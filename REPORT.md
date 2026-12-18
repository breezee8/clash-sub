# REPORT

> 生成时间：2026-12-18T00:36:11Z  
> 运行 ID：`50191686231`  
> Commit：`04065847`  
> 耗时：823.0 秒

## 一、来源

- 启用来源：9 个
- 成功：9 个
- 失败：0 个

| 源 | 状态 | 抓取 | 错误 |
|---|---|---|---|
| ruk1ng001 | ✅ | 390 | — |
| ermaozi | ✅ | 383 | — |
| pawdroid | ✅ | 0 | — |
| anaer | ✅ | 1795 | — |
| barabama | ✅ | 1354 | — |
| w1770946466 | ✅ | 186 | — |
| mahdibland | ✅ | 60 | — |
| peasoft | ✅ | 73 | — |
| ripaojiedian | ✅ | 12 | — |

## 二、漏斗

| 阶段 | 数量 | 占候选 |
|---|---|---|
| 候选池 | 4253 | 100% |
| 解析成功 | 4253 | 100% |
| 去重后 | 4253 | 100% |
| 安全通过 | 3828 | 90% |
| TCP 可达 | 699 | 18% |
| 握手成功 | 480 | 13% |
| 代理请求成功 | 470 | 12% |
| 测速成功 | 461 | 12% |

## 三、安全

- 拒绝：425 个

| 拒绝码 | 数量 |
|---|---|
| `dns_unresolved` | 309 |
| `ip_literal_sni` | 79 |
| `protocol_not_allowed` | 17 |
| `denied_ip:loopback` | 11 |
| `invalid_domain` | 8 |
| `dns_points_to_denied:loopback` | 1 |

- 丢弃未知字段：`{"servername": 27, "tls": 79, "x-toolall-mihomo": 217, "delay": 24, "skip-cert-verify": 16, "sub_tag": 1069, "sni": 32, "alterId": 1, "auth": 1, "encryption": 345, "xhttp-opts": 58, "security": 11, "headerType": 7, "ech-opts": 9, "allowInsecure": 4, "fp": 4, "ech": 2, "insecure": 4, "http-opts": 9, "network": 3, "alpn": 25}`
- 强制改写字段：`{"skip-cert-verify": 2543}`

## 四、性能

### 延迟（实测）

- 样本：480
- 最小 / 中位 / 最大：3 / 95 / 1315 ms

| 区间 | 数量 |
|---|---|
| <100ms | 260 |
| 100-300ms | 193 |
| 300-800ms | 25 |
| >=800ms | 2 |

### 下载速度（实测）

- 样本：461
- 最小 / 最大：0.04 / 24.75 Mbps

| 区间 | 数量 |
|---|---|
| <0.5 | 81 |
| 0.5-2 | 247 |
| 2-5 | 102 |
| >=5 | 31 |

## 五、协议分布

| 协议 | 数量 |
|---|---|
| ss | 169 |
| vmess | 136 |
| vless | 91 |
| socks5 | 55 |
| http | 14 |
| trojan | 4 |
| anytls | 1 |

## 六、订阅发布

| 文件 | 节点数 | 状态 |
|---|---|---|
| `mobile.yaml` | 470 | ✅ |
| `desktop.yaml` | 470 | ✅ |
| `fast.yaml` | 337 | ✅ |
| `stable.yaml` | 457 | ✅ |
| `mobile-compat.yaml` | 378 | ✅ |
| `desktop-compat.yaml` | 378 | ✅ |

---

**说明**：以上数据全部来自本次真实运行。「TCP 可达」仅表示端口能连上，不代表代理可用；「握手成功」「代理请求成功」「测速成功」才是真实可用性的分级证据。
