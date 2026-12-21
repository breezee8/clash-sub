# REPORT

> 生成时间：2026-12-21T12:49:05Z  
> 运行 ID：`50802190381`  
> Commit：`9eaf7519`  
> 耗时：699.9 秒

## 一、来源

- 启用来源：9 个
- 成功：9 个
- 失败：0 个

| 源 | 状态 | 抓取 | 错误 |
|---|---|---|---|
| ruk1ng001 | ✅ | 390 | — |
| ermaozi | ✅ | 433 | — |
| pawdroid | ✅ | 0 | — |
| anaer | ✅ | 2526 | — |
| barabama | ✅ | 2781 | — |
| w1770946466 | ✅ | 184 | — |
| mahdibland | ✅ | 10 | — |
| peasoft | ✅ | 0 | — |
| ripaojiedian | ✅ | 15 | — |

## 二、漏斗

| 阶段 | 数量 | 占候选 |
|---|---|---|
| 候选池 | 6339 | 100% |
| 解析成功 | 6339 | 100% |
| 去重后 | 6339 | 100% |
| 安全通过 | 6099 | 96% |
| TCP 可达 | 698 | 11% |
| 握手成功 | 477 | 8% |
| 代理请求成功 | 467 | 8% |
| 测速成功 | 458 | 8% |

## 三、安全

- 拒绝：240 个

| 拒绝码 | 数量 |
|---|---|
| `dns_unresolved` | 116 |
| `ip_literal_sni` | 89 |
| `protocol_not_allowed` | 18 |
| `denied_ip:loopback` | 10 |
| `invalid_domain` | 6 |
| `dns_points_to_denied:loopback` | 1 |

- 丢弃未知字段：`{"servername": 33, "tls": 96, "x-toolall-mihomo": 230, "delay": 78, "skip-cert-verify": 31, "sub_tag": 2413, "sni": 79, "alterId": 1, "encryption": 270, "xhttp-opts": 67, "auth": 1, "security": 11, "headerType": 7, "ech-opts": 9, "allowInsecure": 4, "fp": 4, "ech": 2, "insecure": 4, "http-opts": 9, "network": 1, "reality-opts": 1, "alpn": 14}`
- 强制改写字段：`{"skip-cert-verify": 4097}`

## 四、性能

### 延迟（实测）

- 样本：477
- 最小 / 中位 / 最大：8 / 96 / 2141 ms

| 区间 | 数量 |
|---|---|
| <100ms | 260 |
| 100-300ms | 202 |
| 300-800ms | 11 |
| >=800ms | 4 |

### 下载速度（实测）

- 样本：458
- 最小 / 最大：0.04 / 10.87 Mbps

| 区间 | 数量 |
|---|---|
| <0.5 | 64 |
| 0.5-2 | 268 |
| 2-5 | 112 |
| >=5 | 14 |

## 五、协议分布

| 协议 | 数量 |
|---|---|
| ss | 193 |
| vmess | 179 |
| socks5 | 51 |
| vless | 31 |
| http | 11 |
| trojan | 2 |

## 六、订阅发布

| 文件 | 节点数 | 状态 |
|---|---|---|
| `mobile.yaml` | 467 | ✅ |
| `desktop.yaml` | 467 | ✅ |
| `fast.yaml` | 347 | ✅ |
| `stable.yaml` | 462 | ✅ |
| `mobile-compat.yaml` | 436 | ✅ |
| `desktop-compat.yaml` | 436 | ✅ |

---

**说明**：以上数据全部来自本次真实运行。「TCP 可达」仅表示端口能连上，不代表代理可用；「握手成功」「代理请求成功」「测速成功」才是真实可用性的分级证据。
