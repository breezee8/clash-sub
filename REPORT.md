# REPORT

> 生成时间：2026-12-20T18:44:20Z  
> 运行 ID：`50663738940`  
> Commit：`982d59a5`  
> 耗时：678.4 秒

## 一、来源

- 启用来源：9 个
- 成功：9 个
- 失败：0 个

| 源 | 状态 | 抓取 | 错误 |
|---|---|---|---|
| ruk1ng001 | ✅ | 390 | — |
| ermaozi | ✅ | 341 | — |
| pawdroid | ✅ | 0 | — |
| anaer | ✅ | 2511 | — |
| barabama | ✅ | 2806 | — |
| w1770946466 | ✅ | 184 | — |
| mahdibland | ✅ | 11 | — |
| peasoft | ✅ | 50 | — |
| ripaojiedian | ✅ | 15 | — |

## 二、漏斗

| 阶段 | 数量 | 占候选 |
|---|---|---|
| 候选池 | 6308 | 100% |
| 解析成功 | 6308 | 100% |
| 去重后 | 6308 | 100% |
| 安全通过 | 6063 | 96% |
| TCP 可达 | 698 | 12% |
| 握手成功 | 436 | 7% |
| 代理请求成功 | 432 | 7% |
| 测速成功 | 427 | 7% |

## 三、安全

- 拒绝：245 个

| 拒绝码 | 数量 |
|---|---|
| `dns_unresolved` | 115 |
| `ip_literal_sni` | 93 |
| `protocol_not_allowed` | 20 |
| `denied_ip:loopback` | 10 |
| `invalid_domain` | 6 |
| `dns_points_to_denied:loopback` | 1 |

- 丢弃未知字段：`{"servername": 33, "tls": 103, "x-toolall-mihomo": 228, "delay": 82, "skip-cert-verify": 35, "sub_tag": 2439, "sni": 80, "alterId": 1, "xhttp-opts": 61, "encryption": 265, "security": 11, "headerType": 7, "ech-opts": 9, "allowInsecure": 4, "fp": 4, "ech": 2, "insecure": 4, "http-opts": 9, "network": 1, "reality-opts": 1, "alpn": 14}`
- 强制改写字段：`{"skip-cert-verify": 4077}`

## 四、性能

### 延迟（实测）

- 样本：436
- 最小 / 中位 / 最大：3 / 111 / 1107 ms

| 区间 | 数量 |
|---|---|
| <100ms | 148 |
| 100-300ms | 263 |
| 300-800ms | 20 |
| >=800ms | 5 |

### 下载速度（实测）

- 样本：427
- 最小 / 最大：0.05 / 12.29 Mbps

| 区间 | 数量 |
|---|---|
| <0.5 | 83 |
| 0.5-2 | 228 |
| 2-5 | 28 |
| >=5 | 88 |

## 五、协议分布

| 协议 | 数量 |
|---|---|
| ss | 159 |
| vmess | 134 |
| vless | 66 |
| socks5 | 57 |
| http | 13 |
| trojan | 3 |

## 六、订阅发布

| 文件 | 节点数 | 状态 |
|---|---|---|
| `mobile.yaml` | 432 | ✅ |
| `desktop.yaml` | 432 | ✅ |
| `fast.yaml` | 305 | ✅ |
| `stable.yaml` | 421 | ✅ |
| `mobile-compat.yaml` | 366 | ✅ |
| `desktop-compat.yaml` | 366 | ✅ |

---

**说明**：以上数据全部来自本次真实运行。「TCP 可达」仅表示端口能连上，不代表代理可用；「握手成功」「代理请求成功」「测速成功」才是真实可用性的分级证据。
