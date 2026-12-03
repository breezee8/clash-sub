# REPORT

> 生成时间：2026-12-03T16:09:05Z  
> 运行 ID：`47145516985`  
> Commit：`c7a28465`  
> 耗时：469.8 秒

## 一、来源

- 启用来源：9 个
- 成功：9 个
- 失败：0 个

| 源 | 状态 | 抓取 | 错误 |
|---|---|---|---|
| ruk1ng001 | ✅ | 32 | — |
| ermaozi | ✅ | 343 | — |
| pawdroid | ✅ | 1 | — |
| anaer | ✅ | 2065 | — |
| barabama | ✅ | 305 | — |
| w1770946466 | ✅ | 188 | — |
| mahdibland | ✅ | 111 | — |
| peasoft | ✅ | 0 | — |
| ripaojiedian | ✅ | 17 | — |

## 二、漏斗

| 阶段 | 数量 | 占候选 |
|---|---|---|
| 候选池 | 3062 | 100% |
| 解析成功 | 3062 | 100% |
| 去重后 | 3062 | 100% |
| 安全通过 | 2883 | 94% |
| TCP 可达 | 697 | 24% |
| 握手成功 | 134 | 5% |
| 代理请求成功 | 129 | 4% |
| 测速成功 | 129 | 4% |

## 三、安全

- 拒绝：179 个

| 拒绝码 | 数量 |
|---|---|
| `dns_unresolved` | 114 |
| `ip_literal_sni` | 35 |
| `protocol_not_allowed` | 17 |
| `denied_ip:loopback` | 10 |
| `invalid_domain` | 3 |

- 丢弃未知字段：`{"x-toolall-mihomo": 14, "skip-cert-verify": 12, "tls": 74, "servername": 22, "sni": 6, "client-fingerprint": 1, "encryption": 136, "xhttp-opts": 40, "alpn": 2, "auth": 2, "security": 11, "headerType": 7, "ech-opts": 9, "allowInsecure": 4, "fp": 4, "ech": 2, "insecure": 4, "http-opts": 6, "network": 1, "sub_tag": 53}`
- 强制改写字段：`{"skip-cert-verify": 1780}`

## 四、性能

### 延迟（实测）

- 样本：134
- 最小 / 中位 / 最大：13 / 160 / 1889 ms

| 区间 | 数量 |
|---|---|
| <100ms | 20 |
| 100-300ms | 96 |
| 300-800ms | 13 |
| >=800ms | 5 |

### 下载速度（实测）

- 样本：129
- 最小 / 最大：0.04 / 7.82 Mbps

| 区间 | 数量 |
|---|---|
| <0.5 | 42 |
| 0.5-2 | 75 |
| 2-5 | 8 |
| >=5 | 4 |

## 五、协议分布

| 协议 | 数量 |
|---|---|
| ss | 60 |
| vless | 34 |
| vmess | 17 |
| socks5 | 11 |
| http | 5 |
| anytls | 2 |

## 六、订阅发布

| 文件 | 节点数 | 状态 |
|---|---|---|
| `mobile.yaml` | 129 | ✅ |
| `desktop.yaml` | 129 | ✅ |
| `fast.yaml` | 34 | ✅ |
| `stable.yaml` | 115 | ✅ |
| `mobile-compat.yaml` | 93 | ✅ |
| `desktop-compat.yaml` | 93 | ✅ |

---

**说明**：以上数据全部来自本次真实运行。「TCP 可达」仅表示端口能连上，不代表代理可用；「握手成功」「代理请求成功」「测速成功」才是真实可用性的分级证据。
