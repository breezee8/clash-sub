# REPORT

> 生成时间：2026-12-15T07:42:14Z  
> 运行 ID：`49488106322`  
> Commit：`4144ae13`  
> 耗时：891.3 秒

## 一、来源

- 启用来源：9 个
- 成功：9 个
- 失败：0 个

| 源 | 状态 | 抓取 | 错误 |
|---|---|---|---|
| ruk1ng001 | ✅ | 404 | — |
| ermaozi | ✅ | 303 | — |
| pawdroid | ✅ | 0 | — |
| anaer | ✅ | 2357 | — |
| barabama | ✅ | 412 | — |
| w1770946466 | ✅ | 185 | — |
| mahdibland | ✅ | 69 | — |
| peasoft | ✅ | 0 | — |
| ripaojiedian | ✅ | 20 | — |

## 二、漏斗

| 阶段 | 数量 | 占候选 |
|---|---|---|
| 候选池 | 3750 | 100% |
| 解析成功 | 3750 | 100% |
| 去重后 | 3750 | 100% |
| 安全通过 | 3544 | 95% |
| TCP 可达 | 696 | 20% |
| 握手成功 | 302 | 9% |
| 代理请求成功 | 297 | 8% |
| 测速成功 | 285 | 8% |

## 三、安全

- 拒绝：206 个

| 拒绝码 | 数量 |
|---|---|
| `dns_unresolved` | 112 |
| `ip_literal_sni` | 59 |
| `protocol_not_allowed` | 19 |
| `denied_ip:loopback` | 10 |
| `invalid_domain` | 6 |

- 丢弃未知字段：`{"servername": 23, "tls": 80, "x-toolall-mihomo": 242, "sub_tag": 278, "delay": 4, "skip-cert-verify": 11, "country": 2, "client-fingerprint": 1, "auth": 4, "encryption": 152, "xhttp-opts": 48, "alpn": 9, "security": 11, "headerType": 7, "ech-opts": 9, "allowInsecure": 4, "fp": 4, "ech": 2, "insecure": 4, "http-opts": 5, "network": 1, "sni": 4}`
- 强制改写字段：`{"skip-cert-verify": 2211}`

## 四、性能

### 延迟（实测）

- 样本：302
- 最小 / 中位 / 最大：10 / 156 / 1900 ms

| 区间 | 数量 |
|---|---|
| <100ms | 53 |
| 100-300ms | 205 |
| 300-800ms | 40 |
| >=800ms | 4 |

### 下载速度（实测）

- 样本：285
- 最小 / 最大：0.04 / 7.36 Mbps

| 区间 | 数量 |
|---|---|
| <0.5 | 134 |
| 0.5-2 | 114 |
| 2-5 | 29 |
| >=5 | 8 |

## 五、协议分布

| 协议 | 数量 |
|---|---|
| vless | 83 |
| ss | 81 |
| socks5 | 68 |
| http | 49 |
| vmess | 12 |
| trojan | 3 |
| anytls | 1 |

## 六、订阅发布

| 文件 | 节点数 | 状态 |
|---|---|---|
| `mobile.yaml` | 297 | ✅ |
| `desktop.yaml` | 297 | ✅ |
| `fast.yaml` | 124 | ✅ |
| `stable.yaml` | 266 | ✅ |
| `mobile-compat.yaml` | 213 | ✅ |
| `desktop-compat.yaml` | 213 | ✅ |

---

**说明**：以上数据全部来自本次真实运行。「TCP 可达」仅表示端口能连上，不代表代理可用；「握手成功」「代理请求成功」「测速成功」才是真实可用性的分级证据。
