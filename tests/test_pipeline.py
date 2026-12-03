#!/usr/bin/env python3
"""流水线关键行为测试（离线，不联网、不启动 mihomo）。

覆盖：
  - 节点名去重（防止测速结果按名字串号）
  - 发布整批事务（必需订阅缺失时一个文件都不写）
  - 评分配置真的生效（benchmark / tiers）
  - 历史统计不把「未测」当成「失败」
"""
import os
import shutil
import sys
import tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "scripts"))

import fetch_nodes                     # noqa: E402
import generate_subscriptions as subgen  # noqa: E402
import history as hist_mod             # noqa: E402
import score_nodes                     # noqa: E402


def _node(i, type_="ss", private=False):
    return {
        "name": f"n{i}", "type": type_, "server": f"1.1.1.{i}",
        "port": 1000 + i, "cipher": "aes-128-gcm", "password": "p", "udp": True,
        "_private": private, "score": 80.0, "tier": "fast",
        "latency_ms": 100, "download_mbps": 10.0, "success_rate": 1.0,
        "sample_count": 1, "proxy_request_ok": True,
    }


def test_unique_names():
    nodes = [{"name": "same"}, {"name": "same"}, {"name": "same"}]
    renamed = fetch_nodes.ensure_unique_names(nodes)
    assert renamed == 2, f"应改名 2 个，实际 {renamed}"
    names = [x["name"] for x in nodes]
    assert len(set(names)) == 3, names


def test_unique_names_respects_max_length():
    base = "x" * 60
    nodes = [{"name": base}, {"name": base}]
    fetch_nodes.ensure_unique_names(nodes, max_len=60)
    assert all(len(n["name"]) <= 60 for n in nodes), [len(n["name"]) for n in nodes]


def test_publish_all_or_nothing():
    """兼容版节点不足时，主订阅也不能单独写出去，避免新旧混搭。"""
    d = tempfile.mkdtemp()
    try:
        nodes = [_node(i) for i in range(5)]                      # ss，5 个
        nodes += [_node(100 + i, type_="vless") for i in range(12)]  # 只进主订阅
        built = subgen.generate(nodes, out_dir=d, compat_protocols={"ss"})

        assert built["mobile.yaml"]["ok"] is True
        assert built["mobile-compat.yaml"]["ok"] is False
        # 关键：一份都不能落盘
        written = [f for f in os.listdir(d) if f.endswith(".yaml")]
        assert written == [], f"不应写入任何文件，实际写了 {written}"
        assert all(v.get("published") is False for v in built.values())
    finally:
        shutil.rmtree(d, ignore_errors=True)


def test_publish_writes_when_all_required_ok():
    d = tempfile.mkdtemp()
    try:
        nodes = [_node(i) for i in range(20)]
        built = subgen.generate(nodes, out_dir=d, compat_protocols={"ss"})
        for f in subgen.REQUIRED_SUBSCRIPTIONS:
            assert built[f]["ok"] is True, (f, built[f])
            assert built[f]["published"] is True, (f, built[f])
            assert os.path.exists(os.path.join(d, f)), f
    finally:
        shutil.rmtree(d, ignore_errors=True)


def test_score_benchmark_applied():
    """benchmark 改了必须生效（以前只读 weights，改这里没用）。"""
    cfg = {
        "benchmark": {"latency_best_ms": 10, "latency_worst_ms": 20,
                      "speed_best_mbps": 1.0, "speed_worst_mbps": 0.5},
        "tiers": {"fast": {"min_score": 0, "max_latency_ms": 99999, "min_samples": 1},
                  "stable": {"min_score": 0, "require_full_success": False,
                             "min_samples": 1}},
    }
    t = {"latency_ms": 100, "success_rate": 1.0, "download_mbps": 5.0,
         "sample_count": 1, "proxy_request_ok": True}
    s = score_nodes.score_node(t, None, config=cfg)
    assert s["components"]["latency"] == 0.0, s["components"]
    assert s["components"]["speed"] == 100.0, s["components"]


def test_tier_thresholds_from_config():
    """max_latency_ms 改了必须生效：默认 300 会判 stable，这里放宽后应判 fast。"""
    t = {"latency_ms": 500, "success_rate": 1.0, "download_mbps": 1.0,
         "sample_count": 1, "proxy_request_ok": True}

    default_tier = score_nodes.score_node(t, None)["tier"]
    assert default_tier != "fast", default_tier

    cfg = {"tiers": {"fast": {"min_score": 0, "max_latency_ms": 99999,
                              "min_samples": 1}}}
    assert score_nodes.score_node(t, None, config=cfg)["tier"] == "fast"


def test_unsampled_node_never_gets_tier():
    t = {"latency_ms": 10, "success_rate": 1.0, "download_mbps": 50.0,
         "sample_count": 0, "proxy_request_ok": True}
    assert score_nodes.score_node(t, None)["tier"] == "pool"


def test_history_none_is_not_failure():
    h = {"version": 1, "nodes": {}}
    fp = "fp1"
    base = {"fingerprint": fp, "type": "ss", "server": "1.1.1.1"}

    hist_mod.update(h, [dict(base, proxy_request_ok=True)])
    e = h["nodes"][fp]
    assert e["tests"] == 1 and e["online_rate"] == 1.0, e

    # 未测（None）不能拉低在线率
    hist_mod.update(h, [dict(base, proxy_request_ok=None)])
    e = h["nodes"][fp]
    assert e["tests"] == 1, e["tests"]
    assert e["online_rate"] == 1.0, e

    # 真失败才计入
    hist_mod.update(h, [dict(base, proxy_request_ok=False)])
    e = h["nodes"][fp]
    assert e["tests"] == 2 and e["online_rate"] == 0.5, e


def test_score_config_loads_all_sections():
    cfg = score_nodes.load_score_config(
        os.path.join(HERE, "..", "config", "score.yaml"))
    assert set(cfg) == {"weights", "benchmark", "tiers"}
    assert "latency_best_ms" in cfg["benchmark"]
    assert "min_score" in cfg["tiers"]["fast"]


def test_cn_traffic_matched_by_domain_before_match():
    """国内流量必须在 MATCH 之前被域名规则拦住，否则会掉进代理。

    fake-ip 模式下 GEOIP,CN 对域名判定会落空，只有 GEOSITE,cn 能兜住
    除 .cn 以外的国内站点（douyin.com、bdurl.net 之类）。
    实测：缺这条规则时 /connections 里这些域名全是 rule=Match、chains 带节点名。
    """
    nodes = [_node(i) for i in range(12)]
    rules = subgen.build_config(nodes, True)["rules"]

    cn_domain = "GEOSITE,cn,🎯 全球直连"
    cn_ip = "GEOIP,CN,🎯 全球直连"

    assert cn_domain in rules, rules
    assert cn_ip in rules, rules
    assert rules.index(cn_domain) < rules.index(cn_ip), rules
    assert rules[-1].startswith("MATCH,"), rules
    # 内网直连规则必须仍然排在最前面
    assert rules[0].startswith("DOMAIN-SUFFIX,lan"), rules
