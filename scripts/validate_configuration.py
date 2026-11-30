#!/usr/bin/env python3
"""离线校验所有配置文件。

目的：把「拼错的键名 / 写反的开关 / 越界的数字 / 泄露的私有源」
在抓取之前就拦下来，而不是跑到一半才失败，或者静默不生效。

用法：
    python scripts/validate_configuration.py            # 校验全部
    python scripts/validate_configuration.py --quiet    # 只输出错误

退出码：0 全部通过，1 有错误。
"""
from __future__ import annotations

import argparse
import math
import sys
from pathlib import Path
from urllib.parse import urlparse

import yaml

ROOT = Path(__file__).resolve().parents[1]

# 生成的配置里会出现的分组名（改 generate_subscriptions.py 时要同步）
KNOWN_GROUPS = {
    "🚀 节点选择", "♻️ 自动选择", "💎 我的机场", "🆓 免费节点",
    "🎯 全球直连", "🛑 全球拦截", "🐟 漏网之鱼",
}
KNOWN_TARGETS = KNOWN_GROUPS | {"DIRECT", "REJECT"}


class Problem(Exception):
    pass


def load_yaml(path: Path) -> dict:
    if not path.exists():
        raise Problem(f"{path.name}: 文件不存在")
    with open(path, encoding="utf-8-sig") as f:
        data = yaml.safe_load(f)
    if not isinstance(data, dict):
        raise Problem(f"{path.name}: 顶层必须是映射（key: value）")
    return data


def check_keys(obj, allowed, where: str) -> None:
    if not isinstance(obj, dict):
        raise Problem(f"{where}: 必须是映射")
    unknown = set(obj) - set(allowed)
    if unknown:
        raise Problem(f"{where}: 未知配置项 {', '.join(sorted(map(str, unknown)))}")


def check_number(value, lo, hi, where: str, *, integer: bool = False) -> None:
    if isinstance(value, bool) or not isinstance(value, (int, float)):
        raise Problem(f"{where}: 必须是数字")
    if not math.isfinite(value):
        raise Problem(f"{where}: 必须是有限数字")
    if integer and not isinstance(value, int):
        raise Problem(f"{where}: 必须是整数")
    if not lo <= value <= hi:
        raise Problem(f"{where}: 必须在 {lo} ~ {hi} 之间")


def check_bool(value, where: str) -> None:
    if not isinstance(value, bool):
        raise Problem(f"{where}: 必须写 true / false（不要加引号）")


def check_https_url(value, where: str) -> None:
    p = urlparse(str(value))
    if p.scheme != "https" or not p.hostname:
        raise Problem(f"{where}: 必须是 https 地址")
    if p.username or p.password:
        raise Problem(f"{where}: 不要在地址里内嵌账号密码")


# ---------------------------------------------------------------- runtime

RUNTIME_SCHEMA = {
    "paths": {"config_dir", "data_dir", "output_dir",
              "history_file", "sources_status_file"},
    "fetch": {"timeout", "retries", "max_workers", "user_agent", "max_source_bytes"},
    "dedupe": {"include_credential_fingerprint", "include_transport_fingerprint"},
    "tcp_probe": {"enabled", "timeout", "max_workers"},
    "proxy_test": {"enabled", "rounds", "timeout", "max_workers", "max_nodes",
                   "delay_timeout_ms"},
    "report": {"redact_credentials", "fingerprint_length"},
    "retention": {"history_days", "max_history_bytes"},
}

RANGES = {
    ("fetch", "timeout"): (1, 300),
    ("fetch", "retries"): (0, 5),
    ("fetch", "max_workers"): (1, 100),
    ("fetch", "max_source_bytes"): (1024, 64 * 1024 * 1024),
    ("tcp_probe", "timeout"): (0.1, 60),
    ("tcp_probe", "max_workers"): (1, 200),
    ("proxy_test", "rounds"): (1, 10),
    ("proxy_test", "timeout"): (1, 300),
    ("proxy_test", "max_workers"): (1, 50),
    ("proxy_test", "max_nodes"): (1, 10000),
    ("proxy_test", "delay_timeout_ms"): (1000, 60000),
    ("report", "fingerprint_length"): (6, 64),
    ("retention", "history_days"): (1, 3650),
    ("retention", "max_history_bytes"): (1024, 512 * 1024 * 1024),
}

BOOLS = {
    ("dedupe", "include_credential_fingerprint"),
    ("dedupe", "include_transport_fingerprint"),
    ("tcp_probe", "enabled"),
    ("proxy_test", "enabled"),
    ("report", "redact_credentials"),
}


def validate_runtime(cfg: dict) -> None:
    check_keys(cfg, {"version", *RUNTIME_SCHEMA}, "runtime.yaml")
    for section, allowed in RUNTIME_SCHEMA.items():
        if section not in cfg:
            continue
        check_keys(cfg[section], allowed, f"runtime.{section}")
        for key, value in cfg[section].items():
            where = f"runtime.{section}.{key}"
            if (section, key) in BOOLS:
                check_bool(value, where)
            elif (section, key) in RANGES:
                lo, hi = RANGES[(section, key)]
                integer = (section, key) in {
                    ("fetch", "retries"), ("fetch", "max_workers"),
                    ("tcp_probe", "max_workers"), ("proxy_test", "rounds"),
                    ("proxy_test", "max_workers"), ("proxy_test", "max_nodes"),
                    ("proxy_test", "delay_timeout_ms"), ("report", "fingerprint_length"),
                    ("retention", "history_days"), ("retention", "max_history_bytes"),
                    ("fetch", "max_source_bytes"),
                }
                check_number(value, lo, hi, where, integer=integer)

    pt = cfg.get("proxy_test") or {}
    if pt.get("enabled") and not pt.get("max_nodes", 0):
        raise Problem("runtime.proxy_test.max_nodes: 启用真实测试时不能为 0")


# ---------------------------------------------------------------- score

def validate_score(cfg: dict) -> None:
    check_keys(cfg, {"weights", "benchmark", "tiers"}, "score.yaml")

    weights = cfg.get("weights") or {}
    check_keys(weights, {"latency", "success", "speed", "history"}, "score.weights")
    total = 0.0
    for k, v in weights.items():
        check_number(v, 0, 1, f"score.weights.{k}")
        total += v
    if weights and abs(total - 1.0) > 0.01:
        raise Problem(f"score.weights: 四项权重之和应约等于 1.0，当前 {total:.2f}")

    bm = cfg.get("benchmark") or {}
    check_keys(bm, {"latency_best_ms", "latency_worst_ms",
                    "speed_best_mbps", "speed_worst_mbps"}, "score.benchmark")
    if "latency_best_ms" in bm and "latency_worst_ms" in bm:
        if bm["latency_best_ms"] >= bm["latency_worst_ms"]:
            raise Problem("score.benchmark: latency_best_ms 必须小于 latency_worst_ms")
    if "speed_best_mbps" in bm and "speed_worst_mbps" in bm:
        if bm["speed_best_mbps"] <= bm["speed_worst_mbps"]:
            raise Problem("score.benchmark: speed_best_mbps 必须大于 speed_worst_mbps")

    tiers = cfg.get("tiers") or {}
    check_keys(tiers, {"fast", "stable"}, "score.tiers")
    for name, val in tiers.items():
        where = f"score.tiers.{name}"
        if not isinstance(val, dict):
            raise Problem(f"{where}: 必须是映射")
        check_keys(val, {"min_score", "max_latency_ms",
                         "require_full_success", "min_samples"}, where)
        if "min_score" in val:
            check_number(val["min_score"], 0, 100, f"{where}.min_score")
        if "max_latency_ms" in val:
            check_number(val["max_latency_ms"], 1, 60000, f"{where}.max_latency_ms")
        if "min_samples" in val:
            check_number(val["min_samples"], 1, 10, f"{where}.min_samples", integer=True)
        if "require_full_success" in val:
            check_bool(val["require_full_success"], f"{where}.require_full_success")


# ---------------------------------------------------------------- security

def validate_security(cfg: dict) -> None:
    protocols = cfg.get("allowed_protocols") or []
    if not protocols:
        raise Problem("security.yaml: allowed_protocols 不能为空")
    if not {"ss", "vmess", "trojan"} & set(protocols):
        raise Problem("security.yaml: allowed_protocols 至少要保留 ss / vmess / trojan")

    forced = cfg.get("forced_values") or {}
    if forced.get("skip-cert-verify") is not False:
        raise Problem("security.yaml: forced_values.skip-cert-verify 必须是 false（强制校验证书）")

    compat = cfg.get("compat_protocols") or []
    bad = set(compat) - set(protocols)
    if bad:
        raise Problem(f"security.yaml: compat_protocols 含未允许协议 {sorted(bad)}")

    limits = cfg.get("limits") or {}
    if "min_port" in limits and "max_port" in limits:
        if limits["min_port"] >= limits["max_port"]:
            raise Problem("security.yaml: limits.min_port 必须小于 max_port")

    publish = cfg.get("publish") or {}
    if "min_publish_nodes" in publish:
        check_number(publish["min_publish_nodes"], 1, 5000,
                     "security.publish.min_publish_nodes", integer=True)
    if "min_retain_ratio" in publish:
        check_number(publish["min_retain_ratio"], 0, 1,
                     "security.publish.min_retain_ratio")


# ---------------------------------------------------------------- sources

def validate_sources(cfg: dict) -> None:
    sources = cfg.get("sources") or []
    if not isinstance(sources, list) or not sources:
        raise Problem("sources.yaml: sources 不能为空")

    seen_ids = set()
    enabled_count = 0
    for i, src in enumerate(sources):
        where = f"sources[{i}]"
        if not isinstance(src, dict):
            raise Problem(f"{where}: 必须是映射")
        sid = src.get("id")
        if not sid:
            raise Problem(f"{where}: 缺少 id")
        if sid in seen_ids:
            raise Problem(f"{where}: id 重复 {sid}")
        seen_ids.add(sid)
        where = f"sources.{sid}"

        check_keys(src, {"id", "name", "url", "url_env", "private", "enabled",
                         "format", "trust", "max_bytes", "timeout", "retries",
                         "note"}, where)

        if src.get("format") not in (None, "auto", "clash", "base64"):
            raise Problem(f"{where}: format 只能是 auto / clash / base64")

        if src.get("private"):
            # 私有源地址绝不能落盘
            if src.get("url"):
                raise Problem(f"{where}: 私有源不能直接写 url，必须用 url_env")
            if not src.get("url_env"):
                raise Problem(f"{where}: 私有源缺少 url_env")
        else:
            if not src.get("url"):
                raise Problem(f"{where}: 公开源缺少 url")
            check_https_url(src["url"], f"{where}.url")

        if src.get("enabled", True):
            enabled_count += 1

        if "max_bytes" in src:
            check_number(src["max_bytes"], 1024, 64 * 1024 * 1024,
                         f"{where}.max_bytes", integer=True)
        if "timeout" in src:
            check_number(src["timeout"], 1, 300, f"{where}.timeout", integer=True)
        if "retries" in src:
            check_number(src["retries"], 0, 5, f"{where}.retries", integer=True)

    if enabled_count == 0:
        raise Problem("sources.yaml: 没有任何启用的源")


# ---------------------------------------------------------------- subscriptions

def validate_subscriptions(cfg: dict) -> None:
    check_keys(cfg, {"version", "client", "dns", "mobile_tun", "groups",
                     "rules_prepend", "publication"}, "subscriptions.yaml")

    client = cfg.get("client") or {}
    check_keys(client, {"mixed_port", "allow_lan", "ipv6", "log_level", "mode",
                        "unified_delay", "tcp_concurrent"}, "subscriptions.client")
    if "mixed_port" in client:
        check_number(client["mixed_port"], 1024, 65535,
                     "subscriptions.client.mixed_port", integer=True)
    if "allow_lan" in client:
        check_bool(client["allow_lan"], "subscriptions.client.allow_lan")
    if "mode" in client and client["mode"] not in ("rule", "global", "direct"):
        raise Problem("subscriptions.client.mode 只能是 rule / global / direct")

    dns = cfg.get("dns") or {}
    if dns.get("enable"):
        if not dns.get("nameserver"):
            raise Problem("subscriptions.dns.nameserver 不能为空")

    rules = cfg.get("rules_prepend") or []
    if not isinstance(rules, list):
        raise Problem("subscriptions.rules_prepend: 必须是列表")
    for i, rule in enumerate(rules):
        if not isinstance(rule, str) or "," not in rule:
            raise Problem(f"subscriptions.rules_prepend[{i}]: 格式应为 TYPE,value,分组")
        target = rule.rsplit(",", 1)[-1].strip()
        if target not in KNOWN_TARGETS:
            raise Problem(
                f"subscriptions.rules_prepend[{i}]: 目标分组「{target}」不存在，"
                f"可用：{', '.join(sorted(KNOWN_TARGETS))}")

    pub = cfg.get("publication") or {}
    for k in ("min_optional_nodes", "min_private_nodes"):
        if k in pub:
            check_number(pub[k], 1, 5000, f"subscriptions.publication.{k}",
                         integer=True)


# ---------------------------------------------------------------- 主流程

CHECKS = [
    ("config/runtime.yaml", validate_runtime),
    ("config/score.yaml", validate_score),
    ("config/security.yaml", validate_security),
    ("config/sources.yaml", validate_sources),
    ("config/subscriptions.yaml", validate_subscriptions),
]


def main() -> int:
    ap = argparse.ArgumentParser(description="离线校验配置文件")
    ap.add_argument("--quiet", action="store_true", help="只输出错误")
    args = ap.parse_args()

    failed = 0
    for rel, fn in CHECKS:
        path = ROOT / rel
        if not path.exists():
            if rel.endswith("subscriptions.yaml"):
                if not args.quiet:
                    print(f"  skip {rel}（可选文件，不存在）")
                continue
            print(f"  FAIL {rel}: 文件不存在")
            failed += 1
            continue
        try:
            fn(load_yaml(path))
            if not args.quiet:
                print(f"  OK   {rel}")
        except Problem as e:
            print(f"  FAIL {e}")
            failed += 1
        except Exception as e:  # noqa: BLE001
            print(f"  FAIL {rel}: {type(e).__name__}: {e}")
            failed += 1

    if failed:
        print(f"\n配置校验失败：{failed} 个文件有问题")
        return 1
    if not args.quiet:
        print("\n配置校验全部通过")
    return 0


if __name__ == "__main__":
    sys.exit(main())
