# REPORT

> 生成时间：2026-11-30T06:07:46Z  
> 运行 ID：`46363450829`  
> Commit：`9439444e`  
> 耗时：373.7 秒

## 一、来源

- 启用来源：9 个
- 成功：9 个
- 失败：0 个

| 源 | 状态 | 抓取 | 错误 |
|---|---|---|---|
| ruk1ng001 | ✅ | 43 | — |
| ermaozi | ✅ | 344 | — |
| pawdroid | ✅ | 1 | — |
| anaer | ✅ | 2068 | — |
| barabama | ✅ | 708 | — |
| w1770946466 | ✅ | 185 | — |
| mahdibland | ✅ | 69 | — |
| peasoft | ✅ | 1 | — |
| ripaojiedian | ✅ | 14 | — |

## 二、漏斗

| 阶段 | 数量 | 占候选 |
|---|---|---|
| 候选池 | 3433 | 100% |
| 解析成功 | 3433 | 100% |
| 去重后 | 3433 | 100% |
| 安全通过 | 3231 | 94% |
| TCP 可达 | 696 | 22% |
| 握手成功 | 156 | 5% |
| 代理请求成功 | 155 | 5% |
| 测速成功 | 155 | 5% |

## 三、安全

- 拒绝：202 个

| 拒绝码 | 数量 |
|---|---|
| `dns_unresolved` | 116 |
| `ip_literal_sni` | 60 |
| `protocol_not_allowed` | 10 |
| `denied_ip:loopback` | 10 |
| `invalid_domain` | 3 |
| `dns_points_to_denied:private` | 2 |
| `ss_plugin_present` | 1 |

- 丢弃未知字段：`{"x-toolall-mihomo": 19, "tls": 163, "servername": 20, "sni": 5, "skip-cert-verify": 93, "auth": 5, "encryption": 141, "http-opts": 7, "xhttp-opts": 52, "security": 11, "headerType": 7, "ech-opts": 9, "allowInsecure": 4, "fp": 4, "ech": 2, "insecure": 4, "network": 1, "sub_tag": 362, "alpn": 5, "country": 1, "delay": 1}`
- 强制改写字段：`{"skip-cert-verify": 2144}`

## 四、性能

### 延迟（实测）

- 样本：156
- 最小 / 中位 / 最大：21 / 143 / 1548 ms

| 区间 | 数量 |
|---|---|
| <100ms | 34 |
| 100-300ms | 109 |
| 300-800ms | 12 |
| >=800ms | 1 |

### 下载速度（实测）

- 样本：155
- 最小 / 最大：0.06 / 5.38 Mbps

| 区间 | 数量 |
|---|---|
| <0.5 | 42 |
| 0.5-2 | 92 |
| 2-5 | 20 |
| >=5 | 1 |

## 五、协议分布

| 协议 | 数量 |
|---|---|
| ss | 65 |
| vless | 52 |
| vmess | 23 |
| socks5 | 7 |
| http | 5 |
| anytls | 2 |
| trojan | 1 |

## 六、订阅发布

| 文件 | 节点数 | 状态 |
|---|---|---|
| `mobile.yaml` | 155 | ✅ |
| `desktop.yaml` | 155 | ✅ |
| `fast.yaml` | 39 | ✅ |
| `stable.yaml` | 144 | ✅ |
| `mobile-compat.yaml` | 101 | ✅ |
| `desktop-compat.yaml` | 101 | ✅ |

---

**说明**：以上数据全部来自本次真实运行。「TCP 可达」仅表示端口能连上，不代表代理可用；「握手成功」「代理请求成功」「测速成功」才是真实可用性的分级证据。
