# REPORT

> 生成时间：2026-12-05T06:55:58Z  
> 运行 ID：`47490834619`  
> Commit：`d3684ff2`  
> 耗时：438.7 秒

## 一、来源

- 启用来源：9 个
- 成功：9 个
- 失败：0 个

| 源 | 状态 | 抓取 | 错误 |
|---|---|---|---|
| ruk1ng001 | ✅ | 36 | — |
| ermaozi | ✅ | 338 | — |
| pawdroid | ✅ | 0 | — |
| anaer | ✅ | 2057 | — |
| barabama | ✅ | 306 | — |
| w1770946466 | ✅ | 188 | — |
| mahdibland | ✅ | 113 | — |
| peasoft | ✅ | 11 | — |
| ripaojiedian | ✅ | 17 | — |

## 二、漏斗

| 阶段 | 数量 | 占候选 |
|---|---|---|
| 候选池 | 3066 | 100% |
| 解析成功 | 3066 | 100% |
| 去重后 | 3066 | 100% |
| 安全通过 | 2892 | 94% |
| TCP 可达 | 698 | 24% |
| 握手成功 | 147 | 5% |
| 代理请求成功 | 144 | 5% |
| 测速成功 | 144 | 5% |

## 三、安全

- 拒绝：174 个

| 拒绝码 | 数量 |
|---|---|
| `dns_unresolved` | 113 |
| `ip_literal_sni` | 33 |
| `protocol_not_allowed` | 12 |
| `denied_ip:loopback` | 10 |
| `invalid_domain` | 3 |
| `dns_points_to_denied:private` | 2 |
| `ss_plugin_present` | 1 |

- 丢弃未知字段：`{"x-toolall-mihomo": 13, "tls": 70, "servername": 22, "sni": 6, "skip-cert-verify": 9, "client-fingerprint": 1, "encryption": 136, "xhttp-opts": 31, "alpn": 10, "auth": 7, "security": 11, "headerType": 7, "ech-opts": 9, "allowInsecure": 4, "fp": 4, "ech": 2, "insecure": 4, "http-opts": 6, "network": 1, "sub_tag": 54}`
- 强制改写字段：`{"skip-cert-verify": 1810}`

## 四、性能

### 延迟（实测）

- 样本：147
- 最小 / 中位 / 最大：23 / 162 / 1447 ms

| 区间 | 数量 |
|---|---|
| <100ms | 35 |
| 100-300ms | 87 |
| 300-800ms | 22 |
| >=800ms | 3 |

### 下载速度（实测）

- 样本：144
- 最小 / 最大：0.05 / 4.88 Mbps

| 区间 | 数量 |
|---|---|
| <0.5 | 44 |
| 0.5-2 | 80 |
| 2-5 | 20 |
| >=5 | 0 |

## 五、协议分布

| 协议 | 数量 |
|---|---|
| ss | 62 |
| vless | 41 |
| vmess | 24 |
| socks5 | 13 |
| http | 4 |

## 六、订阅发布

| 文件 | 节点数 | 状态 |
|---|---|---|
| `mobile.yaml` | 144 | ✅ |
| `desktop.yaml` | 144 | ✅ |
| `fast.yaml` | 42 | ✅ |
| `stable.yaml` | 128 | ✅ |
| `mobile-compat.yaml` | 103 | ✅ |
| `desktop-compat.yaml` | 103 | ✅ |

---

**说明**：以上数据全部来自本次真实运行。「TCP 可达」仅表示端口能连上，不代表代理可用；「握手成功」「代理请求成功」「测速成功」才是真实可用性的分级证据。
