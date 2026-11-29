#!/usr/bin/env python3
"""节点指纹：用于历史追踪，不落明文凭证。"""
from __future__ import annotations

import hashlib


def node_fingerprint(node: dict, length: int = 12) -> str:
    """稳定指纹。

    组成：协议 + 服务器 + 端口 + 凭证指纹 + 传输指纹
    凭证字段只参与 sha256 计算，不进入返回值，避免历史文件泄露。
    """
    parts = [
        "v1",
        str(node.get("type", "")),
        str(node.get("server", "")).lower().strip(),
        str(node.get("port", "")),
    ]
    cred = []
    for k in ("password", "uuid", "username", "cipher", "alterId"):
        v = node.get(k)
        if v is not None:
            cred.append(f"{k}={v}")
    if cred:
        parts.append(hashlib.sha256("|".join(cred).encode()).hexdigest()[:16])
    return hashlib.sha256("|".join(parts).encode()).hexdigest()[:length]


def target_fingerprint(node: dict, length: int = 12) -> str:
    """只看「服务器+端口」的指纹，用于判断同一个出口换了凭证。"""
    raw = f"{node.get('type','')}|{str(node.get('server','')).lower()}|{node.get('port','')}"
    return hashlib.sha256(raw.encode()).hexdigest()[:length]


def mask_server(server: str) -> str:
    """脱敏展示：保留前两段与最后一段。"""
    if not server:
        return "unknown"
    if "." in server and not any(c.isalpha() for c in server.split(".")[-1]):
        parts = server.split(".")
        if len(parts) == 4:
            return f"{parts[0]}.{parts[1]}.*.{parts[3]}"
    return server[:6] + "***" if len(server) > 8 else "***"
