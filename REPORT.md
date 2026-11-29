# REPORT

> 生成时间：2026-11-29T12:07:16Z  
> 运行 ID：`local`  
> Commit：`unknown`  
> 耗时：539.8 秒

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
| peasoft | ✅ | 8 | — |
| ripaojiedian | ✅ | 14 | — |
| freefq | ❌ | 0 | yaml_not_mapping |

## 二、漏斗

| 阶段 | 数量 | 占候选 |
|---|---|---|
| 候选池 | 3194 | 100% |
| 解析成功 | 3194 | 100% |
| 去重后 | 3194 | 100% |
| 安全通过 | 2805 | 88% |
| TCP 可达 | 681 | 24% |
| 握手成功 | 42 | 1% |
| 代理请求成功 | 42 | 1% |
| 测速成功 | 42 | 1% |

## 三、安全

- 拒绝：389 个

| 拒绝码 | 数量 |
|---|---|
| `dns_unresolved` | 309 |
| `ip_literal_sni` | 51 |
| `denied_ip:loopback` | 11 |
| `protocol_not_allowed` | 9 |
| `invalid_domain` | 8 |
| `ss_plugin_present` | 1 |

- 丢弃未知字段：`{"x-toolall-mihomo": 29, "tls": 163, "servername": 20, "sni": 6, "auth": 8, "client-fingerprint": 1, "encryption": 144, "xhttp-opts": 26, "security": 11, "headerType": 7, "ech-opts": 9, "allowInsecure": 4, "fp": 4, "ech": 2, "insecure": 4, "http-opts": 6, "network": 3, "skip-cert-verify": 94, "sub_tag": 370, "alpn": 6, "country": 1, "delay": 1}`
- 强制改写字段：`{"skip-cert-verify": 1719}`

## 四、性能

### 延迟（实测）

- 样本：42
- 最小 / 中位 / 最大：84 / 301 / 1746 ms

| 区间 | 数量 |
|---|---|
| <100ms | 2 |
| 100-300ms | 19 |
| 300-800ms | 15 |
| >=800ms | 6 |

### 下载速度（实测）

- 样本：42
- 最小 / 最大：3.65 / 10.8 Mbps

| 区间 | 数量 |
|---|---|
| <0.5 | 0 |
| 0.5-2 | 0 |
| 2-5 | 1 |
| >=5 | 41 |

## 五、协议分布

| 协议 | 数量 |
|---|---|
| vless | 11 |
| ss | 10 |
| socks5 | 8 |
| http | 6 |
| vmess | 4 |
| anytls | 2 |
| hysteria2 | 1 |

## 六、订阅发布

| 文件 | 节点数 | 状态 |
|---|---|---|
| `mobile.yaml` | 42 | ✅ |
| `desktop.yaml` | 42 | ✅ |
| `fast.yaml` | 21 | ✅ |
| `stable.yaml` | 38 | ✅ |
| `mobile-compat.yaml` | 28 | ✅ |
| `desktop-compat.yaml` | 28 | ✅ |

---

**说明**：以上数据全部来自本次真实运行。「TCP 可达」仅表示端口能连上，不代表代理可用；「握手成功」「代理请求成功」「测速成功」才是真实可用性的分级证据。
