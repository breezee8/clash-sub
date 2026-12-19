# REPORT

> 生成时间：2026-12-19T00:36:54Z  
> 运行 ID：`50417505253`  
> Commit：`c128b525`  
> 耗时：868.1 秒

## 一、来源

- 启用来源：9 个
- 成功：9 个
- 失败：0 个

| 源 | 状态 | 抓取 | 错误 |
|---|---|---|---|
| ruk1ng001 | ✅ | 390 | — |
| ermaozi | ✅ | 362 | — |
| pawdroid | ✅ | 0 | — |
| anaer | ✅ | 2480 | — |
| barabama | ✅ | 1347 | — |
| w1770946466 | ✅ | 186 | — |
| mahdibland | ✅ | 65 | — |
| peasoft | ✅ | 0 | — |
| ripaojiedian | ✅ | 15 | — |

## 二、漏斗

| 阶段 | 数量 | 占候选 |
|---|---|---|
| 候选池 | 4845 | 100% |
| 解析成功 | 4845 | 100% |
| 去重后 | 4845 | 100% |
| 安全通过 | 4593 | 95% |
| TCP 可达 | 699 | 15% |
| 握手成功 | 474 | 10% |
| 代理请求成功 | 472 | 10% |
| 测速成功 | 463 | 10% |

## 三、安全

- 拒绝：252 个

| 拒绝码 | 数量 |
|---|---|
| `dns_unresolved` | 128 |
| `ip_literal_sni` | 87 |
| `protocol_not_allowed` | 20 |
| `denied_ip:loopback` | 10 |
| `invalid_domain` | 6 |
| `dns_points_to_denied:loopback` | 1 |

- 丢弃未知字段：`{"servername": 27, "tls": 79, "x-toolall-mihomo": 217, "delay": 89, "skip-cert-verify": 14, "sub_tag": 1060, "sni": 32, "alterId": 1, "auth": 1, "encryption": 336, "xhttp-opts": 54, "security": 11, "headerType": 7, "ech-opts": 9, "allowInsecure": 4, "fp": 4, "ech": 2, "insecure": 4, "http-opts": 8, "network": 1, "alpn": 25}`
- 强制改写字段：`{"skip-cert-verify": 3143}`

## 四、性能

### 延迟（实测）

- 样本：474
- 最小 / 中位 / 最大：3 / 96 / 1318 ms

| 区间 | 数量 |
|---|---|
| <100ms | 254 |
| 100-300ms | 201 |
| 300-800ms | 18 |
| >=800ms | 1 |

### 下载速度（实测）

- 样本：463
- 最小 / 最大：0.04 / 24.17 Mbps

| 区间 | 数量 |
|---|---|
| <0.5 | 85 |
| 0.5-2 | 247 |
| 2-5 | 111 |
| >=5 | 20 |

## 五、协议分布

| 协议 | 数量 |
|---|---|
| ss | 180 |
| vmess | 141 |
| vless | 74 |
| socks5 | 58 |
| http | 13 |
| trojan | 4 |
| anytls | 2 |

## 六、订阅发布

| 文件 | 节点数 | 状态 |
|---|---|---|
| `mobile.yaml` | 472 | ✅ |
| `desktop.yaml` | 472 | ✅ |
| `fast.yaml` | 334 | ✅ |
| `stable.yaml` | 460 | ✅ |
| `mobile-compat.yaml` | 396 | ✅ |
| `desktop-compat.yaml` | 396 | ✅ |

---

**说明**：以上数据全部来自本次真实运行。「TCP 可达」仅表示端口能连上，不代表代理可用；「握手成功」「代理请求成功」「测速成功」才是真实可用性的分级证据。
