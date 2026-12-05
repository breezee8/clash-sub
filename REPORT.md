# REPORT

> 生成时间：2026-12-05T12:50:57Z  
> 运行 ID：`47521185453`  
> Commit：`1e4d3646`  
> 耗时：428.7 秒

## 一、来源

- 启用来源：9 个
- 成功：9 个
- 失败：0 个

| 源 | 状态 | 抓取 | 错误 |
|---|---|---|---|
| ruk1ng001 | ✅ | 36 | — |
| ermaozi | ✅ | 293 | — |
| pawdroid | ✅ | 1 | — |
| anaer | ✅ | 2066 | — |
| barabama | ✅ | 308 | — |
| w1770946466 | ✅ | 188 | — |
| mahdibland | ✅ | 119 | — |
| peasoft | ✅ | 0 | — |
| ripaojiedian | ✅ | 12 | — |

## 二、漏斗

| 阶段 | 数量 | 占候选 |
|---|---|---|
| 候选池 | 3023 | 100% |
| 解析成功 | 3023 | 100% |
| 去重后 | 3023 | 100% |
| 安全通过 | 2855 | 94% |
| TCP 可达 | 697 | 24% |
| 握手成功 | 132 | 5% |
| 代理请求成功 | 130 | 5% |
| 测速成功 | 130 | 5% |

## 三、安全

- 拒绝：168 个

| 拒绝码 | 数量 |
|---|---|
| `dns_unresolved` | 112 |
| `ip_literal_sni` | 34 |
| `denied_ip:loopback` | 10 |
| `protocol_not_allowed` | 6 |
| `invalid_domain` | 3 |
| `dns_points_to_denied:private` | 2 |
| `ss_plugin_present` | 1 |

- 丢弃未知字段：`{"x-toolall-mihomo": 10, "tls": 77, "servername": 22, "sni": 6, "skip-cert-verify": 9, "client-fingerprint": 1, "encryption": 132, "auth": 7, "xhttp-opts": 29, "alpn": 16, "security": 11, "headerType": 7, "ech-opts": 9, "allowInsecure": 4, "fp": 4, "ech": 2, "insecure": 4, "http-opts": 6, "network": 1, "sub_tag": 54}`
- 强制改写字段：`{"skip-cert-verify": 1769}`

## 四、性能

### 延迟（实测）

- 样本：132
- 最小 / 中位 / 最大：3 / 158 / 2810 ms

| 区间 | 数量 |
|---|---|
| <100ms | 37 |
| 100-300ms | 81 |
| 300-800ms | 11 |
| >=800ms | 3 |

### 下载速度（实测）

- 样本：130
- 最小 / 最大：0.04 / 19.05 Mbps

| 区间 | 数量 |
|---|---|
| <0.5 | 32 |
| 0.5-2 | 69 |
| 2-5 | 20 |
| >=5 | 9 |

## 五、协议分布

| 协议 | 数量 |
|---|---|
| ss | 55 |
| vmess | 34 |
| vless | 30 |
| socks5 | 4 |
| http | 3 |
| trojan | 2 |
| anytls | 2 |

## 六、订阅发布

| 文件 | 节点数 | 状态 |
|---|---|---|
| `mobile.yaml` | 130 | ✅ |
| `desktop.yaml` | 130 | ✅ |
| `fast.yaml` | 47 | ✅ |
| `stable.yaml` | 118 | ✅ |
| `mobile-compat.yaml` | 98 | ✅ |
| `desktop-compat.yaml` | 98 | ✅ |

---

**说明**：以上数据全部来自本次真实运行。「TCP 可达」仅表示端口能连上，不代表代理可用；「握手成功」「代理请求成功」「测速成功」才是真实可用性的分级证据。
