#!/usr/bin/env python3
"""批量探测候选节点源：可用性、节点数、协议分布、地区分布。"""
import sys
import time
import urllib.request
import urllib.error
import yaml
import base64
import re
from collections import Counter

CANDIDATES = [
    ("freefq", "https://raw.githubusercontent.com/freefq/free/master/v2"),
    ("ripaojiedian", "https://raw.githubusercontent.com/ripaojiedian/freenode/main/clash"),
    ("mfuu", "https://raw.githubusercontent.com/mfuu/v2ray/master/clash.yaml"),
    ("vveg26", "https://raw.githubusercontent.com/vveg26/get_proxy/main/dist/clash.config.yaml"),
    ("anaer", "https://raw.githubusercontent.com/anaer/Sub/main/clash.yaml"),
    ("aiboboxx-v2", "https://raw.githubusercontent.com/aiboboxx/v2rayfree/main/v2"),
    ("peasoft", "https://raw.githubusercontent.com/peasoft/NoMoreWalls/master/list.yml"),
    ("Barabama", "https://raw.githubusercontent.com/Barabama/FreeNodes/main/nodes/clashmeta.yaml"),
    ("mahdibland", "https://raw.githubusercontent.com/mahdibland/ShadowsocksAggregator/master/Eternity.yml"),
    ("Alvin9999", "https://raw.githubusercontent.com/Alvin9999/pac2/master/clash/config.yaml"),
    ("w1770946466", "https://raw.githubusercontent.com/w1770946466/Auto_proxy/main/Long_term_subscription_num"),
    ("ermaozi-base64", "https://raw.githubusercontent.com/ermaozi/get_subscribe/main/subscribe/v2ray.txt"),
    ("snakem982", "https://raw.githubusercontent.com/snakem982/proxypool/main/source/clash-meta.yaml"),
    ("Flik6", "https://raw.githubusercontent.com/Flik6/getNode/main/clash.yaml"),
    ("learnhard-cn", "https://raw.githubusercontent.com/learnhard-cn/free_proxy_ss/main/clash/config.yaml"),
]

PROXY = "http://127.0.0.1:7890"
opener = urllib.request.build_opener(
    urllib.request.ProxyHandler({"https": PROXY, "http": PROXY}))

REGION_RE = {
    "HK": ("香港", "HK", "Hong Kong", "HongKong"),
    "TW": ("台湾", "TW", "Taiwan"),
    "JP": ("日本", "JP", "Japan", "东京", "大阪"),
    "SG": ("新加坡", "SG", "Singapore", "狮城"),
    "KR": ("韩国", "KR", "Korea", "首尔"),
    "US": ("美国", "US", "United States", "洛杉矶", "硅谷"),
    "MO": ("澳门", "MO", "Macao"),
}


def probe(name, url, timeout=35):
    t0 = time.time()
    try:
        req = urllib.request.Request(url, headers={"User-Agent": "clash-meta/1.19"})
        with opener.open(req, timeout=timeout) as r:
            raw = r.read(12 * 1024 * 1024)
        text = raw.decode("utf-8", errors="ignore")
        elapsed = time.time() - t0

        nodes = []
        if "proxies:" in text[:3000]:
            try:
                d = yaml.safe_load(text) or {}
                nodes = [p for p in (d.get("proxies") or []) if isinstance(p, dict)]
            except Exception:
                nodes = []
        else:
            # base64 链接
            try:
                dec = base64.b64decode(text + "=" * (-len(text) % 4)).decode(
                    "utf-8", errors="ignore")
                nodes = [{"name": ln.split("#")[-1] if "#" in ln else "n",
                          "type": ln.split("://")[0]}
                         for ln in dec.splitlines() if "://" in ln]
            except Exception:
                nodes = []

        types = Counter(n.get("type") for n in nodes)
        regions = Counter()
        for n in nodes:
            nm = str(n.get("name", ""))
            for code, kws in REGION_RE.items():
                if any(k in nm for k in kws):
                    regions[code] += 1
                    break

        return {
            "name": name, "ok": True, "bytes": len(raw), "elapsed": elapsed,
            "nodes": len(nodes), "types": dict(types), "regions": dict(regions),
        }
    except urllib.error.HTTPError as e:
        return {"name": name, "ok": False, "error": f"http_{e.code}"}
    except Exception as e:
        return {"name": name, "ok": False, "error": type(e).__name__}


def main():
    print(f"探测 {len(CANDIDATES)} 个候选源\n")
    results = []
    usable = [
        "ss", "vmess", "trojan", "socks5", "http",
    ]
    for name, url in CANDIDATES:
        r = probe(name, url)
        results.append(r)
        if r["ok"]:
            kept = sum(v for k, v in r["types"].items() if k in usable)
            regs = " ".join(f"{k}:{v}" for k, v in
                            sorted(r["regions"].items(), key=lambda x: -x[1])[:4])
            print(f"  {name:<18} OK   {r['nodes']:>4} 节点  "
                  f"可用协议 {kept:>4}  {r['bytes']//1024:>5}KB  {r['elapsed']:.1f}s  {regs}")
        else:
            print(f"  {name:<18} FAIL {r.get('error')}")
        time.sleep(0.8)

    print("\n=== 汇总 ===")
    ok = [r for r in results if r["ok"]]
    print(f"  可用源 {len(ok)}/{len(results)}")
    total_usable = 0
    for r in ok:
        kept = sum(v for k, v in r["types"].items() if k in usable)
        total_usable += kept
    print(f"  可用协议节点合计 {total_usable}")

    # 推荐（节点多且包含亚太地区）
    print("\n=== 推荐加入 ===")
    for r in sorted(ok, key=lambda x: -(sum(v for k, v in x["types"].items()
                                           if k in usable))):
        kept = sum(v for k, v in r["types"].items() if k in usable)
        if kept < 10:
            continue
        asia = sum(r["regions"].get(k, 0) for k in ("HK", "TW", "JP", "SG", "KR", "MO"))
        tag = "★" if asia >= 3 else " "
        print(f"  {tag} {r['name']:<18} {kept:>4} 可用  亚太 {asia} 个")


if __name__ == "__main__":
    main()
