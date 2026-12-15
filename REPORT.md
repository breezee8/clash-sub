# REPORT

> 生成时间：2026-12-15T01:12:51Z  
> 运行 ID：`49434149876`  
> Commit：`1bd0bc59`  
> 耗时：797.2 秒

## 一、来源

- 启用来源：9 个
- 成功：9 个
- 失败：0 个

| 源 | 状态 | 抓取 | 错误 |
|---|---|---|---|
| ruk1ng001 | ✅ | 446 | — |
| ermaozi | ✅ | 294 | — |
| pawdroid | ✅ | 0 | — |
| anaer | ✅ | 1797 | — |
| barabama | ✅ | 411 | — |
| w1770946466 | ✅ | 185 | — |
| mahdibland | ✅ | 103 | — |
| peasoft | ✅ | 0 | — |
| ripaojiedian | ✅ | 20 | — |

## 二、漏斗

| 阶段 | 数量 | 占候选 |
|---|---|---|
| 候选池 | 3256 | 100% |
| 解析成功 | 3256 | 100% |
| 去重后 | 3256 | 100% |
| 安全通过 | 2862 | 88% |
| TCP 可达 | 697 | 24% |
| 握手成功 | 339 | 12% |
| 代理请求成功 | 336 | 12% |
| 测速成功 | 327 | 11% |

## 三、安全

- 拒绝：394 个

| 拒绝码 | 数量 |
|---|---|
| `dns_unresolved` | 303 |
| `ip_literal_sni` | 56 |
| `protocol_not_allowed` | 16 |
| `denied_ip:loopback` | 11 |
| `invalid_domain` | 8 |

- 丢弃未知字段：`{"x-toolall-mihomo": 263, "tls": 81, "servername": 25, "encryption": 156, "sub_tag": 275, "delay": 4, "client-fingerprint": 1, "auth": 4, "xhttp-opts": 50, "security": 11, "headerType": 7, "ech-opts": 9, "allowInsecure": 4, "fp": 4, "ech": 2, "insecure": 4, "http-opts": 5, "network": 3, "skip-cert-verify": 11, "sni": 4, "alpn": 8}`
- 强制改写字段：`{"skip-cert-verify": 1751}`

## 四、性能

### 延迟（实测）

- 样本：339
- 最小 / 中位 / 最大：7 / 155 / 1860 ms

| 区间 | 数量 |
|---|---|
| <100ms | 118 |
| 100-300ms | 188 |
| 300-800ms | 30 |
| >=800ms | 3 |

### 下载速度（实测）

- 样本：327
- 最小 / 最大：0.04 / 9.92 Mbps

| 区间 | 数量 |
|---|---|
| <0.5 | 117 |
| 0.5-2 | 172 |
| 2-5 | 18 |
| >=5 | 20 |

## 五、协议分布

| 协议 | 数量 |
|---|---|
| vless | 117 |
| ss | 90 |
| socks5 | 64 |
| http | 51 |
| trojan | 7 |
| vmess | 5 |
| anytls | 2 |

## 六、订阅发布

| 文件 | 节点数 | 状态 |
|---|---|---|
| `mobile.yaml` | 336 | ✅ |
| `desktop.yaml` | 336 | ✅ |
| `fast.yaml` | 152 | ✅ |
| `stable.yaml` | 320 | ✅ |
| `mobile-compat.yaml` | 217 | ✅ |
| `desktop-compat.yaml` | 217 | ✅ |

---

**说明**：以上数据全部来自本次真实运行。「TCP 可达」仅表示端口能连上，不代表代理可用；「握手成功」「代理请求成功」「测速成功」才是真实可用性的分级证据。
