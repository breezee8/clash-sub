# REPORT

> 生成时间：2026-12-19T18:30:28Z  
> 运行 ID：`50522420132`  
> Commit：`8d8ce916`  
> 耗时：823.0 秒

## 一、来源

- 启用来源：9 个
- 成功：9 个
- 失败：0 个

| 源 | 状态 | 抓取 | 错误 |
|---|---|---|---|
| ruk1ng001 | ✅ | 390 | — |
| ermaozi | ✅ | 356 | — |
| pawdroid | ✅ | 3 | — |
| anaer | ✅ | 1795 | — |
| barabama | ✅ | 572 | — |
| w1770946466 | ✅ | 187 | — |
| mahdibland | ✅ | 84 | — |
| peasoft | ✅ | 62 | — |
| ripaojiedian | ✅ | 15 | — |

## 二、漏斗

| 阶段 | 数量 | 占候选 |
|---|---|---|
| 候选池 | 3464 | 100% |
| 解析成功 | 3464 | 100% |
| 去重后 | 3464 | 100% |
| 安全通过 | 3080 | 89% |
| TCP 可达 | 697 | 23% |
| 握手成功 | 442 | 14% |
| 代理请求成功 | 439 | 14% |
| 测速成功 | 429 | 14% |

## 三、安全

- 拒绝：384 个

| 拒绝码 | 数量 |
|---|---|
| `dns_unresolved` | 291 |
| `ip_literal_sni` | 55 |
| `protocol_not_allowed` | 18 |
| `denied_ip:loopback` | 11 |
| `invalid_domain` | 8 |
| `dns_points_to_denied:loopback` | 1 |

- 丢弃未知字段：`{"servername": 10, "tls": 221, "x-toolall-mihomo": 213, "delay": 24, "skip-cert-verify": 177, "sub_tag": 366, "sni": 34, "alterId": 1, "auth": 1, "encryption": 171, "xhttp-opts": 13, "security": 11, "headerType": 7, "ech-opts": 9, "allowInsecure": 4, "fp": 4, "ech": 2, "insecure": 4, "http-opts": 5, "network": 3, "alpn": 11}`
- 强制改写字段：`{"skip-cert-verify": 2097}`

## 四、性能

### 延迟（实测）

- 样本：442
- 最小 / 中位 / 最大：5 / 113 / 1491 ms

| 区间 | 数量 |
|---|---|
| <100ms | 155 |
| 100-300ms | 263 |
| 300-800ms | 22 |
| >=800ms | 2 |

### 下载速度（实测）

- 样本：429
- 最小 / 最大：0.05 / 15.03 Mbps

| 区间 | 数量 |
|---|---|
| <0.5 | 88 |
| 0.5-2 | 224 |
| 2-5 | 37 |
| >=5 | 80 |

## 五、协议分布

| 协议 | 数量 |
|---|---|
| ss | 164 |
| vmess | 148 |
| socks5 | 59 |
| vless | 53 |
| http | 13 |
| trojan | 2 |

## 六、订阅发布

| 文件 | 节点数 | 状态 |
|---|---|---|
| `mobile.yaml` | 439 | ✅ |
| `desktop.yaml` | 439 | ✅ |
| `fast.yaml` | 317 | ✅ |
| `stable.yaml` | 427 | ✅ |
| `mobile-compat.yaml` | 386 | ✅ |
| `desktop-compat.yaml` | 386 | ✅ |

---

**说明**：以上数据全部来自本次真实运行。「TCP 可达」仅表示端口能连上，不代表代理可用；「握手成功」「代理请求成功」「测速成功」才是真实可用性的分级证据。
