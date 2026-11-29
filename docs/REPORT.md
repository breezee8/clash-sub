# REPORT

> 生成时间：2026-11-29T11:32:44Z  
> 运行 ID：`local`  
> Commit：`unknown`  
> 耗时：312.4 秒

## 一、来源

- 启用来源：10 个
- 成功：9 个
- 失败：1 个

| 源 | 状态 | 抓取 | 错误 |
|---|---|---|---|
| ruk1ng001 | ✅ | 47 | — |
| ermaozi | ✅ | 344 | — |
| pawdroid | ✅ | 0 | — |
| anaer | ✅ | 1795 | — |
| barabama | ✅ | 722 | — |
| w1770946466 | ✅ | 185 | — |
| mahdibland | ✅ | 79 | — |
| peasoft | ✅ | 1 | — |
| ripaojiedian | ✅ | 14 | — |
| freefq | ❌ | 0 | yaml_not_mapping |

## 二、漏斗

| 阶段 | 数量 | 占候选 |
|---|---|---|
| 候选池 | 3187 | 100% |
| 解析成功 | 3187 | 100% |
| 去重后 | 3187 | 100% |
| 安全通过 | 1615 | 51% |
| TCP 可达 | 453 | 28% |
| 握手成功 | 38 | 2% |
| 代理请求成功 | 38 | 2% |
| 测速成功 | 38 | 2% |

## 三、安全

- 拒绝：1572 个

| 拒绝码 | 数量 |
|---|---|
| `protocol_not_allowed` | 1398 |
| `dns_unresolved` | 127 |
| `ip_literal_sni` | 33 |
| `denied_ip:loopback` | 10 |
| `invalid_domain` | 3 |
| `ss_plugin_present` | 1 |

- 丢弃未知字段：`{"x-toolall-mihomo": 23, "sni": 6, "servername": 12, "allowInsecure": 2, "fp": 2, "security": 2, "ech": 2, "insecure": 2, "xudp": 34, "packet-encoding": 34, "network": 3, "skip-cert-verify": 94, "tls": 102, "sub_tag": 334, "alpn": 5, "country": 1, "delay": 1}`
- 强制改写字段：`{"skip-cert-verify": 1442}`

## 四、性能

### 延迟（实测）

- 样本：38
- 最小 / 中位 / 最大：82 / 256 / 1024 ms

| 区间 | 数量 |
|---|---|
| <100ms | 2 |
| 100-300ms | 25 |
| 300-800ms | 10 |
| >=800ms | 1 |

### 下载速度（实测）

- 样本：38
- 最小 / 最大：3.52 / 12.28 Mbps

| 区间 | 数量 |
|---|---|
| <0.5 | 0 |
| 0.5-2 | 0 |
| 2-5 | 1 |
| >=5 | 37 |

## 五、协议分布

| 协议 | 数量 |
|---|---|
| socks5 | 13 |
| http | 13 |
| ss | 7 |
| vmess | 5 |

## 六、订阅发布

| 文件 | 节点数 | 状态 |
|---|---|---|
| `mobile.yaml` | 38 | ✅ |
| `desktop.yaml` | 38 | ✅ |
| `mobile-compat.yaml` | 38 | ✅ |
| `desktop-compat.yaml` | 38 | ✅ |
| `fast.yaml` | 27 | ✅ |
| `stable.yaml` | 38 | ✅ |

---

**说明**：以上数据全部来自本次真实运行。「TCP 可达」仅表示端口能连上，不代表代理可用；「握手成功」「代理请求成功」「测速成功」才是真实可用性的分级证据。
