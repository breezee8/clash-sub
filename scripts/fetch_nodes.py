#!/usr/bin/env python3
"""抓取公开 Clash 节点源，安全过滤后生成订阅文件。

2.0 阶段 B 改造点（对应 AUDIT_REPORT）：
  B1  源清单来自 config/sources.yaml，运行后写 data/sources_status.json
  B2  安全策略来自 config/security.yaml
  B3  节点必须过 security_check.py 白名单，skip-cert-verify 强制 false（P0-1）
  B4  地址校验交给 ipaddress 全覆盖（P2-6）
  B5  发布前校验门槛，未达标不覆盖旧文件（P0-4）
  P1-5 去重键加入凭证/传输指纹，避免误删同服务器不同凭证的节点

保留不变：输出文件名 mobile-compat.yaml / desktop-compat.yaml，
旧订阅地址继续有效（任务书 §8 兼容迁移）。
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
from security_check import load_security_config, sanitize_batch  # noqa: E402

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DEFAULT_SOURCES = os.path.join(ROOT, "config", "sources.yaml")
DEFAULT_SECURITY = os.path.join(ROOT, "config", "security.yaml")
DEFAULT_RUNTIME = os.path.join(ROOT, "config", "runtime.yaml")


# ----------------------------------------------------------------------
# 配置加载
# ----------------------------------------------------------------------

def _load_yaml(path: str, default=None):
    try:
        with open(path, encoding="utf-8") as f:
            return yaml.safe_load(f) or (default if default is not None else {})
    except FileNotFoundError:
        return default if default is not None else {}


def load_sources(path: str = DEFAULT_SOURCES) -> list[dict]:
    data = _load_yaml(path, {})
    items = data.get("sources") or []
    if not items:
        # 配置文件缺失时的兜底，保证脚本仍可运行
        print("  [warn] sources.yaml 缺失或为空，使用内置兜底源")
        items = [{
            "id": "ruk1ng001",
            "name": "Ruk1ng001/freeSub",
            "url": "https://raw.githubusercontent.com/Ruk1ng001/freeSub/main/clash.yaml",
            "enabled": True, "format": "auto",
            "timeout": 30, "retries": 1, "max_bytes": 4194304,
        }]
    return [s for s in items if s.get("enabled", True)]


# ----------------------------------------------------------------------
# 抓取与解析
# ----------------------------------------------------------------------

def fetch_source(src: dict, runtime: dict) -> tuple[str | None, str | None, dict]:
    """返回 (yaml_text, links_text, status)。status 用于健康记录。"""
    url = src["url"]
    timeout = int(src.get("timeout", runtime.get("fetch", {}).get("timeout", 30)))
    retries = int(src.get("retries", 1))
    max_bytes = int(src.get("max_bytes", runtime.get("fetch", {}).get("max_source_bytes", 8388608)))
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

            # 自动判断格式
            fmt = src.get("format", "auto")
            if fmt == "auto":
                fmt = "clash" if "proxies:" in text[:2000] else "base64"

            if fmt == "clash":
                return text, None, {"ok": True, "bytes": len(raw), "attempts": attempt,
                                    "format": "clash"}
            # base64 分享链接
            decoded = text
            if "://" not in text:
                try:
                    decoded = base64.b64decode(text + "=" * (-len(text) % 4)).decode(
                        "utf-8", errors="ignore")
                except Exception:
                    return None, None, {"ok": False, "error": "base64_decode_failed",
                                        "bytes": len(raw), "attempts": attempt}
            return None, decoded, {"ok": True, "bytes": len(raw), "attempts": attempt,
                                   "format": "base64"}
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
    """把分享链接转成 proxy dict。仅支持白名单协议。"""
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
                info = base64.urlsafe_b64decode(b64 + "=" * (-len(b64) % 4)).decode(
                    "utf-8", errors="ignore")
                cipher, pwd = info.split(":", 1)
                host, port = hostpart.rsplit(":", 1)
                out.append({"name": tag or host, "type": "ss", "server": host,
                            "port": int(port), "cipher": cipher, "password": pwd,
                            "udp": True})
            elif scheme in ("http", "https"):
                if "@" in rest:
                    cred, hostpart = rest.rsplit("@", 1)
                else:
                    cred, hostpart = None, rest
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


# ----------------------------------------------------------------------
# 去重指纹
# ----------------------------------------------------------------------

def credential_fingerprint(node: dict, length: int = 12) -> str:
    """对凭证字段做不可逆指纹，只参与去重，不落明文。"""
    parts = []
    for key in ("password", "uuid", "username", "cipher", "alterId"):
        v = node.get(key)
        if v is not None:
            parts.append(f"{key}={v}")
    if not parts:
        return ""
    return hashlib.sha256("|".join(parts).encode()).hexdigest()[:length]


def transport_fingerprint(node: dict, length: int = 8) -> str:
    """传输层参数指纹（ws 路径、grpc 服务名等），避免不同路径被误判重复。"""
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


# ----------------------------------------------------------------------
# TCP 探测（仅端口可达，不作为可用依据）
# ----------------------------------------------------------------------

def tcp_probe(server: str, port: int, timeout: float = 2.5) -> bool:
    try:
        s = socket.create_connection((server, int(port)), timeout=timeout)
        s.close()
        return True
    except Exception:
        return False


# ----------------------------------------------------------------------
# 订阅生成
# ----------------------------------------------------------------------

def build_config(nodes: list[dict], drop_tun: bool) -> dict:
    names = [n["name"] for n in nodes]
    cfg = {
        "mixed-port": 7890,
        "allow-lan": False,
        "mode": "rule",
        "log-level": "warning",
        "ipv6": True,
        "unified-delay": True,
        "tcp-concurrent": True,
        "dns": {
            "enable": True,
            "ipv6": False,
            "enhanced-mode": "fake-ip",
            "fake-ip-range": "198.18.0.1/16",
            "default-nameserver": ["223.5.5.5", "119.29.29.29"],
            "nameserver": ["https://doh.pub/dns-query", "https://dns.alidns.com/dns-query"],
        },
        "proxies": nodes,
        "proxy-groups": [
            {"name": "🚀 节点选择", "type": "select", "proxies": ["♻️ 自动选择", "DIRECT"]},
            {"name": "♻️ 自动选择", "type": "url-test",
             "url": "https://www.gstatic.com/generate_204",
             "interval": 300, "tolerance": 50, "proxies": names},
            {"name": "🎯 全球直连", "type": "select", "proxies": ["DIRECT", "🚀 节点选择"]},
            {"name": "🛑 全球拦截", "type": "select", "proxies": ["REJECT", "DIRECT"]},
            {"name": "🐟 漏网之鱼", "type": "select",
             "proxies": ["🚀 节点选择", "♻️ 自动选择", "DIRECT"]},
        ],
        "rules": [
            "DOMAIN-SUFFIX,lan,🎯 全球直连",
            "DOMAIN-SUFFIX,local,🎯 全球直连",
            "IP-CIDR,127.0.0.0/8,🎯 全球直连,no-resolve",
            "IP-CIDR,10.0.0.0/8,🎯 全球直连,no-resolve",
            "IP-CIDR,172.16.0.0/12,🎯 全球直连,no-resolve",
            "IP-CIDR,192.168.0.0/16,🎯 全球直连,no-resolve",
            "DOMAIN-SUFFIX,cn,🎯 全球直连",
            "GEOIP,CN,🎯 全球直连",
            "MATCH,🐟 漏网之鱼",
        ],
    }
    if not drop_tun:
        cfg["tun"] = {"enable": True, "stack": "mixed", "dns-hijack": ["any:53"],
                      "auto-route": True, "auto-detect-interface": True}
    return cfg


def validate_config(cfg: dict) -> tuple[bool, str]:
    """发布前的最后一道结构校验。"""
    proxies = cfg.get("proxies") or []
    if not proxies:
        return False, "empty_proxies"
    names = {p.get("name") for p in proxies}
    if len(names) != len(proxies):
        return False, "duplicate_names"
    for g in cfg.get("proxy-groups") or []:
        for target in g.get("proxies") or []:
            if target in ("DIRECT", "REJECT"):
                continue
            if target not in names and target not in {x["name"] for x in cfg["proxy-groups"]}:
                return False, f"dangling_group_ref:{g['name']}->{target}"
    for r in cfg.get("rules") or []:
        if not isinstance(r, str) or "," not in r:
            return False, f"bad_rule:{r}"
    return True, "ok"


def count_existing(path: str) -> int:
    """读上一份订阅的节点数，用于保留比例校验。"""
    try:
        with open(path, encoding="utf-8") as f:
            data = yaml.safe_load(f) or {}
        return len(data.get("proxies") or [])
    except Exception:
        return 0


def atomic_write(path: str, content: str) -> None:
    """先写临时文件再替换，避免写一半被中断留下坏文件。"""
    tmp = f"{path}.tmp"
    with open(tmp, "w", encoding="utf-8") as f:
        f.write(content)
        f.flush()
        os.fsync(f.fileno())
    os.replace(tmp, path)


# ----------------------------------------------------------------------
# 主流程
# ----------------------------------------------------------------------

def main() -> int:
    t_start = time.time()
    sources = load_sources()
    sec = load_security_config(DEFAULT_SECURITY)
    runtime = _load_yaml(DEFAULT_RUNTIME, {})
    dedupe_cfg = runtime.get("dedupe", {})
    limits = sec.get("limits", {})
    publish = sec.get("publish", {})
    max_candidates = int(limits.get("max_candidates", 10000))

    print(f"[1/6] 载入 {len(sources)} 个启用源")

    # --- 抓取 ---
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
                items = data.get("proxies") or []
            except Exception as e:  # noqa: BLE001
                st = {"ok": False, "error": f"yaml_parse:{type(e).__name__}"}
                items = []
        elif links:
            items = parse_links(links)

        got = 0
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
            raw_nodes.append(p)
            got += 1
            if len(raw_nodes) >= max_candidates:
                break

        parsed_total += got
        status[sid] = {
            "name": src.get("name"),
            "ok": bool(st.get("ok")),
            "error": st.get("error", ""),
            "items": got,
            "bytes": st.get("bytes", 0),
            "attempts": st.get("attempts", 0),
            "checked_at": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
        }
        flag = "ok" if st.get("ok") else f"FAIL({st.get('error')})"
        print(f"      {sid:<12} {flag:<24} +{got}")

    print(f"[2/6] 候选池 {len(raw_nodes)} 个（解析成功 {parsed_total}）")

    # --- 安全过滤 ---
    sec_stats = sanitize_batch(raw_nodes, sec)
    accepted = sec_stats.accepted
    print(f"[3/6] 安全过滤：通过 {len(accepted)}，拒绝 {len(sec_stats.rejected)}")
    if sec_stats.rejected:
        from collections import Counter
        for code, cnt in Counter(r["code"] for r in sec_stats.rejected).most_common(8):
            print(f"      reject {code:<32} {cnt}")
    if sec_stats.dropped_fields:
        top = sorted(sec_stats.dropped_fields.items(), key=lambda x: -x[1])[:6]
        print(f"      丢弃未知字段: {dict(top)}")
    if sec_stats.rewritten_fields:
        print(f"      强制改写字段: {sec_stats.rewritten_fields}")

    # --- TCP 探测（仅参考） ---
    probe_cfg = runtime.get("tcp_probe", {})
    if probe_cfg.get("enabled", True) and accepted:
        workers = int(probe_cfg.get("max_workers", 50))
        tmo = float(probe_cfg.get("timeout", 2.5))
        with ThreadPoolExecutor(max_workers=workers) as ex:
            results = list(ex.map(
                lambda p: tcp_probe(p.get("server"), p.get("port"), tmo), accepted))
        for p, ok in zip(accepted, results):
            p["_tcp_reachable"] = bool(ok)
        tcp_ok_count = sum(1 for ok in results if ok)
        print(f"[4/6] TCP 端口可达 {tcp_ok_count}/{len(accepted)}（仅作参考，不代表代理可用）")
        pool = [p for p, ok in zip(accepted, results) if ok]
    else:
        pool = accepted
        print("[4/6] TCP 探测已禁用，跳过")

    for p in pool:
        p.pop("_tcp_reachable", None)

    # --- 命名与截断 ---
    for i, p in enumerate(pool, 1):
        p["name"] = f"{i:03d}-{p.get('type')}-{p.get('server')}"[
            : int(limits.get("max_name_length", 60))]
    final = pool[:120]
    print(f"      最终候选 {len(final)} 个")

    # --- 发布门槛（P0-4）---
    min_nodes = int(publish.get("min_publish_nodes", 30))
    min_ratio = float(publish.get("min_retain_ratio", 0.5))
    if len(final) < min_nodes:
        print(f"[FAIL] 合格节点 {len(final)} < 门槛 {min_nodes}，拒绝覆盖旧订阅")
        _write_status(status, {
            "ok": False, "reason": "below_min_publish",
            "final": len(final), "min": min_nodes,
        })
        return 1

    prev = count_existing("mobile-compat.yaml")
    if prev and len(final) < prev * min_ratio:
        print(f"[FAIL] 本次 {len(final)} 个 < 上一份 {prev} 个的 {min_ratio:.0%}，拒绝覆盖")
        _write_status(status, {
            "ok": False, "reason": "retain_ratio_too_low",
            "final": len(final), "previous": prev,
        })
        return 1

    # --- 生成 + 校验 + 原子写 ---
    head = (f"# 自动生成 | 节点数 {len(final)} | "
            f"更新时间 {time.strftime('%Y-%m-%d %H:%M UTC', time.gmtime())}\n")
    written = []
    for fname, drop_tun in (("mobile-compat.yaml", False), ("desktop-compat.yaml", True)):
        cfg = build_config(final, drop_tun)
        ok, why = validate_config(cfg)
        if not ok:
            print(f"[FAIL] {fname} 结构校验失败: {why}，放弃本次发布")
            _write_status(status, {"ok": False, "reason": f"validate:{why}"})
            return 1
        body = head + yaml.safe_dump(cfg, allow_unicode=True, sort_keys=False, width=10**6)
        atomic_write(fname, body)
        written.append(fname)
        print(f"      写入 {fname}")

    print(f"[5/6] 生成完成：{', '.join(written)}")
    _write_status(status, {
        "ok": True, "final": len(final),
        "candidates": len(raw_nodes),
        "security_passed": len(accepted),
        "security_rejected": len(sec_stats.rejected),
        "duration_sec": round(time.time() - t_start, 1),
    })
    print(f"[6/6] 完成，耗时 {time.time() - t_start:.1f}s")
    return 0


def _write_status(sources_status: dict, run_summary: dict) -> None:
    """写来源健康与本次运行摘要，供报告/Pages 使用。"""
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


if __name__ == "__main__":
    sys.exit(main())
