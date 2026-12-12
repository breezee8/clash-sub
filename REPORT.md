# REPORT

> 生成时间：2026-12-12T19:02:32Z  
> 运行 ID：`49012090468`  
> Commit：`4cb5f178`  
> 耗时：903.3 秒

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
| peasoft | ✅ | 7 | — |
| ripaojiedian | ✅ | 12 | — |

## 二、漏斗

| 阶段 | 数量 | 占候选 |
|---|---|---|
| 候选池 | 3109 | 100% |
| 解析成功 | 3109 | 100% |
| 去重后 | 3109 | 100% |
| 安全通过 | 2709 | 87% |
| TCP 可达 | 695 | 26% |
| 握手成功 | 225 | 8% |
| 代理请求成功 | 222 | 8% |
| 测速成功 | 215 | 8% |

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
- 强制改写字段：`{"skip-cert-verify": 1564}`

## 四、性能

### 延迟（实测）

- 样本：225
- 最小 / 中位 / 最大：24 / 158 / 1851 ms

| 区间 | 数量 |
|---|---|
| <100ms | 55 |
| 100-300ms | 131 |
| 300-800ms | 20 |
| >=800ms | 19 |

### 下载速度（实测）

- 样本：215
- 最小 / 最大：0.07 / 4.28 Mbps

| 区间 | 数量 |
|---|---|
| <0.5 | 80 |
| 0.5-2 | 100 |
| 2-5 | 35 |
| >=5 | 0 |

## 五、协议分布

| 协议 | 数量 |
|---|---|
| ss | 89 |
| http | 55 |
| vless | 42 |
| socks5 | 23 |
| vmess | 11 |
| anytls | 1 |
| trojan | 1 |

## 六、订阅发布

| 文件 | 节点数 | 状态 |
|---|---|---|
| `mobile.yaml` | 222 | ✅ |
| `desktop.yaml` | 222 | ✅ |
| `fast.yaml` | 68 | ✅ |
| `stable.yaml` | 188 | ✅ |
| `mobile-compat.yaml` | 179 | ✅ |
| `desktop-compat.yaml` | 179 | ✅ |

---

**说明**：以上数据全部来自本次真实运行。「TCP 可达」仅表示端口能连上，不代表代理可用；「握手成功」「代理请求成功」「测速成功」才是真实可用性的分级证据。
