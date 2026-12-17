# REPORT

> 生成时间：2026-12-17T06:42:50Z  
> 运行 ID：`49992828970`  
> Commit：`1e85c396`  
> 耗时：605.8 秒

## 一、来源

- 启用来源：9 个
- 成功：9 个
- 失败：0 个

| 源 | 状态 | 抓取 | 错误 |
|---|---|---|---|
| ruk1ng001 | ✅ | 390 | — |
| ermaozi | ✅ | 381 | — |
| pawdroid | ✅ | 0 | — |
| anaer | ✅ | 2376 | — |
| barabama | ✅ | 1327 | — |
| w1770946466 | ✅ | 186 | — |
| mahdibland | ✅ | 46 | — |
| peasoft | ✅ | 31 | — |
| ripaojiedian | ✅ | 12 | — |

## 二、漏斗

| 阶段 | 数量 | 占候选 |
|---|---|---|
| 候选池 | 4749 | 100% |
| 解析成功 | 4749 | 100% |
| 去重后 | 4749 | 100% |
| 安全通过 | 4515 | 95% |
| TCP 可达 | 697 | 15% |
| 握手成功 | 435 | 10% |
| 代理请求成功 | 429 | 10% |
| 测速成功 | 426 | 9% |

## 三、安全

- 拒绝：234 个

| 拒绝码 | 数量 |
|---|---|
| `dns_unresolved` | 119 |
| `ip_literal_sni` | 81 |
| `protocol_not_allowed` | 17 |
| `denied_ip:loopback` | 10 |
| `invalid_domain` | 6 |
| `dns_points_to_denied:loopback` | 1 |

- 丢弃未知字段：`{"servername": 27, "tls": 83, "x-toolall-mihomo": 217, "delay": 26, "skip-cert-verify": 14, "sub_tag": 1042, "sni": 32, "alterId": 1, "auth": 1, "encryption": 333, "xhttp-opts": 52, "security": 11, "headerType": 7, "ech-opts": 9, "allowInsecure": 4, "fp": 4, "ech": 2, "insecure": 4, "http-opts": 9, "network": 1, "alpn": 25}`
- 强制改写字段：`{"skip-cert-verify": 2996}`

## 四、性能

### 延迟（实测）

- 样本：435
- 最小 / 中位 / 最大：2 / 97 / 1083 ms

| 区间 | 数量 |
|---|---|
| <100ms | 234 |
| 100-300ms | 162 |
| 300-800ms | 33 |
| >=800ms | 6 |

### 下载速度（实测）

- 样本：426
- 最小 / 最大：0.04 / 22.67 Mbps

| 区间 | 数量 |
|---|---|
| <0.5 | 104 |
| 0.5-2 | 190 |
| 2-5 | 42 |
| >=5 | 90 |

## 五、协议分布

| 协议 | 数量 |
|---|---|
| ss | 147 |
| vmess | 130 |
| vless | 76 |
| socks5 | 59 |
| http | 14 |
| trojan | 2 |
| anytls | 1 |

## 六、订阅发布

| 文件 | 节点数 | 状态 |
|---|---|---|
| `mobile.yaml` | 429 | ✅ |
| `desktop.yaml` | 429 | ✅ |
| `fast.yaml` | 285 | ✅ |
| `stable.yaml` | 395 | ✅ |
| `mobile-compat.yaml` | 352 | ✅ |
| `desktop-compat.yaml` | 352 | ✅ |

---

**说明**：以上数据全部来自本次真实运行。「TCP 可达」仅表示端口能连上，不代表代理可用；「握手成功」「代理请求成功」「测速成功」才是真实可用性的分级证据。
