"""安全过滤单元测试。"""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'scripts'))

from security_check import (load_security_config, sanitize_node,
                            check_server_address, SecurityResult)

SEC = load_security_config()


def _stat():
    return SecurityResult()


def test_protocol_whitelist():
    """白名单外的协议必须被拒；白名单内的必须被接受。"""
    # 不在白名单：wireguard / ssh / snell
    for bad in ("wireguard", "ssh", "snell", "unknown-proto"):
        s = _stat()
        r = sanitize_node({"name": "x", "type": bad, "server": "1.1.1.1",
                           "port": 443}, SEC, s)
        assert r is None, f"{bad} 应被拒绝"
        assert s.rejected[0]["code"] == "protocol_not_allowed"
    # 在白名单：hysteria2 现在合法（2.0 放开）
    s = _stat()
    r = sanitize_node({"name": "x", "type": "hysteria2", "server": "1.1.1.1",
                       "port": 443, "password": "p"}, SEC, s)
    assert r is not None, "hysteria2 在 2.0 白名单内，应被接受"


def test_loopback_rejected():
    for srv in ("127.0.0.1", "127.1.2.3", "::1"):
        s = _stat()
        r = sanitize_node({"name": "x", "type": "ss", "server": srv, "port": 80,
                           "cipher": "aes-128-gcm", "password": "p"}, SEC, s)
        assert r is None, f"{srv} 应被拒绝"
        assert "denied_ip:loopback" in s.rejected[0]["code"]


def test_private_rejected():
    for srv in ("10.0.0.1", "192.168.1.1", "172.16.5.5", "169.254.1.1",
                "100.64.0.1", "fc00::1", "fe80::1"):
        s = _stat()
        r = sanitize_node({"name": "x", "type": "ss", "server": srv, "port": 80,
                           "cipher": "aes-128-gcm", "password": "p"}, SEC, s)
        assert r is None, f"{srv} 应被拒绝"


def test_document_range_rejected():
    s = _stat()
    ok, why = check_server_address("192.0.2.5", SEC["address"])
    assert not ok, f"192.0.2.5 应被拒绝，实际通过（reason={why}）"


def test_skip_cert_verify_forced_false():
    s = _stat()
    r = sanitize_node({"name": "x", "type": "trojan", "server": "1.1.1.1",
                       "port": 443, "password": "p",
                       "skip-cert-verify": True}, SEC, s)
    assert r is not None, "节点应被接受"
    assert r["skip-cert-verify"] is False, "必须强制为 False"
    assert s.rewritten_fields.get("skip-cert-verify") == 1


def test_unknown_field_dropped():
    s = _stat()
    r = sanitize_node({"name": "x", "type": "ss", "server": "1.1.1.1", "port": 80,
                       "cipher": "aes-128-gcm", "password": "p",
                       "x-toolall-mihomo": True, "evil": "rm -rf /"}, SEC, s)
    assert r is not None
    assert "x-toolall-mihomo" not in r
    assert "evil" not in r
    assert s.dropped_fields.get("x-toolall-mihomo") == 1


def test_port_range():
    for port in (0, 65536, -1):
        s = _stat()
        r = sanitize_node({"name": "x", "type": "ss", "server": "1.1.1.1",
                           "port": port, "cipher": "aes-128-gcm",
                           "password": "p"}, SEC, s)
        assert r is None, f"端口 {port} 应被拒绝"


def test_ip_literal_sni_rejected():
    s = _stat()
    r = sanitize_node({"name": "x", "type": "trojan", "server": "1.1.1.1",
                       "port": 443, "password": "p",
                       "sni": "8.8.8.8"}, SEC, s)
    assert r is None
    assert s.rejected[0]["code"] == "ip_literal_sni"


def test_ss_plugin_rejected():
    s = _stat()
    r = sanitize_node({"name": "x", "type": "ss", "server": "1.1.1.1", "port": 80,
                       "cipher": "aes-128-gcm", "password": "p",
                       "plugin": "v2ray-plugin"}, SEC, s)
    assert r is None
    assert s.rejected[0]["code"] == "ss_plugin_present"


def test_non_dict_rejected():
    s = _stat()
    r = sanitize_node("not-a-dict", SEC, s)
    assert r is None and s.rejected[0]["code"] == "not_a_mapping"
