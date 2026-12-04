# REPORT

> 生成时间：2026-12-04T18:55:27Z  
> 运行 ID：`47401655308`  
> Commit：`cd873c2c`  
> 耗时：400.7 秒

## 一、来源

- 启用来源：9 个
- 成功：9 个
- 失败：0 个

| 源 | 状态 | 抓取 | 错误 |
|---|---|---|---|
| ruk1ng001 | ✅ | 32 | — |
| ermaozi | ✅ | 309 | — |
| pawdroid | ✅ | 0 | — |
| anaer | ✅ | 2079 | — |
| barabama | ✅ | 311 | — |
| w1770946466 | ✅ | 188 | — |
| mahdibland | ✅ | 117 | — |
| peasoft | ✅ | 13 | — |
| ripaojiedian | ✅ | 14 | — |

## 二、漏斗

| 阶段 | 数量 | 占候选 |
|---|---|---|
| 候选池 | 3063 | 100% |
| 解析成功 | 3063 | 100% |
| 去重后 | 3063 | 100% |
| 安全通过 | 2897 | 95% |
| TCP 可达 | 697 | 24% |
| 握手成功 | 102 | 4% |
| 代理请求成功 | 98 | 3% |
| 测速成功 | 98 | 3% |

## 三、安全

- 拒绝：166 个

| 拒绝码 | 数量 |
|---|---|
| `dns_unresolved` | 117 |
| `ip_literal_sni` | 34 |
| `denied_ip:loopback` | 10 |
| `invalid_domain` | 3 |
| `protocol_not_allowed` | 2 |

- 丢弃未知字段：`{"x-toolall-mihomo": 11, "skip-cert-verify": 7, "tls": 101, "servername": 20, "client-fingerprint": 1, "encryption": 134, "xhttp-opts": 27, "auth": 38, "security": 11, "headerType": 7, "ech-opts": 9, "allowInsecure": 4, "fp": 4, "ech": 2, "insecure": 4, "http-opts": 6, "network": 1, "sni": 4, "sub_tag": 52, "alpn": 8}`
- 强制改写字段：`{"skip-cert-verify": 1786}`

## 四、性能

### 延迟（实测）

- 样本：102
- 最小 / 中位 / 最大：4 / 116 / 1073 ms

| 区间 | 数量 |
|---|---|
| <100ms | 33 |
| 100-300ms | 59 |
| 300-800ms | 6 |
| >=800ms | 4 |

### 下载速度（实测）

- 样本：98
- 最小 / 最大：0.06 / 12.85 Mbps

| 区间 | 数量 |
|---|---|
| <0.5 | 29 |
| 0.5-2 | 59 |
| 2-5 | 7 |
| >=5 | 3 |

## 五、协议分布

| 协议 | 数量 |
|---|---|
| ss | 54 |
| vless | 23 |
| vmess | 13 |
| http | 3 |
| socks5 | 3 |
| anytls | 2 |

## 六、订阅发布

| 文件 | 节点数 | 状态 |
|---|---|---|
| `mobile.yaml` | 98 | ✅ |
| `desktop.yaml` | 98 | ✅ |
| `fast.yaml` | 54 | ✅ |
| `stable.yaml` | 93 | ✅ |
| `mobile-compat.yaml` | 73 | ✅ |
| `desktop-compat.yaml` | 73 | ✅ |

---

**说明**：以上数据全部来自本次真实运行。「TCP 可达」仅表示端口能连上，不代表代理可用；「握手成功」「代理请求成功」「测速成功」才是真实可用性的分级证据。
