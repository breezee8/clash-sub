#!/usr/bin/env python3
"""生成运行报告 REPORT.md / REPORT.json。

约束（任务书 §10）：
  - 只使用本次真实运行数据
  - 明确区分实测 / 估算 / 未测试
  - 不出现 password、uuid、完整节点 URI、Token
  - 失败类别按 code 统计，不暴露节点凭证
"""
from __future__ import annotations

import json
import os
import time
from collections import Counter


def _pct(a: int, b: int) -> str:
    if not b:
        return "—"
    return f"{a / b * 100:.0f}%"


def _dist(values: list[float], buckets: list[tuple[float, float, str]]) -> list[dict]:
    out = []
    for lo, hi, label in buckets:
        c = sum(1 for v in values if v is not None and lo <= v < hi)
        out.append({"label": label, "count": c})
    return out


def build(run: dict) -> dict:
    """run 结构见 fetch_nodes 里构造的 report 上下文。"""
    tested = run.get("tests") or []
    scored = run.get("scored") or []
    sources = run.get("sources") or {}
    sec = run.get("security") or {}

    latencies = [t.get("latency_ms") for t in tested if t.get("latency_ms") is not None]
    speeds = [t.get("download_mbps") for t in tested if t.get("download_mbps") is not None]

    tcp_ok = sum(1 for t in tested if t.get("tcp_reachable") is True)
    hs_ok = sum(1 for t in tested if t.get("handshake_ok") is True)
    req_ok = sum(1 for t in tested if t.get("proxy_request_ok") is True)
    dl_ok = sum(1 for t in tested if t.get("download_mbps") is not None)

    sub_counts = run.get("subscriptions") or {}
    protocols = Counter(s.get("type") for s in scored)

    return {
        "meta": {
            "generated_at": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
            "run_id": run.get("run_id", ""),
            "commit": run.get("commit", ""),
            "duration_sec": run.get("duration_sec"),
            "engine": "clash-sub 2.0",
        },
        "sources": {
            "enabled": sum(1 for s in sources.values() if s.get("ok") is not None),
            "ok": sum(1 for s in sources.values() if s.get("ok")),
            "failed": sum(1 for s in sources.values() if s.get("ok") is False),
            "detail": {k: {"ok": v.get("ok"), "items": v.get("items", 0),
                           "error": v.get("error", "")}
                       for k, v in sources.items()},
        },
        "funnel": {
            "candidates": run.get("candidates", 0),
            "parsed": run.get("parsed", 0),
            "deduped": run.get("deduped", 0),
            "security_passed": sec.get("accepted", 0),
            "security_rejected": sec.get("rejected", 0),
            "tcp_reachable": tcp_ok,
            "handshake_ok": hs_ok,
            "proxy_request_ok": req_ok,
            "download_tested": dl_ok,
            "published_max": max((v.get("count", 0) for v in sub_counts.values()),
                                 default=0),
        },
        "security": {
            "reject_by_code": sec.get("reject_by_code", {}),
            "dropped_fields": sec.get("dropped_fields", {}),
            "rewritten_fields": sec.get("rewritten_fields", {}),
        },
        "tests": {
            "sample_total": len(tested),
            "latency_ms": {
                "count": len(latencies),
                "min": min(latencies) if latencies else None,
                "median": (sorted(latencies)[len(latencies) // 2] if latencies else None),
                "max": max(latencies) if latencies else None,
                "dist": _dist(latencies, [(0, 100, "<100ms"), (100, 300, "100-300ms"),
                                          (300, 800, "300-800ms"),
                                          (800, 99999, ">=800ms")]),
            },
            "download_mbps": {
                "count": len(speeds),
                "min": round(min(speeds), 2) if speeds else None,
                "max": round(max(speeds), 2) if speeds else None,
                "dist": _dist(speeds, [(0, 0.5, "<0.5"), (0.5, 2, "0.5-2"),
                                       (2, 5, "2-5"), (5, 9999, ">=5")]),
            },
        },
        "protocols": dict(protocols),
        "subscriptions": sub_counts,
        "untested": run.get("untested") or [],
    }


def render_md(data: dict) -> str:
    m = data["meta"]
    f = data["funnel"]
    s = data["sources"]
    t = data["tests"]
    sec = data["security"]

    lines = [
        "# REPORT",
        "",
        f"> 生成时间：{m['generated_at']}  ",
        f"> 运行 ID：`{m['run_id'] or 'local'}`  ",
        f"> Commit：`{m['commit'] or 'unknown'}`  ",
        f"> 耗时：{m['duration_sec'] or '—'} 秒",
        "",
        "## 一、来源",
        "",
        f"- 启用来源：{s['enabled']} 个",
        f"- 成功：{s['ok']} 个",
        f"- 失败：{s['failed']} 个",
        "",
        "| 源 | 状态 | 抓取 | 错误 |",
        "|---|---|---|---|",
    ]
    for k, v in s["detail"].items():
        lines.append(f"| {k} | {'✅' if v['ok'] else '❌'} | {v['items']} | {v['error'] or '—'} |")

    lines += [
        "",
        "## 二、漏斗",
        "",
        "| 阶段 | 数量 | 占候选 |",
        "|---|---|---|",
        f"| 候选池 | {f['candidates']} | 100% |",
        f"| 解析成功 | {f['parsed']} | {_pct(f['parsed'], f['candidates'])} |",
        f"| 去重后 | {f['deduped']} | {_pct(f['deduped'], f['candidates'])} |",
        f"| 安全通过 | {f['security_passed']} | {_pct(f['security_passed'], f['candidates'])} |",
        f"| TCP 可达 | {f['tcp_reachable']} | {_pct(f['tcp_reachable'], f['security_passed'])} |",
        f"| 握手成功 | {f['handshake_ok']} | {_pct(f['handshake_ok'], f['security_passed'])} |",
        f"| 代理请求成功 | {f['proxy_request_ok']} | {_pct(f['proxy_request_ok'], f['security_passed'])} |",
        f"| 测速成功 | {f['download_tested']} | {_pct(f['download_tested'], f['security_passed'])} |",
        "",
        "## 三、安全",
        "",
        f"- 拒绝：{f['security_rejected']} 个",
        "",
    ]
    if sec["reject_by_code"]:
        lines += ["| 拒绝码 | 数量 |", "|---|---|"]
        for k, v in sorted(sec["reject_by_code"].items(), key=lambda x: -x[1]):
            lines.append(f"| `{k}` | {v} |")
        lines.append("")
    if sec["dropped_fields"]:
        lines.append(f"- 丢弃未知字段：`{json.dumps(sec['dropped_fields'], ensure_ascii=False)}`")
    if sec["rewritten_fields"]:
        lines.append(f"- 强制改写字段：`{json.dumps(sec['rewritten_fields'], ensure_ascii=False)}`")

    lat = t["latency_ms"]
    spd = t["download_mbps"]
    lines += [
        "",
        "## 四、性能",
        "",
        "### 延迟（实测）",
        "",
        f"- 样本：{lat['count']}",
        f"- 最小 / 中位 / 最大：{lat['min']} / {lat['median']} / {lat['max']} ms",
        "",
        "| 区间 | 数量 |",
        "|---|---|",
    ]
    for b in lat["dist"]:
        lines.append(f"| {b['label']} | {b['count']} |")

    lines += [
        "",
        "### 下载速度（实测）",
        "",
        f"- 样本：{spd['count']}",
        f"- 最小 / 最大：{spd['min']} / {spd['max']} Mbps",
        "",
        "| 区间 | 数量 |",
        "|---|---|",
    ]
    for b in spd["dist"]:
        lines.append(f"| {b['label']} | {b['count']} |")

    lines += [
        "",
        "## 五、协议分布",
        "",
        "| 协议 | 数量 |",
        "|---|---|",
    ]
    for k, v in sorted(data["protocols"].items(), key=lambda x: -x[1]):
        lines.append(f"| {k} | {v} |")

    lines += ["", "## 六、订阅发布", "", "| 文件 | 节点数 | 状态 |", "|---|---|---|"]
    for k, v in data["subscriptions"].items():
        status = "✅" if v.get("ok") else f"❌ {v.get('error', '')}"
        lines.append(f"| `{k}` | {v.get('count', 0)} | {status} |")

    if data["untested"]:
        lines += ["", "## 七、未测试项", ""]
        for u in data["untested"]:
            lines.append(f"- {u}")

    lines += [
        "",
        "---",
        "",
        "**说明**：以上数据全部来自本次真实运行。"
        "「TCP 可达」仅表示端口能连上，不代表代理可用；"
        "「握手成功」「代理请求成功」「测速成功」才是真实可用性的分级证据。",
        "",
    ]
    return "\n".join(lines)


def write_json(out_dir: str, data: dict) -> str:
    """只写 REPORT.json（Pages 用）。"""
    js_path = os.path.join(out_dir, "REPORT.json")
    tmp = f"{js_path}.tmp"
    with open(tmp, "w", encoding="utf-8") as f:
        f.write(json.dumps(data, ensure_ascii=False, indent=1))
        f.flush()
        os.fsync(f.fileno())
    os.replace(tmp, js_path)
    return js_path


def write(out_dir: str, data: dict) -> tuple[str, str]:
    md_path = os.path.join(out_dir, "REPORT.md")
    js_path = os.path.join(out_dir, "REPORT.json")
    for p, content in ((md_path, render_md(data)),
                       (js_path, json.dumps(data, ensure_ascii=False, indent=1))):
        tmp = f"{p}.tmp"
        with open(tmp, "w", encoding="utf-8") as f:
            f.write(content)
            f.flush()
            os.fsync(f.fileno())
        os.replace(tmp, p)
    return md_path, js_path
