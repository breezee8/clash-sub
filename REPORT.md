# REPORT

> 生成时间：2026-12-16T00:59:15Z  
> 运行 ID：`49686784211`  
> Commit：`e8147037`  
> 耗时：658.9 秒

## 一、来源

- 启用来源：9 个
- 成功：9 个
- 失败：0 个

| 源 | 状态 | 抓取 | 错误 |
|---|---|---|---|
| ruk1ng001 | ✅ | 404 | — |
| ermaozi | ✅ | 356 | — |
| pawdroid | ✅ | 0 | — |
| anaer | ✅ | 2382 | — |
| barabama | ✅ | 1264 | — |
| w1770946466 | ✅ | 186 | — |
| mahdibland | ✅ | 38 | — |
| peasoft | ✅ | 0 | — |
| ripaojiedian | ✅ | 12 | — |

## 二、漏斗

| 阶段 | 数量 | 占候选 |
|---|---|---|
| 候选池 | 4642 | 100% |
| 解析成功 | 4642 | 100% |
| 去重后 | 4642 | 100% |
| 安全通过 | 4408 | 95% |
| TCP 可达 | 699 | 16% |
| 握手成功 | 345 | 8% |
| 代理请求成功 | 342 | 8% |
| 测速成功 | 339 | 8% |

## 三、安全

- 拒绝：234 个

| 拒绝码 | 数量 |
|---|---|
| `dns_unresolved` | 120 |
| `ip_literal_sni` | 82 |
| `protocol_not_allowed` | 16 |
| `denied_ip:loopback` | 10 |
| `invalid_domain` | 6 |

- 丢弃未知字段：`{"servername": 28, "tls": 81, "x-toolall-mihomo": 246, "sub_tag": 1089, "delay": 4, "skip-cert-verify": 11, "country": 2, "auth": 1, "encryption": 340, "xhttp-opts": 63, "security": 11, "headerType": 7, "ech-opts": 9, "allowInsecure": 4, "fp": 4, "ech": 2, "insecure": 4, "http-opts": 10, "network": 1, "sni": 4, "alpn": 25}`
- 强制改写字段：`{"skip-cert-verify": 2899}`

## 四、性能

### 延迟（实测）

- 样本：345
- 最小 / 中位 / 最大：8 / 174 / 1521 ms

| 区间 | 数量 |
|---|---|
| <100ms | 56 |
| 100-300ms | 254 |
| 300-800ms | 28 |
| >=800ms | 7 |

### 下载速度（实测）

- 样本：339
- 最小 / 最大：0.04 / 11.18 Mbps

| 区间 | 数量 |
|---|---|
| <0.5 | 120 |
| 0.5-2 | 188 |
| 2-5 | 23 |
| >=5 | 8 |

## 五、协议分布

| 协议 | 数量 |
|---|---|
| ss | 114 |
| vless | 83 |
| socks5 | 69 |
| vmess | 41 |
| http | 29 |
| trojan | 6 |

## 六、订阅发布

| 文件 | 节点数 | 状态 |
|---|---|---|
| `mobile.yaml` | 342 | ✅ |
| `desktop.yaml` | 342 | ✅ |
| `fast.yaml` | 71 | ✅ |
| `stable.yaml` | 315 | ✅ |
| `mobile-compat.yaml` | 259 | ✅ |
| `desktop-compat.yaml` | 259 | ✅ |

---

**说明**：以上数据全部来自本次真实运行。「TCP 可达」仅表示端口能连上，不代表代理可用；「握手成功」「代理请求成功」「测速成功」才是真实可用性的分级证据。
