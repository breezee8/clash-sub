# REPORT

> 生成时间：2026-12-18T18:37:51Z  
> 运行 ID：`50360011916`  
> Commit：`e720ea93`  
> 耗时：779.7 秒

## 一、来源

- 启用来源：9 个
- 成功：9 个
- 失败：0 个

| 源 | 状态 | 抓取 | 错误 |
|---|---|---|---|
| ruk1ng001 | ✅ | 390 | — |
| ermaozi | ✅ | 344 | — |
| pawdroid | ✅ | 2 | — |
| anaer | ✅ | 2441 | — |
| barabama | ✅ | 1344 | — |
| w1770946466 | ✅ | 186 | — |
| mahdibland | ✅ | 60 | — |
| peasoft | ✅ | 0 | — |
| ripaojiedian | ✅ | 15 | — |

## 二、漏斗

| 阶段 | 数量 | 占候选 |
|---|---|---|
| 候选池 | 4782 | 100% |
| 解析成功 | 4782 | 100% |
| 去重后 | 4782 | 100% |
| 安全通过 | 4533 | 95% |
| TCP 可达 | 694 | 15% |
| 握手成功 | 393 | 9% |
| 代理请求成功 | 390 | 9% |
| 测速成功 | 383 | 8% |

## 三、安全

- 拒绝：249 个

| 拒绝码 | 数量 |
|---|---|
| `dns_unresolved` | 128 |
| `ip_literal_sni` | 87 |
| `protocol_not_allowed` | 17 |
| `denied_ip:loopback` | 10 |
| `invalid_domain` | 6 |
| `dns_points_to_denied:loopback` | 1 |

- 丢弃未知字段：`{"servername": 27, "tls": 80, "x-toolall-mihomo": 217, "delay": 90, "skip-cert-verify": 14, "sub_tag": 1057, "sni": 32, "alterId": 1, "client-fingerprint": 1, "auth": 1, "encryption": 335, "xhttp-opts": 53, "security": 11, "headerType": 7, "ech-opts": 9, "allowInsecure": 4, "fp": 4, "ech": 2, "insecure": 4, "http-opts": 8, "network": 1, "alpn": 25}`
- 强制改写字段：`{"skip-cert-verify": 3082}`

## 四、性能

### 延迟（实测）

- 样本：393
- 最小 / 中位 / 最大：20 / 162 / 1190 ms

| 区间 | 数量 |
|---|---|
| <100ms | 127 |
| 100-300ms | 240 |
| 300-800ms | 18 |
| >=800ms | 8 |

### 下载速度（实测）

- 样本：383
- 最小 / 最大：0.04 / 4.21 Mbps

| 区间 | 数量 |
|---|---|
| <0.5 | 82 |
| 0.5-2 | 255 |
| 2-5 | 46 |
| >=5 | 0 |

## 五、协议分布

| 协议 | 数量 |
|---|---|
| ss | 146 |
| vmess | 130 |
| vless | 57 |
| socks5 | 41 |
| http | 13 |
| trojan | 2 |
| anytls | 1 |

## 六、订阅发布

| 文件 | 节点数 | 状态 |
|---|---|---|
| `mobile.yaml` | 390 | ✅ |
| `desktop.yaml` | 390 | ✅ |
| `fast.yaml` | 150 | ✅ |
| `stable.yaml` | 374 | ✅ |
| `mobile-compat.yaml` | 332 | ✅ |
| `desktop-compat.yaml` | 332 | ✅ |

---

**说明**：以上数据全部来自本次真实运行。「TCP 可达」仅表示端口能连上，不代表代理可用；「握手成功」「代理请求成功」「测速成功」才是真实可用性的分级证据。
