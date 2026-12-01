# REPORT

> 生成时间：2026-12-01T13:51:10Z  
> 运行 ID：`46659578868`  
> Commit：`8aedac91`  
> 耗时：384.5 秒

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
| TCP 可达 | 694 | 21% |
| 握手成功 | 137 | 4% |
| 代理请求成功 | 134 | 4% |
| 测速成功 | 132 | 4% |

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
- 强制改写字段：`{"skip-cert-verify": 2187}`

## 四、性能

### 延迟（实测）

- 样本：137
- 最小 / 中位 / 最大：14 / 125 / 945 ms

| 区间 | 数量 |
|---|---|
| <100ms | 29 |
| 100-300ms | 99 |
| 300-800ms | 8 |
| >=800ms | 1 |

### 下载速度（实测）

- 样本：132
- 最小 / 最大：0.07 / 7.15 Mbps

| 区间 | 数量 |
|---|---|
| <0.5 | 24 |
| 0.5-2 | 94 |
| 2-5 | 10 |
| >=5 | 4 |

## 五、协议分布

| 协议 | 数量 |
|---|---|
| ss | 62 |
| vless | 39 |
| vmess | 21 |
| socks5 | 9 |
| http | 3 |

## 六、订阅发布

| 文件 | 节点数 | 状态 |
|---|---|---|
| `mobile.yaml` | 134 | ✅ |
| `desktop.yaml` | 134 | ✅ |
| `fast.yaml` | 68 | ✅ |
| `stable.yaml` | 126 | ✅ |
| `mobile-compat.yaml` | 95 | ✅ |
| `desktop-compat.yaml` | 95 | ✅ |

---

**说明**：以上数据全部来自本次真实运行。「TCP 可达」仅表示端口能连上，不代表代理可用；「握手成功」「代理请求成功」「测速成功」才是真实可用性的分级证据。
