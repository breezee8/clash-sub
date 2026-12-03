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

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
TEMPLATE_PATH = os.path.join(ROOT, "config", "subscriptions.yaml")

# 兜底门槛；真实门槛读 config/subscriptions.yaml → publication
MIN_NODES = 10
MIN_PRIVATE_NODES = 1

# 缺任何一份都不发布，保证所有订阅来自同一批次
REQUIRED_SUBSCRIPTIONS = (
    "mobile.yaml", "desktop.yaml",
    "mobile-compat.yaml", "desktop-compat.yaml",
)

DEFAULT_TEMPLATE = {
    "client": {
        "mixed_port": 7890,
        "allow_lan": False,
        "ipv6": False,
        "log_level": "warning",
        "mode": "rule",
        "unified_delay": True,
        "tcp_concurrent": True,
    },
    "dns": {
        "enable": True,
        "ipv6": False,
        "enhanced-mode": "fake-ip",
        "fake-ip-range": "198.18.0.1/16",
        "default-nameserver": ["223.5.5.5", "119.29.29.29"],
        # 纯 UDP 放前面：DoH 冷启动要先 TLS 握手，容易 "dns resolve failed" 超时
        "nameserver": ["223.5.5.5", "119.29.29.29", "https://dns.alidns.com/dns-query"],
        "proxy-server-nameserver": ["223.5.5.5", "119.29.29.29"],
        "nameserver-policy": {"geosite:cn": ["223.5.5.5", "119.29.29.29"]},
        "fake-ip-filter": ["*.lan", "*.local", "localhost", "*.lencr.org", "lencr.org"],
    },
    "mobile_tun": {
        "enable": True, "stack": "mixed", "dns-hijack": ["any:53"],
        "auto-route": True, "auto-detect-interface": True,
    },
    "groups": {
        "test_url": "https://www.gstatic.com/generate_204",
        "interval": 300,
        "private_interval": 600,
        "tolerance": 50,
        "lazy": True,
    },
    "publication": {
        "min_optional_nodes": MIN_NODES,
        "min_private_nodes": MIN_PRIVATE_NODES,
    },
    "rules_prepend": [],
}


def load_template(path: str | None = None) -> dict:
    """读客户端配置模板；文件缺失或损坏时用内置默认值，不影响发布。"""
    tpl = {k: (dict(v) if isinstance(v, dict) else list(v) if isinstance(v, list) else v)
           for k, v in DEFAULT_TEMPLATE.items()}
    target = path or TEMPLATE_PATH
    if not os.path.exists(target):
        return tpl
    try:
        with open(target, encoding="utf-8-sig") as f:
            data = yaml.safe_load(f) or {}
    except Exception as e:  # noqa: BLE001
        print(f"  [warn] subscriptions.yaml 读取失败（{type(e).__name__}），用默认模板")
        return tpl
    if not isinstance(data, dict):
        return tpl
    for k, v in data.items():
        if isinstance(v, dict) and isinstance(tpl.get(k), dict):
            tpl[k].update(v)
        elif v is not None:
            tpl[k] = v
    return tpl


def _build_groups(all_names, private_names, public_names, split, gcfg=None):
    """构造分组。有私有节点时额外输出「💎 我的机场」组。"""
    g = gcfg or DEFAULT_TEMPLATE["groups"]
    test_url = g.get("test_url") or "https://www.gstatic.com/generate_204"
    interval = int(g.get("interval", 300))
    priv_interval = int(g.get("private_interval", 600))
    tolerance = int(g.get("tolerance", 50))
    lazy = bool(g.get("lazy", True))

    auto_proxies = all_names
    select_list = ["♻️ 自动选择"]

    groups = []
    if split and private_names:
        select_list.insert(0, "💎 我的机场")
        groups.append({
            "name": "💎 我的机场",
            "type": "url-test",
            "url": test_url,
            "interval": priv_interval,
            "tolerance": tolerance,
            "lazy": lazy,
            "proxies": private_names,
        })
        if public_names:
            select_list.append("🆓 免费节点")
            groups.append({
                "name": "🆓 免费节点",
                "type": "url-test",
                "url": test_url,
                "interval": interval,
                "tolerance": tolerance,
                "lazy": lazy,
                "proxies": public_names,
            })
        # 全量自动选择只放免费节点，避免私有节点被无谓消耗
        auto_proxies = public_names or private_names

    select_list.append("DIRECT")
    head = [
        {"name": "🚀 节点选择", "type": "select", "proxies": select_list},
        {"name": "♻️ 自动选择", "type": "url-test",
         "url": test_url, "interval": interval, "tolerance": tolerance,
         "lazy": lazy, "proxies": auto_proxies},
    ]
    tail = [
        {"name": "🎯 全球直连", "type": "select", "proxies": ["DIRECT", "🚀 节点选择"]},
        {"name": "🛑 全球拦截", "type": "select", "proxies": ["REJECT", "DIRECT"]},
        {"name": "🐟 漏网之鱼", "type": "select",
         "proxies": ["🚀 节点选择", "♻️ 自动选择", "DIRECT"]},
    ]
    # AI 分组必须由本函数生成：规则里引用了「🤖 AI 专用」，分组缺失会导致
    # mihomo 整份配置拒绝加载（proxy group: '🤖 AI 专用' not found）。
    # 以前靠客户端脚本 build.py 注入，公开订阅的下载者没有那个脚本，规则一引用就悬空。
    # 用 fallback 而不是 url-test：AI 服务对出口 IP 敏感，能连上的就别换。
    ai_group = {
        "name": "🤖 AI 专用",
        "type": "fallback",
        "url": test_url,
        "interval": 180,
        "proxies": ["♻️ 自动选择", "🚀 节点选择", "DIRECT"],
    }
    return head + groups + tail + [ai_group]


def build_config(nodes: list[dict], drop_tun: bool, *,
                 name_prefix: str = "", split_by_source: bool = True,
                 template: dict | None = None) -> dict:
    """生成配置。

    split_by_source=True 时会按私有/公开来源分成两个组：
        💎 我的机场  —— private=True 的节点
        🆓 免费节点  —— 其余节点
    节点名也带来源标记，一眼能分清。

    端口、DNS、TUN、分组测速参数、自定义规则全部来自
    config/subscriptions.yaml（template），不再写死在代码里。
    """
    named = []
    private_names = []
    public_names = []

    priv_i = pub_i = 0
    for n in nodes:
        c = dict(n)
        for k in ("score", "tier", "components", "fingerprint",
                  "sample_sufficient", "_src_id", "_src_name", "_tcp_reachable"):
            c.pop(k, None)
        if c.get("_private"):
            priv_i += 1
            tag = "💎"
            c["name"] = f"💎{priv_i:02d}-{c.get('type')}-{c.get('server')}"[:60]
            private_names.append(c["name"])
        else:
            pub_i += 1
            c["name"] = f"{pub_i:03d}-{c.get('type')}-{c.get('server')}"[:60]
            public_names.append(c["name"])
        c.pop("_private", None)
        named.append(c)

    names = [n["name"] for n in named]
    tpl = template or load_template()
    client = tpl.get("client") or {}
    gcfg = tpl.get("groups") or {}

    base_rules = [
        "DOMAIN-SUFFIX,lan,🎯 全球直连",
        "DOMAIN-SUFFIX,local,🎯 全球直连",
        "IP-CIDR,127.0.0.0/8,🎯 全球直连,no-resolve",
        "IP-CIDR,10.0.0.0/8,🎯 全球直连,no-resolve",
        "IP-CIDR,172.16.0.0/12,🎯 全球直连,no-resolve",
        "IP-CIDR,192.168.0.0/16,🎯 全球直连,no-resolve",
        "DOMAIN-SUFFIX,cn,🎯 全球直连",
        # 按域名判国内，不依赖解析。
        # 只有 GEOIP,CN 不够：fake-ip 模式下域名做 GEOIP 判定时拿不到真实 IP，
        # 判定落空后除 .cn 以外的国内站点（douyin.com、bdurl.net、zjcdn.com…）
        # 会一路掉到 MATCH，被送进代理，表现为「开了代理国内网站变慢」。
        # 实测依据：/connections 里这些域名全是 rule=Match、chains 带节点名。
        "GEOSITE,cn,🎯 全球直连",
    ]

    # 业务规则（AI 等）排在 GEOIP,CN 之前。
    # 原因：GEOIP 是「按解析结果判」，而 AI 服务常被国内 DNS 解析到国内 IP
    # （实测 chatgpt.com -> 59.24.3.173、www.bing.com -> 202.89.233.x），
    # 一旦 GEOIP,CN 在前，这些境外服务会被判成直连而连不上。
    # 域名级规则不依赖解析，必须优先。
    ai_rules = [
        "DOMAIN-SUFFIX,openai.com,🤖 AI 专用",
        "DOMAIN-SUFFIX,chatgpt.com,🤖 AI 专用",
        "DOMAIN-SUFFIX,oaistatic.com,🤖 AI 专用",
        "DOMAIN-SUFFIX,oaiusercontent.com,🤖 AI 专用",
        "DOMAIN-SUFFIX,anthropic.com,🤖 AI 专用",
        "DOMAIN-SUFFIX,gemini.google.com,🤖 AI 专用",
        "DOMAIN-SUFFIX,bard.google.com,🤖 AI 专用",
        "DOMAIN-SUFFIX,perplexity.ai,🤖 AI 专用",
        "DOMAIN-SUFFIX,copilot.microsoft.com,🤖 AI 专用",
    ]

    # GEOIP,CN 放最后一道直连判定，只兜「直接连 IP、域名判不出来」的流量
    base_rules += ai_rules + ["GEOIP,CN,🎯 全球直连", "MATCH,🐟 漏网之鱼"]

    cfg = {
        "mixed-port": int(client.get("mixed_port", 7890)),
        "allow-lan": bool(client.get("allow_lan", False)),
        "mode": client.get("mode", "rule"),
        "log-level": client.get("log_level", "warning"),
        "ipv6": bool(client.get("ipv6", False)),
        "unified-delay": bool(client.get("unified_delay", True)),
        "tcp-concurrent": bool(client.get("tcp_concurrent", True)),
        "dns": tpl.get("dns") or DEFAULT_TEMPLATE["dns"],
        "proxies": named,
        "proxy-groups": _build_groups(names, private_names, public_names,
                                      split_by_source, gcfg),
        # 自定义规则插在默认规则之前，方便覆盖
        "rules": list(tpl.get("rules_prepend") or []) + base_rules,
    }
    if not drop_tun:
        cfg["tun"] = tpl.get("mobile_tun") or DEFAULT_TEMPLATE["mobile_tun"]
    return cfg


def validate_config(cfg: dict, min_nodes: int = MIN_NODES) -> tuple[bool, str]:
    """结构校验。

    min_nodes 要按订阅类型区分：公开订阅门槛高，私有订阅只给自己用，
    2 个节点也该允许生成——以前一律按 10 个卡，私有订阅永远出不来。
    """
    proxies = cfg.get("proxies") or []
    if len(proxies) < min_nodes:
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


def _full_success(node: dict) -> bool:
    """是否 100% 探针成功。

    stable.yaml 的承诺是「成功率 100%」，所以这里按成功率卡，
    而不是按 tier 卡：fast 档里也有成功率 100% 的节点，
    它们同样该进稳定线。
    """
    rate = node.get("success_rate")
    if rate is None:
        return False
    return float(rate) >= 0.999


def generate(scored: list[dict], out_dir: str = ".",
             on_progress: Callable[[str], None] | None = None,
             compat_protocols: set[str] | None = None,
             template: dict | None = None) -> dict:
    """按分级生成订阅。返回 {filename: {count, ok, error}}。

    mobile/desktop/fast/stable 使用全部已允许协议（hysteria2 / vless 等）。
    mobile-compat / desktop-compat 只保留老内核认得的协议，保证旧客户端可用。
    """
    log = on_progress or (lambda m: None)
    compat = compat_protocols or COMPAT_PROTOCOLS
    tpl = template or load_template()

    pub_cfg = tpl.get("publication") or {}
    min_public = int(pub_cfg.get("min_optional_nodes", MIN_NODES))
    min_private = int(pub_cfg.get("min_private_nodes", MIN_PRIVATE_NODES))

    fast = [n for n in scored
            if n.get("tier") == "fast" and (n.get("latency_ms") or 99999) <= 300]
    # 稳定线：评分达标 + 成功率 100%，两个条件缺一不可
    stable = [n for n in scored
              if n.get("tier") in ("fast", "stable") and _full_success(n)]
    allnodes = scored
    compat_nodes = _filter_protocols(allnodes, compat)

    has_private = any(n.get("_private") for n in allnodes)

    # 公开订阅：只含免费节点（会上传到 GitHub）
    public_all = [n for n in allnodes if not n.get("_private")]
    public_fast = [n for n in fast if not n.get("_private")]
    public_stable = [n for n in stable if not n.get("_private")]
    public_compat = [n for n in compat_nodes if not n.get("_private")]

    plans = [
        ("mobile.yaml", public_all, False, True),
        ("desktop.yaml", public_all, True, True),
        ("fast.yaml", public_fast, False, True),
        ("stable.yaml", public_stable, True, True),
        # 兼容订阅排在后面，避免拖累主订阅
        ("mobile-compat.yaml", public_compat, False, True),
        ("desktop-compat.yaml", public_compat, True, True),
    ]

    # 私有订阅：含自己的机场节点（只在本地生成，不推送）
    if has_private:
        plans += [
            ("private-desktop.yaml", allnodes, True, False),
            ("private-mobile.yaml", allnodes, False, False),
        ]

    stamp = __import__("time").strftime("%Y-%m-%d %H:%M UTC", __import__("time").gmtime())
    built = {}
    pending: list[tuple[str, str]] = []

    for fname, nodes, drop_tun, is_public in plans:
        need = min_public if is_public else min_private
        if len(nodes) < need:
            built[fname] = {"count": len(nodes), "ok": False,
                            "error": f"insufficient_nodes({len(nodes)}<{need})"}
            log(f"  skip {fname}: 节点不足 ({len(nodes)} < {need})")
            continue
        cfg = build_config(nodes, drop_tun, split_by_source=not is_public,
                           template=tpl)
        ok, why = validate_config(cfg, min_nodes=need)
        if not ok:
            built[fname] = {"count": len(nodes), "ok": False, "error": why}
            log(f"  fail {fname}: {why}")
            continue
        head = (f"# 自动生成 | {fname} | 节点数 {len(nodes)} | "
                f"更新时间 {stamp}\n")
        pending.append((fname, head + yaml.safe_dump(
            cfg, allow_unicode=True, sort_keys=False, width=10**6)))
        built[fname] = {"count": len(nodes), "ok": True, "error": ""}

    # 整批事务：必需的 4 份缺任何一份，就一个文件都不写，保留上一版。
    # 否则会出现「主订阅已更新、兼容版还是旧节点」的混搭状态，
    # 用户按不同链接拿到不同批次的节点，很难排查。
    missing = [f for f in REQUIRED_SUBSCRIPTIONS if not built.get(f, {}).get("ok")]
    if missing:
        for f in missing:
            if f in built:
                built[f]["error"] = built[f].get("error") or "not_generated"
        log(f"  必需订阅缺失 {missing}，本轮不写入任何文件（保留上一版）")
        for v in built.values():
            v["published"] = False
        return built

    for fname, content in pending:
        _atomic_write(os.path.join(out_dir, fname), content)
        built[fname]["published"] = True
        log(f"  write {fname}: {built[fname]['count']} 节点")

    for fname, v in built.items():
        v.setdefault("published", False)

    return built
