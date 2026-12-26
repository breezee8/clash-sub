# REPORT

> 生成时间：2026-12-26T12:36:41Z  
> 运行 ID：`51947189743`  
> Commit：`5369f5fc`  
> 耗时：778.3 秒

## 一、来源

- 启用来源：9 个
- 成功：9 个
- 失败：0 个

| 源 | 状态 | 抓取 | 错误 |
|---|---|---|---|
| ruk1ng001 | ✅ | 309 | — |
| ermaozi | ✅ | 479 | — |
| pawdroid | ✅ | 0 | — |
| anaer | ✅ | 2405 | — |
| barabama | ✅ | 2409 | — |
| w1770946466 | ✅ | 184 | — |
| mahdibland | ✅ | 21 | — |
| peasoft | ✅ | 0 | — |
| ripaojiedian | ✅ | 17 | — |

## 二、漏斗

| 阶段 | 数量 | 占候选 |
|---|---|---|
| 候选池 | 5824 | 100% |
| 解析成功 | 5824 | 100% |
| 去重后 | 5824 | 100% |
| 安全通过 | 5573 | 96% |
| TCP 可达 | 696 | 12% |
| 握手成功 | 282 | 5% |
| 代理请求成功 | 280 | 5% |
| 测速成功 | 272 | 5% |

## 三、安全

- 拒绝：251 个

| 拒绝码 | 数量 |
|---|---|
| `dns_unresolved` | 127 |
| `ip_literal_sni` | 63 |
| `protocol_not_allowed` | 44 |
| `denied_ip:loopback` | 10 |
| `invalid_domain` | 6 |
| `dns_points_to_denied:loopback` | 1 |

- 丢弃未知字段：`{"x-toolall-mihomo": 135, "sub_tag": 2061, "tls": 95, "auth": 2, "encryption": 252, "xhttp-opts": 38, "http-opts": 6, "alpn": 18, "delay": 1, "security": 11, "headerType": 7, "ech-opts": 9, "servername": 25, "allowInsecure": 4, "fp": 4, "ech": 2, "insecure": 4, "network": 1, "skip-cert-verify": 33, "sni": 66}`
- 强制改写字段：`{"skip-cert-verify": 3813}`

## 四、性能

### 延迟（实测）

- 样本：282
- 最小 / 中位 / 最大：2 / 158 / 1406 ms

| 区间 | 数量 |
|---|---|
| <100ms | 43 |
| 100-300ms | 227 |
| 300-800ms | 10 |
| >=800ms | 2 |

### 下载速度（实测）

- 样本：272
- 最小 / 最大：0.05 / 19.02 Mbps

| 区间 | 数量 |
|---|---|
| <0.5 | 58 |
| 0.5-2 | 191 |
| 2-5 | 14 |
| >=5 | 9 |

## 五、协议分布

| 协议 | 数量 |
|---|---|
| ss | 146 |
| vless | 45 |
| socks5 | 39 |
| http | 23 |
| vmess | 23 |
| anytls | 2 |
| trojan | 2 |

## 六、订阅发布

| 文件 | 节点数 | 状态 |
|---|---|---|
| `mobile.yaml` | 280 | ✅ |
| `desktop.yaml` | 280 | ✅ |
| `fast.yaml` | 86 | ✅ |
| `stable.yaml` | 274 | ✅ |
| `mobile-compat.yaml` | 233 | ✅ |
| `desktop-compat.yaml` | 233 | ✅ |

---

**说明**：以上数据全部来自本次真实运行。「TCP 可达」仅表示端口能连上，不代表代理可用；「握手成功」「代理请求成功」「测速成功」才是真实可用性的分级证据。
