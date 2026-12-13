# REPORT

> 生成时间：2026-12-13T19:03:19Z  
> 运行 ID：`49149223953`  
> Commit：`9469c5e8`  
> 耗时：831.4 秒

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
| 安全通过 | 3421 | 95% |
| TCP 可达 | 695 | 20% |
| 握手成功 | 234 | 7% |
| 代理请求成功 | 227 | 7% |
| 测速成功 | 219 | 6% |

## 三、安全

- 拒绝：190 个

| 拒绝码 | 数量 |
|---|---|
| `dns_unresolved` | 118 |
| `ip_literal_sni` | 51 |
| `denied_ip:loopback` | 10 |
| `invalid_domain` | 6 |
| `protocol_not_allowed` | 5 |

- 丢弃未知字段：`{"x-toolall-mihomo": 154, "servername": 27, "tls": 89, "sub_tag": 103, "request-timeout": 1, "alpn": 2, "skip-cert-verify": 16, "encryption": 146, "http-opts": 7, "country": 2, "auth": 10, "xhttp-opts": 49, "security": 11, "headerType": 7, "ech-opts": 9, "allowInsecure": 4, "fp": 4, "ech": 2, "insecure": 4, "network": 1, "sni": 5}`
- 强制改写字段：`{"skip-cert-verify": 2020}`

## 四、性能

### 延迟（实测）

- 样本：234
- 最小 / 中位 / 最大：13 / 158 / 1609 ms

| 区间 | 数量 |
|---|---|
| <100ms | 36 |
| 100-300ms | 150 |
| 300-800ms | 39 |
| >=800ms | 9 |

### 下载速度（实测）

- 样本：219
- 最小 / 最大：0.08 / 7.34 Mbps

| 区间 | 数量 |
|---|---|
| <0.5 | 85 |
| 0.5-2 | 107 |
| 2-5 | 24 |
| >=5 | 3 |

## 五、协议分布

| 协议 | 数量 |
|---|---|
| ss | 79 |
| vless | 66 |
| http | 41 |
| socks5 | 28 |
| vmess | 6 |
| anytls | 5 |
| trojan | 2 |

## 六、订阅发布

| 文件 | 节点数 | 状态 |
|---|---|---|
| `mobile.yaml` | 227 | ✅ |
| `desktop.yaml` | 227 | ✅ |
| `fast.yaml` | 74 | ✅ |
| `stable.yaml` | 193 | ✅ |
| `mobile-compat.yaml` | 156 | ✅ |
| `desktop-compat.yaml` | 156 | ✅ |

---

**说明**：以上数据全部来自本次真实运行。「TCP 可达」仅表示端口能连上，不代表代理可用；「握手成功」「代理请求成功」「测速成功」才是真实可用性的分级证据。
