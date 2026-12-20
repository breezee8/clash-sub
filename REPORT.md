# REPORT

> 生成时间：2026-12-20T12:30:23Z  
> 运行 ID：`50624329880`  
> Commit：`d24b8968`  
> 耗时：570.7 秒

## 一、来源

- 启用来源：9 个
- 成功：9 个
- 失败：0 个

| 源 | 状态 | 抓取 | 错误 |
|---|---|---|---|
| ruk1ng001 | ✅ | 390 | — |
| ermaozi | ✅ | 341 | — |
| pawdroid | ✅ | 5 | — |
| anaer | ✅ | 1795 | — |
| barabama | ✅ | 2829 | — |
| w1770946466 | ✅ | 184 | — |
| mahdibland | ✅ | 10 | — |
| peasoft | ✅ | 0 | — |
| ripaojiedian | ✅ | 15 | — |

## 二、漏斗

| 阶段 | 数量 | 占候选 |
|---|---|---|
| 候选池 | 5569 | 100% |
| 解析成功 | 5569 | 100% |
| 去重后 | 5569 | 100% |
| 安全通过 | 5133 | 92% |
| TCP 可达 | 699 | 14% |
| 握手成功 | 431 | 8% |
| 代理请求成功 | 427 | 8% |
| 测速成功 | 424 | 8% |

## 三、安全

- 拒绝：436 个

| 拒绝码 | 数量 |
|---|---|
| `dns_unresolved` | 304 |
| `ip_literal_sni` | 92 |
| `protocol_not_allowed` | 20 |
| `denied_ip:loopback` | 11 |
| `invalid_domain` | 8 |
| `dns_points_to_denied:loopback` | 1 |

- 丢弃未知字段：`{"servername": 33, "tls": 102, "x-toolall-mihomo": 228, "delay": 24, "skip-cert-verify": 36, "sub_tag": 2462, "sni": 78, "alterId": 1, "xhttp-opts": 67, "encryption": 278, "security": 11, "headerType": 7, "ech-opts": 9, "allowInsecure": 4, "fp": 4, "ech": 2, "insecure": 4, "http-opts": 9, "network": 3, "reality-opts": 1, "alpn": 15}`
- 强制改写字段：`{"skip-cert-verify": 3309}`

## 四、性能

### 延迟（实测）

- 样本：431
- 最小 / 中位 / 最大：22 / 159 / 1505 ms

| 区间 | 数量 |
|---|---|
| <100ms | 137 |
| 100-300ms | 274 |
| 300-800ms | 15 |
| >=800ms | 5 |

### 下载速度（实测）

- 样本：424
- 最小 / 最大：0.04 / 5.3 Mbps

| 区间 | 数量 |
|---|---|
| <0.5 | 93 |
| 0.5-2 | 213 |
| 2-5 | 116 |
| >=5 | 2 |

## 五、协议分布

| 协议 | 数量 |
|---|---|
| ss | 167 |
| vmess | 132 |
| vless | 62 |
| socks5 | 52 |
| http | 11 |
| trojan | 3 |

## 六、订阅发布

| 文件 | 节点数 | 状态 |
|---|---|---|
| `mobile.yaml` | 427 | ✅ |
| `desktop.yaml` | 427 | ✅ |
| `fast.yaml` | 161 | ✅ |
| `stable.yaml` | 413 | ✅ |
| `mobile-compat.yaml` | 365 | ✅ |
| `desktop-compat.yaml` | 365 | ✅ |

---

**说明**：以上数据全部来自本次真实运行。「TCP 可达」仅表示端口能连上，不代表代理可用；「握手成功」「代理请求成功」「测速成功」才是真实可用性的分级证据。
