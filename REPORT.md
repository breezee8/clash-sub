# REPORT

> 生成时间：2026-12-19T06:37:00Z  
> 运行 ID：`50453974308`  
> Commit：`933c550b`  
> 耗时：831.7 秒

## 一、来源

- 启用来源：9 个
- 成功：9 个
- 失败：0 个

| 源 | 状态 | 抓取 | 错误 |
|---|---|---|---|
| ruk1ng001 | ✅ | 390 | — |
| ermaozi | ✅ | 362 | — |
| pawdroid | ✅ | 0 | — |
| anaer | ✅ | 2480 | — |
| barabama | ✅ | 1347 | — |
| w1770946466 | ✅ | 186 | — |
| mahdibland | ✅ | 58 | — |
| peasoft | ✅ | 0 | — |
| ripaojiedian | ✅ | 15 | — |

## 二、漏斗

| 阶段 | 数量 | 占候选 |
|---|---|---|
| 候选池 | 4838 | 100% |
| 解析成功 | 4838 | 100% |
| 去重后 | 4838 | 100% |
| 安全通过 | 4582 | 95% |
| TCP 可达 | 699 | 15% |
| 握手成功 | 459 | 10% |
| 代理请求成功 | 456 | 10% |
| 测速成功 | 446 | 10% |

## 三、安全

- 拒绝：256 个

| 拒绝码 | 数量 |
|---|---|
| `dns_unresolved` | 132 |
| `ip_literal_sni` | 87 |
| `protocol_not_allowed` | 20 |
| `denied_ip:loopback` | 10 |
| `invalid_domain` | 6 |
| `dns_points_to_denied:loopback` | 1 |

- 丢弃未知字段：`{"servername": 27, "tls": 79, "x-toolall-mihomo": 217, "delay": 89, "skip-cert-verify": 14, "sub_tag": 1060, "sni": 32, "alterId": 1, "auth": 1, "encryption": 336, "xhttp-opts": 54, "security": 11, "headerType": 7, "ech-opts": 9, "allowInsecure": 4, "fp": 4, "ech": 2, "insecure": 4, "http-opts": 8, "network": 1, "alpn": 25}`
- 强制改写字段：`{"skip-cert-verify": 3135}`

## 四、性能

### 延迟（实测）

- 样本：459
- 最小 / 中位 / 最大：3 / 99 / 1104 ms

| 区间 | 数量 |
|---|---|
| <100ms | 230 |
| 100-300ms | 198 |
| 300-800ms | 28 |
| >=800ms | 3 |

### 下载速度（实测）

- 样本：446
- 最小 / 最大：0.04 / 12.45 Mbps

| 区间 | 数量 |
|---|---|
| <0.5 | 86 |
| 0.5-2 | 229 |
| 2-5 | 111 |
| >=5 | 20 |

## 五、协议分布

| 协议 | 数量 |
|---|---|
| ss | 174 |
| vmess | 141 |
| vless | 68 |
| socks5 | 59 |
| http | 12 |
| trojan | 2 |

## 六、订阅发布

| 文件 | 节点数 | 状态 |
|---|---|---|
| `mobile.yaml` | 456 | ✅ |
| `desktop.yaml` | 456 | ✅ |
| `fast.yaml` | 330 | ✅ |
| `stable.yaml` | 440 | ✅ |
| `mobile-compat.yaml` | 388 | ✅ |
| `desktop-compat.yaml` | 388 | ✅ |

---

**说明**：以上数据全部来自本次真实运行。「TCP 可达」仅表示端口能连上，不代表代理可用；「握手成功」「代理请求成功」「测速成功」才是真实可用性的分级证据。
