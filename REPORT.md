# REPORT

> 生成时间：2026-12-20T00:27:55Z  
> 运行 ID：`50558102118`  
> Commit：`0fd2f097`  
> 耗时：811.6 秒

## 一、来源

- 启用来源：9 个
- 成功：9 个
- 失败：0 个

| 源 | 状态 | 抓取 | 错误 |
|---|---|---|---|
| ruk1ng001 | ✅ | 390 | — |
| ermaozi | ✅ | 356 | — |
| pawdroid | ✅ | 2 | — |
| anaer | ✅ | 1795 | — |
| barabama | ✅ | 572 | — |
| w1770946466 | ✅ | 187 | — |
| mahdibland | ✅ | 85 | — |
| peasoft | ✅ | 94 | — |
| ripaojiedian | ✅ | 15 | — |

## 二、漏斗

| 阶段 | 数量 | 占候选 |
|---|---|---|
| 候选池 | 3496 | 100% |
| 解析成功 | 3496 | 100% |
| 去重后 | 3496 | 100% |
| 安全通过 | 3112 | 89% |
| TCP 可达 | 699 | 22% |
| 握手成功 | 468 | 15% |
| 代理请求成功 | 465 | 15% |
| 测速成功 | 454 | 15% |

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

- 丢弃未知字段：`{"servername": 10, "tls": 225, "x-toolall-mihomo": 213, "delay": 24, "skip-cert-verify": 181, "sub_tag": 366, "sni": 39, "alterId": 1, "auth": 1, "encryption": 171, "xhttp-opts": 13, "security": 11, "headerType": 7, "ech-opts": 9, "allowInsecure": 4, "fp": 4, "ech": 2, "insecure": 4, "http-opts": 5, "network": 3, "alpn": 11}`
- 强制改写字段：`{"skip-cert-verify": 2114}`

## 四、性能

### 延迟（实测）

- 样本：468
- 最小 / 中位 / 最大：3 / 97 / 1592 ms

| 区间 | 数量 |
|---|---|
| <100ms | 261 |
| 100-300ms | 182 |
| 300-800ms | 22 |
| >=800ms | 3 |

### 下载速度（实测）

- 样本：454
- 最小 / 最大：0.05 / 16.13 Mbps

| 区间 | 数量 |
|---|---|
| <0.5 | 83 |
| 0.5-2 | 245 |
| 2-5 | 38 |
| >=5 | 88 |

## 五、协议分布

| 协议 | 数量 |
|---|---|
| ss | 170 |
| vmess | 148 |
| vless | 70 |
| socks5 | 59 |
| http | 14 |
| trojan | 4 |

## 六、订阅发布

| 文件 | 节点数 | 状态 |
|---|---|---|
| `mobile.yaml` | 465 | ✅ |
| `desktop.yaml` | 465 | ✅ |
| `fast.yaml` | 342 | ✅ |
| `stable.yaml` | 454 | ✅ |
| `mobile-compat.yaml` | 395 | ✅ |
| `desktop-compat.yaml` | 395 | ✅ |

---

**说明**：以上数据全部来自本次真实运行。「TCP 可达」仅表示端口能连上，不代表代理可用；「握手成功」「代理请求成功」「测速成功」才是真实可用性的分级证据。
