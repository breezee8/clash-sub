# REPORT

> 生成时间：2026-12-21T07:02:10Z  
> 运行 ID：`50746184251`  
> Commit：`a5e7aa87`  
> 耗时：688.4 秒

## 一、来源

- 启用来源：9 个
- 成功：9 个
- 失败：0 个

| 源 | 状态 | 抓取 | 错误 |
|---|---|---|---|
| ruk1ng001 | ✅ | 390 | — |
| ermaozi | ✅ | 391 | — |
| pawdroid | ✅ | 0 | — |
| anaer | ✅ | 2528 | — |
| barabama | ✅ | 2783 | — |
| w1770946466 | ✅ | 184 | — |
| mahdibland | ✅ | 10 | — |
| peasoft | ✅ | 42 | — |
| ripaojiedian | ✅ | 16 | — |

## 二、漏斗

| 阶段 | 数量 | 占候选 |
|---|---|---|
| 候选池 | 6344 | 100% |
| 解析成功 | 6344 | 100% |
| 去重后 | 6344 | 100% |
| 安全通过 | 6105 | 96% |
| TCP 可达 | 700 | 11% |
| 握手成功 | 475 | 8% |
| 代理请求成功 | 474 | 8% |
| 测速成功 | 470 | 8% |

## 三、安全

- 拒绝：239 个

| 拒绝码 | 数量 |
|---|---|
| `dns_unresolved` | 115 |
| `ip_literal_sni` | 89 |
| `protocol_not_allowed` | 18 |
| `denied_ip:loopback` | 10 |
| `invalid_domain` | 6 |
| `dns_points_to_denied:loopback` | 1 |

- 丢弃未知字段：`{"servername": 33, "tls": 94, "x-toolall-mihomo": 230, "delay": 76, "skip-cert-verify": 29, "sub_tag": 2419, "sni": 80, "alterId": 1, "encryption": 265, "xhttp-opts": 62, "auth": 1, "security": 11, "headerType": 7, "ech-opts": 9, "allowInsecure": 4, "fp": 4, "ech": 2, "insecure": 4, "http-opts": 9, "network": 1, "reality-opts": 1, "alpn": 14}`
- 强制改写字段：`{"skip-cert-verify": 4101}`

## 四、性能

### 延迟（实测）

- 样本：475
- 最小 / 中位 / 最大：8 / 136 / 2564 ms

| 区间 | 数量 |
|---|---|
| <100ms | 159 |
| 100-300ms | 300 |
| 300-800ms | 13 |
| >=800ms | 3 |

### 下载速度（实测）

- 样本：470
- 最小 / 最大：0.04 / 11.34 Mbps

| 区间 | 数量 |
|---|---|
| <0.5 | 79 |
| 0.5-2 | 344 |
| 2-5 | 37 |
| >=5 | 10 |

## 五、协议分布

| 协议 | 数量 |
|---|---|
| vmess | 183 |
| ss | 178 |
| socks5 | 56 |
| vless | 43 |
| http | 11 |
| trojan | 3 |

## 六、订阅发布

| 文件 | 节点数 | 状态 |
|---|---|---|
| `mobile.yaml` | 474 | ✅ |
| `desktop.yaml` | 474 | ✅ |
| `fast.yaml` | 301 | ✅ |
| `stable.yaml` | 463 | ✅ |
| `mobile-compat.yaml` | 431 | ✅ |
| `desktop-compat.yaml` | 431 | ✅ |

---

**说明**：以上数据全部来自本次真实运行。「TCP 可达」仅表示端口能连上，不代表代理可用；「握手成功」「代理请求成功」「测速成功」才是真实可用性的分级证据。
