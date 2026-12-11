# REPORT

> 生成时间：2026-12-11T19:08:37Z  
> 运行 ID：`48852927339`  
> Commit：`5e2d9255`  
> 耗时：673.1 秒

## 一、来源

- 启用来源：9 个
- 成功：9 个
- 失败：0 个

| 源 | 状态 | 抓取 | 错误 |
|---|---|---|---|
| ruk1ng001 | ✅ | 320 | — |
| ermaozi | ✅ | 270 | — |
| pawdroid | ✅ | 0 | — |
| anaer | ✅ | 2320 | — |
| barabama | ✅ | 360 | — |
| w1770946466 | ✅ | 188 | — |
| mahdibland | ✅ | 100 | — |
| peasoft | ✅ | 0 | — |
| ripaojiedian | ✅ | 12 | — |

## 二、漏斗

| 阶段 | 数量 | 占候选 |
|---|---|---|
| 候选池 | 3570 | 100% |
| 解析成功 | 3570 | 100% |
| 去重后 | 3570 | 100% |
| 安全通过 | 3366 | 94% |
| TCP 可达 | 692 | 21% |
| 握手成功 | 214 | 6% |
| 代理请求成功 | 211 | 6% |
| 测速成功 | 209 | 6% |

## 三、安全

- 拒绝：204 个

| 拒绝码 | 数量 |
|---|---|
| `dns_unresolved` | 117 |
| `ip_literal_sni` | 59 |
| `protocol_not_allowed` | 12 |
| `denied_ip:loopback` | 10 |
| `invalid_domain` | 6 |

- 丢弃未知字段：`{"x-toolall-mihomo": 147, "encryption": 140, "http-opts": 5, "sub_tag": 112, "delay": 3, "tls": 93, "sni": 5, "country": 2, "client-fingerprint": 1, "auth": 8, "xhttp-opts": 39, "security": 11, "headerType": 7, "ech-opts": 9, "servername": 23, "allowInsecure": 4, "fp": 4, "ech": 2, "insecure": 4, "network": 1, "skip-cert-verify": 15, "alpn": 1}`
- 强制改写字段：`{"skip-cert-verify": 1984}`

## 四、性能

### 延迟（实测）

- 样本：214
- 最小 / 中位 / 最大：13 / 147 / 1404 ms

| 区间 | 数量 |
|---|---|
| <100ms | 67 |
| 100-300ms | 108 |
| 300-800ms | 30 |
| >=800ms | 9 |

### 下载速度（实测）

- 样本：209
- 最小 / 最大：0.04 / 8.23 Mbps

| 区间 | 数量 |
|---|---|
| <0.5 | 69 |
| 0.5-2 | 93 |
| 2-5 | 45 |
| >=5 | 2 |

## 五、协议分布

| 协议 | 数量 |
|---|---|
| http | 68 |
| ss | 55 |
| vless | 53 |
| socks5 | 24 |
| vmess | 9 |
| anytls | 1 |
| trojan | 1 |

## 六、订阅发布

| 文件 | 节点数 | 状态 |
|---|---|---|
| `mobile.yaml` | 211 | ✅ |
| `desktop.yaml` | 211 | ✅ |
| `fast.yaml` | 97 | ✅ |
| `stable.yaml` | 184 | ✅ |
| `mobile-compat.yaml` | 157 | ✅ |
| `desktop-compat.yaml` | 157 | ✅ |

---

**说明**：以上数据全部来自本次真实运行。「TCP 可达」仅表示端口能连上，不代表代理可用；「握手成功」「代理请求成功」「测速成功」才是真实可用性的分级证据。
