# REPORT

> 生成时间：2026-12-20T06:33:37Z  
> 运行 ID：`50590926386`  
> Commit：`b0c14efa`  
> 耗时：514.1 秒

## 一、来源

- 启用来源：9 个
- 成功：9 个
- 失败：0 个

| 源 | 状态 | 抓取 | 错误 |
|---|---|---|---|
| ruk1ng001 | ✅ | 390 | — |
| ermaozi | ✅ | 399 | — |
| pawdroid | ✅ | 3 | — |
| anaer | ✅ | 1795 | — |
| barabama | ✅ | 577 | — |
| w1770946466 | ✅ | 187 | — |
| mahdibland | ✅ | 87 | — |
| peasoft | ✅ | 59 | — |
| ripaojiedian | ✅ | 15 | — |

## 二、漏斗

| 阶段 | 数量 | 占候选 |
|---|---|---|
| 候选池 | 3512 | 100% |
| 解析成功 | 3512 | 100% |
| 去重后 | 3512 | 100% |
| 安全通过 | 3126 | 89% |
| TCP 可达 | 700 | 22% |
| 握手成功 | 502 | 16% |
| 代理请求成功 | 498 | 16% |
| 测速成功 | 494 | 16% |

## 三、安全

- 拒绝：386 个

| 拒绝码 | 数量 |
|---|---|
| `dns_unresolved` | 291 |
| `ip_literal_sni` | 56 |
| `protocol_not_allowed` | 19 |
| `denied_ip:loopback` | 11 |
| `invalid_domain` | 8 |
| `dns_points_to_denied:loopback` | 1 |

- 丢弃未知字段：`{"servername": 10, "tls": 224, "x-toolall-mihomo": 214, "delay": 24, "skip-cert-verify": 182, "sub_tag": 371, "sni": 41, "alterId": 1, "encryption": 173, "xhttp-opts": 13, "security": 11, "headerType": 7, "ech-opts": 9, "allowInsecure": 4, "fp": 4, "ech": 2, "insecure": 4, "http-opts": 5, "network": 3, "alpn": 11}`
- 强制改写字段：`{"skip-cert-verify": 2117}`

## 四、性能

### 延迟（实测）

- 样本：502
- 最小 / 中位 / 最大：3 / 96 / 1100 ms

| 区间 | 数量 |
|---|---|
| <100ms | 287 |
| 100-300ms | 184 |
| 300-800ms | 27 |
| >=800ms | 4 |

### 下载速度（实测）

- 样本：494
- 最小 / 最大：0.04 / 14.6 Mbps

| 区间 | 数量 |
|---|---|
| <0.5 | 99 |
| 0.5-2 | 251 |
| 2-5 | 43 |
| >=5 | 101 |

## 五、协议分布

| 协议 | 数量 |
|---|---|
| vmess | 182 |
| ss | 179 |
| vless | 67 |
| socks5 | 56 |
| http | 12 |
| trojan | 2 |

## 六、订阅发布

| 文件 | 节点数 | 状态 |
|---|---|---|
| `mobile.yaml` | 498 | ✅ |
| `desktop.yaml` | 498 | ✅ |
| `fast.yaml` | 355 | ✅ |
| `stable.yaml` | 480 | ✅ |
| `mobile-compat.yaml` | 431 | ✅ |
| `desktop-compat.yaml` | 431 | ✅ |

---

**说明**：以上数据全部来自本次真实运行。「TCP 可达」仅表示端口能连上，不代表代理可用；「握手成功」「代理请求成功」「测速成功」才是真实可用性的分级证据。
