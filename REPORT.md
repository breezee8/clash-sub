# REPORT

> 生成时间：2026-12-04T13:03:14Z  
> 运行 ID：`47338990727`  
> Commit：`c8c213c1`  
> 耗时：370.9 秒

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
| mahdibland | ✅ | 118 | — |
| peasoft | ✅ | 0 | — |
| ripaojiedian | ✅ | 14 | — |

## 二、漏斗

| 阶段 | 数量 | 占候选 |
|---|---|---|
| 候选池 | 3051 | 100% |
| 解析成功 | 3051 | 100% |
| 去重后 | 3051 | 100% |
| 安全通过 | 2887 | 95% |
| TCP 可达 | 694 | 24% |
| 握手成功 | 112 | 4% |
| 代理请求成功 | 109 | 4% |
| 测速成功 | 108 | 4% |

## 三、安全

- 拒绝：164 个

| 拒绝码 | 数量 |
|---|---|
| `dns_unresolved` | 115 |
| `ip_literal_sni` | 34 |
| `denied_ip:loopback` | 10 |
| `invalid_domain` | 3 |
| `protocol_not_allowed` | 2 |

- 丢弃未知字段：`{"x-toolall-mihomo": 11, "skip-cert-verify": 7, "tls": 101, "servername": 20, "client-fingerprint": 1, "encryption": 134, "xhttp-opts": 27, "auth": 38, "security": 11, "headerType": 7, "ech-opts": 9, "allowInsecure": 4, "fp": 4, "ech": 2, "insecure": 4, "http-opts": 6, "network": 1, "sni": 4, "sub_tag": 52, "alpn": 1}`
- 强制改写字段：`{"skip-cert-verify": 1784}`

## 四、性能

### 延迟（实测）

- 样本：112
- 最小 / 中位 / 最大：14 / 124 / 1116 ms

| 区间 | 数量 |
|---|---|
| <100ms | 21 |
| 100-300ms | 82 |
| 300-800ms | 6 |
| >=800ms | 3 |

### 下载速度（实测）

- 样本：108
- 最小 / 最大：0.05 / 5.89 Mbps

| 区间 | 数量 |
|---|---|
| <0.5 | 26 |
| 0.5-2 | 68 |
| 2-5 | 11 |
| >=5 | 3 |

## 五、协议分布

| 协议 | 数量 |
|---|---|
| ss | 61 |
| vless | 27 |
| vmess | 14 |
| http | 3 |
| socks5 | 3 |
| anytls | 1 |

## 六、订阅发布

| 文件 | 节点数 | 状态 |
|---|---|---|
| `mobile.yaml` | 109 | ✅ |
| `desktop.yaml` | 109 | ✅ |
| `fast.yaml` | 63 | ✅ |
| `stable.yaml` | 102 | ✅ |
| `mobile-compat.yaml` | 81 | ✅ |
| `desktop-compat.yaml` | 81 | ✅ |

---

**说明**：以上数据全部来自本次真实运行。「TCP 可达」仅表示端口能连上，不代表代理可用；「握手成功」「代理请求成功」「测速成功」才是真实可用性的分级证据。
