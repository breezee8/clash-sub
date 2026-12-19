# REPORT

> 生成时间：2026-12-19T12:35:57Z  
> 运行 ID：`50486601641`  
> Commit：`7c5ab632`  
> 耗时：935.2 秒

## 一、来源

- 启用来源：9 个
- 成功：9 个
- 失败：0 个

| 源 | 状态 | 抓取 | 错误 |
|---|---|---|---|
| ruk1ng001 | ✅ | 390 | — |
| ermaozi | ✅ | 356 | — |
| pawdroid | ✅ | 1 | — |
| anaer | ✅ | 2478 | — |
| barabama | ✅ | 568 | — |
| w1770946466 | ✅ | 187 | — |
| mahdibland | ✅ | 88 | — |
| peasoft | ✅ | 0 | — |
| ripaojiedian | ✅ | 15 | — |

## 二、漏斗

| 阶段 | 数量 | 占候选 |
|---|---|---|
| 候选池 | 4083 | 100% |
| 解析成功 | 4083 | 100% |
| 去重后 | 4083 | 100% |
| 安全通过 | 3874 | 95% |
| TCP 可达 | 697 | 18% |
| 握手成功 | 446 | 12% |
| 代理请求成功 | 440 | 11% |
| 测速成功 | 427 | 11% |

## 三、安全

- 拒绝：209 个

| 拒绝码 | 数量 |
|---|---|
| `dns_unresolved` | 113 |
| `ip_literal_sni` | 61 |
| `protocol_not_allowed` | 18 |
| `denied_ip:loopback` | 10 |
| `invalid_domain` | 6 |
| `dns_points_to_denied:loopback` | 1 |

- 丢弃未知字段：`{"servername": 10, "tls": 221, "x-toolall-mihomo": 213, "delay": 87, "skip-cert-verify": 175, "sub_tag": 362, "sni": 34, "alterId": 1, "auth": 1, "encryption": 166, "xhttp-opts": 12, "security": 11, "headerType": 7, "ech-opts": 9, "allowInsecure": 4, "fp": 4, "ech": 2, "insecure": 4, "http-opts": 5, "network": 1, "alpn": 11}`
- 强制改写字段：`{"skip-cert-verify": 2729}`

## 四、性能

### 延迟（实测）

- 样本：446
- 最小 / 中位 / 最大：7 / 98 / 2268 ms

| 区间 | 数量 |
|---|---|
| <100ms | 231 |
| 100-300ms | 190 |
| 300-800ms | 22 |
| >=800ms | 3 |

### 下载速度（实测）

- 样本：427
- 最小 / 最大：0.04 / 14.79 Mbps

| 区间 | 数量 |
|---|---|
| <0.5 | 69 |
| 0.5-2 | 237 |
| 2-5 | 115 |
| >=5 | 6 |

## 五、协议分布

| 协议 | 数量 |
|---|---|
| ss | 167 |
| vmess | 152 |
| socks5 | 57 |
| vless | 51 |
| http | 11 |
| trojan | 2 |

## 六、订阅发布

| 文件 | 节点数 | 状态 |
|---|---|---|
| `mobile.yaml` | 440 | ✅ |
| `desktop.yaml` | 440 | ✅ |
| `fast.yaml` | 314 | ✅ |
| `stable.yaml` | 428 | ✅ |
| `mobile-compat.yaml` | 389 | ✅ |
| `desktop-compat.yaml` | 389 | ✅ |

---

**说明**：以上数据全部来自本次真实运行。「TCP 可达」仅表示端口能连上，不代表代理可用；「握手成功」「代理请求成功」「测速成功」才是真实可用性的分级证据。
