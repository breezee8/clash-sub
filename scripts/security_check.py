#!/usr/bin/env python3
"""安全过滤模块。

职责：把不可信的原始节点字典，收敛成可安全发布的节点字典。
本模块是硬门槛，不参与评分；调用方必须把 rejected 结果记录并上报。

设计约束（对应 AUDIT_REPORT / 任务书 §4）：
  1. 字段白名单：白名单外的字段一律丢弃，不透传（P1-1）
  2. 强制改写：skip-cert-verify 强制 false（P0-1）
  3. 地址校验：用 ipaddress 全覆盖私有/保留/链路本地/IPv6 特殊段（P2-6）
  4. 类型校验：port/server/cipher/uuid 等做范围与长度检查
  5. 返回结构化结果，调用方能按类别统计拒绝原因
"""
from __future__ import annotations

import ipaddress
import re
import socket
from dataclasses import dataclass, field
from typing import Any

# 默认值，与 config/security.yaml 保持同步；运行时以配置文件为准
DEFAULT_SECURITY = {
    "allowed_protocols": ["ss", "vmess", "trojan", "socks5", "http",
                          "hysteria2", "vless", "tuic", "anytls"],
    "compat_protocols": ["ss", "vmess", "trojan", "socks5", "http"],
    # 默认值必须与 config/security.yaml 一致，否则配置缺失时会把所有字段剥光
    "allowed_fields": {
        "common": ["name", "type", "server", "port", "udp", "tfo", "mptcp",
                   "ip-version"],
        "ss": ["cipher", "password"],
        "vmess": ["uuid", "alterId", "cipher", "tls", "servername", "network",
                  "ws-opts", "grpc-opts", "h2-opts", "http-opts",
                  "client-fingerprint", "skip-cert-verify",
                  "packet-encoding", "xudp"],
        "trojan": ["password", "sni", "alpn", "network", "ws-opts", "grpc-opts",
                   "client-fingerprint", "skip-cert-verify", "fingerprint"],
        "socks5": ["username", "password", "tls", "skip-cert-verify"],
        "http": ["username", "password", "tls", "sni", "skip-cert-verify", "headers"],
        "hysteria2": ["password", "obfs", "obfs-password", "sni", "skip-cert-verify",
                      "up", "down", "ports", "hop-interval", "alpn", "fingerprint",
                      "ca", "ca-str", "fast-open"],
        "vless": ["uuid", "flow", "tls", "servername", "network", "ws-opts",
                  "grpc-opts", "reality-opts", "client-fingerprint",
                  "skip-cert-verify", "packet-encoding", "xudp", "sni", "alpn",
                  "fingerprint"],
        "tuic": ["uuid", "password", "sni", "alpn", "congestion-controller",
                 "udp-relay-mode", "reduce-rtt", "skip-cert-verify", "disable-sni"],
        "anytls": ["password", "sni", "alpn", "skip-cert-verify",
                   "client-fingerprint", "fingerprint", "udp"],
    },
    "forced_values": {"skip-cert-verify": False},
    "hard_reject": {
        "reject_skip_cert_verify": False,
        "reject_ss_plugin": True,
        "reject_ip_literal_sni": True,
        "reject_invalid_server": True,
        "reject_invalid_port": True,
    },
    "address": {
        "deny_categories": [
            "loopback", "private", "link_local", "reserved",
            "multicast", "unspecified", "cgnat",
        ],
        "deny_extra_cidrs": [
            "192.0.2.0/24", "198.51.100.0/24", "203.0.113.0/24",
            "198.18.0.0/15", "2001:db8::/32",
        ],
        "allow_domain_server": True,
        "check_all_resolved_ips": True,
        "dns_cache_ttl": 300,
    },
    "limits": {
        "max_server_length": 253,
        "max_name_length": 60,
        "max_password_length": 512,
        "max_uuid_length": 64,
        "min_port": 1,
        "max_port": 65535,
    },
}

_DOMAIN_RE = re.compile(r"^(?=.{1,253}$)(?!-)[A-Za-z0-9-]{1,63}(?<!-)"
                        r"(\.[A-Za-z0-9-]{1,63}(?<!-))*\.?$")
_IPV4_LITERAL = re.compile(r"^\d{1,3}(\.\d{1,3}){3}$")


@dataclass
class RejectReason:
    code: str
    detail: str = ""


@dataclass
class SecurityResult:
    accepted: list[dict] = field(default_factory=list)
    rejected: list[dict] = field(default_factory=list)   # {fingerprint_hint, code, detail}
    dropped_fields: dict = field(default_factory=dict)   # field -> count
    rewritten_fields: dict = field(default_factory=dict)  # field -> count

    def reject(self, hint: str, code: str, detail: str = "") -> None:
        self.rejected.append({"node": hint, "code": code, "detail": detail})

    def summary(self) -> dict:
        from collections import Counter
        return {
            "accepted": len(self.accepted),
            "rejected": len(self.rejected),
            "reject_by_code": dict(Counter(r["code"] for r in self.rejected)),
            "dropped_fields": dict(self.dropped_fields),
            "rewritten_fields": dict(self.rewritten_fields),
        }


def _deep_merge(base: dict, override: dict) -> dict:
    out = dict(base)
    for k, v in (override or {}).items():
        if isinstance(v, dict) and isinstance(out.get(k), dict):
            out[k] = _deep_merge(out[k], v)
        else:
            out[k] = v
    return out


def load_security_config(path: str | None = None) -> dict:
    """读取 security.yaml，缺失时回落默认值（默认值本身是安全的）。"""
    import yaml
    cfg = dict(DEFAULT_SECURITY)
    if path:
        try:
            with open(path, encoding="utf-8") as f:
                loaded = yaml.safe_load(f) or {}
            cfg = _deep_merge(cfg, loaded)
        except FileNotFoundError:
            pass
    return cfg


# ------------------------------------------------------------------
# 地址校验
# ------------------------------------------------------------------

_CATEGORY_ATTR = {
    "loopback": "is_loopback",
    "private": "is_private",
    "link_local": "is_link_local",
    "reserved": "is_reserved",
    "multicast": "is_multicast",
    "unspecified": "is_unspecified",
}

_CGNAT = ipaddress.ip_network("100.64.0.0/10")


def _ip_denied_reason(ip: ipaddress._BaseAddress, addr_cfg: dict) -> str | None:
    cats = addr_cfg.get("deny_categories", [])
    for cat in cats:
        if cat == "cgnat":
            if ip.version == 4 and ip in _CGNAT:
                return "cgnat"
            continue
        attr = _CATEGORY_ATTR.get(cat)
        if attr and getattr(ip, attr, False):
            return cat
    for cidr in addr_cfg.get("deny_extra_cidrs", []) or []:
        try:
            if ip in ipaddress.ip_network(cidr, strict=False):
                return f"cidr:{cidr}"
        except ValueError:
            continue
    return None


def check_server_address(server: str, addr_cfg: dict,
                         dns_cache: dict | None = None) -> tuple[bool, str]:
    """返回 (是否允许, 拒绝原因或空串)。

    对 IP 直接判断；对域名先做格式校验，再按需解析全部 A/AAAA 记录逐个判断，
    防止 DNS Rebinding（任务书 §4.3）。
    """
    if not server or not isinstance(server, str):
        return False, "empty_server"
    if len(server) > int(addr_cfg.get("max_server_length", 253)):
        return False, "server_too_long"

    # 纯 IP
    try:
        ip = ipaddress.ip_address(server)
        reason = _ip_denied_reason(ip, addr_cfg)
        if reason:
            return False, f"denied_ip:{reason}"
        return True, ""
    except ValueError:
        pass

    # 域名
    if not _DOMAIN_RE.match(server):
        return False, "invalid_domain"
    if not addr_cfg.get("allow_domain_server", True):
        return False, "domain_not_allowed"
    if not addr_cfg.get("check_all_resolved_ips", True):
        return True, ""

    if dns_cache is not None and server in dns_cache:
        resolved = dns_cache[server]
    else:
        try:
            infos = socket.getaddrinfo(server, None)
            resolved = sorted({info[4][0] for info in infos})
        except socket.gaierror:
            return False, "dns_unresolved"
        if dns_cache is not None:
            dns_cache[server] = resolved

    if not resolved:
        return False, "dns_no_answer"
    for r in resolved:
        try:
            ip = ipaddress.ip_address(r)
        except ValueError:
            return False, "dns_bad_record"
        reason = _ip_denied_reason(ip, addr_cfg)
        if reason:
            return False, f"dns_points_to_denied:{reason}"
    return True, ""


# ------------------------------------------------------------------
# 主过滤
# ------------------------------------------------------------------

def sanitize_node(node: Any, sec: dict, stats: SecurityResult,
                  dns_cache: dict | None = None) -> dict | None:
    """单个节点过安全门槛。通过返回清洗后的 dict，否则记入 stats.rejected 并返回 None。"""
    if not isinstance(node, dict):
        stats.reject("non-dict", "not_a_mapping")
        return None

    ptype = node.get("type")
    hint = f"{ptype}:{node.get('server')}:{node.get('port')}"

    allowed_protocols = set(sec.get("allowed_protocols") or [])
    if ptype not in allowed_protocols:
        stats.reject(hint, "protocol_not_allowed", str(ptype))
        return None

    hr = sec.get("hard_reject", {})
    limits = sec.get("limits", {})

    # --- server ---
    server = node.get("server")
    if hr.get("reject_invalid_server", True):
        ok, why = check_server_address(server, sec.get("address", {}), dns_cache)
        if not ok:
            stats.reject(hint, why or "invalid_server")
            return None
    elif not server:
        stats.reject(hint, "empty_server")
        return None

    # --- port ---
    port = node.get("port")
    if hr.get("reject_invalid_port", True):
        if not isinstance(port, int) or isinstance(port, bool):
            try:
                port = int(port)
            except (TypeError, ValueError):
                stats.reject(hint, "port_not_int")
                return None
        lo = int(limits.get("min_port", 1))
        hi = int(limits.get("max_port", 65535))
        if not (lo <= port <= hi):
            stats.reject(hint, "port_out_of_range", str(port))
            return None

    # --- 硬拒绝：ss plugin（必须在字段白名单之前，否则 plugin 会先被剥掉）---
    if hr.get("reject_ss_plugin", True) and ptype == "ss":
        if node.get("plugin"):
            stats.reject(hint, "ss_plugin_present", str(node.get("plugin")))
            return None

    # --- 硬拒绝：sni 为 IP 字面量（同样要在白名单前判断原始值）---
    if hr.get("reject_ip_literal_sni", True):
        for key in ("sni", "servername"):
            val = node.get(key)
            if isinstance(val, str) and _IPV4_LITERAL.match(val.strip()):
                stats.reject(hint, "ip_literal_sni", f"{key}={val}")
                return None

    # --- 字段白名单 ---
    common = set(sec.get("allowed_fields", {}).get("common", []))
    per_proto = set(sec.get("allowed_fields", {}).get(ptype, []))
    allowed = common | per_proto | {"type"}

    clean: dict = {}
    for k, v in node.items():
        # 下划线开头的是内部标记（来源、指纹等），不是节点配置字段
        if k.startswith("_"):
            clean[k] = v
            continue
        if k in allowed:
            clean[k] = v
        else:
            stats.dropped_fields[k] = stats.dropped_fields.get(k, 0) + 1

    # --- 强制改写 ---
    for k, v in (sec.get("forced_values") or {}).items():
        if clean.get(k) != v:
            clean[k] = v
            stats.rewritten_fields[k] = stats.rewritten_fields.get(k, 0) + 1

    # --- 显式 reject_skip_cert_verify 分支 ---
    if hr.get("reject_skip_cert_verify", False):
        if node.get("skip-cert-verify") is True:
            stats.reject(hint, "skip_cert_verify_true")
            return None

    # --- 长度限制 ---
    name = str(clean.get("name") or "")
    if len(name) > int(limits.get("max_name_length", 60)):
        clean["name"] = name[: int(limits.get("max_name_length", 60))]

    pwd = clean.get("password")
    if isinstance(pwd, str) and len(pwd) > int(limits.get("max_password_length", 512)):
        stats.reject(hint, "password_too_long")
        return None
    uuid = clean.get("uuid")
    if isinstance(uuid, str) and len(uuid) > int(limits.get("max_uuid_length", 64)):
        stats.reject(hint, "uuid_too_long")
        return None

    # --- 必填字段复核 ---
    if not clean.get("name"):
        clean["name"] = f"{ptype}-{server}-{port}"

    stats.accepted.append(clean)
    return clean


def sanitize_batch(nodes: list, sec: dict) -> SecurityResult:
    """批量过滤。内部共用 DNS 缓存，避免重复解析。"""
    stats = SecurityResult()
    dns_cache: dict = {}
    for n in nodes:
        sanitize_node(n, sec, stats, dns_cache)
    return stats
