# REPORT

> 生成时间：2026-12-25T12:38:45Z  
> 运行 ID：`51784924846`  
> Commit：`bd64f698`  
> 耗时：687.3 秒

## 一、来源

- 启用来源：9 个
- 成功：9 个
- 失败：0 个

| 源 | 状态 | 抓取 | 错误 |
|---|---|---|---|
| ruk1ng001 | ✅ | 309 | — |
| ermaozi | ✅ | 518 | — |
| pawdroid | ✅ | 0 | — |
| anaer | ✅ | 2440 | — |
| barabama | ✅ | 2409 | — |
| w1770946466 | ✅ | 184 | — |
| mahdibland | ✅ | 22 | — |
| peasoft | ✅ | 0 | — |
| ripaojiedian | ✅ | 15 | — |

## 二、漏斗

| 阶段 | 数量 | 占候选 |
|---|---|---|
| 候选池 | 5897 | 100% |
| 解析成功 | 5897 | 100% |
| 去重后 | 5897 | 100% |
| 安全通过 | 5618 | 95% |
| TCP 可达 | 693 | 12% |
| 握手成功 | 323 | 6% |
| 代理请求成功 | 316 | 6% |
| 测速成功 | 308 | 5% |

## 三、安全

- 拒绝：279 个

| 拒绝码 | 数量 |
|---|---|
| `dns_unresolved` | 150 |
| `ip_literal_sni` | 62 |
| `protocol_not_allowed` | 50 |
| `denied_ip:loopback` | 10 |
| `invalid_domain` | 6 |
| `dns_points_to_denied:loopback` | 1 |

- 丢弃未知字段：`{"x-toolall-mihomo": 135, "sub_tag": 2061, "tls": 96, "encryption": 251, "http-opts": 8, "xhttp-opts": 37, "delay": 3, "security": 11, "headerType": 7, "ech-opts": 9, "servername": 25, "allowInsecure": 4, "fp": 4, "ech": 2, "insecure": 4, "network": 2, "skip-cert-verify": 34, "sni": 66, "alpn": 18}`
- 强制改写字段：`{"skip-cert-verify": 3859}`

## 四、性能

### 延迟（实测）

- 样本：323
- 最小 / 中位 / 最大：6 / 107 / 887 ms

| 区间 | 数量 |
|---|---|
| <100ms | 130 |
| 100-300ms | 172 |
| 300-800ms | 19 |
| >=800ms | 2 |

### 下载速度（实测）

- 样本：308
- 最小 / 最大：0.05 / 14.21 Mbps

| 区间 | 数量 |
|---|---|
| <0.5 | 63 |
| 0.5-2 | 209 |
| 2-5 | 29 |
| >=5 | 7 |

## 五、协议分布

| 协议 | 数量 |
|---|---|
| ss | 155 |
| vless | 51 |
| vmess | 46 |
| socks5 | 36 |
| http | 23 |
| anytls | 3 |
| trojan | 2 |

## 六、订阅发布

| 文件 | 节点数 | 状态 |
|---|---|---|
| `mobile.yaml` | 316 | ✅ |
| `desktop.yaml` | 316 | ✅ |
| `fast.yaml` | 200 | ✅ |
| `stable.yaml` | 303 | ✅ |
| `mobile-compat.yaml` | 262 | ✅ |
| `desktop-compat.yaml` | 262 | ✅ |

---

**说明**：以上数据全部来自本次真实运行。「TCP 可达」仅表示端口能连上，不代表代理可用；「握手成功」「代理请求成功」「测速成功」才是真实可用性的分级证据。
