# REPORT

> 生成时间：2026-11-30T18:56:36Z  
> 运行 ID：`46488437752`  
> Commit：`89e922f4`  
> 耗时：439.3 秒

## 一、来源

- 启用来源：9 个
- 成功：9 个
- 失败：0 个

| 源 | 状态 | 抓取 | 错误 |
|---|---|---|---|
| ruk1ng001 | ✅ | 43 | — |
| ermaozi | ✅ | 345 | — |
| pawdroid | ✅ | 1 | — |
| anaer | ✅ | 2069 | — |
| barabama | ✅ | 710 | — |
| w1770946466 | ✅ | 185 | — |
| mahdibland | ✅ | 77 | — |
| peasoft | ✅ | 2 | — |
| ripaojiedian | ✅ | 13 | — |

## 二、漏斗

| 阶段 | 数量 | 占候选 |
|---|---|---|
| 候选池 | 3445 | 100% |
| 解析成功 | 3445 | 100% |
| 去重后 | 3445 | 100% |
| 安全通过 | 3240 | 94% |
| TCP 可达 | 698 | 22% |
| 握手成功 | 131 | 4% |
| 代理请求成功 | 131 | 4% |
| 测速成功 | 129 | 4% |

## 三、安全

- 拒绝：205 个

| 拒绝码 | 数量 |
|---|---|
| `dns_unresolved` | 120 |
| `ip_literal_sni` | 59 |
| `protocol_not_allowed` | 10 |
| `denied_ip:loopback` | 10 |
| `invalid_domain` | 3 |
| `dns_points_to_denied:private` | 2 |
| `ss_plugin_present` | 1 |

- 丢弃未知字段：`{"x-toolall-mihomo": 19, "tls": 164, "servername": 20, "sni": 6, "skip-cert-verify": 94, "encryption": 140, "xhttp-opts": 54, "auth": 1, "alpn": 6, "http-opts": 7, "security": 11, "headerType": 7, "ech-opts": 9, "allowInsecure": 4, "fp": 4, "ech": 2, "insecure": 4, "network": 1, "sub_tag": 361, "country": 1, "delay": 1}`
- 强制改写字段：`{"skip-cert-verify": 2149}`

## 四、性能

### 延迟（实测）

- 样本：131
- 最小 / 中位 / 最大：10 / 139 / 2878 ms

| 区间 | 数量 |
|---|---|
| <100ms | 39 |
| 100-300ms | 76 |
| 300-800ms | 11 |
| >=800ms | 5 |

### 下载速度（实测）

- 样本：129
- 最小 / 最大：0.04 / 13.61 Mbps

| 区间 | 数量 |
|---|---|
| <0.5 | 32 |
| 0.5-2 | 87 |
| 2-5 | 8 |
| >=5 | 2 |

## 五、协议分布

| 协议 | 数量 |
|---|---|
| ss | 60 |
| vless | 32 |
| vmess | 28 |
| http | 5 |
| socks5 | 5 |
| anytls | 1 |

## 六、订阅发布

| 文件 | 节点数 | 状态 |
|---|---|---|
| `mobile.yaml` | 131 | ✅ |
| `desktop.yaml` | 131 | ✅ |
| `fast.yaml` | 63 | ✅ |
| `stable.yaml` | 118 | ✅ |
| `mobile-compat.yaml` | 98 | ✅ |
| `desktop-compat.yaml` | 98 | ✅ |

---

**说明**：以上数据全部来自本次真实运行。「TCP 可达」仅表示端口能连上，不代表代理可用；「握手成功」「代理请求成功」「测速成功」才是真实可用性的分级证据。
