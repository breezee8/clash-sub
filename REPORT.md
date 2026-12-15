# REPORT

> 生成时间：2026-12-15T13:24:12Z  
> 运行 ID：`49548044568`  
> Commit：`350aceee`  
> 耗时：715.7 秒

## 一、来源

- 启用来源：9 个
- 成功：9 个
- 失败：0 个

| 源 | 状态 | 抓取 | 错误 |
|---|---|---|---|
| ruk1ng001 | ✅ | 404 | — |
| ermaozi | ✅ | 298 | — |
| pawdroid | ✅ | 0 | — |
| anaer | ✅ | 2355 | — |
| barabama | ✅ | 412 | — |
| w1770946466 | ✅ | 185 | — |
| mahdibland | ✅ | 85 | — |
| peasoft | ✅ | 0 | — |
| ripaojiedian | ✅ | 22 | — |

## 二、漏斗

| 阶段 | 数量 | 占候选 |
|---|---|---|
| 候选池 | 3761 | 100% |
| 解析成功 | 3761 | 100% |
| 去重后 | 3761 | 100% |
| 安全通过 | 3555 | 95% |
| TCP 可达 | 696 | 20% |
| 握手成功 | 280 | 8% |
| 代理请求成功 | 273 | 8% |
| 测速成功 | 268 | 8% |

## 三、安全

- 拒绝：206 个

| 拒绝码 | 数量 |
|---|---|
| `dns_unresolved` | 112 |
| `ip_literal_sni` | 60 |
| `protocol_not_allowed` | 18 |
| `denied_ip:loopback` | 10 |
| `invalid_domain` | 6 |

- 丢弃未知字段：`{"servername": 23, "tls": 80, "x-toolall-mihomo": 242, "sub_tag": 278, "delay": 4, "skip-cert-verify": 11, "country": 2, "client-fingerprint": 1, "auth": 3, "encryption": 144, "xhttp-opts": 27, "alpn": 9, "security": 11, "headerType": 7, "ech-opts": 9, "allowInsecure": 4, "fp": 4, "ech": 2, "insecure": 4, "http-opts": 5, "network": 1, "sni": 4}`
- 强制改写字段：`{"skip-cert-verify": 2207}`

## 四、性能

### 延迟（实测）

- 样本：280
- 最小 / 中位 / 最大：10 / 163 / 1702 ms

| 区间 | 数量 |
|---|---|
| <100ms | 45 |
| 100-300ms | 199 |
| 300-800ms | 30 |
| >=800ms | 6 |

### 下载速度（实测）

- 样本：268
- 最小 / 最大：0.04 / 6.03 Mbps

| 区间 | 数量 |
|---|---|
| <0.5 | 128 |
| 0.5-2 | 109 |
| 2-5 | 21 |
| >=5 | 10 |

## 五、协议分布

| 协议 | 数量 |
|---|---|
| ss | 73 |
| vless | 71 |
| socks5 | 70 |
| http | 44 |
| vmess | 10 |
| trojan | 3 |
| anytls | 2 |

## 六、订阅发布

| 文件 | 节点数 | 状态 |
|---|---|---|
| `mobile.yaml` | 273 | ✅ |
| `desktop.yaml` | 273 | ✅ |
| `fast.yaml` | 110 | ✅ |
| `stable.yaml` | 248 | ✅ |
| `mobile-compat.yaml` | 200 | ✅ |
| `desktop-compat.yaml` | 200 | ✅ |

---

**说明**：以上数据全部来自本次真实运行。「TCP 可达」仅表示端口能连上，不代表代理可用；「握手成功」「代理请求成功」「测速成功」才是真实可用性的分级证据。
