#!/usr/bin/env python3
"""生成含 WARP 的手机订阅。

用途：GitHub 上的公开订阅不含 WARP（私钥不能公开），
      这个脚本在本地把 WARP 注入进去，产出可直接给手机用的配置。

产物：
  deploy-pages/mobile-warp.yaml   手机用（含 TUN）
  deploy-pages/desktop-warp.yaml  电脑用（无 TUN）

部署：结果放到 Cloudflare Pages，手机订阅 https://sub.breezee.ccwu.cc/mobile-warp.yaml
"""
import json
import os
import sys

# 分组名里有 emoji，Windows 控制台默认 GBK，直接 print 会抛
# UnicodeEncodeError 把整个脚本打断。
for _s in (sys.stdout, sys.stderr):
    try:
        _s.reconfigure(encoding="utf-8")
    except Exception:
        pass

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT_DIR = os.path.join(ROOT, "deploy-pages")


def find_warp_json():
    """定位 WARP 凭证文件。

    优先级：环境变量 WARP_JSON > 仓库根 warp.json。
    warp.json 含注册私钥，已在 .gitignore 里，不要提交。
    """
    cand = []
    env = os.environ.get("WARP_JSON")
    if env:
        cand.append(env)
    cand.append(os.path.join(ROOT, "warp.json"))
    for p in cand:
        if p and os.path.exists(p):
            return p
    return None


WARP = find_warp_json()

try:
    import yaml
except ImportError:
    print("需要 pyyaml")
    sys.exit(1)


def build_warp_node(w):
    pub = "".join(l for l in w["endpoint_pub_key"].splitlines()
                  if not l.startswith("-----"))
    return {
        "name": "☁️ WARP",
        "type": "masque",
        "server": w["endpoint_v4"],
        "port": 443,
        "private-key": w["private_key"],
        "public-key": pub,
        "ip": w["ipv4"] + "/32",
        "ipv6": w["ipv6"] + "/128",
        "mtu": 1280,
        "udp": True,
        "remote-dns-resolve": True,
        "dns": ["1.1.1.1", "8.8.8.8"],
        "congestion-controller": "bbr",
    }


def inject(src_path, out_path, drop_tun):
    if not WARP:
        raise SystemExit(
            "找不到 WARP 凭证文件。把 warp.json 放到仓库根目录，"
            "或设置环境变量 WARP_JSON 指向它。"
        )
    cfg = yaml.safe_load(open(src_path, encoding="utf-8"))
    w = json.load(open(WARP, encoding="utf-8"))

    proxies = cfg.get("proxies") or []
    if not any(p.get("type") == "masque" for p in proxies):
        proxies = [build_warp_node(w)] + proxies
    cfg["proxies"] = proxies

    # 分组：WARP 作为独立选项 + AI 专用组
    groups = cfg.get("proxy-groups") or []
    names = [p["name"] for p in proxies]

    for g in groups:
        if g["name"] == "🚀 节点选择" and "☁️ WARP" not in g["proxies"]:
            g["proxies"].insert(-1 if "DIRECT" in g["proxies"] else len(g["proxies"]),
                                "☁️ WARP")

    if not any(g["name"] == "☁️ WARP 专用" for g in groups):
        # 插到「节点选择」后面
        idx = next((i for i, g in enumerate(groups)
                    if g["name"] == "🚀 节点选择"), -1) + 1
        groups.insert(idx, {
            "name": "☁️ WARP 专用",
            "type": "select",
            "proxies": ["☁️ WARP", "DIRECT"],
        })

    if not any(g["name"] == "🤖 AI 专用" for g in groups):
        idx = next((i for i, g in enumerate(groups)
                    if g["name"] == "🚀 节点选择"), -1) + 1
        groups.insert(idx, {
            "name": "🤖 AI 专用",
            "type": "fallback",
            "url": "https://www.gstatic.com/generate_204",
            "interval": 180,
            "proxies": ["☁️ WARP", "🚀 节点选择"],
        })
    cfg["proxy-groups"] = groups

    # AI 域名规则
    #
    # 位置很关键：必须排在 `GEOIP,CN` 之前。GEOIP 靠解析结果判断国家，
    # 而 AI 服务在国外，一旦先命中 GEOIP,CN 就无从判断；再加上 fake-ip
    # 下拿不到真实 IP，AI 规则放太后面等于不生效。
    # 新版生成器已经内置这些规则，这里的注入只是兼容几轮前生成的老订阅。
    if not any("AI 专用" in r for r in (cfg.get("rules") or [])):
        doms = ["openai.com", "chatgpt.com", "oaistatic.com", "oaiusercontent.com",
                "anthropic.com", "claude.ai", "gemini.google.com",
                "bard.google.com", "perplexity.ai", "copilot.microsoft.com"]
        inject_rules = [f"DOMAIN-SUFFIX,{d},🤖 AI 专用" for d in doms]
        out = []
        anchored = False
        for r in cfg.get("rules") or []:
            if not anchored and (r.startswith("GEOIP,CN") or r.startswith("MATCH,")):
                out.extend(inject_rules)
                anchored = True
            out.append(r)
        if not anchored:
            out.extend(inject_rules)
        cfg["rules"] = out

    # 控制端口：让手机浏览器里的控制页能直连本机 Clash
    cfg["external-controller"] = "127.0.0.1:9090"
    cfg["external-controller-cors"] = {
        "allow-origins": ["*"],
        "allow-private-network": True,
    }
    # 局域网内其他设备要访问就改成 0.0.0.0:9090（安全性下降，默认不开）
    cfg.pop("secret", None)

    # TUN 控制
    if drop_tun:
        cfg.pop("tun", None)
    else:
        cfg["tun"] = {
            "enable": True,
            "stack": "mixed",
            "dns-hijack": ["any:53"],
            "auto-route": True,
            "auto-detect-interface": True,
        }

    os.makedirs(os.path.dirname(out_path), exist_ok=True)
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(f"# WARP 版 | 节点 {len(cfg['proxies'])} | 含 Cloudflare WARP\n")
        yaml.safe_dump(cfg, f, allow_unicode=True, sort_keys=False, width=10**6)

    return len(cfg["proxies"]), [g["name"] for g in cfg["proxy-groups"]]


def main():
    jobs = [
        ("mobile.yaml", "mobile-warp.yaml", False),
        ("desktop.yaml", "desktop-warp.yaml", True),
    ]
    for src, dst, drop_tun in jobs:
        sp = os.path.join(ROOT, src)
        if not os.path.exists(sp):
            print(f"  跳过 {src}（不存在）")
            continue
        n, groups = inject(sp, os.path.join(OUT_DIR, dst), drop_tun)
        print(f"  {dst}: {n} 节点")
        print(f"      分组: {groups}")
    print(f"\n输出目录: {OUT_DIR}")


if __name__ == "__main__":
    main()
