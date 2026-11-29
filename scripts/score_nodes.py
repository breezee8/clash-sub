#!/usr/bin/env python3
"""评分模块。

评分只用于内部排序，**不是安全认证**。
安全不合格的节点在 security_check 阶段就被隔离了，不会到达这里。

默认权重（可在 config/score.yaml 覆盖）：
    latency   40%  延迟越低越高分
    success   30%  成功率
    speed     20%  下载速度
    history   10%  历史在线率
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

# 打分基准
LATENCY_BEST = 50      # ms，<= 此值满分
LATENCY_WORST = 1500   # ms，>= 此值零分
SPEED_BEST = 20.0      # Mbps，>= 此值满分
SPEED_WORST = 0.5      # Mbps，<= 此值零分

# 分级阈值
TIERS = {
    "fast": 70.0,      # 评分 >= 70 且延迟 <= 300ms
    "stable": 55.0,    # 评分 >= 55 且成功率 100%
}


def _latency_score(ms: float | None) -> float:
    if ms is None:
        return 0.0
    if ms <= LATENCY_BEST:
        return 100.0
    if ms >= LATENCY_WORST:
        return 0.0
    # 对数衰减，低延迟区间更敏感
    ratio = (math.log(ms) - math.log(LATENCY_BEST)) / (
        math.log(LATENCY_WORST) - math.log(LATENCY_BEST))
    return round(100.0 * (1 - ratio), 1)


def _speed_score(mbps: float | None) -> float:
    if mbps is None:
        return 0.0
    if mbps >= SPEED_BEST:
        return 100.0
    if mbps <= SPEED_WORST:
        return 0.0
    ratio = (math.log(mbps) - math.log(SPEED_WORST)) / (
        math.log(SPEED_BEST) - math.log(SPEED_WORST))
    return round(100.0 * ratio, 1)


def score_node(test: dict, history_entry: dict | None = None,
               weights: dict | None = None) -> dict:
    """根据测试结果与历史算分。返回 {score, components, tier, sample_sufficient}。"""
    w = dict(DEFAULT_WEIGHTS)
    if weights:
        w.update(weights)

    lat = _latency_score(test.get("latency_ms"))
    succ = round(100.0 * (test.get("success_rate") or 0.0), 1)
    spd = _speed_score(test.get("download_mbps"))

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
    sufficient = samples >= 2 and test.get("proxy_request_ok") is True

    tier = "pool"
    if sufficient:
        if total >= TIERS["fast"] and (test.get("latency_ms") or 99999) <= 300:
            tier = "fast"
        elif total >= TIERS["stable"] and succ >= 100.0:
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
                weights: dict | None = None) -> list[dict]:
    """给测试结果补上评分字段，返回按分数降序的列表。

    history 结构：{fingerprint: {online_rate, ...}}
    """
    hist = history or {}
    out = []
    for t in tests:
        fp = t.get("fingerprint") or ""
        s = score_node(t, hist.get(fp), weights)
        merged = dict(t)
        merged.update(s)
        out.append(merged)
    out.sort(key=lambda x: x["score"], reverse=True)
    return out


def load_weights(path: str | None = None) -> dict:
    if not path or not os.path.exists(path):
        return dict(DEFAULT_WEIGHTS)
    try:
        with open(path, encoding="utf-8") as f:
            d = yaml.safe_load(f) or {}
        return {**DEFAULT_WEIGHTS, **(d.get("weights") or {})}
    except Exception:
        return dict(DEFAULT_WEIGHTS)
