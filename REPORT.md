# REPORT

> 生成时间：2026-12-15T19:11:17Z  
> 运行 ID：`49621555781`  
> Commit：`dda3cd18`  
> 耗时：720.7 秒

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
| peasoft | ✅ | 62 | — |
| ripaojiedian | ✅ | 18 | — |

## 二、漏斗

| 阶段 | 数量 | 占候选 |
|---|---|---|
| 候选池 | 3819 | 100% |
| 解析成功 | 3819 | 100% |
| 去重后 | 3819 | 100% |
| 安全通过 | 3611 | 95% |
| TCP 可达 | 694 | 19% |
| 握手成功 | 250 | 7% |
| 代理请求成功 | 243 | 7% |
| 测速成功 | 237 | 7% |

## 三、安全

- 拒绝：208 个

| 拒绝码 | 数量 |
|---|---|
| `dns_unresolved` | 114 |
| `ip_literal_sni` | 60 |
| `protocol_not_allowed` | 18 |
| `denied_ip:loopback` | 10 |
| `invalid_domain` | 6 |

- 丢弃未知字段：`{"servername": 23, "tls": 80, "x-toolall-mihomo": 242, "sub_tag": 278, "delay": 4, "skip-cert-verify": 11, "country": 2, "client-fingerprint": 1, "auth": 3, "encryption": 144, "xhttp-opts": 27, "alpn": 9, "security": 11, "headerType": 7, "ech-opts": 9, "allowInsecure": 4, "fp": 4, "ech": 2, "insecure": 4, "http-opts": 5, "network": 1, "sni": 4}`
- 强制改写字段：`{"skip-cert-verify": 2265}`

## 四、性能

### 延迟（实测）

- 样本：250
- 最小 / 中位 / 最大：8 / 161 / 2841 ms

| 区间 | 数量 |
|---|---|
| <100ms | 74 |
| 100-300ms | 134 |
| 300-800ms | 33 |
| >=800ms | 9 |

### 下载速度（实测）

- 样本：237
- 最小 / 最大：0.05 / 10.88 Mbps

| 区间 | 数量 |
|---|---|
| <0.5 | 118 |
| 0.5-2 | 96 |
| 2-5 | 8 |
| >=5 | 15 |

## 五、协议分布

| 协议 | 数量 |
|---|---|
| ss | 73 |
| socks5 | 63 |
| vless | 57 |
| http | 44 |
| trojan | 3 |
| anytls | 2 |
| vmess | 1 |

## 六、订阅发布

| 文件 | 节点数 | 状态 |
|---|---|---|
| `mobile.yaml` | 243 | ✅ |
| `desktop.yaml` | 243 | ✅ |
| `fast.yaml` | 100 | ✅ |
| `stable.yaml` | 212 | ✅ |
| `mobile-compat.yaml` | 184 | ✅ |
| `desktop-compat.yaml` | 184 | ✅ |

---

**说明**：以上数据全部来自本次真实运行。「TCP 可达」仅表示端口能连上，不代表代理可用；「握手成功」「代理请求成功」「测速成功」才是真实可用性的分级证据。
