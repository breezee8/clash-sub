# REPORT

> 生成时间：2026-12-24T18:38:09Z  
> 运行 ID：`51643307519`  
> Commit：`0b6b1ba2`  
> 耗时：807.6 秒

## 一、来源

- 启用来源：9 个
- 成功：9 个
- 失败：0 个

| 源 | 状态 | 抓取 | 错误 |
|---|---|---|---|
| ruk1ng001 | ✅ | 329 | — |
| ermaozi | ✅ | 333 | — |
| pawdroid | ✅ | 0 | — |
| anaer | ✅ | 2429 | — |
| barabama | ✅ | 2402 | — |
| w1770946466 | ✅ | 184 | — |
| mahdibland | ✅ | 20 | — |
| peasoft | ✅ | 39 | — |
| ripaojiedian | ✅ | 16 | — |

## 二、漏斗

| 阶段 | 数量 | 占候选 |
|---|---|---|
| 候选池 | 5752 | 100% |
| 解析成功 | 5752 | 100% |
| 去重后 | 5752 | 100% |
| 安全通过 | 5494 | 96% |
| TCP 可达 | 690 | 13% |
| 握手成功 | 291 | 5% |
| 代理请求成功 | 282 | 5% |
| 测速成功 | 271 | 5% |

## 三、安全

- 拒绝：258 个

| 拒绝码 | 数量 |
|---|---|
| `dns_unresolved` | 138 |
| `ip_literal_sni` | 59 |
| `protocol_not_allowed` | 44 |
| `denied_ip:loopback` | 10 |
| `invalid_domain` | 6 |
| `dns_points_to_denied:loopback` | 1 |

- 丢弃未知字段：`{"x-toolall-mihomo": 144, "sub_tag": 2059, "sni": 67, "username": 1, "country": 1, "tls": 98, "xhttp-opts": 44, "auth": 2, "alpn": 19, "encryption": 253, "delay": 3, "security": 11, "headerType": 7, "ech-opts": 9, "servername": 30, "allowInsecure": 4, "fp": 4, "ech": 2, "insecure": 4, "http-opts": 5, "network": 2, "skip-cert-verify": 33}`
- 强制改写字段：`{"skip-cert-verify": 3729}`

## 四、性能

### 延迟（实测）

- 样本：291
- 最小 / 中位 / 最大：7 / 147 / 947 ms

| 区间 | 数量 |
|---|---|
| <100ms | 47 |
| 100-300ms | 222 |
| 300-800ms | 19 |
| >=800ms | 3 |

### 下载速度（实测）

- 样本：271
- 最小 / 最大：0.04 / 11.82 Mbps

| 区间 | 数量 |
|---|---|
| <0.5 | 61 |
| 0.5-2 | 183 |
| 2-5 | 23 |
| >=5 | 4 |

## 五、协议分布

| 协议 | 数量 |
|---|---|
| ss | 144 |
| socks5 | 48 |
| vless | 35 |
| http | 27 |
| vmess | 26 |
| anytls | 1 |
| trojan | 1 |

## 六、订阅发布

| 文件 | 节点数 | 状态 |
|---|---|---|
| `mobile.yaml` | 282 | ✅ |
| `desktop.yaml` | 282 | ✅ |
| `fast.yaml` | 140 | ✅ |
| `stable.yaml` | 271 | ✅ |
| `mobile-compat.yaml` | 246 | ✅ |
| `desktop-compat.yaml` | 246 | ✅ |

---

**说明**：以上数据全部来自本次真实运行。「TCP 可达」仅表示端口能连上，不代表代理可用；「握手成功」「代理请求成功」「测速成功」才是真实可用性的分级证据。
