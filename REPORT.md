# REPORT

> 生成时间：2026-12-10T19:08:29Z  
> 运行 ID：`48622685168`  
> Commit：`a47463a7`  
> 耗时：551.4 秒

## 一、来源

- 启用来源：9 个
- 成功：9 个
- 失败：0 个

| 源 | 状态 | 抓取 | 错误 |
|---|---|---|---|
| ruk1ng001 | ✅ | 344 | — |
| ermaozi | ✅ | 325 | — |
| pawdroid | ✅ | 0 | — |
| anaer | ✅ | 2325 | — |
| barabama | ✅ | 356 | — |
| w1770946466 | ✅ | 188 | — |
| mahdibland | ✅ | 81 | — |
| peasoft | ✅ | 3 | — |
| ripaojiedian | ✅ | 14 | — |

## 二、漏斗

| 阶段 | 数量 | 占候选 |
|---|---|---|
| 候选池 | 3636 | 100% |
| 解析成功 | 3636 | 100% |
| 去重后 | 3636 | 100% |
| 安全通过 | 3439 | 95% |
| TCP 可达 | 695 | 20% |
| 握手成功 | 257 | 7% |
| 代理请求成功 | 253 | 7% |
| 测速成功 | 248 | 7% |

## 三、安全

- 拒绝：197 个

| 拒绝码 | 数量 |
|---|---|
| `dns_unresolved` | 120 |
| `ip_literal_sni` | 51 |
| `protocol_not_allowed` | 10 |
| `denied_ip:loopback` | 10 |
| `invalid_domain` | 6 |

- 丢弃未知字段：`{"x-toolall-mihomo": 164, "skip-cert-verify": 18, "tls": 93, "sub_tag": 107, "country": 3, "http-opts": 6, "delay": 1, "sni": 7, "auth": 51, "client-fingerprint": 1, "xhttp-opts": 65, "encryption": 151, "security": 11, "headerType": 7, "ech-opts": 9, "servername": 23, "allowInsecure": 4, "fp": 4, "ech": 2, "insecure": 4, "network": 1, "alpn": 1}`
- 强制改写字段：`{"skip-cert-verify": 2111}`

## 四、性能

### 延迟（实测）

- 样本：257
- 最小 / 中位 / 最大：8 / 113 / 1265 ms

| 区间 | 数量 |
|---|---|
| <100ms | 104 |
| 100-300ms | 115 |
| 300-800ms | 31 |
| >=800ms | 7 |

### 下载速度（实测）

- 样本：248
- 最小 / 最大：0.04 / 8.6 Mbps

| 区间 | 数量 |
|---|---|
| <0.5 | 81 |
| 0.5-2 | 113 |
| 2-5 | 18 |
| >=5 | 36 |

## 五、协议分布

| 协议 | 数量 |
|---|---|
| http | 82 |
| vless | 64 |
| ss | 61 |
| socks5 | 31 |
| vmess | 13 |
| trojan | 1 |
| anytls | 1 |

## 六、订阅发布

| 文件 | 节点数 | 状态 |
|---|---|---|
| `mobile.yaml` | 253 | ✅ |
| `desktop.yaml` | 253 | ✅ |
| `fast.yaml` | 134 | ✅ |
| `stable.yaml` | 228 | ✅ |
| `mobile-compat.yaml` | 188 | ✅ |
| `desktop-compat.yaml` | 188 | ✅ |

---

**说明**：以上数据全部来自本次真实运行。「TCP 可达」仅表示端口能连上，不代表代理可用；「握手成功」「代理请求成功」「测速成功」才是真实可用性的分级证据。
