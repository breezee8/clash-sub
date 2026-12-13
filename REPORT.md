# REPORT

> 生成时间：2026-12-13T13:07:11Z  
> 运行 ID：`49111799401`  
> Commit：`18e02758`  
> 耗时：925.1 秒

## 一、来源

- 启用来源：9 个
- 成功：9 个
- 失败：0 个

| 源 | 状态 | 抓取 | 错误 |
|---|---|---|---|
| ruk1ng001 | ✅ | 301 | — |
| ermaozi | ✅ | 280 | — |
| pawdroid | ✅ | 0 | — |
| anaer | ✅ | 2370 | — |
| barabama | ✅ | 360 | — |
| w1770946466 | ✅ | 188 | — |
| mahdibland | ✅ | 100 | — |
| peasoft | ✅ | 0 | — |
| ripaojiedian | ✅ | 12 | — |

## 二、漏斗

| 阶段 | 数量 | 占候选 |
|---|---|---|
| 候选池 | 3611 | 100% |
| 解析成功 | 3611 | 100% |
| 去重后 | 3611 | 100% |
| 安全通过 | 3425 | 95% |
| TCP 可达 | 696 | 20% |
| 握手成功 | 242 | 7% |
| 代理请求成功 | 234 | 7% |
| 测速成功 | 227 | 7% |

## 三、安全

- 拒绝：186 个

| 拒绝码 | 数量 |
|---|---|
| `dns_unresolved` | 114 |
| `ip_literal_sni` | 51 |
| `denied_ip:loopback` | 10 |
| `invalid_domain` | 6 |
| `protocol_not_allowed` | 5 |

- 丢弃未知字段：`{"x-toolall-mihomo": 154, "servername": 27, "tls": 89, "sub_tag": 103, "request-timeout": 1, "alpn": 2, "skip-cert-verify": 16, "encryption": 146, "http-opts": 7, "country": 2, "auth": 10, "xhttp-opts": 49, "security": 11, "headerType": 7, "ech-opts": 9, "allowInsecure": 4, "fp": 4, "ech": 2, "insecure": 4, "network": 1, "sni": 5}`
- 强制改写字段：`{"skip-cert-verify": 2023}`

## 四、性能

### 延迟（实测）

- 样本：242
- 最小 / 中位 / 最大：24 / 162 / 3750 ms

| 区间 | 数量 |
|---|---|
| <100ms | 35 |
| 100-300ms | 150 |
| 300-800ms | 49 |
| >=800ms | 8 |

### 下载速度（实测）

- 样本：227
- 最小 / 最大：0.04 / 2.86 Mbps

| 区间 | 数量 |
|---|---|
| <0.5 | 102 |
| 0.5-2 | 118 |
| 2-5 | 7 |
| >=5 | 0 |

## 五、协议分布

| 协议 | 数量 |
|---|---|
| ss | 77 |
| vless | 72 |
| http | 43 |
| socks5 | 28 |
| vmess | 7 |
| anytls | 5 |
| trojan | 2 |

## 六、订阅发布

| 文件 | 节点数 | 状态 |
|---|---|---|
| `mobile.yaml` | 234 | ✅ |
| `desktop.yaml` | 234 | ✅ |
| `fast.yaml` | 86 | ✅ |
| `stable.yaml` | 186 | ✅ |
| `mobile-compat.yaml` | 157 | ✅ |
| `desktop-compat.yaml` | 157 | ✅ |

---

**说明**：以上数据全部来自本次真实运行。「TCP 可达」仅表示端口能连上，不代表代理可用；「握手成功」「代理请求成功」「测速成功」才是真实可用性的分级证据。
