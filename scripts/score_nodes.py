#!/usr/bin/env python3
"""评分模块。

评分只用于内部排序与分级，**不是安全认证**。
安全不合格的节点在 security_check 阶段就被隔离了，不会到达这里。

权重、评分基准、分级阈值全部来自 config/score.yaml；
以前只读了 weights，benchmark 和 tiers 改了不生效，属于「能改但没用」的坑。
"""
from __future__ import annotations

import math
import os

import yaml

DEFAULT_WEIGHTS = {
    "latency": 0.40,
    "success": 0.30,
    "speed": 0.20,
    "history": 0.10,
}

# 打分基准（config/score.yaml → benchmark）
DEFAULT_BENCHMARK = {
    "latency_best_ms": 50,      # <= 此值延迟项满分
    "latency_worst_ms": 1500,   # >= 此值延迟项零分
    "speed_best_mbps": 20.0,    # >= 此值速度项满分
    "speed_worst_mbps": 0.5,    # <= 此值速度项零分
}

# 分级阈值（config/score.yaml → tiers）
DEFAULT_TIERS = {
    "fast": {"min_score": 70.0, "max_latency_ms": 300, "min_samples": 1},
    "stable": {"min_score": 55.0, "require_full_success": True, "min_samples": 1},
}

# 兼容旧名字
LATENCY_BEST = DEFAULT_BENCHMARK["latency_best_ms"]
LATENCY_WORST = DEFAULT_BENCHMARK["latency_worst_ms"]
SPEED_BEST = DEFAULT_BENCHMARK["speed_best_mbps"]
SPEED_WORST = DEFAULT_BENCHMARK["speed_worst_mbps"]
TIERS = {k: v["min_score"] for k, v in DEFAULT_TIERS.items()}


def _latency_score(ms: float | None, best: float = LATENCY_BEST,
                   worst: float = LATENCY_WORST) -> float:
    if ms is None:
        return 0.0
    if ms <= best:
        return 100.0
    if ms >= worst:
        return 0.0
    # 对数衰减，低延迟区间更敏感
    ratio = (math.log(ms) - math.log(best)) / (math.log(worst) - math.log(best))
    return round(100.0 * (1 - ratio), 1)


def _speed_score(mbps: float | None, best: float = SPEED_BEST,
                 worst: float = SPEED_WORST) -> float:
    if mbps is None:
        return 0.0
    if mbps >= best:
        return 100.0
    if mbps <= worst:
        return 0.0
    ratio = (math.log(mbps) - math.log(worst)) / (math.log(best) - math.log(worst))
    return round(100.0 * ratio, 1)


def score_node(test: dict, history_entry: dict | None = None,
               weights: dict | None = None, config: dict | None = None) -> dict:
    """根据测试结果与历史算分。

    config 可传 load_score_config() 的返回值（含 weights/benchmark/tiers），
    不传则用内置默认值。
    """
    w = dict(DEFAULT_WEIGHTS)
    bm = dict(DEFAULT_BENCHMARK)
    tiers = {k: dict(v) for k, v in DEFAULT_TIERS.items()}

    if config:
        w.update(config.get("weights") or {})
        bm.update(config.get("benchmark") or {})
        for name, val in (config.get("tiers") or {}).items():
            if isinstance(val, dict):
                tiers.setdefault(name, {}).update(val)
            else:
                # 允许写成 fast: 70 这种简写
                tiers.setdefault(name, {})["min_score"] = val
    if weights:
        w.update(weights)

    lat = _latency_score(test.get("latency_ms"),
                         bm["latency_best_ms"], bm["latency_worst_ms"])
    succ = round(100.0 * (test.get("success_rate") or 0.0), 1)
    spd = _speed_score(test.get("download_mbps"),
                       bm["speed_best_mbps"], bm["speed_worst_mbps"])

    hist = 0.0
    if history_entry:
        online = history_entry.get("online_rate")
        if isinstance(online, (int, float)):
            hist = round(100.0 * float(online), 1)
    else:
        # 首次出现的节点给中性分，不奖励也不惩罚
        hist = 50.0

    total = round(
        lat * w["latency"] + succ * w["success"] + spd * w["speed"] + hist * w["history"], 1)

    samples = int(test.get("sample_count") or 0)
    latency = test.get("latency_ms") or 99999
    fast_cfg = tiers.get("fast", {})
    stable_cfg = tiers.get("stable", {})

    sufficient = (
        test.get("proxy_request_ok") is True
        and samples >= int(stable_cfg.get("min_samples", 1))
    )

    tier = "pool"
    if sufficient:
        if (total >= float(fast_cfg.get("min_score", 70))
                and latency <= float(fast_cfg.get("max_latency_ms", 300))):
            tier = "fast"
        elif total >= float(stable_cfg.get("min_score", 55)):
            need_full = bool(stable_cfg.get("require_full_success", True))
            if not need_full or succ >= 100.0:
                tier = "stable"

    return {
        "score": total,
        "components": {
            "latency": lat,
            "success": succ,
            "speed": spd,
            "history": hist,
        },
        "tier": tier,
        "sample_sufficient": sufficient,
    }


def score_batch(tests: list[dict], history: dict | None = None,
                weights: dict | None = None, config: dict | None = None) -> list[dict]:
    """给测试结果补上评分字段，返回按分数降序的列表。

    history 结构：{fingerprint: {online_rate, ...}}
    """
    hist = history or {}
    out = []
    for t in tests:
        fp = t.get("fingerprint") or ""
        s = score_node(t, hist.get(fp), weights, config)
        merged = dict(t)
        merged.update(s)
        out.append(merged)
    out.sort(key=lambda x: x["score"], reverse=True)
    return out


def load_score_config(path: str | None = None) -> dict:
    """读完整评分配置：weights / benchmark / tiers。"""
    cfg = {
        "weights": dict(DEFAULT_WEIGHTS),
        "benchmark": dict(DEFAULT_BENCHMARK),
        "tiers": {k: dict(v) for k, v in DEFAULT_TIERS.items()},
    }
    if not path or not os.path.exists(path):
        return cfg
    try:
        with open(path, encoding="utf-8-sig") as f:
            d = yaml.safe_load(f) or {}
    except Exception as e:  # noqa: BLE001
        print(f"  [warn] 评分配置读取失败（{type(e).__name__}），使用默认值")
        return cfg

    if isinstance(d.get("weights"), dict):
        cfg["weights"].update(d["weights"])
    if isinstance(d.get("benchmark"), dict):
        cfg["benchmark"].update(d["benchmark"])
    if isinstance(d.get("tiers"), dict):
        for name, val in d["tiers"].items():
            if isinstance(val, dict):
                cfg["tiers"].setdefault(name, {}).update(val)
            else:
                cfg["tiers"].setdefault(name, {})["min_score"] = val
    return cfg


def load_weights(path: str | None = None) -> dict:
    """只取权重（保留旧接口）。"""
    return load_score_config(path)["weights"]
