# REPORT

> 生成时间：2026-12-04T06:59:39Z  
> 运行 ID：`47284672365`  
> Commit：`835a558b`  
> 耗时：444.3 秒

## 一、来源

- 启用来源：9 个
- 成功：9 个
- 失败：0 个

| 源 | 状态 | 抓取 | 错误 |
|---|---|---|---|
| ruk1ng001 | ✅ | 32 | — |
| ermaozi | ✅ | 359 | — |
| pawdroid | ✅ | 0 | — |
| anaer | ✅ | 2069 | — |
| barabama | ✅ | 305 | — |
| w1770946466 | ✅ | 188 | — |
| mahdibland | ✅ | 112 | — |
| peasoft | ✅ | 2 | — |
| ripaojiedian | ✅ | 15 | — |

## 二、漏斗

| 阶段 | 数量 | 占候选 |
|---|---|---|
| 候选池 | 3082 | 100% |
| 解析成功 | 3082 | 100% |
| 去重后 | 3082 | 100% |
| 安全通过 | 2901 | 94% |
| TCP 可达 | 696 | 24% |
| 握手成功 | 129 | 4% |
| 代理请求成功 | 127 | 4% |
| 测速成功 | 126 | 4% |

## 三、安全

- 拒绝：181 个

| 拒绝码 | 数量 |
|---|---|
| `dns_unresolved` | 116 |
| `ip_literal_sni` | 35 |
| `protocol_not_allowed` | 17 |
| `denied_ip:loopback` | 10 |
| `invalid_domain` | 3 |

- 丢弃未知字段：`{"x-toolall-mihomo": 14, "skip-cert-verify": 12, "tls": 74, "servername": 22, "sni": 6, "client-fingerprint": 1, "encryption": 134, "xhttp-opts": 39, "alpn": 2, "auth": 37, "security": 11, "headerType": 7, "ech-opts": 9, "allowInsecure": 4, "fp": 4, "ech": 2, "insecure": 4, "http-opts": 6, "network": 1, "sub_tag": 52}`
- 强制改写字段：`{"skip-cert-verify": 1798}`

## 四、性能

### 延迟（实测）

- 样本：129
- 最小 / 中位 / 最大：9 / 108 / 1613 ms

| 区间 | 数量 |
|---|---|
| <100ms | 46 |
| 100-300ms | 65 |
| 300-800ms | 15 |
| >=800ms | 3 |

### 下载速度（实测）

- 样本：126
- 最小 / 最大：0.06 / 8.0 Mbps

| 区间 | 数量 |
|---|---|
| <0.5 | 34 |
| 0.5-2 | 81 |
| 2-5 | 7 |
| >=5 | 4 |

## 五、协议分布

| 协议 | 数量 |
|---|---|
| ss | 67 |
| vless | 30 |
| vmess | 16 |
| socks5 | 9 |
| http | 5 |

## 六、订阅发布

| 文件 | 节点数 | 状态 |
|---|---|---|
| `mobile.yaml` | 127 | ✅ |
| `desktop.yaml` | 127 | ✅ |
| `fast.yaml` | 80 | ✅ |
| `stable.yaml` | 118 | ✅ |
| `mobile-compat.yaml` | 97 | ✅ |
| `desktop-compat.yaml` | 97 | ✅ |

---

**说明**：以上数据全部来自本次真实运行。「TCP 可达」仅表示端口能连上，不代表代理可用；「握手成功」「代理请求成功」「测速成功」才是真实可用性的分级证据。
