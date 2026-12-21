# REPORT

> 生成时间：2026-12-21T00:44:06Z  
> 运行 ID：`50701745753`  
> Commit：`c915f147`  
> 耗时：547.1 秒

## 一、来源

- 启用来源：9 个
- 成功：9 个
- 失败：0 个

| 源 | 状态 | 抓取 | 错误 |
|---|---|---|---|
| ruk1ng001 | ✅ | 390 | — |
| ermaozi | ✅ | 391 | — |
| pawdroid | ✅ | 3 | — |
| anaer | ✅ | 2528 | — |
| barabama | ✅ | 2780 | — |
| w1770946466 | ✅ | 184 | — |
| mahdibland | ✅ | 11 | — |
| peasoft | ✅ | 0 | — |
| ripaojiedian | ✅ | 20 | — |

## 二、漏斗

| 阶段 | 数量 | 占候选 |
|---|---|---|
| 候选池 | 6307 | 100% |
| 解析成功 | 6307 | 100% |
| 去重后 | 6307 | 100% |
| 安全通过 | 6068 | 96% |
| TCP 可达 | 698 | 12% |
| 握手成功 | 510 | 8% |
| 代理请求成功 | 508 | 8% |
| 测速成功 | 506 | 8% |

## 三、安全

- 拒绝：239 个

| 拒绝码 | 数量 |
|---|---|
| `dns_unresolved` | 115 |
| `ip_literal_sni` | 89 |
| `protocol_not_allowed` | 18 |
| `denied_ip:loopback` | 10 |
| `invalid_domain` | 6 |
| `dns_points_to_denied:loopback` | 1 |

- 丢弃未知字段：`{"servername": 33, "tls": 93, "x-toolall-mihomo": 230, "delay": 76, "skip-cert-verify": 28, "sub_tag": 2417, "sni": 80, "alterId": 1, "encryption": 265, "xhttp-opts": 62, "auth": 1, "security": 11, "headerType": 7, "ech-opts": 9, "allowInsecure": 4, "fp": 4, "ech": 2, "insecure": 4, "http-opts": 9, "network": 1, "reality-opts": 1, "alpn": 14}`
- 强制改写字段：`{"skip-cert-verify": 4074}`

## 四、性能

### 延迟（实测）

- 样本：510
- 最小 / 中位 / 最大：6 / 93 / 1203 ms

| 区间 | 数量 |
|---|---|
| <100ms | 292 |
| 100-300ms | 197 |
| 300-800ms | 17 |
| >=800ms | 4 |

### 下载速度（实测）

- 样本：506
- 最小 / 最大：0.07 / 12.55 Mbps

| 区间 | 数量 |
|---|---|
| <0.5 | 82 |
| 0.5-2 | 279 |
| 2-5 | 128 |
| >=5 | 17 |

## 五、协议分布

| 协议 | 数量 |
|---|---|
| vmess | 183 |
| ss | 181 |
| vless | 72 |
| socks5 | 55 |
| http | 12 |
| trojan | 5 |

## 六、订阅发布

| 文件 | 节点数 | 状态 |
|---|---|---|
| `mobile.yaml` | 508 | ✅ |
| `desktop.yaml` | 508 | ✅ |
| `fast.yaml` | 376 | ✅ |
| `stable.yaml` | 496 | ✅ |
| `mobile-compat.yaml` | 436 | ✅ |
| `desktop-compat.yaml` | 436 | ✅ |

---

**说明**：以上数据全部来自本次真实运行。「TCP 可达」仅表示端口能连上，不代表代理可用；「握手成功」「代理请求成功」「测速成功」才是真实可用性的分级证据。
