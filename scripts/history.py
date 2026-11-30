#!/usr/bin/env python3
"""历史数据存储。

只用 JSON 文件，不引入数据库（任务书 §7 要求轻量方案）。
只存脱敏指纹与统计数据，**不存密码/UUID/完整 URI**。

结构：
{
  "version": 1,
  "updated_at": "...",
  "nodes": {
      "<fingerprint>": {
          "type": "ss",
          "server_masked": "1.2.*.4",
          "first_seen": "...",
          "last_seen": "...",
          "last_online": "...",
          "seen_count": 12,
          "online_count": 9,
          "online_rate": 0.75,
          "last_latency_ms": 120,
          "last_speed_mbps": 4.2,
          "tests": 12
      }
  }
}
"""
from __future__ import annotations

import calendar
import json
import os
import time

from fingerprint import mask_server

MAX_BYTES = 5 * 1024 * 1024
DEFAULT_TTL_DAYS = 30


def _now() -> str:
    return time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime())


def load(path: str) -> dict:
    """读取历史。文件缺失或损坏时返回空结构，不阻塞主流程（任务书 §7）。"""
    empty = {"version": 1, "updated_at": _now(), "nodes": {}}
    if not os.path.exists(path):
        return empty
    try:
        if os.path.getsize(path) > MAX_BYTES:
            print(f"  [warn] 历史文件超过 {MAX_BYTES} 字节，忽略并从空开始")
            return empty
        with open(path, encoding="utf-8") as f:
            d = json.load(f)
        if not isinstance(d, dict) or "nodes" not in d:
            return empty
        return d
    except Exception as e:  # noqa: BLE001
        print(f"  [warn] 历史文件损坏（{type(e).__name__}），从空开始")
        return empty


def update(history: dict, results: list[dict], ttl_days: int = DEFAULT_TTL_DAYS) -> dict:
    """用本轮测试结果更新历史。

    results 每项需含：fingerprint, type, server, tcp_reachable,
    handshake_ok, proxy_request_ok, latency_ms, download_mbps
    """
    nodes = history.setdefault("nodes", {})
    now = _now()

    for r in results:
        fp = r.get("fingerprint")
        if not fp:
            continue
        e = nodes.get(fp)
        if not e:
            e = {
                "type": r.get("type", ""),
                "server_masked": mask_server(str(r.get("server", ""))),
                "first_seen": now,
                "last_seen": now,
                "last_online": None,
                "seen_count": 0,
                "online_count": 0,
                "online_rate": None,
                "last_latency_ms": None,
                "last_speed_mbps": None,
                "tests": 0,
            }
            nodes[fp] = e

        e["last_seen"] = now
        e["seen_count"] = int(e.get("seen_count", 0)) + 1

        # None = 本轮没测到（未测/跳过），不能当成失败，
        # 否则一次没测到就会永久拉低这个节点的在线率。
        online = r.get("proxy_request_ok")
        if online is not None:
            e["tests"] = int(e.get("tests", 0)) + 1
            if online:
                e["online_count"] = int(e.get("online_count", 0)) + 1
                e["last_online"] = now

        tests = int(e.get("tests", 0))
        e["online_rate"] = (round(int(e.get("online_count", 0)) / tests, 3)
                            if tests else None)

        if r.get("latency_ms") is not None:
            e["last_latency_ms"] = r["latency_ms"]
        if r.get("download_mbps") is not None:
            e["last_speed_mbps"] = r["download_mbps"]

    history["updated_at"] = now
    history["nodes"] = _prune(nodes, ttl_days)
    return history


def _prune(nodes: dict, ttl_days: int) -> dict:
    """按 last_seen 清理过期条目，控制文件体积。"""
    if ttl_days <= 0:
        return nodes
    cutoff = time.time() - ttl_days * 86400
    out = {}
    for fp, e in nodes.items():
        ts = e.get("last_seen") or e.get("first_seen") or ""
        try:
            # 时间戳是 UTC，必须用 timegm；用 mktime 会按本地时区算，差 8 小时
            t = calendar.timegm(time.strptime(ts, "%Y-%m-%dT%H:%M:%SZ"))
        except Exception:
            out[fp] = e
            continue
        if t >= cutoff:
            out[fp] = e
    return out


def save(path: str, history: dict) -> None:
    os.makedirs(os.path.dirname(path) or ".", exist_ok=True)
    tmp = f"{path}.tmp"
    with open(tmp, "w", encoding="utf-8") as f:
        json.dump(history, f, ensure_ascii=False, indent=1, sort_keys=True)
        f.flush()
        os.fsync(f.fileno())
    os.replace(tmp, path)


def stats(history: dict) -> dict:
    nodes = history.get("nodes") or {}
    total = len(nodes)
    if not total:
        return {"tracked": 0}
    rates = [e.get("online_rate") for e in nodes.values()
             if isinstance(e.get("online_rate"), (int, float))]
    return {
        "tracked": total,
        "avg_online_rate": round(sum(rates) / len(rates), 3) if rates else None,
        "ever_online": sum(1 for e in nodes.values() if e.get("last_online")),
    }
