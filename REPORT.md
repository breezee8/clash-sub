# REPORT

> 生成时间：2026-12-11T07:31:32Z  
> 运行 ID：`48735746169`  
> Commit：`7455cfcc`  
> 耗时：551.1 秒

## 一、来源

- 启用来源：9 个
- 成功：9 个
- 失败：0 个

| 源 | 状态 | 抓取 | 错误 |
|---|---|---|---|
| ruk1ng001 | ✅ | 320 | — |
| ermaozi | ✅ | 294 | — |
| pawdroid | ✅ | 0 | — |
| anaer | ✅ | 2313 | — |
| barabama | ✅ | 359 | — |
| w1770946466 | ✅ | 188 | — |
| mahdibland | ✅ | 100 | — |
| peasoft | ✅ | 0 | — |
| ripaojiedian | ✅ | 13 | — |

## 二、漏斗

| 阶段 | 数量 | 占候选 |
|---|---|---|
| 候选池 | 3587 | 100% |
| 解析成功 | 3587 | 100% |
| 去重后 | 3587 | 100% |
| 安全通过 | 3388 | 94% |
| TCP 可达 | 698 | 21% |
| 握手成功 | 266 | 8% |
| 代理请求成功 | 260 | 8% |
| 测速成功 | 259 | 8% |

## 三、安全

- 拒绝：199 个

| 拒绝码 | 数量 |
|---|---|
| `dns_unresolved` | 114 |
| `ip_literal_sni` | 58 |
| `protocol_not_allowed` | 11 |
| `denied_ip:loopback` | 10 |
| `invalid_domain` | 6 |

- 丢弃未知字段：`{"x-toolall-mihomo": 148, "encryption": 138, "http-opts": 5, "sub_tag": 112, "delay": 3, "tls": 134, "sni": 5, "country": 2, "client-fingerprint": 1, "auth": 49, "xhttp-opts": 54, "security": 11, "headerType": 7, "ech-opts": 9, "servername": 23, "allowInsecure": 4, "fp": 4, "ech": 2, "insecure": 4, "network": 1, "skip-cert-verify": 14, "alpn": 1}`
- 强制改写字段：`{"skip-cert-verify": 2009}`

## 四、性能

### 延迟（实测）

- 样本：266
- 最小 / 中位 / 最大：15 / 115 / 1488 ms

| 区间 | 数量 |
|---|---|
| <100ms | 85 |
| 100-300ms | 144 |
| 300-800ms | 30 |
| >=800ms | 7 |

### 下载速度（实测）

- 样本：259
- 最小 / 最大：0.05 / 7.12 Mbps

| 区间 | 数量 |
|---|---|
| <0.5 | 78 |
| 0.5-2 | 124 |
| 2-5 | 56 |
| >=5 | 1 |

## 五、协议分布

| 协议 | 数量 |
|---|---|
| vless | 75 |
| http | 74 |
| ss | 70 |
| socks5 | 24 |
| vmess | 15 |
| trojan | 1 |
| anytls | 1 |

## 六、订阅发布

| 文件 | 节点数 | 状态 |
|---|---|---|
| `mobile.yaml` | 260 | ✅ |
| `desktop.yaml` | 260 | ✅ |
| `fast.yaml` | 146 | ✅ |
| `stable.yaml` | 232 | ✅ |
| `mobile-compat.yaml` | 184 | ✅ |
| `desktop-compat.yaml` | 184 | ✅ |

---

**说明**：以上数据全部来自本次真实运行。「TCP 可达」仅表示端口能连上，不代表代理可用；「握手成功」「代理请求成功」「测速成功」才是真实可用性的分级证据。
