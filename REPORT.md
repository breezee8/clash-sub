# REPORT

> 生成时间：2026-12-22T00:36:52Z  
> 运行 ID：`50934800154`  
> Commit：`a8e33ab1`  
> 耗时：679.0 秒

## 一、来源

- 启用来源：9 个
- 成功：9 个
- 失败：0 个

| 源 | 状态 | 抓取 | 错误 |
|---|---|---|---|
| ruk1ng001 | ✅ | 390 | — |
| ermaozi | ✅ | 427 | — |
| pawdroid | ✅ | 1 | — |
| anaer | ✅ | 2500 | — |
| barabama | ✅ | 2811 | — |
| w1770946466 | ✅ | 184 | — |
| mahdibland | ✅ | 14 | — |
| peasoft | ✅ | 0 | — |
| ripaojiedian | ✅ | 15 | — |

## 二、漏斗

| 阶段 | 数量 | 占候选 |
|---|---|---|
| 候选池 | 6342 | 100% |
| 解析成功 | 6342 | 100% |
| 去重后 | 6342 | 100% |
| 安全通过 | 6092 | 96% |
| TCP 可达 | 699 | 11% |
| 握手成功 | 486 | 8% |
| 代理请求成功 | 483 | 8% |
| 测速成功 | 480 | 8% |

## 三、安全

- 拒绝：250 个

| 拒绝码 | 数量 |
|---|---|
| `dns_unresolved` | 120 |
| `ip_literal_sni` | 87 |
| `protocol_not_allowed` | 25 |
| `denied_ip:loopback` | 10 |
| `invalid_domain` | 7 |
| `dns_points_to_denied:loopback` | 1 |

- 丢弃未知字段：`{"servername": 33, "tls": 102, "x-toolall-mihomo": 236, "delay": 27, "skip-cert-verify": 36, "sub_tag": 2438, "sni": 78, "alterId": 1, "xhttp-opts": 65, "encryption": 268, "username": 1, "auth": 6, "http-opts": 10, "security": 11, "headerType": 7, "ech-opts": 9, "allowInsecure": 4, "fp": 4, "ech": 2, "insecure": 4, "network": 1, "reality-opts": 1, "alpn": 13}`
- 强制改写字段：`{"skip-cert-verify": 4142}`

## 四、性能

### 延迟（实测）

- 样本：486
- 最小 / 中位 / 最大：8 / 100 / 1957 ms

| 区间 | 数量 |
|---|---|
| <100ms | 238 |
| 100-300ms | 221 |
| 300-800ms | 26 |
| >=800ms | 1 |

### 下载速度（实测）

- 样本：480
- 最小 / 最大：0.05 / 13.16 Mbps

| 区间 | 数量 |
|---|---|
| <0.5 | 92 |
| 0.5-2 | 271 |
| 2-5 | 112 |
| >=5 | 5 |

## 五、协议分布

| 协议 | 数量 |
|---|---|
| ss | 170 |
| vmess | 160 |
| vless | 75 |
| socks5 | 61 |
| http | 13 |
| trojan | 4 |

## 六、订阅发布

| 文件 | 节点数 | 状态 |
|---|---|---|
| `mobile.yaml` | 483 | ✅ |
| `desktop.yaml` | 483 | ✅ |
| `fast.yaml` | 328 | ✅ |
| `stable.yaml` | 475 | ✅ |
| `mobile-compat.yaml` | 408 | ✅ |
| `desktop-compat.yaml` | 408 | ✅ |

---

**说明**：以上数据全部来自本次真实运行。「TCP 可达」仅表示端口能连上，不代表代理可用；「握手成功」「代理请求成功」「测速成功」才是真实可用性的分级证据。
