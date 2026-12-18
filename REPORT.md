# REPORT

> 生成时间：2026-12-18T12:41:38Z  
> 运行 ID：`50295012885`  
> Commit：`7f77e2ec`  
> 耗时：890.4 秒

## 一、来源

- 启用来源：9 个
- 成功：9 个
- 失败：0 个

| 源 | 状态 | 抓取 | 错误 |
|---|---|---|---|
| ruk1ng001 | ✅ | 390 | — |
| ermaozi | ✅ | 344 | — |
| pawdroid | ✅ | 4 | — |
| anaer | ✅ | 1795 | — |
| barabama | ✅ | 1356 | — |
| w1770946466 | ✅ | 186 | — |
| mahdibland | ✅ | 72 | — |
| peasoft | ✅ | 0 | — |
| ripaojiedian | ✅ | 15 | — |

## 二、漏斗

| 阶段 | 数量 | 占候选 |
|---|---|---|
| 候选池 | 4162 | 100% |
| 解析成功 | 4162 | 100% |
| 去重后 | 4162 | 100% |
| 安全通过 | 3734 | 90% |
| TCP 可达 | 695 | 19% |
| 握手成功 | 417 | 11% |
| 代理请求成功 | 412 | 11% |
| 测速成功 | 404 | 11% |

## 三、安全

- 拒绝：428 个

| 拒绝码 | 数量 |
|---|---|
| `dns_unresolved` | 310 |
| `ip_literal_sni` | 81 |
| `protocol_not_allowed` | 17 |
| `denied_ip:loopback` | 11 |
| `invalid_domain` | 8 |
| `dns_points_to_denied:loopback` | 1 |

- 丢弃未知字段：`{"servername": 27, "tls": 80, "x-toolall-mihomo": 217, "delay": 24, "skip-cert-verify": 16, "sub_tag": 1070, "sni": 32, "alterId": 1, "client-fingerprint": 1, "auth": 1, "encryption": 345, "xhttp-opts": 59, "security": 11, "headerType": 7, "ech-opts": 9, "allowInsecure": 4, "fp": 4, "ech": 2, "insecure": 4, "http-opts": 9, "network": 3, "alpn": 25}`
- 强制改写字段：`{"skip-cert-verify": 2448}`

## 四、性能

### 延迟（实测）

- 样本：417
- 最小 / 中位 / 最大：11 / 126 / 1113 ms

| 区间 | 数量 |
|---|---|
| <100ms | 129 |
| 100-300ms | 262 |
| 300-800ms | 24 |
| >=800ms | 2 |

### 下载速度（实测）

- 样本：404
- 最小 / 最大：0.04 / 7.87 Mbps

| 区间 | 数量 |
|---|---|
| <0.5 | 93 |
| 0.5-2 | 194 |
| 2-5 | 110 |
| >=5 | 7 |

## 五、协议分布

| 协议 | 数量 |
|---|---|
| ss | 159 |
| vmess | 128 |
| socks5 | 58 |
| vless | 50 |
| http | 14 |
| trojan | 2 |
| anytls | 1 |

## 六、订阅发布

| 文件 | 节点数 | 状态 |
|---|---|---|
| `mobile.yaml` | 412 | ✅ |
| `desktop.yaml` | 412 | ✅ |
| `fast.yaml` | 229 | ✅ |
| `stable.yaml` | 397 | ✅ |
| `mobile-compat.yaml` | 361 | ✅ |
| `desktop-compat.yaml` | 361 | ✅ |

---

**说明**：以上数据全部来自本次真实运行。「TCP 可达」仅表示端口能连上，不代表代理可用；「握手成功」「代理请求成功」「测速成功」才是真实可用性的分级证据。
