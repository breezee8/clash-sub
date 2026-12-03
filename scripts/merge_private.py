#!/usr/bin/env python3
"""把「刚测好的公开节点」与「本机已有的私有节点」合并成一份私有订阅。

解决的问题
----------
`generate_subscriptions.generate()` 产出的私有订阅（private-desktop.yaml）本来是
「私有 + 公开」的合并结果，但它只在本地跑完整流水线时才会重新生成。
而本地网络常常测不了速（出站被封、或没装 mihomo），于是这个文件会一直停在旧快照：
公开节点慢慢失效，私有节点又舍不得丢，客户端只能读到一堆过期节点。

这个脚本把两件事拆开：

    公开部分 ← 用 CI 已经测好的 desktop.yaml（或任意订阅文件/URL）
    私有部分 ← 从本机现有订阅里按 💎 前缀挑出来，原样保留

然后复用 `generate_subscriptions.build_config()` 重建分组
（💎 我的机场 / 🆓 免费节点 / 🚀 节点选择 …），保证结构和流水线产物完全一致。

用法
----
    # 最常用：读 desktop.yaml，保留 private-desktop.yaml 里的 💎 节点，原地更新
    python scripts/merge_private.py

    # 指定输入输出
    python scripts/merge_private.py \
        --base desktop.yaml \
        --keep-private-from D:\\ClashTool\\private-desktop.yaml \
        --out D:\\ClashTool\\private-desktop.yaml

    # 只看结果不写盘
    python scripts/merge_private.py --dry-run

之后让客户端重新加载配置即可（ClashTool 用户：clash update）。
"""
from __future__ import annotations

import argparse
import os
import shutil
import sys
import time

import yaml

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, HERE)

import generate_subscriptions as subgen  # noqa: E402

PRIVATE_PREFIX = "💎"
MIN_MERGED_NODES = 10


def load_yaml(path: str) -> dict:
    with open(path, encoding="utf-8-sig") as f:
        data = yaml.safe_load(f)
    if not isinstance(data, dict):
        raise SystemExit(f"{path} 不是一个 YAML 映射")
    return data


def read_source(src: str) -> dict:
    """支持本地文件或 http(s) URL。"""
    if src.startswith(("http://", "https://")):
        import urllib.request

        req = urllib.request.Request(src, headers={"User-Agent": "clash-meta/1.19"})
        with urllib.request.urlopen(req, timeout=40) as r:
            raw = r.read()
        data = yaml.safe_load(raw.decode("utf-8", errors="ignore"))
        if not isinstance(data, dict):
            raise SystemExit(f"{src} 返回的不是 YAML 映射")
        return data
    return load_yaml(src)


def take_private(cfg: dict) -> list[dict]:
    """按名字前缀挑出私有节点，并打上 _private 标记。"""
    out = []
    for p in cfg.get("proxies") or []:
        if str(p.get("name", "")).startswith(PRIVATE_PREFIX):
            q = dict(p)
            q["_private"] = True
            out.append(q)
    return out


def endpoint_key(p: dict) -> tuple:
    return (str(p.get("type", "")), str(p.get("server", "")), int(p.get("port") or 0))


def merge(base: dict, private_nodes: list[dict]) -> tuple[list[dict], int]:
    """公开节点在前，私有节点在后；同一端点只保留公开那条。"""
    public = [dict(p) for p in (base.get("proxies") or [])]
    seen = {endpoint_key(p) for p in public}
    kept, skipped = [], 0
    for p in private_nodes:
        if endpoint_key(p) in seen:
            skipped += 1
            continue
        seen.add(endpoint_key(p))
        kept.append(p)
    return public + kept, skipped


def backup(path: str) -> str | None:
    if not os.path.exists(path):
        return None
    dst = f"{path}.bak-{time.strftime('%Y%m%d-%H%M%S')}"
    shutil.copy2(path, dst)
    return dst


def atomic_write(path: str, text: str) -> None:
    tmp = f"{path}.tmp"
    with open(tmp, "w", encoding="utf-8") as f:
        f.write(text)
        f.flush()
        os.fsync(f.fileno())
    os.replace(tmp, path)


def main() -> int:
    ap = argparse.ArgumentParser(description="合并公开节点与私有节点，生成本地私有订阅")
    ap.add_argument("--base", default=os.path.join(ROOT, "desktop.yaml"),
                    help="公开节点来源（本地文件或 URL），默认 ./desktop.yaml")
    ap.add_argument("--keep-private-from", default="",
                    help="从哪个文件里取 💎 私有节点，默认与 --out 相同")
    ap.add_argument("--out", default=os.path.join(ROOT, "private-desktop.yaml"),
                    help="输出路径，默认 ./private-desktop.yaml")
    ap.add_argument("--tun", choices=["auto", "on", "off"], default="auto",
                    help="是否带 TUN：auto=跟随输出文件现有设置（默认）")
    ap.add_argument("--min-nodes", type=int, default=MIN_MERGED_NODES,
                    help=f"合并后少于这个数就不写盘（默认 {MIN_MERGED_NODES}）")
    ap.add_argument("--dry-run", action="store_true", help="只打印结果，不写盘")
    ap.add_argument("--no-backup", action="store_true", help="不备份原文件")
    args = ap.parse_args()

    keep_from = args.keep_private_from or args.out

    print(f"  公开来源  {args.base}")
    base = read_source(args.base)
    public_nodes = base.get("proxies") or []
    if not public_nodes:
        raise SystemExit("公开来源里没有 proxies，检查 --base")
    print(f"            {len(public_nodes)} 个节点")

    private_nodes = []
    if os.path.exists(keep_from):
        old = load_yaml(keep_from)
        private_nodes = take_private(old)
        print(f"  私有来源  {keep_from}")
        print(f"            {len(private_nodes)} 个 💎 节点")
    else:
        print(f"  私有来源  {keep_from} 不存在，只合并公开节点")

    merged, skipped = merge(base, private_nodes)
    if skipped:
        print(f"            跳过 {skipped} 个与公开节点同端点的私有节点")

    # TUN 跟随输出文件现有设置，避免桌面订阅被误加 tun
    drop_tun = True
    if args.tun == "on":
        drop_tun = False
    elif args.tun == "auto" and os.path.exists(args.out):
        drop_tun = not bool(load_yaml(args.out).get("tun"))

    tpl = subgen.load_template()
    cfg = subgen.build_config(merged, drop_tun, split_by_source=True, template=tpl)

    ok, why = subgen.validate_config(cfg, min_nodes=args.min_nodes)
    if not ok:
        raise SystemExit(f"合并结果未通过校验：{why}")

    groups = cfg.get("proxy-groups") or []
    priv_group = next((g for g in groups if g["name"] == "💎 我的机场"), None)
    print(f"  合并结果  {len(cfg['proxies'])} 个节点"
          f"（私有 {len(priv_group['proxies']) if priv_group else 0}）"
          f" / {len(groups)} 个分组 / TUN {'关' if drop_tun else '开'}")

    if args.dry_run:
        print("  --dry-run：未写盘")
        return 0

    bak = None if args.no_backup else backup(args.out)
    if bak:
        print(f"  已备份    {os.path.basename(bak)}")

    header = (f"# 由 merge_private.py 生成 | 公开 {len(public_nodes)} + "
              f"私有 {len(private_nodes)} | {time.strftime('%Y-%m-%d %H:%M UTC', time.gmtime())}\n")
    atomic_write(args.out, header + yaml.safe_dump(cfg, allow_unicode=True,
                                                   sort_keys=False, width=10 ** 6))
    print(f"  已写入    {args.out}")
    print("  下一步：让客户端重新加载配置（ClashTool 用户执行 clash update）")
    return 0


if __name__ == "__main__":
    sys.exit(main())
