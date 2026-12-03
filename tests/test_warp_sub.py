#!/usr/bin/env python3
"""build_warp_sub.py 的回归用例。

这个脚本是本地工具，跑在仓库外，生成器那套单元测试覆盖不到它。
历史上它把 AI 域名规则插在 MATCH 之前，而正确位置是 GEOIP,CN 之前——
GEOIP 靠解析结果判国，国内 DNS 会把境外服务解析到国内 IP，先命中
GEOIP,CN 就送去直连，规则看着对、网站打不开。
"""
import json
import os
import sys
import tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "scripts"))

import yaml

import build_warp_sub as bw

FAKE_WARP = {
    "private_key": "PRIV",
    "endpoint_pub_key": "-----BEGIN PUBLIC KEY-----\nPUB\n-----END PUBLIC KEY-----",
    "endpoint_v4": "162.159.192.1",
    "ipv4": "172.16.0.2",
    "ipv6": "2606:4700:110:8a36:df92:102a:9602:fa18",
}

# 老订阅的规则：没有 AI 规则，9 条一组
OLD_RULES = [
    "DOMAIN-SUFFIX,lan,🎯 全球直连",
    "DOMAIN-SUFFIX,local,🎯 全球直连",
    "IP-CIDR,127.0.0.0/8,🎯 全球直连,no-resolve",
    "IP-CIDR,10.0.0.0/8,🎯 全球直连,no-resolve",
    "IP-CIDR,172.16.0.0/12,🎯 全球直连,no-resolve",
    "IP-CIDR,192.168.0.0/16,🎯 全球直连,no-resolve",
    "DOMAIN-SUFFIX,cn,🎯 全球直连",
    "GEOIP,CN,🎯 全球直连",
    "MATCH,🐟 漏网之鱼",
]


def _cfg(rules=None):
    return {
        "proxies": [{"name": "001-ss-1.2.3.4", "type": "ss", "server": "1.2.3.4",
                     "port": 443, "cipher": "aes-128-gcm", "password": "p"}],
        "proxy-groups": [
            {"name": "🚀 节点选择", "type": "select",
             "proxies": ["♻️ 自动选择", "DIRECT"]},
            {"name": "♻️ 自动选择", "type": "select", "proxies": ["001-ss-1.2.3.4"]},
            {"name": "🎯 全球直连", "type": "select", "proxies": ["DIRECT"]},
            {"name": "🐟 漏网之鱼", "type": "select",
             "proxies": ["🚀 节点选择", "DIRECT"]},
        ],
        "rules": list(rules if rules is not None else OLD_RULES),
    }


def _run(cfg, drop_tun=False):
    """把 cfg 写进临时目录，跑一遍 inject，返回解析后的结果。"""
    tmp = tempfile.mkdtemp()
    src = os.path.join(tmp, "src.yaml")
    dst = os.path.join(tmp, "out.yaml")
    with open(src, "w", encoding="utf-8") as f:
        yaml.safe_dump(cfg, f, allow_unicode=True)

    warp_json = os.path.join(tmp, "warp.json")
    with open(warp_json, "w", encoding="utf-8") as f:
        json.dump(FAKE_WARP, f)

    old_warp = bw.WARP
    bw.WARP = warp_json
    try:
        bw.inject(src, dst, drop_tun)
    finally:
        bw.WARP = old_warp
    with open(dst, encoding="utf-8") as f:
        return yaml.safe_load(f)


def test_ai_rules_precede_geoip():
    out = _run(_cfg())
    rules = out["rules"]
    geoip = next(i for i, r in enumerate(rules) if r.startswith("GEOIP,CN"))
    first_ai = next(i for i, r in enumerate(rules) if "AI 专用" in r)
    assert first_ai < geoip, f"AI 规则在第 {first_ai} 行，晚于 GEOIP,CN（第 {geoip} 行）"


def test_ai_group_created_and_referenced():
    out = _run(_cfg())
    names = {g["name"] for g in out["proxy-groups"]}
    assert "🤖 AI 专用" in names, "缺少 🤖 AI 专用 分组"

    targets = set()
    for r in out["rules"]:
        parts = r.split(",")
        if parts[0] in ("MATCH",):
            targets.add(parts[1])
        elif parts[0] in ("DOMAIN-SUFFIX", "DOMAIN-KEYWORD", "GEOSITE"):
            targets.add(parts[2])
        elif parts[0] in ("IP-CIDR", "GEOIP"):
            targets.add(parts[2])
    builtin = {"DIRECT", "REJECT", "REJECT-DROP", "PASS", "COMPATIBLE"}
    dangling = targets - names - builtin
    assert not dangling, f"规则引用了不存在的分组: {dangling}"


def test_warp_node_is_injected_once():
    out = _run(_cfg())
    warp = [p for p in out["proxies"] if p.get("type") == "masque"]
    assert len(warp) == 1, f"期望 1 个 WARP 节点，实际 {len(warp)}"
    assert warp[0]["name"] == "☁️ WARP"
    # 重复注入不能再加一个
    again = _run(out)
    assert len([p for p in again["proxies"] if p.get("type") == "masque"]) == 1


def test_rules_untouched_when_already_present():
    """新订阅已经内置 AI 规则时，不能重复插入。"""
    out = _run(_cfg())
    out2 = _run(out)
    n1 = sum(1 for r in out["rules"] if "AI 专用" in r)
    n2 = sum(1 for r in out2["rules"] if "AI 专用" in r)
    assert n1 == n2 == 10, f"AI 规则应为 10 条，实际 {n1} / {n2}"
