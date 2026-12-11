# REPORT

> 生成时间：2026-12-11T01:03:19Z  
> 运行 ID：`48685674746`  
> Commit：`7936debe`  
> 耗时：516.1 秒

## 一、来源

- 启用来源：9 个
- 成功：9 个
- 失败：0 个

| 源 | 状态 | 抓取 | 错误 |
|---|---|---|---|
| ruk1ng001 | ✅ | 344 | — |
| ermaozi | ✅ | 296 | — |
| pawdroid | ✅ | 0 | — |
| anaer | ✅ | 2329 | — |
| barabama | ✅ | 357 | — |
| w1770946466 | ✅ | 188 | — |
| mahdibland | ✅ | 79 | — |
| peasoft | ✅ | 0 | — |
| ripaojiedian | ✅ | 13 | — |

## 二、漏斗

| 阶段 | 数量 | 占候选 |
|---|---|---|
| 候选池 | 3606 | 100% |
| 解析成功 | 3606 | 100% |
| 去重后 | 3606 | 100% |
| 安全通过 | 3416 | 95% |
| TCP 可达 | 697 | 20% |
| 握手成功 | 303 | 9% |
| 代理请求成功 | 300 | 9% |
| 测速成功 | 297 | 9% |

## 三、安全

- 拒绝：190 个

| 拒绝码 | 数量 |
|---|---|
| `dns_unresolved` | 115 |
| `ip_literal_sni` | 51 |
| `denied_ip:loopback` | 10 |
| `protocol_not_allowed` | 8 |
| `invalid_domain` | 6 |

- 丢弃未知字段：`{"x-toolall-mihomo": 156, "skip-cert-verify": 19, "tls": 139, "sub_tag": 103, "country": 3, "http-opts": 6, "delay": 1, "sni": 7, "client-fingerprint": 1, "auth": 49, "encryption": 138, "xhttp-opts": 58, "security": 11, "headerType": 7, "ech-opts": 9, "servername": 23, "allowInsecure": 4, "fp": 4, "ech": 2, "insecure": 4, "network": 1, "alpn": 1}`
- 强制改写字段：`{"skip-cert-verify": 2090}`

## 四、性能

### 延迟（实测）

- 样本：303
- 最小 / 中位 / 最大：7 / 143 / 1427 ms

| 区间 | 数量 |
|---|---|
| <100ms | 108 |
| 100-300ms | 166 |
| 300-800ms | 21 |
| >=800ms | 8 |

### 下载速度（实测）

- 样本：297
- 最小 / 最大：0.08 / 9.77 Mbps

| 区间 | 数量 |
|---|---|
| <0.5 | 68 |
| 0.5-2 | 149 |
| 2-5 | 52 |
| >=5 | 28 |

## 五、协议分布

| 协议 | 数量 |
|---|---|
| vless | 106 |
| ss | 71 |
| http | 68 |
| socks5 | 32 |
| vmess | 19 |
| trojan | 3 |
| anytls | 1 |

## 六、订阅发布

| 文件 | 节点数 | 状态 |
|---|---|---|
| `mobile.yaml` | 300 | ✅ |
| `desktop.yaml` | 300 | ✅ |
| `fast.yaml` | 153 | ✅ |
| `stable.yaml` | 279 | ✅ |
| `mobile-compat.yaml` | 193 | ✅ |
| `desktop-compat.yaml` | 193 | ✅ |

---

**说明**：以上数据全部来自本次真实运行。「TCP 可达」仅表示端口能连上，不代表代理可用；「握手成功」「代理请求成功」「测速成功」才是真实可用性的分级证据。
