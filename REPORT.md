# REPORT

> 生成时间：2026-12-17T00:34:56Z  
> 运行 ID：`49940846646`  
> Commit：`f325c42d`  
> 耗时：678.3 秒

## 一、来源

- 启用来源：9 个
- 成功：9 个
- 失败：0 个

| 源 | 状态 | 抓取 | 错误 |
|---|---|---|---|
| ruk1ng001 | ✅ | 404 | — |
| ermaozi | ✅ | 394 | — |
| pawdroid | ✅ | 0 | — |
| anaer | ✅ | 2375 | — |
| barabama | ✅ | 1266 | — |
| w1770946466 | ✅ | 186 | — |
| mahdibland | ✅ | 49 | — |
| peasoft | ✅ | 0 | — |
| ripaojiedian | ✅ | 13 | — |

## 二、漏斗

| 阶段 | 数量 | 占候选 |
|---|---|---|
| 候选池 | 4687 | 100% |
| 解析成功 | 4687 | 100% |
| 去重后 | 4687 | 100% |
| 安全通过 | 4462 | 95% |
| TCP 可达 | 697 | 16% |
| 握手成功 | 369 | 8% |
| 代理请求成功 | 367 | 8% |
| 测速成功 | 364 | 8% |

## 三、安全

- 拒绝：225 个

| 拒绝码 | 数量 |
|---|---|
| `dns_unresolved` | 117 |
| `ip_literal_sni` | 77 |
| `protocol_not_allowed` | 14 |
| `denied_ip:loopback` | 10 |
| `invalid_domain` | 6 |
| `dns_points_to_denied:loopback` | 1 |

- 丢弃未知字段：`{"servername": 28, "tls": 81, "x-toolall-mihomo": 246, "sub_tag": 1091, "delay": 3, "skip-cert-verify": 11, "country": 2, "auth": 1, "encryption": 334, "xhttp-opts": 52, "security": 11, "headerType": 7, "ech-opts": 9, "allowInsecure": 4, "fp": 4, "ech": 2, "insecure": 4, "http-opts": 10, "network": 1, "sni": 4, "alpn": 25}`
- 强制改写字段：`{"skip-cert-verify": 2998}`

## 四、性能

### 延迟（实测）

- 样本：369
- 最小 / 中位 / 最大：2 / 122 / 2659 ms

| 区间 | 数量 |
|---|---|
| <100ms | 87 |
| 100-300ms | 253 |
| 300-800ms | 25 |
| >=800ms | 4 |

### 下载速度（实测）

- 样本：364
- 最小 / 最大：0.04 / 16.49 Mbps

| 区间 | 数量 |
|---|---|
| <0.5 | 102 |
| 0.5-2 | 203 |
| 2-5 | 32 |
| >=5 | 27 |

## 五、协议分布

| 协议 | 数量 |
|---|---|
| ss | 150 |
| vless | 78 |
| socks5 | 64 |
| vmess | 44 |
| http | 25 |
| trojan | 6 |

## 六、订阅发布

| 文件 | 节点数 | 状态 |
|---|---|---|
| `mobile.yaml` | 367 | ✅ |
| `desktop.yaml` | 367 | ✅ |
| `fast.yaml` | 181 | ✅ |
| `stable.yaml` | 346 | ✅ |
| `mobile-compat.yaml` | 289 | ✅ |
| `desktop-compat.yaml` | 289 | ✅ |

---

**说明**：以上数据全部来自本次真实运行。「TCP 可达」仅表示端口能连上，不代表代理可用；「握手成功」「代理请求成功」「测速成功」才是真实可用性的分级证据。
