# REPORT

> 生成时间：2026-12-18T06:42:40Z  
> 运行 ID：`50240124471`  
> Commit：`d4a971fc`  
> 耗时：895.7 秒

## 一、来源

- 启用来源：9 个
- 成功：9 个
- 失败：0 个

| 源 | 状态 | 抓取 | 错误 |
|---|---|---|---|
| ruk1ng001 | ✅ | 390 | — |
| ermaozi | ✅ | 384 | — |
| pawdroid | ✅ | 2 | — |
| anaer | ✅ | 1795 | — |
| barabama | ✅ | 1356 | — |
| w1770946466 | ✅ | 186 | — |
| mahdibland | ✅ | 71 | — |
| peasoft | ✅ | 29 | — |
| ripaojiedian | ✅ | 14 | — |

## 二、漏斗

| 阶段 | 数量 | 占候选 |
|---|---|---|
| 候选池 | 4227 | 100% |
| 解析成功 | 4227 | 100% |
| 去重后 | 4227 | 100% |
| 安全通过 | 3800 | 90% |
| TCP 可达 | 693 | 18% |
| 握手成功 | 458 | 12% |
| 代理请求成功 | 453 | 12% |
| 测速成功 | 442 | 12% |

## 三、安全

- 拒绝：427 个

| 拒绝码 | 数量 |
|---|---|
| `dns_unresolved` | 310 |
| `ip_literal_sni` | 80 |
| `protocol_not_allowed` | 17 |
| `denied_ip:loopback` | 11 |
| `invalid_domain` | 8 |
| `dns_points_to_denied:loopback` | 1 |

- 丢弃未知字段：`{"servername": 27, "tls": 81, "x-toolall-mihomo": 217, "delay": 24, "skip-cert-verify": 16, "sub_tag": 1070, "sni": 32, "alterId": 1, "auth": 1, "encryption": 346, "xhttp-opts": 61, "security": 11, "headerType": 7, "ech-opts": 9, "allowInsecure": 4, "fp": 4, "ech": 2, "insecure": 4, "http-opts": 9, "network": 3, "alpn": 25}`
- 强制改写字段：`{"skip-cert-verify": 2515}`

## 四、性能

### 延迟（实测）

- 样本：458
- 最小 / 中位 / 最大：10 / 128 / 2695 ms

| 区间 | 数量 |
|---|---|
| <100ms | 163 |
| 100-300ms | 262 |
| 300-800ms | 27 |
| >=800ms | 6 |

### 下载速度（实测）

- 样本：442
- 最小 / 最大：0.05 / 11.9 Mbps

| 区间 | 数量 |
|---|---|
| <0.5 | 86 |
| 0.5-2 | 206 |
| 2-5 | 141 |
| >=5 | 9 |

## 五、协议分布

| 协议 | 数量 |
|---|---|
| ss | 162 |
| vmess | 149 |
| vless | 72 |
| socks5 | 55 |
| http | 11 |
| trojan | 3 |
| anytls | 1 |

## 六、订阅发布

| 文件 | 节点数 | 状态 |
|---|---|---|
| `mobile.yaml` | 453 | ✅ |
| `desktop.yaml` | 453 | ✅ |
| `fast.yaml` | 264 | ✅ |
| `stable.yaml` | 427 | ✅ |
| `mobile-compat.yaml` | 380 | ✅ |
| `desktop-compat.yaml` | 380 | ✅ |

---

**说明**：以上数据全部来自本次真实运行。「TCP 可达」仅表示端口能连上，不代表代理可用；「握手成功」「代理请求成功」「测速成功」才是真实可用性的分级证据。
