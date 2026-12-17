# REPORT

> 生成时间：2026-12-17T12:38:34Z  
> 运行 ID：`50052462610`  
> Commit：`cd03accf`  
> 耗时：739.6 秒

## 一、来源

- 启用来源：9 个
- 成功：9 个
- 失败：0 个

| 源 | 状态 | 抓取 | 错误 |
|---|---|---|---|
| ruk1ng001 | ✅ | 390 | — |
| ermaozi | ✅ | 383 | — |
| pawdroid | ✅ | 0 | — |
| anaer | ✅ | 2405 | — |
| barabama | ✅ | 1329 | — |
| w1770946466 | ✅ | 186 | — |
| mahdibland | ✅ | 62 | — |
| peasoft | ✅ | 0 | — |
| ripaojiedian | ✅ | 12 | — |

## 二、漏斗

| 阶段 | 数量 | 占候选 |
|---|---|---|
| 候选池 | 4767 | 100% |
| 解析成功 | 4767 | 100% |
| 去重后 | 4767 | 100% |
| 安全通过 | 4531 | 95% |
| TCP 可达 | 695 | 15% |
| 握手成功 | 445 | 10% |
| 代理请求成功 | 441 | 10% |
| 测速成功 | 436 | 10% |

## 三、安全

- 拒绝：236 个

| 拒绝码 | 数量 |
|---|---|
| `dns_unresolved` | 121 |
| `ip_literal_sni` | 81 |
| `protocol_not_allowed` | 17 |
| `denied_ip:loopback` | 10 |
| `invalid_domain` | 6 |
| `dns_points_to_denied:loopback` | 1 |

- 丢弃未知字段：`{"servername": 27, "tls": 79, "x-toolall-mihomo": 217, "delay": 26, "skip-cert-verify": 14, "sub_tag": 1044, "sni": 32, "alterId": 1, "auth": 1, "encryption": 333, "xhttp-opts": 51, "security": 11, "headerType": 7, "ech-opts": 9, "allowInsecure": 4, "fp": 4, "ech": 2, "insecure": 4, "http-opts": 9, "network": 1, "alpn": 25}`
- 强制改写字段：`{"skip-cert-verify": 3014}`

## 四、性能

### 延迟（实测）

- 样本：445
- 最小 / 中位 / 最大：3 / 96 / 1882 ms

| 区间 | 数量 |
|---|---|
| <100ms | 236 |
| 100-300ms | 180 |
| 300-800ms | 25 |
| >=800ms | 4 |

### 下载速度（实测）

- 样本：436
- 最小 / 最大：0.05 / 24.34 Mbps

| 区间 | 数量 |
|---|---|
| <0.5 | 104 |
| 0.5-2 | 181 |
| 2-5 | 119 |
| >=5 | 32 |

## 五、协议分布

| 协议 | 数量 |
|---|---|
| ss | 164 |
| vmess | 134 |
| vless | 71 |
| socks5 | 59 |
| http | 11 |
| trojan | 2 |

## 六、订阅发布

| 文件 | 节点数 | 状态 |
|---|---|---|
| `mobile.yaml` | 441 | ✅ |
| `desktop.yaml` | 441 | ✅ |
| `fast.yaml` | 294 | ✅ |
| `stable.yaml` | 418 | ✅ |
| `mobile-compat.yaml` | 370 | ✅ |
| `desktop-compat.yaml` | 370 | ✅ |

---

**说明**：以上数据全部来自本次真实运行。「TCP 可达」仅表示端口能连上，不代表代理可用；「握手成功」「代理请求成功」「测速成功」才是真实可用性的分级证据。
