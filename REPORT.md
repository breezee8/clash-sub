# REPORT

> 生成时间：2026-12-25T18:39:23Z  
> 运行 ID：`51829007176`  
> Commit：`d878068c`  
> 耗时：774.2 秒

## 一、来源

- 启用来源：9 个
- 成功：9 个
- 失败：0 个

| 源 | 状态 | 抓取 | 错误 |
|---|---|---|---|
| ruk1ng001 | ✅ | 309 | — |
| ermaozi | ✅ | 518 | — |
| pawdroid | ✅ | 1 | — |
| anaer | ✅ | 2385 | — |
| barabama | ✅ | 2410 | — |
| w1770946466 | ✅ | 184 | — |
| mahdibland | ✅ | 22 | — |
| peasoft | ✅ | 6 | — |
| ripaojiedian | ✅ | 15 | — |

## 二、漏斗

| 阶段 | 数量 | 占候选 |
|---|---|---|
| 候选池 | 5850 | 100% |
| 解析成功 | 5850 | 100% |
| 去重后 | 5850 | 100% |
| 安全通过 | 5590 | 96% |
| TCP 可达 | 698 | 12% |
| 握手成功 | 313 | 6% |
| 代理请求成功 | 309 | 6% |
| 测速成功 | 302 | 5% |

## 三、安全

- 拒绝：260 个

| 拒绝码 | 数量 |
|---|---|
| `dns_unresolved` | 130 |
| `ip_literal_sni` | 63 |
| `protocol_not_allowed` | 50 |
| `denied_ip:loopback` | 10 |
| `invalid_domain` | 6 |
| `dns_points_to_denied:loopback` | 1 |

- 丢弃未知字段：`{"x-toolall-mihomo": 135, "sub_tag": 2062, "tls": 97, "encryption": 251, "http-opts": 8, "xhttp-opts": 35, "delay": 2, "security": 11, "headerType": 7, "ech-opts": 9, "servername": 26, "allowInsecure": 4, "fp": 4, "ech": 2, "insecure": 4, "network": 1, "skip-cert-verify": 33, "sni": 66, "alpn": 17}`
- 强制改写字段：`{"skip-cert-verify": 3831}`

## 四、性能

### 延迟（实测）

- 样本：313
- 最小 / 中位 / 最大：13 / 130 / 1127 ms

| 区间 | 数量 |
|---|---|
| <100ms | 57 |
| 100-300ms | 233 |
| 300-800ms | 22 |
| >=800ms | 1 |

### 下载速度（实测）

- 样本：302
- 最小 / 最大：0.06 / 7.63 Mbps

| 区间 | 数量 |
|---|---|
| <0.5 | 64 |
| 0.5-2 | 200 |
| 2-5 | 25 |
| >=5 | 13 |

## 五、协议分布

| 协议 | 数量 |
|---|---|
| ss | 150 |
| vless | 48 |
| vmess | 44 |
| socks5 | 39 |
| http | 23 |
| anytls | 3 |
| trojan | 2 |

## 六、订阅发布

| 文件 | 节点数 | 状态 |
|---|---|---|
| `mobile.yaml` | 309 | ✅ |
| `desktop.yaml` | 309 | ✅ |
| `fast.yaml` | 199 | ✅ |
| `stable.yaml` | 292 | ✅ |
| `mobile-compat.yaml` | 258 | ✅ |
| `desktop-compat.yaml` | 258 | ✅ |

---

**说明**：以上数据全部来自本次真实运行。「TCP 可达」仅表示端口能连上，不代表代理可用；「握手成功」「代理请求成功」「测速成功」才是真实可用性的分级证据。
