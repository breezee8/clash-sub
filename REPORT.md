# REPORT

> 生成时间：2026-12-22T12:44:32Z  
> 运行 ID：`51058266935`  
> Commit：`b07075ce`  
> 耗时：716.3 秒

## 一、来源

- 启用来源：9 个
- 成功：9 个
- 失败：0 个

| 源 | 状态 | 抓取 | 错误 |
|---|---|---|---|
| ruk1ng001 | ✅ | 362 | — |
| ermaozi | ✅ | 350 | — |
| pawdroid | ✅ | 0 | — |
| anaer | ✅ | 2530 | — |
| barabama | ✅ | 2396 | — |
| w1770946466 | ✅ | 184 | — |
| mahdibland | ✅ | 10 | — |
| peasoft | ✅ | 0 | — |
| ripaojiedian | ✅ | 15 | — |

## 二、漏斗

| 阶段 | 数量 | 占候选 |
|---|---|---|
| 候选池 | 5847 | 100% |
| 解析成功 | 5847 | 100% |
| 去重后 | 5847 | 100% |
| 安全通过 | 5608 | 96% |
| TCP 可达 | 696 | 12% |
| 握手成功 | 387 | 7% |
| 代理请求成功 | 381 | 7% |
| 测速成功 | 375 | 7% |

## 三、安全

- 拒绝：239 个

| 拒绝码 | 数量 |
|---|---|
| `dns_unresolved` | 129 |
| `ip_literal_sni` | 63 |
| `protocol_not_allowed` | 29 |
| `denied_ip:loopback` | 10 |
| `invalid_domain` | 7 |
| `dns_points_to_denied:loopback` | 1 |

- 丢弃未知字段：`{"x-toolall-mihomo": 180, "sub_tag": 2066, "username": 1, "country": 5, "delay": 4, "http-opts": 7, "servername": 31, "encryption": 262, "tls": 92, "auth": 2, "xhttp-opts": 41, "alpn": 20, "security": 11, "headerType": 7, "ech-opts": 9, "allowInsecure": 4, "fp": 4, "ech": 2, "insecure": 4, "network": 1, "skip-cert-verify": 29, "sni": 66}`
- 强制改写字段：`{"skip-cert-verify": 3821}`

## 四、性能

### 延迟（实测）

- 样本：387
- 最小 / 中位 / 最大：9 / 143 / 772 ms

| 区间 | 数量 |
|---|---|
| <100ms | 85 |
| 100-300ms | 285 |
| 300-800ms | 17 |
| >=800ms | 0 |

### 下载速度（实测）

- 样本：375
- 最小 / 最大：0.05 / 15.42 Mbps

| 区间 | 数量 |
|---|---|
| <0.5 | 67 |
| 0.5-2 | 253 |
| 2-5 | 37 |
| >=5 | 18 |

## 五、协议分布

| 协议 | 数量 |
|---|---|
| ss | 162 |
| vmess | 97 |
| socks5 | 52 |
| vless | 42 |
| http | 26 |
| anytls | 1 |
| trojan | 1 |

## 六、订阅发布

| 文件 | 节点数 | 状态 |
|---|---|---|
| `mobile.yaml` | 381 | ✅ |
| `desktop.yaml` | 381 | ✅ |
| `fast.yaml` | 202 | ✅ |
| `stable.yaml` | 374 | ✅ |
| `mobile-compat.yaml` | 338 | ✅ |
| `desktop-compat.yaml` | 338 | ✅ |

---

**说明**：以上数据全部来自本次真实运行。「TCP 可达」仅表示端口能连上，不代表代理可用；「握手成功」「代理请求成功」「测速成功」才是真实可用性的分级证据。
