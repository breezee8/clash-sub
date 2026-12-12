# REPORT

> 生成时间：2026-12-12T13:03:23Z  
> 运行 ID：`48976049277`  
> Commit：`fac2b869`  
> 耗时：924.4 秒

## 一、来源

- 启用来源：9 个
- 成功：9 个
- 失败：0 个

| 源 | 状态 | 抓取 | 错误 |
|---|---|---|---|
| ruk1ng001 | ✅ | 320 | — |
| ermaozi | ✅ | 308 | — |
| pawdroid | ✅ | 0 | — |
| anaer | ✅ | 1795 | — |
| barabama | ✅ | 358 | — |
| w1770946466 | ✅ | 188 | — |
| mahdibland | ✅ | 121 | — |
| peasoft | ✅ | 0 | — |
| ripaojiedian | ✅ | 12 | — |

## 二、漏斗

| 阶段 | 数量 | 占候选 |
|---|---|---|
| 候选池 | 3102 | 100% |
| 解析成功 | 3102 | 100% |
| 去重后 | 3102 | 100% |
| 安全通过 | 2702 | 87% |
| TCP 可达 | 697 | 26% |
| 握手成功 | 222 | 8% |
| 代理请求成功 | 221 | 8% |
| 测速成功 | 208 | 8% |

## 三、安全

- 拒绝：400 个

| 拒绝码 | 数量 |
|---|---|
| `dns_unresolved` | 309 |
| `ip_literal_sni` | 48 |
| `protocol_not_allowed` | 24 |
| `denied_ip:loopback` | 11 |
| `invalid_domain` | 8 |

- 丢弃未知字段：`{"x-toolall-mihomo": 147, "encryption": 141, "http-opts": 8, "sub_tag": 110, "delay": 3, "tls": 91, "sni": 5, "country": 2, "client-fingerprint": 1, "auth": 2, "xhttp-opts": 51, "security": 11, "headerType": 7, "ech-opts": 9, "servername": 23, "allowInsecure": 4, "fp": 4, "ech": 2, "insecure": 4, "network": 3, "skip-cert-verify": 17, "alpn": 1}`
- 强制改写字段：`{"skip-cert-verify": 1557}`

## 四、性能

### 延迟（实测）

- 样本：222
- 最小 / 中位 / 最大：12 / 109 / 1440 ms

| 区间 | 数量 |
|---|---|
| <100ms | 92 |
| 100-300ms | 94 |
| 300-800ms | 29 |
| >=800ms | 7 |

### 下载速度（实测）

- 样本：208
- 最小 / 最大：0.06 / 7.79 Mbps

| 区间 | 数量 |
|---|---|
| <0.5 | 65 |
| 0.5-2 | 97 |
| 2-5 | 20 |
| >=5 | 26 |

## 五、协议分布

| 协议 | 数量 |
|---|---|
| ss | 82 |
| vless | 53 |
| http | 51 |
| socks5 | 23 |
| vmess | 10 |
| anytls | 1 |
| trojan | 1 |

## 六、订阅发布

| 文件 | 节点数 | 状态 |
|---|---|---|
| `mobile.yaml` | 221 | ✅ |
| `desktop.yaml` | 221 | ✅ |
| `fast.yaml` | 122 | ✅ |
| `stable.yaml` | 192 | ✅ |
| `mobile-compat.yaml` | 167 | ✅ |
| `desktop-compat.yaml` | 167 | ✅ |

---

**说明**：以上数据全部来自本次真实运行。「TCP 可达」仅表示端口能连上，不代表代理可用；「握手成功」「代理请求成功」「测速成功」才是真实可用性的分级证据。
