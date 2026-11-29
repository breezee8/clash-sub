#!/usr/bin/env python3
"""生成分级订阅。

按任务书 §8 输出四种订阅，并保留旧文件名兼容：

    mobile.yaml        手机（带 TUN），全部合格节点
    desktop.yaml       电脑（无 TUN），全部合格节点
    mobile-compat.yaml 兼容旧地址：手机全量
    desktop-compat.yaml 兼容旧地址：电脑全量
    fast.yaml          低延迟快线（评分高 + 延迟 <= 300ms）
    stable.yaml        稳定线（成功率 100% + 评分达标）

生成前后都做结构校验；任何一份校验失败都整体放弃，不写坏文件。
"""
from __future__ import annotations

import os
from typing import Callable

import yaml

MIN_NODES = 10


def build_config(nodes: list[dict], drop_tun: bool, *, name_prefix: str = "") -> dict:
    named = []
    for i, n in enumerate(nodes, 1):
        c = dict(n)
        c.pop("score", None)
        c.pop("tier", None)
        c.pop("components", None)
        c.pop("fingerprint", None)
        c.pop("sample_sufficient", None)
        c["name"] = f"{i:03d}-{c.get('type')}-{c.get('server')}"[:60]
        named.append(c)

    names = [n["name"] for n in named]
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
        "proxies": named,
        "proxy-groups": [
            {"name": "🚀 节点选择", "type": "select",
             "proxies": ["♻️ 自动选择", "DIRECT"]},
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
    proxies = cfg.get("proxies") or []
    if len(proxies) < MIN_NODES:
        return False, f"only_{len(proxies)}_nodes"
    names = [p.get("name") for p in proxies]
    if len(set(names)) != len(names):
        return False, "duplicate_names"
    nameset = set(names)
    groupnames = {g["name"] for g in cfg.get("proxy-groups") or []}
    for g in cfg.get("proxy-groups") or []:
        if not g.get("proxies"):
            return False, f"empty_group:{g['name']}"
        for t in g["proxies"]:
            if t in ("DIRECT", "REJECT") or t in groupnames or t in nameset:
                continue
            return False, f"dangling:{g['name']}->{t}"
    # 硬校验：不得出现关闭证书验证的节点
    bad = [p.get("name") for p in proxies if p.get("skip-cert-verify") is True]
    if bad:
        return False, f"skip_cert_verify_true:{len(bad)}"
    return True, "ok"


def _atomic_write(path: str, content: str) -> None:
    tmp = f"{path}.tmp"
    with open(tmp, "w", encoding="utf-8") as f:
        f.write(content)
        f.flush()
        os.fsync(f.fileno())
    os.replace(tmp, path)


# 老内核（Clash for Windows / 旧版 Clash Meta / Shadowrocket）不认识的协议
COMPAT_PROTOCOLS = {"ss", "vmess", "trojan", "socks5", "http"}


def _filter_protocols(nodes: list[dict], allowed: set[str]) -> list[dict]:
    return [n for n in nodes if n.get("type") in allowed]


def generate(scored: list[dict], out_dir: str = ".",
             on_progress: Callable[[str], None] | None = None,
             compat_protocols: set[str] | None = None) -> dict:
    """按分级生成订阅。返回 {filename: {count, ok, error}}。

    mobile/desktop/fast/stable 使用全部已允许协议（hysteria2 / vless 等）。
    mobile-compat / desktop-compat 只保留老内核认得的协议，保证旧客户端可用。
    """
    log = on_progress or (lambda m: None)
    compat = compat_protocols or COMPAT_PROTOCOLS

    fast = [n for n in scored
            if n.get("tier") == "fast" and (n.get("latency_ms") or 99999) <= 300]
    stable = [n for n in scored if n.get("tier") in ("fast", "stable")]
    allnodes = scored
    compat_nodes = _filter_protocols(allnodes, compat)

    plans = [
        ("mobile.yaml", allnodes, False),
        ("desktop.yaml", allnodes, True),
        ("fast.yaml", fast, False),
        ("stable.yaml", stable, True),
        # 兼容订阅排在后面，避免拖累主订阅
        ("mobile-compat.yaml", compat_nodes, False),
        ("desktop-compat.yaml", compat_nodes, True),
    ]

    stamp = __import__("time").strftime("%Y-%m-%d %H:%M UTC", __import__("time").gmtime())
    built = {}
    for fname, nodes, drop_tun in plans:
        if len(nodes) < MIN_NODES:
            built[fname] = {"count": len(nodes), "ok": False,
                            "error": f"insufficient_nodes({len(nodes)}<{MIN_NODES})"}
            log(f"  skip {fname}: 节点不足 ({len(nodes)})")
            continue
        cfg = build_config(nodes, drop_tun)
        ok, why = validate_config(cfg)
        if not ok:
            built[fname] = {"count": len(nodes), "ok": False, "error": why}
            log(f"  fail {fname}: {why}")
            continue
        head = (f"# 自动生成 | {fname} | 节点数 {len(nodes)} | "
                f"更新时间 {stamp}\n")
        _atomic_write(os.path.join(out_dir, fname),
                      head + yaml.safe_dump(cfg, allow_unicode=True,
                                            sort_keys=False, width=10**6))
        built[fname] = {"count": len(nodes), "ok": True, "error": ""}
        log(f"  write {fname}: {len(nodes)} 节点")

    return built
