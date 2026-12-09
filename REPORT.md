# REPORT

> 生成时间：2026-12-09T18:54:19Z  
> 运行 ID：`48377842339`  
> Commit：`faed1ceb`  
> 耗时：472.3 秒

## 一、来源

- 启用来源：9 个
- 成功：9 个
- 失败：0 个

| 源 | 状态 | 抓取 | 错误 |
|---|---|---|---|
| ruk1ng001 | ✅ | 295 | — |
| ermaozi | ✅ | 282 | — |
| pawdroid | ✅ | 0 | — |
| anaer | ✅ | 1795 | — |
| barabama | ✅ | 358 | — |
| w1770946466 | ✅ | 188 | — |
| mahdibland | ✅ | 125 | — |
| peasoft | ✅ | 0 | — |
| ripaojiedian | ✅ | 11 | — |

## 二、漏斗

| 阶段 | 数量 | 占候选 |
|---|---|---|
| 候选池 | 3054 | 100% |
| 解析成功 | 3054 | 100% |
| 去重后 | 3054 | 100% |
| 安全通过 | 2674 | 88% |
| TCP 可达 | 694 | 26% |
| 握手成功 | 275 | 10% |
| 代理请求成功 | 266 | 10% |
| 测速成功 | 265 | 10% |

## 三、安全

- 拒绝：380 个

| 拒绝码 | 数量 |
|---|---|
| `dns_unresolved` | 309 |
| `ip_literal_sni` | 42 |
| `denied_ip:loopback` | 11 |
| `protocol_not_allowed` | 10 |
| `invalid_domain` | 8 |

- 丢弃未知字段：`{"x-toolall-mihomo": 114, "sub_tag": 107, "delay": 3, "skip-cert-verify": 17, "tls": 92, "country": 2, "alterId": 1, "encryption": 144, "http-opts": 7, "servername": 23, "auth": 5, "xhttp-opts": 35, "request-timeout": 1, "alpn": 2, "security": 11, "headerType": 7, "ech-opts": 9, "allowInsecure": 4, "fp": 4, "ech": 2, "insecure": 4, "network": 3, "sni": 4}`
- 强制改写字段：`{"skip-cert-verify": 1545}`

## 四、性能

### 延迟（实测）

- 样本：275
- 最小 / 中位 / 最大：3 / 155 / 1301 ms

| 区间 | 数量 |
|---|---|
| <100ms | 77 |
| 100-300ms | 151 |
| 300-800ms | 40 |
| >=800ms | 7 |

### 下载速度（实测）

- 样本：265
- 最小 / 最大：0.07 / 9.76 Mbps

| 区间 | 数量 |
|---|---|
| <0.5 | 70 |
| 0.5-2 | 135 |
| 2-5 | 11 |
| >=5 | 49 |

## 五、协议分布

| 协议 | 数量 |
|---|---|
| http | 124 |
| vless | 63 |
| ss | 50 |
| socks5 | 16 |
| vmess | 8 |
| trojan | 3 |
| anytls | 2 |

## 六、订阅发布

| 文件 | 节点数 | 状态 |
|---|---|---|
| `mobile.yaml` | 266 | ✅ |
| `desktop.yaml` | 266 | ✅ |
| `fast.yaml` | 124 | ✅ |
| `stable.yaml` | 230 | ✅ |
| `mobile-compat.yaml` | 201 | ✅ |
| `desktop-compat.yaml` | 201 | ✅ |

---

**说明**：以上数据全部来自本次真实运行。「TCP 可达」仅表示端口能连上，不代表代理可用；「握手成功」「代理请求成功」「测速成功」才是真实可用性的分级证据。
