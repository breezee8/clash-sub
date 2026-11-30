#!/usr/bin/env python3
"""抓取公开 Clash 节点源，安全过滤 + 真实代理测试 + 评分 + 分级订阅 + 报告。

2.0 流水线：
  [1] 载入源清单              config/sources.yaml
  [2] 抓取解析去重            dedupe 键含凭证/传输指纹
  [3] 安全过滤（硬门槛）       security_check.py：白名单 + 地址 + 强制改写
  [4] 生成脱敏指纹            fingerprint.py
  [5] 四层真实代理测试         test_nodes.py：跑 mihomo，TCP/握手/请求/测速分开统计
  [6] 评分 + 历史              score_nodes.py + history.py
  [7] 分级订阅 + 发布门槛      generate_subscriptions.py
  [8] 报告                    generate_report.py → REPORT.md / REPORT.json / docs/

用法：
  python scripts/fetch_nodes.py                 完整流程
  python scripts/fetch_nodes.py --no-proxy-test  跳过代理测试（快速调试）
"""
from __future__ import annotations

import base64
import hashlib
import json
import os
import socket
import sys
import time
import urllib.error
import urllib.request
from concurrent.futures import ThreadPoolExecutor

import yaml

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from security_check import load_security_config, sanitize_batch          # noqa: E402
from fingerprint import node_fingerprint                                  # noqa: E402
from test_nodes import test_batch, find_mihomo                            # noqa: E402
from score_nodes import score_batch, load_score_config                          # noqa: E402
import history as hist_mod                                               # noqa: E402
import generate_subscriptions as subgen                                  # noqa: E402
import generate_report as reportgen                                      # noqa: E402

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DEFAULT_SOURCES = os.path.join(ROOT, "config", "sources.yaml")
DEFAULT_SECURITY = os.path.join(ROOT, "config", "security.yaml")
DEFAULT_RUNTIME = os.path.join(ROOT, "config", "runtime.yaml")
DEFAULT_WEIGHTS = os.path.join(ROOT, "config", "score.yaml")


# ======================================================================
# 配置
# ======================================================================

def _load_yaml(path: str, default=None):
    try:
        with open(path, encoding="utf-8") as f:
            return yaml.safe_load(f) or (default if default is not None else {})
    except FileNotFoundError:
        return default if default is not None else {}


def _load_dotenv(path: str) -> dict:
    """读简单的 KEY=VALUE 文件（.env.private）。"""
    out = {}
    try:
        with open(path, encoding="utf-8") as f:
            for line in f:
                line = line.strip()
                if not line or line.startswith("#") or "=" not in line:
                    continue
                k, v = line.split("=", 1)
                out[k.strip()] = v.strip().strip('"').strip("'")
    except FileNotFoundError:
        pass
    return out


def load_sources(path: str = DEFAULT_SOURCES) -> list[dict]:
    data = _load_yaml(path, {})
    items = data.get("sources") or []
    if not items:
        print("  [warn] sources.yaml 缺失或为空，使用内置兜底源")
        items = [{
            "id": "ruk1ng001", "name": "Ruk1ng001/freeSub",
            "url": "https://raw.githubusercontent.com/Ruk1ng001/freeSub/main/clash.yaml",
            "enabled": True, "format": "auto", "timeout": 30, "retries": 1,
            "max_bytes": 4194304,
        }]

    dotenv = _load_dotenv(os.path.join(ROOT, ".env.private"))

    active = []
    for src in items:
        if not src.get("enabled", True):
            continue
        # 私有源：地址从环境变量或 .env.private 读
        env_key = src.get("url_env")
        if env_key:
            url = os.environ.get(env_key) or dotenv.get(env_key)
            if not url:
                print(f"  [skip] {src.get('id')}: 未设置 {env_key}（私有源已跳过）")
                continue
            src = dict(src)
            src["url"] = url
        if not src.get("url"):
            continue
        active.append(src)
    return active


# ======================================================================
# 抓取解析
# ======================================================================

def fetch_source(src: dict, runtime: dict) -> tuple[str | None, str | None, dict]:
    url = src["url"]
    timeout = int(src.get("timeout", runtime.get("fetch", {}).get("timeout", 30)))
    retries = int(src.get("retries", 1))
    max_bytes = int(src.get("max_bytes",
                            runtime.get("fetch", {}).get("max_source_bytes", 8388608)))
    ua = runtime.get("fetch", {}).get("user_agent", "clash-meta/1.19")

    last_err = ""
    for attempt in range(1, retries + 1):
        try:
            req = urllib.request.Request(url, headers={"User-Agent": ua})
            with urllib.request.urlopen(req, timeout=timeout) as r:
                raw = r.read(max_bytes + 1)
            if len(raw) > max_bytes:
                return None, None, {"ok": False, "error": "response_too_large",
                                    "bytes": len(raw), "attempts": attempt}
            text = raw.decode("utf-8", errors="ignore")
            fmt = src.get("format", "auto")
            if fmt == "auto":
                fmt = "clash" if "proxies:" in text[:2000] else "base64"

            if fmt == "clash":
                return text, None, {"ok": True, "bytes": len(raw),
                                    "attempts": attempt, "format": "clash"}
            decoded = text
            if "://" not in text:
                try:
                    decoded = base64.b64decode(
                        text + "=" * (-len(text) % 4)).decode("utf-8", errors="ignore")
                except Exception:
                    return None, None, {"ok": False, "error": "base64_decode_failed",
                                        "bytes": len(raw), "attempts": attempt}
            return None, decoded, {"ok": True, "bytes": len(raw),
                                   "attempts": attempt, "format": "base64"}
        except urllib.error.HTTPError as e:
            last_err = f"http_{e.code}"
        except (urllib.error.URLError, socket.timeout, TimeoutError) as e:
            last_err = f"network_{type(e).__name__}"
        except Exception as e:  # noqa: BLE001
            last_err = f"error_{type(e).__name__}"
        if attempt < retries:
            time.sleep(min(2 ** attempt, 5))
    return None, None, {"ok": False, "error": last_err or "unknown", "attempts": retries}


def parse_links(text: str) -> list[dict]:
    out: list[dict] = []
    for line in text.splitlines():
        line = line.strip()
        if not line or "://" not in line:
            continue
        try:
            scheme, rest = line.split("://", 1)
            tag = ""
            if "#" in rest:
                rest, tag = rest.split("#", 1)
            if scheme == "ss":
                b64, hostpart = rest.rsplit("@", 1)
                info = base64.urlsafe_b64decode(
                    b64 + "=" * (-len(b64) % 4)).decode("utf-8", errors="ignore")
                cipher, pwd = info.split(":", 1)
                host, port = hostpart.rsplit(":", 1)
                out.append({"name": tag or host, "type": "ss", "server": host,
                            "port": int(port), "cipher": cipher, "password": pwd,
                            "udp": True})
            elif scheme in ("http", "https"):
                cred, hostpart = (rest.rsplit("@", 1) if "@" in rest else (None, rest))
                host, port = hostpart.rsplit(":", 1)
                p = {"name": tag or host, "type": "http", "server": host,
                     "port": int(port), "tls": scheme == "https"}
                if cred:
                    u, pw = cred.split(":", 1)
                    p["username"], p["password"] = u, pw
                out.append(p)
            elif scheme == "socks5":
                hostpart = rest.rsplit("@", 1)[-1]
                host, port = hostpart.rsplit(":", 1)
                out.append({"name": tag or host, "type": "socks5", "server": host,
                            "port": int(port)})
        except Exception:
            continue
    return out


# ======================================================================
# 指纹与去重
# ======================================================================

def credential_fingerprint(node: dict, length: int = 12) -> str:
    parts = []
    for key in ("password", "uuid", "username", "cipher", "alterId"):
        v = node.get(key)
        if v is not None:
            parts.append(f"{key}={v}")
    if not parts:
        return ""
    return hashlib.sha256("|".join(parts).encode()).hexdigest()[:length]


def transport_fingerprint(node: dict, length: int = 8) -> str:
    parts = []
    for key in ("network", "sni", "servername", "plugin"):
        v = node.get(key)
        if v:
            parts.append(f"{key}={v}")
    ws = node.get("ws-opts")
    if isinstance(ws, dict):
        parts.append(f"ws_path={ws.get('path', '')}")
        hdrs = ws.get("headers")
        if isinstance(hdrs, dict) and hdrs.get("Host"):
            parts.append(f"ws_host={hdrs['Host']}")
    grpc = node.get("grpc-opts")
    if isinstance(grpc, dict):
        parts.append(f"grpc={grpc.get('grpc-service-name', '')}")
    if not parts:
        return ""
    return hashlib.sha256("|".join(parts).encode()).hexdigest()[:length]


def dedupe_key(node: dict, dedupe_cfg: dict) -> tuple:
    base = (node.get("type"), str(node.get("server")).lower(), int(node.get("port", 0)))
    if dedupe_cfg.get("include_credential_fingerprint", True):
        base += (credential_fingerprint(node),)
    if dedupe_cfg.get("include_transport_fingerprint", True):
        base += (transport_fingerprint(node),)
    return base


# ======================================================================
# TCP 探测（仅参考）
# ======================================================================

def tcp_probe(server: str, port: int, timeout: float = 2.5) -> bool:
    try:
        s = socket.create_connection((server, int(port)), timeout=timeout)
        s.close()
        return True
    except Exception:
        return False


# ======================================================================
# 工具
# ======================================================================

def count_existing(path: str) -> int:
    try:
        with open(path, encoding="utf-8") as f:
            data = yaml.safe_load(f) or {}
        return len(data.get("proxies") or [])
    except Exception:
        return 0


def atomic_write(path: str, content: str) -> None:
    tmp = f"{path}.tmp"
    with open(tmp, "w", encoding="utf-8") as f:
        f.write(content)
        f.flush()
        os.fsync(f.fileno())
    os.replace(tmp, path)


def ensure_unique_names(nodes: list[dict], max_len: int = 60) -> int:
    """保证节点名唯一。

    mihomo 里节点名是主键：重名会让分组引用串号，
    也会让 {name: result} 的测速结果互相覆盖——
    一个失败的节点可能借到另一个同名节点的成功结果，从而被误发布。
    """
    used: set[str] = set()
    renamed = 0
    for n in nodes:
        base = str(n.get("name") or f"{n.get('type')}-{n.get('server')}-{n.get('port')}")
        name = base
        i = 1
        while name in used:
            i += 1
            suffix = f"#{i}"
            name = base[: max(1, max_len - len(suffix))] + suffix
        if name != base:
            n["name"] = name
            renamed += 1
        used.add(name)
    return renamed


def _prev_run_had_proxy_test() -> bool:
    """上一次运行是否包含真实代理测试（读 data/sources_status.json）。"""
    try:
        with open("data/sources_status.json", encoding="utf-8") as f:
            d = json.load(f)
        return "proxy_request_ok" in (d.get("summary") or {})
    except Exception:
        return False


def _write_status(sources_status: dict, run_summary: dict) -> None:
    path = "data/sources_status.json"
    os.makedirs("data", exist_ok=True)
    payload = {
        "run_at": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
        "sources": sources_status,
        "summary": run_summary,
    }
    try:
        atomic_write(path, json.dumps(payload, ensure_ascii=False, indent=1))
    except Exception as e:  # noqa: BLE001
        print(f"      [warn] 状态文件写入失败: {e}")


# ======================================================================
# 主流程
# ======================================================================

def main() -> int:
    t_start = time.time()
    sources = load_sources()
    sec = load_security_config(DEFAULT_SECURITY)
    runtime = _load_yaml(DEFAULT_RUNTIME, {})
    dedupe_cfg = runtime.get("dedupe", {})
    limits = sec.get("limits", {})
    publish = sec.get("publish", {})
    max_candidates = int(limits.get("max_candidates", 10000))
    skip_proxy = "--no-proxy-test" in sys.argv

    print(f"[1/8] 载入 {len(sources)} 个启用源")

    # ---------- 抓取 ----------
    raw_nodes: list[dict] = []
    seen: set = set()
    status: dict = {}
    parsed_total = 0

    for src in sources:
        sid = src.get("id") or src.get("name") or "unknown"
        yaml_text, links, st = fetch_source(src, runtime)
        items: list[dict] = []
        if yaml_text:
            try:
                data = yaml.safe_load(yaml_text) or {}
                if not isinstance(data, dict):
                    st = {"ok": False, "error": "yaml_not_mapping"}
                    items = []
                else:
                    raw_items = data.get("proxies") or []
                    if not isinstance(raw_items, list):
                        st = {"ok": False, "error": "proxies_not_list"}
                        items = []
                    else:
                        items = [x for x in raw_items if isinstance(x, dict)]
            except Exception as e:  # noqa: BLE001
                st = {"ok": False, "error": f"yaml_parse:{type(e).__name__}"}
                items = []
        elif links:
            items = parse_links(links)

        got = 0
        is_private = bool(src.get("private"))
        for p in items:
            if not isinstance(p, dict):
                continue
            try:
                key = dedupe_key(p, dedupe_cfg)
            except Exception:
                continue
            if key in seen:
                continue
            seen.add(key)
            # 标记来源，供后续分组与命名使用
            p["_src_id"] = sid
            p["_src_name"] = src.get("name") or sid
            p["_private"] = is_private
            raw_nodes.append(p)
            got += 1
            if len(raw_nodes) >= max_candidates:
                break

        parsed_total += got
        status[sid] = {
            "name": src.get("name"), "ok": bool(st.get("ok")),
            "error": st.get("error", ""), "items": got,
            "bytes": st.get("bytes", 0), "attempts": st.get("attempts", 0),
            "checked_at": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
        }
        flag = "ok" if st.get("ok") else f"FAIL({st.get('error')})"
        print(f"      {sid:<12} {flag:<24} +{got}")

    print(f"[2/8] 候选池 {len(raw_nodes)} 个（解析成功 {parsed_total}）")

    # ---------- 安全过滤 ----------
    sec_stats = sanitize_batch(raw_nodes, sec)
    accepted = sec_stats.accepted
    sec_summary = sec_stats.summary()
    print(f"[3/8] 安全过滤：通过 {len(accepted)}，拒绝 {len(sec_stats.rejected)}")
    if sec_stats.rejected:
        from collections import Counter
        for code, cnt in Counter(r["code"] for r in sec_stats.rejected).most_common(8):
            print(f"      reject {code:<32} {cnt}")
    if sec_stats.dropped_fields:
        top = sorted(sec_stats.dropped_fields.items(), key=lambda x: -x[1])[:6]
        print(f"      丢弃未知字段: {dict(top)}")
    if sec_stats.rewritten_fields:
        print(f"      强制改写字段: {sec_stats.rewritten_fields}")

    # 节点名去重：必须在测速之前，否则结果会按名字互相覆盖
    renamed = ensure_unique_names(accepted)
    if renamed:
        print(f"      重名节点改名 {renamed} 个（避免测速结果串号）")

    # ---------- 指纹 ----------
    for p in accepted:
        p["_fp"] = node_fingerprint(p)
    print(f"[4/8] 已生成脱敏指纹 {len(accepted)} 个")

    # ---------- 四层代理测试 ----------
    untested: list[str] = []
    tests: list[dict] = []
    analysis_only = False
    if skip_proxy:
        print("[5/8] 已跳过代理测试（--no-proxy-test）→ 仅分析，不发布订阅")
        untested.append("真实代理测试：被 --no-proxy-test 显式跳过")
        pool = []
        analysis_only = True
    else:
        bin_path = find_mihomo()
        if not bin_path:
            print("[5/8] 未找到 mihomo → 无法做真实代理测试，仅分析，不发布订阅")
            untested.append("真实代理测试：未找到 mihomo 可执行文件")
            pool = []
            analysis_only = True
        else:
            print(f"[5/8] 真实代理测试中…（{os.path.basename(bin_path)}）")
            # 私有节点优先测，避免因测试量上限被漏掉
            accepted.sort(key=lambda x: 0 if x.get("_private") else 1)
            n_priv = sum(1 for x in accepted if x.get("_private"))
            if n_priv:
                print(f"      私有节点 {n_priv} 个优先测试")
            probe_cfg = runtime.get("proxy_test", {})
            tests = test_batch(
                accepted, binary=bin_path,
                rounds=int(probe_cfg.get("rounds", 1)),
                concurrency=int(probe_cfg.get("max_workers", 10)),
                max_nodes=int(probe_cfg.get("max_nodes", 600)),
            )
            tmap = {t["name"]: t for t in tests}
            pool = [p for p in accepted
                    if tmap.get(p["name"], {}).get("proxy_request_ok")]
            n_tcp = sum(1 for t in tests if t.get("tcp_reachable"))
            n_hs = sum(1 for t in tests if t.get("handshake_ok"))
            n_req = sum(1 for t in tests if t.get("proxy_request_ok"))
            n_dl = sum(1 for t in tests if t.get("download_mbps") is not None)
            print(f"      TCP {n_tcp} / 握手 {n_hs} / 代理请求 {n_req} / 测速 {n_dl}")

    # ---------- 评分 + 历史 ----------
    hist_path = runtime.get("paths", {}).get("history_file", "data/history.json")
    history = hist_mod.load(hist_path)
    score_cfg = load_score_config(DEFAULT_WEIGHTS)

    tmap = {t["name"]: t for t in tests}
    enriched = []
    for p in pool:
        t = dict(tmap.get(p["name"], {}))
        for k, default in (("latency_ms", None), ("download_mbps", None),
                           ("success_rate", None), ("sample_count", 0),
                           ("proxy_request_ok", None), ("handshake_ok", None),
                           ("tcp_reachable", None)):
            t.setdefault(k, default)
        t["fingerprint"] = p.get("_fp")
        t["type"] = p.get("type")
        t["server"] = p.get("server")
        t["_node"] = p
        enriched.append(t)

    scored_tests = score_batch(enriched, history.get("nodes", {}), config=score_cfg)
    scored = []
    for st in scored_tests:
        node = st.pop("_node")
        merged = dict(node)
        merged.update(st)
        scored.append(merged)

    # 历史要记录「所有被测试过的节点」，包括失败的。
    # 只喂成功节点的话 online_rate 永远接近 1，历史分就失去区分度了。
    node_by_name = {p.get("name"): p for p in accepted}
    hist_results = []
    for t in tests:
        node = node_by_name.get(t.get("name")) or {}
        hist_results.append({
            "fingerprint": node.get("_fp"),
            "type": node.get("type"),
            "server": node.get("server"),
            "proxy_request_ok": t.get("proxy_request_ok"),
            "latency_ms": t.get("latency_ms"),
            "download_mbps": t.get("download_mbps"),
        })
    hist_mod.update(history, hist_results,
                    ttl_days=int(runtime.get("retention", {}).get("history_days", 30)))
    hist_mod.save(hist_path, history)
    hstats = hist_mod.stats(history)

    tiers = {"fast": 0, "stable": 0, "pool": 0}
    for s in scored:
        key = s.get("tier", "pool")
        tiers[key] = tiers.get(key, 0) + 1
    print(f"[6/8] 评分完成：fast {tiers['fast']} / stable {tiers['stable']} / "
          f"pool {tiers['pool']}；历史跟踪 {hstats.get('tracked', 0)} 个")

    # ---------- 仅分析模式：不发布订阅 ----------
    if analysis_only:
        report_ctx = {
            "run_id": os.environ.get("GITHUB_RUN_ID", ""),
            "commit": os.environ.get("GITHUB_SHA", "")[:8],
            "duration_sec": round(time.time() - t_start, 1),
            "candidates": len(raw_nodes), "parsed": parsed_total,
            "deduped": len(raw_nodes), "security": sec_summary,
            "sources": status, "tests": [], "scored": [],
            "subscriptions": {}, "untested": untested,
        }
        data = reportgen.build(report_ctx)
        md_path, js_path = reportgen.write(".", data)
        print(f"[analysis] 报告已生成：{md_path} / {js_path}")
        print("[analysis] 未做真实代理测试，订阅文件保持原样不动")
        _write_status(status, {"ok": False, "reason": "analysis_only",
                               "candidates": len(raw_nodes),
                               "security_passed": len(accepted)})
        return 0

    # ---------- 发布门槛 ----------
    min_nodes = int(publish.get("min_publish_nodes", 30))
    min_ratio = float(publish.get("min_retain_ratio", 0.5))
    if len(scored) < min_nodes:
        print(f"[FAIL] 合格节点 {len(scored)} < 门槛 {min_nodes}，拒绝覆盖旧订阅")
        _write_status(status, {"ok": False, "reason": "below_min_publish",
                               "final": len(scored), "min": min_nodes})
        return 1
    # 保留比例检查只在「上一份也是真实测试结果」时生效。
    # 首次从「仅 TCP 探测」切换到「真实代理测试」时，可用数会大幅下降，
    # 此时保留比例检查会误判为异常。
    prev = count_existing("mobile-compat.yaml")
    prev_was_tested = _prev_run_had_proxy_test()
    if prev and prev_was_tested and len(scored) < prev * min_ratio:
        print(f"[FAIL] 本次 {len(scored)} < 上一份 {prev} 的 {min_ratio:.0%}，拒绝覆盖")
        _write_status(status, {"ok": False, "reason": "retain_ratio_too_low",
                               "final": len(scored), "previous": prev})
        return 1
    if prev and not prev_was_tested:
        print(f"      [note] 上一份 {prev} 个为未测试节点，本次真实可用 "
              f"{len(scored)} 个，跳过保留比例检查")

    # ---------- 分级订阅 ----------
    compat = set(sec.get("compat_protocols") or
                 ["ss", "vmess", "trojan", "socks5", "http"])
    subs = subgen.generate(scored, out_dir=".", on_progress=lambda m: print(m),
                           compat_protocols=compat)
    ok_subs = [k for k, v in subs.items() if v.get("ok") and v.get("published")]
    if not ok_subs:
        print("[FAIL] 本轮没有任何订阅真正写入（事务未提交），保留旧文件")
        _write_status(status, {"ok": False, "reason": "publish_not_committed",
                               "detail": subs})
        return 1
    print(f"[7/8] 订阅生成：{', '.join(ok_subs)}")

    # ---------- 报告 ----------
    report_ctx = {
        "run_id": os.environ.get("GITHUB_RUN_ID", ""),
        "commit": os.environ.get("GITHUB_SHA", "")[:8],
        "duration_sec": round(time.time() - t_start, 1),
        "candidates": len(raw_nodes),
        "parsed": parsed_total,
        "deduped": len(raw_nodes),
        "security": sec_summary,
        "sources": status,
        "tests": tests,
        "scored": scored,
        "subscriptions": subs,
        "untested": untested,
    }
    data = reportgen.build(report_ctx)
    md_path, js_path = reportgen.write(".", data)
    # docs 只需要 JSON（index.html 读它），不写重复的 Markdown
    os.makedirs("docs", exist_ok=True)
    reportgen.write_json("docs", data)
    print(f"[8/8] 报告：{md_path} / {js_path} / docs/REPORT.json")

    _write_status(status, {
        "ok": True, "final": len(scored),
        "candidates": len(raw_nodes),
        "security_passed": len(accepted),
        "security_rejected": len(sec_stats.rejected),
        "proxy_request_ok": sum(1 for t in tests if t.get("proxy_request_ok")),
        "tiers": tiers,
        "subscriptions": {k: v.get("count", 0) for k, v in subs.items() if v.get("ok")},
        "duration_sec": round(time.time() - t_start, 1),
    })
    print(f"完成，耗时 {time.time() - t_start:.1f}s")
    return 0


if __name__ == "__main__":
    sys.exit(main())
