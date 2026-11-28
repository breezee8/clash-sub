#!/usr/bin/env python3
"""定时抓取公开 Clash 节点源，合并去重后生成订阅文件。"""
import json
import re
import socket
import sys
import time
import urllib.request
from concurrent.futures import ThreadPoolExecutor

import yaml

SOURCES = [
    "https://raw.githubusercontent.com/Ruk1ng001/freeSub/main/clash.yaml",
    "https://raw.githubusercontent.com/ermaozi/get_subscribe/main/subscribe/clash.yml",
    "https://raw.githubusercontent.com/aiboboxx/clashfree/main/clash.yml",
    "https://raw.githubusercontent.com/Pawdroid/Free-servers/main/sub",
]

# 只保留通用协议，保证老内核也能读
KEEP_TYPES = {"http", "socks5", "ss", "vmess", "trojan"}

# 明显是占位符/文档地址的 IP 段
BAD_NETS = ("192.0.2.", "198.51.100.", "203.0.113.", "0.0.0.0", "127.")


def fetch(url, timeout=30):
    try:
        req = urllib.request.Request(url, headers={"User-Agent": "clash-meta/1.19"})
        with urllib.request.urlopen(req, timeout=timeout) as r:
            raw = r.read()
        text = raw.decode("utf-8", errors="ignore")
        # 有些源返回 base64
        if "proxies:" not in text[:2000]:
            try:
                import base64
                decoded = base64.b64decode(text).decode("utf-8", errors="ignore")
                if "://" in decoded:
                    return None, decoded
            except Exception:
                pass
        return text, None
    except Exception as e:
        print(f"  [skip] {url.split('/')[3]}: {type(e).__name__}")
        return None, None


def parse_links(text):
    """把 base64 解码后的分享链接转成 proxy dict。"""
    out = []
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
                import base64
                b64, hostpart = rest.rsplit("@", 1)
                pad = "=" * (-len(b64) % 4)
                info = base64.urlsafe_b64decode(b64 + pad).decode("utf-8", errors="ignore")
                cipher, pwd = info.split(":", 1)
                host, port = hostpart.rsplit(":", 1)
                out.append({"name": tag or host, "type": "ss", "server": host,
                            "port": int(port), "cipher": cipher, "password": pwd,
                            "udp": True})
            elif scheme in ("http", "https"):
                cred, hostpart = (rest.rsplit("@", 1) + [None])[:2] if "@" in rest else (None, rest)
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


def bad_server(server):
    if not server or not isinstance(server, str):
        return True
    if any(server.startswith(n) for n in BAD_NETS):
        return True
    if server in ("localhost",):
        return True
    return False


def tcp_ok(server, port, timeout=2.5):
    try:
        s = socket.create_connection((server, int(port)), timeout=timeout)
        s.close()
        return True
    except Exception:
        return False


def main():
    pool = []
    seen = set()

    for url in SOURCES:
        yaml_text, links = fetch(url)
        items = []
        if yaml_text:
            try:
                data = yaml.safe_load(yaml_text)
                items = (data or {}).get("proxies") or []
            except Exception as e:
                print(f"  [yaml-fail] {url.split('/')[3]}: {e}")
                items = []
        elif links:
            items = parse_links(links)
            print(f"  [links] {url.split('/')[3]}: {len(items)}")

        got = 0
        for p in items:
            if not isinstance(p, dict):
                continue
            t = p.get("type")
            srv = p.get("server")
            port = p.get("port")
            if t not in KEEP_TYPES or bad_server(srv) or not port:
                continue
            try:
                key = (t, str(srv), int(port))
            except Exception:
                continue
            if key in seen:
                continue
            seen.add(key)
            pool.append(p)
            got += 1
        print(f"  [ok] {url.split('/')[3]}: +{got}")

    print(f"合并后 {len(pool)} 个，开始 TCP 探测...")

    with ThreadPoolExecutor(max_workers=50) as ex:
        results = list(ex.map(lambda p: tcp_ok(p.get("server"), p.get("port")), pool))

    alive = [p for p, ok in zip(pool, results) if ok]
    print(f"TCP 可达 {len(alive)} 个")

    # 重命名 + 数量上限
    final = alive[:120]
    for i, p in enumerate(final, 1):
        t = p.get("type", "?")
        p["name"] = f"{i:03d}-{t}-{p.get('server')}"[:60]

    names = [p["name"] for p in final]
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
        "proxies": final,
        "proxy-groups": [
            {"name": "🚀 节点选择", "type": "select",
             "proxies": ["♻️ 自动选择", "DIRECT"]},
            {"name": "♻️ 自动选择", "type": "url-test",
             "url": "http://www.gstatic.com/generate_204",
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

    head = f"# 自动生成 | 节点数 {len(final)} | 更新时间 {time.strftime('%Y-%m-%d %H:%M UTC', time.gmtime())}\n"
    for fname, drop_tun in (("mobile-compat.yaml", False), ("desktop-compat.yaml", True)):
        c = dict(cfg)
        if not drop_tun:
            c["tun"] = {"enable": True, "stack": "mixed",
                        "dns-hijack": ["any:53"], "auto-route": True,
                        "auto-detect-interface": True}
        with open(fname, "w", encoding="utf-8") as f:
            f.write(head)
            yaml.safe_dump(c, f, allow_unicode=True, sort_keys=False, width=10**6)
        print(f"写入 {fname}")


if __name__ == "__main__":
    main()
