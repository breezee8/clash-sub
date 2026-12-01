# REPORT

> 生成时间：2026-12-01T19:45:04Z  
> 运行 ID：`46728464254`  
> Commit：`c8f1be30`  
> 耗时：430.8 秒

## 一、来源

- 启用来源：9 个
- 成功：9 个
- 失败：0 个

| 源 | 状态 | 抓取 | 错误 |
|---|---|---|---|
| ruk1ng001 | ✅ | 50 | — |
| ermaozi | ✅ | 365 | — |
| pawdroid | ✅ | 0 | — |
| anaer | ✅ | 2073 | — |
| barabama | ✅ | 708 | — |
| w1770946466 | ✅ | 185 | — |
| mahdibland | ✅ | 84 | — |
| peasoft | ✅ | 0 | — |
| ripaojiedian | ✅ | 13 | — |

## 二、漏斗

| 阶段 | 数量 | 占候选 |
|---|---|---|
| 候选池 | 3478 | 100% |
| 解析成功 | 3478 | 100% |
| 去重后 | 3478 | 100% |
| 安全通过 | 3274 | 94% |
| TCP 可达 | 696 | 21% |
| 握手成功 | 150 | 5% |
| 代理请求成功 | 146 | 4% |
| 测速成功 | 144 | 4% |

## 三、安全

- 拒绝：204 个

| 拒绝码 | 数量 |
|---|---|
| `dns_unresolved` | 120 |
| `ip_literal_sni` | 60 |
| `denied_ip:loopback` | 10 |
| `protocol_not_allowed` | 8 |
| `invalid_domain` | 3 |
| `dns_points_to_denied:private` | 2 |
| `ss_plugin_present` | 1 |

- 丢弃未知字段：`{"x-toolall-mihomo": 24, "skip-cert-verify": 94, "tls": 176, "servername": 17, "sni": 5, "encryption": 142, "xhttp-opts": 41, "auth": 5, "http-opts": 7, "alpn": 8, "security": 11, "headerType": 7, "ech-opts": 9, "allowInsecure": 4, "fp": 4, "ech": 2, "insecure": 4, "network": 1, "sub_tag": 361, "country": 1, "delay": 1}`
- 强制改写字段：`{"skip-cert-verify": 2188}`

## 四、性能

### 延迟（实测）

- 样本：150
- 最小 / 中位 / 最大：33 / 147 / 982 ms

| 区间 | 数量 |
|---|---|
| <100ms | 23 |
| 100-300ms | 97 |
| 300-800ms | 29 |
| >=800ms | 1 |

### 下载速度（实测）

- 样本：144
- 最小 / 最大：0.06 / 4.64 Mbps

| 区间 | 数量 |
|---|---|
| <0.5 | 51 |
| 0.5-2 | 82 |
| 2-5 | 11 |
| >=5 | 0 |

## 五、协议分布

| 协议 | 数量 |
|---|---|
| ss | 63 |
| vless | 47 |
| vmess | 24 |
| socks5 | 9 |
| http | 3 |

## 六、订阅发布

| 文件 | 节点数 | 状态 |
|---|---|---|
| `mobile.yaml` | 146 | ✅ |
| `desktop.yaml` | 146 | ✅ |
| `fast.yaml` | 58 | ✅ |
| `stable.yaml` | 120 | ✅ |
| `mobile-compat.yaml` | 99 | ✅ |
| `desktop-compat.yaml` | 99 | ✅ |

---

**说明**：以上数据全部来自本次真实运行。「TCP 可达」仅表示端口能连上，不代表代理可用；「握手成功」「代理请求成功」「测速成功」才是真实可用性的分级证据。
