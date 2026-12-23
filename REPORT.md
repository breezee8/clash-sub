# REPORT

> 生成时间：2026-12-23T12:44:02Z  
> 运行 ID：`51332902047`  
> Commit：`4f147f11`  
> 耗时：720.4 秒

## 一、来源

- 启用来源：9 个
- 成功：9 个
- 失败：0 个

| 源 | 状态 | 抓取 | 错误 |
|---|---|---|---|
| ruk1ng001 | ✅ | 319 | — |
| ermaozi | ✅ | 369 | — |
| pawdroid | ✅ | 0 | — |
| anaer | ✅ | 1795 | — |
| barabama | ✅ | 2416 | — |
| w1770946466 | ✅ | 184 | — |
| mahdibland | ✅ | 18 | — |
| peasoft | ✅ | 0 | — |
| ripaojiedian | ✅ | 16 | — |

## 二、漏斗

| 阶段 | 数量 | 占候选 |
|---|---|---|
| 候选池 | 5117 | 100% |
| 解析成功 | 5117 | 100% |
| 去重后 | 5117 | 100% |
| 安全通过 | 4678 | 91% |
| TCP 可达 | 695 | 15% |
| 握手成功 | 329 | 7% |
| 代理请求成功 | 323 | 7% |
| 测速成功 | 317 | 7% |

## 三、安全

- 拒绝：439 个

| 拒绝码 | 数量 |
|---|---|
| `dns_unresolved` | 306 |
| `ip_literal_sni` | 69 |
| `protocol_not_allowed` | 44 |
| `denied_ip:loopback` | 11 |
| `invalid_domain` | 8 |
| `dns_points_to_denied:loopback` | 1 |

- 丢弃未知字段：`{"servername": 32, "tls": 99, "x-toolall-mihomo": 141, "sub_tag": 2074, "sni": 67, "country": 1, "delay": 1, "username": 1, "alterId": 1, "http-opts": 6, "xhttp-opts": 48, "encryption": 267, "auth": 3, "security": 11, "headerType": 7, "ech-opts": 9, "allowInsecure": 4, "fp": 4, "ech": 2, "insecure": 4, "network": 3, "skip-cert-verify": 33, "alpn": 20}`
- 强制改写字段：`{"skip-cert-verify": 3010}`

## 四、性能

### 延迟（实测）

- 样本：329
- 最小 / 中位 / 最大：18 / 138 / 1103 ms

| 区间 | 数量 |
|---|---|
| <100ms | 63 |
| 100-300ms | 245 |
| 300-800ms | 15 |
| >=800ms | 6 |

### 下载速度（实测）

- 样本：317
- 最小 / 最大：0.04 / 6.09 Mbps

| 区间 | 数量 |
|---|---|
| <0.5 | 75 |
| 0.5-2 | 193 |
| 2-5 | 46 |
| >=5 | 3 |

## 五、协议分布

| 协议 | 数量 |
|---|---|
| ss | 151 |
| vmess | 53 |
| socks5 | 50 |
| vless | 42 |
| http | 21 |
| trojan | 4 |
| anytls | 2 |

## 六、订阅发布

| 文件 | 节点数 | 状态 |
|---|---|---|
| `mobile.yaml` | 323 | ✅ |
| `desktop.yaml` | 323 | ✅ |
| `fast.yaml` | 182 | ✅ |
| `stable.yaml` | 308 | ✅ |
| `mobile-compat.yaml` | 279 | ✅ |
| `desktop-compat.yaml` | 279 | ✅ |

---

**说明**：以上数据全部来自本次真实运行。「TCP 可达」仅表示端口能连上，不代表代理可用；「握手成功」「代理请求成功」「测速成功」才是真实可用性的分级证据。
