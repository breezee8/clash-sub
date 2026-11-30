#!/usr/bin/env python3
"""四层真实代理测试（多实例并发版）。

四层严格分开统计（任务书 §5）：
  L1 tcp_reachable    端口能连上
  L2 handshake_ok     协议握手/认证通过
  L3 proxy_request_ok 经代理访问受控 HTTPS 目标成功
  L4 download_mbps    有限下载测速

未测字段写 None，不伪造。

并发策略：Mihomo 的 selector 是全局切换，单实例无法并行测多节点。
所以起多个实例（不同端口），每个实例负责一组节点，组间并行。
"""
from __future__ import annotations

import json
import os
import shutil
import socket
import subprocess
import sys
import tempfile
import threading
import time
import urllib.error
import urllib.parse
import urllib.request

import yaml

DEFAULT_TARGETS = {
    "probe_url": "https://www.gstatic.com/generate_204",
    # 多个候选下载目标，按顺序尝试，第一个成功的为准
    # speed.cloudflare.com 在多数免费 HTTP 代理上不可达（实测），已移除
    "download_urls": [
        "https://www.gstatic.com/firebasejs/10.7.1/firebase-app.js",
        "https://proof.ovh.net/files/1Mb.dat",
    ],
}

# 超时收紧，避免坏节点拖慢整体
T_DELAY_MS = 6000
T_REQUEST = 10
T_DOWNLOAD = 20
T_TCP = 2.0

# 只有这些协议是 TCP 传输，可以做端口预筛。
# hysteria2 / tuic 走 UDP，TCP 连不上是正常的，预筛会把它们全部误杀。
TCP_PROTOCOLS = {"ss", "vmess", "trojan", "vless", "http", "socks5", "anytls", "snell"}


def find_mihomo(explicit: str | None = None) -> str | None:
    if explicit and os.path.isfile(explicit):
        return explicit
    env = os.environ.get("MIHOMO_BIN")
    if env and os.path.isfile(env):
        return env
    for name in ("mihomo", "mihomo-windows-amd64-compatible.exe",
                 "mihomo-linux-amd64-compatible", "clash-meta", "verge-mihomo"):
        p = shutil.which(name)
        if p:
            return p
    here = os.path.dirname(os.path.abspath(__file__))
    for rel in ("mihomo", "mihomo-windows-amd64-compatible.exe",
                "mihomo-linux-amd64-compatible"):
        cand = os.path.normpath(os.path.join(here, "..", "bin", rel))
        if os.path.isfile(cand):
            return cand
    return None


class MihomoHarness:
    def __init__(self, binary, nodes, port, api_port, workdir=None):
        self.binary = binary
        self.nodes = nodes
        self.port = port
        self.api_port = api_port
        self.workdir = workdir or tempfile.mkdtemp(prefix=f"mihomo-{port}-")
        self.proc = None

    def __enter__(self):
        cfg = {
            "mixed-port": self.port,
            "allow-lan": False,
            # 必须是 rule 模式：只有 rule 模式下 MATCH,T 才会生效。
            # 用 global 时流量走 GLOBAL 组，而这里只切了 T 组，
            # 会导致 curl 实际走直连，把不可用节点误判为可用。
            "mode": "rule",
            "log-level": "silent",
            "external-controller": f"127.0.0.1:{self.api_port}",
            "unified-delay": True,
            "tcp-concurrent": True,
            "proxies": self.nodes,
            "proxy-groups": [{"name": "T", "type": "select",
                              "proxies": [n["name"] for n in self.nodes] or ["DIRECT"]}],
            "rules": ["MATCH,T"],
        }
        path = os.path.join(self.workdir, "c.yaml")
        with open(path, "w", encoding="utf-8") as f:
            yaml.safe_dump(cfg, f, allow_unicode=True, sort_keys=False, width=10**6)

        env = dict(os.environ)
        for k in ("HTTPS_PROXY", "HTTP_PROXY", "https_proxy", "http_proxy"):
            env.pop(k, None)

        self.proc = subprocess.Popen(
            [self.binary, "-d", self.workdir, "-f", path],
            stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, env=env)
        for _ in range(30):
            try:
                with urllib.request.urlopen(
                        f"http://127.0.0.1:{self.api_port}/version", timeout=2) as r:
                    if r.status == 200:
                        return self
            except Exception:
                time.sleep(0.3)
        self.__exit__(None, None, None)
        raise RuntimeError("mihomo start timeout")

    def __exit__(self, *exc):
        if self.proc and self.proc.poll() is None:
            try:
                self.proc.terminate()
                self.proc.wait(timeout=4)
            except Exception:
                try:
                    self.proc.kill()
                except Exception:
                    pass

    def _select(self, name):
        body = json.dumps({"name": name}).encode()
        req = urllib.request.Request(
            f"http://127.0.0.1:{self.api_port}/proxies/T", data=body, method="PUT",
            headers={"Content-Type": "application/json"})
        try:
            with urllib.request.urlopen(req, timeout=4) as r:
                return r.status in (200, 204)
        except Exception:
            return False

    def _delay(self, name, url):
        q = urllib.parse.quote(name, safe="")
        u = (f"http://127.0.0.1:{self.api_port}/proxies/{q}/delay"
             f"?url={urllib.parse.quote(url, safe='')}&timeout={T_DELAY_MS}")
        try:
            with urllib.request.urlopen(u, timeout=T_DELAY_MS / 1000 + 3) as r:
                d = json.loads(r.read())
            v = d.get("delay")
            return int(v) if isinstance(v, (int, float)) and v > 0 else None
        except Exception:
            return None

    def _curl(self, url, timeout):
        # --noproxy "" 必须显式给：环境里的 NO_PROXY/no_proxy 会让 curl
        # 绕过 -x 指定的代理，测出来的就是直连速度。
        cmd = ["curl", "-sS", "-o", os.devnull, "-m", str(timeout), "--ssl-no-revoke",
               "--noproxy", "",
               "-x", f"http://127.0.0.1:{self.port}",
               "-w", "%{http_code} %{time_total} %{size_download}", url]
        try:
            r = subprocess.run(cmd, capture_output=True, text=True, timeout=timeout + 5)
            if r.returncode != 0:
                return None, 0.0, 0
            parts = r.stdout.strip().split()
            if len(parts) >= 3:
                return int(parts[0]), float(parts[1]), int(parts[2])
        except Exception:
            pass
        return None, 0.0, 0

    def test_one(self, node, rounds=1, targets=None):
        t = targets or DEFAULT_TARGETS
        name = node["name"]
        rounds = max(1, int(rounds))
        res = {
            "tcp_reachable": None, "handshake_ok": None, "proxy_request_ok": None,
            "latency_ms": None, "download_mbps": None, "success_rate": None,
            "sample_count": 0,
            "tested_at": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
            "failure_reason": "",
        }

        # L1：只有 TCP 系协议才做端口探测。
        # hysteria2 / tuic 是 UDP 协议，TCP 连不上是正常的，不能据此判死。
        if node.get("type") in TCP_PROTOCOLS:
            try:
                s = socket.create_connection((str(node["server"]), int(node["port"])),
                                             timeout=T_TCP)
                s.close()
                res["tcp_reachable"] = True
            except Exception as e:
                res["tcp_reachable"] = False
                res["failure_reason"] = f"tcp:{type(e).__name__}"
                return res

        if not self._select(name):
            res["failure_reason"] = "select_failed"
            return res

        # L2
        lats = []
        for _ in range(rounds):
            ms = self._delay(name, t["probe_url"])
            if ms is not None:
                lats.append(ms)
        res["handshake_ok"] = bool(lats)
        if not lats:
            res["failure_reason"] = "handshake_failed"
            return res
        res["latency_ms"] = int(sum(lats) / len(lats))

        # L3：真跑 rounds 次请求，成功率按真实结果算，不拿下载结果顶替
        expected = int(t.get("expected_status", 204))
        ok_count = 0
        last_code = None
        for _ in range(rounds):
            code, _secs, _size = self._curl(t["probe_url"], T_REQUEST)
            last_code = code
            if code is not None and code == expected:
                ok_count += 1
        res["sample_count"] = rounds
        res["success_rate"] = round(ok_count / rounds, 3)
        res["proxy_request_ok"] = ok_count > 0
        if ok_count == 0:
            res["failure_reason"] = f"proxy_http:{last_code}"
            return res

        # L4：下载测速，失败只影响速度分，不篡改成功率
        urls = t.get("download_urls") or ([t["download_url"]] if t.get("download_url") else [])
        dl_code = None
        for url in urls:
            dcode, dsecs, dsize = self._curl(url, T_DOWNLOAD)
            dl_code = dcode
            if dcode and 200 <= dcode < 300 and dsecs > 0.03 and dsize > 1024:
                res["download_mbps"] = round((dsize * 8) / dsecs / 1_000_000, 2)
                break
        if res["download_mbps"] is None and dl_code is not None:
            res["failure_reason"] = f"download:{dl_code}"
        return res


def _prefilter_tcp(nodes, workers=50):
    """只对 TCP 系协议做端口预筛，UDP 协议原样放行到 L2。

    以前对所有节点做 TCP 探测，hysteria2/tuic 会被全部判死，
    等于把可用的 UDP 节点系统性丢弃。
    """
    from concurrent.futures import ThreadPoolExecutor

    tcp_nodes = [n for n in nodes if n.get("type") in TCP_PROTOCOLS]
    udp_nodes = [n for n in nodes if n.get("type") not in TCP_PROTOCOLS]

    def probe(n):
        try:
            s = socket.create_connection((str(n["server"]), int(n["port"])), timeout=T_TCP)
            s.close()
            return True
        except Exception:
            return False

    if tcp_nodes:
        with ThreadPoolExecutor(max_workers=workers) as ex:
            oks = list(ex.map(probe, tcp_nodes))
        alive = [n for n, ok in zip(tcp_nodes, oks) if ok]
        dead = len(tcp_nodes) - len(alive)
    else:
        alive, dead = [], 0
    return alive + udp_nodes, dead


def test_batch(nodes, binary=None, rounds=1, concurrency=6, max_nodes=None):
    """多实例并发测试。concurrency 同时运行的 mihomo 实例数。"""
    if not nodes:
        return []

    bin_path = find_mihomo(binary)
    if not bin_path:
        print("  [skip] 未找到 mihomo，无法做真实代理测试")
        return [{"name": n["name"], "tcp_reachable": None, "handshake_ok": None,
                 "proxy_request_ok": None, "latency_ms": None, "download_mbps": None,
                 "success_rate": None, "sample_count": 0,
                 "tested_at": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
                 "failure_reason": "mihomo_binary_missing"} for n in nodes]

    # TCP 预筛
    alive, dead = _prefilter_tcp(nodes)
    print(f"      TCP 预筛：可达 {len(alive)}，不可达 {dead}（不可达不进入代理测试）")

    results = []
    # 不可达的直接记 L1 失败
    alive_ids = {id(n) for n in alive}
    for n in nodes:
        if id(n) not in alive_ids:
            results.append({
                "name": n["name"], "tcp_reachable": False, "handshake_ok": None,
                "proxy_request_ok": None, "latency_ms": None, "download_mbps": None,
                "success_rate": None, "sample_count": 0,
                "tested_at": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
                "failure_reason": "tcp:unreachable",
            })

    if max_nodes and len(alive) > max_nodes:
        print(f"      限制测试数量为前 {max_nodes} 个")
        alive = alive[:max_nodes]

    if not alive:
        return results

    workers = max(1, min(concurrency, len(alive)))
    chunk_size = (len(alive) + workers - 1) // workers
    chunks = [alive[i:i + chunk_size] for i in range(0, len(alive), chunk_size)]

    lock = threading.Lock()
    done = [0]

    def run_chunk(idx, chunk):
        port = 7911 + idx
        api = 9111 + idx
        out = []
        try:
            with MihomoHarness(bin_path, chunk, port, api) as h:
                for n in chunk:
                    r = h.test_one(n, rounds=rounds)
                    r["name"] = n["name"]
                    out.append(r)
                    with lock:
                        done[0] += 1
                        if done[0] % 10 == 0:
                            print(f"      进度 {done[0]}/{len(alive)}")
        except Exception as e:  # noqa: BLE001
            for n in chunk:
                out.append({
                    "name": n["name"], "tcp_reachable": True, "handshake_ok": None,
                    "proxy_request_ok": None, "latency_ms": None,
                    "download_mbps": None, "success_rate": None, "sample_count": 0,
                    "tested_at": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
                    "failure_reason": f"harness:{type(e).__name__}"})
        return out

    from concurrent.futures import ThreadPoolExecutor
    with ThreadPoolExecutor(max_workers=workers) as ex:
        futures = [ex.submit(run_chunk, i, c) for i, c in enumerate(chunks)]
        for f in futures:
            results.extend(f.result())

    return results


if __name__ == "__main__":
    path = sys.argv[1] if len(sys.argv) > 1 else "mobile-compat.yaml"
    limit = int(sys.argv[2]) if len(sys.argv) > 2 else 20
    d = yaml.safe_load(open(path, encoding="utf-8"))
    px = (d.get("proxies") or [])[:limit]
    print(f"测试 {len(px)} 个节点（并发 6 实例）")
    t0 = time.time()
    res = test_batch(px, rounds=1, concurrency=6)
    ok = sum(1 for r in res if r.get("proxy_request_ok"))
    dl = sum(1 for r in res if r.get("download_mbps") is not None)
    print(f"耗时 {time.time()-t0:.0f}s  代理可用 {ok}/{len(res)}  测速成功 {dl}")
    for r in sorted(res, key=lambda x: (x.get("latency_ms") or 99999))[:15]:
        print(f"  {r['name'][:30]:<32} {r.get('latency_ms') or '-':>5}ms "
              f"{r.get('download_mbps') or '-':>6}Mbps  {r.get('failure_reason') or 'OK'}")
