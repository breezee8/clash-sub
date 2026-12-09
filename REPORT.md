# REPORT

> 生成时间：2026-12-09T13:19:34Z  
> 运行 ID：`48309385399`  
> Commit：`3da21332`  
> 耗时：527.0 秒

## 一、来源

- 启用来源：9 个
- 成功：9 个
- 失败：0 个

| 源 | 状态 | 抓取 | 错误 |
|---|---|---|---|
| ruk1ng001 | ✅ | 372 | — |
| ermaozi | ✅ | 280 | — |
| pawdroid | ✅ | 0 | — |
| anaer | ✅ | 1795 | — |
| barabama | ✅ | 350 | — |
| w1770946466 | ✅ | 188 | — |
| mahdibland | ✅ | 125 | — |
| peasoft | ✅ | 0 | — |
| ripaojiedian | ✅ | 11 | — |

## 二、漏斗

| 阶段 | 数量 | 占候选 |
|---|---|---|
| 候选池 | 3121 | 100% |
| 解析成功 | 3121 | 100% |
| 去重后 | 3121 | 100% |
| 安全通过 | 2736 | 88% |
| TCP 可达 | 697 | 25% |
| 握手成功 | 286 | 10% |
| 代理请求成功 | 281 | 10% |
| 测速成功 | 279 | 10% |

## 三、安全

- 拒绝：385 个

| 拒绝码 | 数量 |
|---|---|
| `dns_unresolved` | 308 |
| `ip_literal_sni` | 45 |
| `protocol_not_allowed` | 13 |
| `denied_ip:loopback` | 11 |
| `invalid_domain` | 8 |

- 丢弃未知字段：`{"servername": 27, "tls": 95, "username": 3, "x-toolall-mihomo": 158, "encryption": 144, "sub_tag": 101, "sni": 4, "skip-cert-verify": 20, "auth": 4, "country": 4, "delay": 1, "http-opts": 7, "xhttp-opts": 35, "request-timeout": 1, "security": 11, "headerType": 7, "ech-opts": 9, "allowInsecure": 4, "fp": 4, "ech": 2, "insecure": 4, "network": 3, "alpn": 1}`
- 强制改写字段：`{"skip-cert-verify": 1609}`

## 四、性能

### 延迟（实测）

- 样本：286
- 最小 / 中位 / 最大：3 / 121 / 3112 ms

| 区间 | 数量 |
|---|---|
| <100ms | 95 |
| 100-300ms | 152 |
| 300-800ms | 34 |
| >=800ms | 5 |

### 下载速度（实测）

- 样本：279
- 最小 / 最大：0.06 / 8.98 Mbps

| 区间 | 数量 |
|---|---|
| <0.5 | 80 |
| 0.5-2 | 126 |
| 2-5 | 14 |
| >=5 | 59 |

## 五、协议分布

| 协议 | 数量 |
|---|---|
| http | 101 |
| vless | 76 |
| ss | 60 |
| socks5 | 26 |
| vmess | 14 |
| anytls | 3 |
| trojan | 1 |

## 六、订阅发布

| 文件 | 节点数 | 状态 |
|---|---|---|
| `mobile.yaml` | 281 | ✅ |
| `desktop.yaml` | 281 | ✅ |
| `fast.yaml` | 159 | ✅ |
| `stable.yaml` | 254 | ✅ |
| `mobile-compat.yaml` | 202 | ✅ |
| `desktop-compat.yaml` | 202 | ✅ |

---

**说明**：以上数据全部来自本次真实运行。「TCP 可达」仅表示端口能连上，不代表代理可用；「握手成功」「代理请求成功」「测速成功」才是真实可用性的分级证据。
