# REPORT

> 生成时间：2026-12-08T18:52:37Z  
> 运行 ID：`48133297508`  
> Commit：`38b25d72`  
> 耗时：629.8 秒

## 一、来源

- 启用来源：9 个
- 成功：9 个
- 失败：0 个

| 源 | 状态 | 抓取 | 错误 |
|---|---|---|---|
| ruk1ng001 | ✅ | 34 | — |
| ermaozi | ✅ | 333 | — |
| pawdroid | ✅ | 1 | — |
| anaer | ✅ | 2356 | — |
| barabama | ✅ | 363 | — |
| w1770946466 | ✅ | 188 | — |
| mahdibland | ✅ | 114 | — |
| peasoft | ✅ | 0 | — |
| ripaojiedian | ✅ | 10 | — |

## 二、漏斗

| 阶段 | 数量 | 占候选 |
|---|---|---|
| 候选池 | 3399 | 100% |
| 解析成功 | 3399 | 100% |
| 去重后 | 3399 | 100% |
| 安全通过 | 3221 | 95% |
| TCP 可达 | 696 | 22% |
| 握手成功 | 111 | 3% |
| 代理请求成功 | 110 | 3% |
| 测速成功 | 106 | 3% |

## 三、安全

- 拒绝：178 个

| 拒绝码 | 数量 |
|---|---|
| `dns_unresolved` | 119 |
| `ip_literal_sni` | 41 |
| `denied_ip:loopback` | 10 |
| `invalid_domain` | 6 |
| `protocol_not_allowed` | 2 |

- 丢弃未知字段：`{"x-toolall-mihomo": 11, "skip-cert-verify": 14, "tls": 83, "encryption": 144, "auth": 12, "xhttp-opts": 24, "servername": 24, "security": 11, "headerType": 7, "ech-opts": 9, "allowInsecure": 4, "fp": 4, "ech": 2, "insecure": 4, "http-opts": 4, "network": 1, "sni": 4, "sub_tag": 89, "alpn": 1}`
- 强制改写字段：`{"skip-cert-verify": 1833}`

## 四、性能

### 延迟（实测）

- 样本：111
- 最小 / 中位 / 最大：10 / 163 / 1199 ms

| 区间 | 数量 |
|---|---|
| <100ms | 13 |
| 100-300ms | 83 |
| 300-800ms | 12 |
| >=800ms | 3 |

### 下载速度（实测）

- 样本：106
- 最小 / 最大：0.08 / 5.7 Mbps

| 区间 | 数量 |
|---|---|
| <0.5 | 29 |
| 0.5-2 | 71 |
| 2-5 | 5 |
| >=5 | 1 |

## 五、协议分布

| 协议 | 数量 |
|---|---|
| ss | 53 |
| vless | 30 |
| vmess | 18 |
| socks5 | 3 |
| trojan | 2 |
| http | 2 |
| anytls | 2 |

## 六、订阅发布

| 文件 | 节点数 | 状态 |
|---|---|---|
| `mobile.yaml` | 110 | ✅ |
| `desktop.yaml` | 110 | ✅ |
| `fast.yaml` | 21 | ✅ |
| `stable.yaml` | 101 | ✅ |
| `mobile-compat.yaml` | 78 | ✅ |
| `desktop-compat.yaml` | 78 | ✅ |

---

**说明**：以上数据全部来自本次真实运行。「TCP 可达」仅表示端口能连上，不代表代理可用；「握手成功」「代理请求成功」「测速成功」才是真实可用性的分级证据。
