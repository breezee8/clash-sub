# REPORT

> 生成时间：2026-12-02T08:04:22Z  
> 运行 ID：`46836956606`  
> Commit：`5d7c97a7`  
> 耗时：410.1 秒

## 一、来源

- 启用来源：9 个
- 成功：9 个
- 失败：0 个

| 源 | 状态 | 抓取 | 错误 |
|---|---|---|---|
| ruk1ng001 | ✅ | 41 | — |
| ermaozi | ✅ | 375 | — |
| pawdroid | ✅ | 0 | — |
| anaer | ✅ | 2115 | — |
| barabama | ✅ | 716 | — |
| w1770946466 | ✅ | 185 | — |
| mahdibland | ✅ | 77 | — |
| peasoft | ✅ | 4 | — |
| ripaojiedian | ✅ | 15 | — |

## 二、漏斗

| 阶段 | 数量 | 占候选 |
|---|---|---|
| 候选池 | 3528 | 100% |
| 解析成功 | 3528 | 100% |
| 去重后 | 3528 | 100% |
| 安全通过 | 3323 | 94% |
| TCP 可达 | 698 | 21% |
| 握手成功 | 136 | 4% |
| 代理请求成功 | 136 | 4% |
| 测速成功 | 135 | 4% |

## 三、安全

- 拒绝：205 个

| 拒绝码 | 数量 |
|---|---|
| `dns_unresolved` | 122 |
| `ip_literal_sni` | 60 |
| `denied_ip:loopback` | 10 |
| `protocol_not_allowed` | 7 |
| `invalid_domain` | 3 |
| `dns_points_to_denied:private` | 2 |
| `ss_plugin_present` | 1 |

- 丢弃未知字段：`{"x-toolall-mihomo": 23, "skip-cert-verify": 96, "tls": 178, "servername": 17, "sni": 5, "encryption": 146, "xhttp-opts": 48, "auth": 3, "http-opts": 7, "alpn": 7, "security": 11, "headerType": 7, "ech-opts": 9, "allowInsecure": 4, "fp": 4, "ech": 2, "insecure": 4, "network": 1, "sub_tag": 366, "country": 1, "delay": 1}`
- 强制改写字段：`{"skip-cert-verify": 2215}`

## 四、性能

### 延迟（实测）

- 样本：136
- 最小 / 中位 / 最大：5 / 148 / 2279 ms

| 区间 | 数量 |
|---|---|
| <100ms | 29 |
| 100-300ms | 93 |
| 300-800ms | 10 |
| >=800ms | 4 |

### 下载速度（实测）

- 样本：135
- 最小 / 最大：0.06 / 7.68 Mbps

| 区间 | 数量 |
|---|---|
| <0.5 | 28 |
| 0.5-2 | 87 |
| 2-5 | 12 |
| >=5 | 8 |

## 五、协议分布

| 协议 | 数量 |
|---|---|
| ss | 66 |
| vmess | 30 |
| vless | 29 |
| socks5 | 8 |
| http | 3 |

## 六、订阅发布

| 文件 | 节点数 | 状态 |
|---|---|---|
| `mobile.yaml` | 136 | ✅ |
| `desktop.yaml` | 136 | ✅ |
| `fast.yaml` | 47 | ✅ |
| `stable.yaml` | 126 | ✅ |
| `mobile-compat.yaml` | 107 | ✅ |
| `desktop-compat.yaml` | 107 | ✅ |

---

**说明**：以上数据全部来自本次真实运行。「TCP 可达」仅表示端口能连上，不代表代理可用；「握手成功」「代理请求成功」「测速成功」才是真实可用性的分级证据。
