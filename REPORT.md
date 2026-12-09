# REPORT

> 生成时间：2026-12-09T07:33:48Z  
> 运行 ID：`48251655276`  
> Commit：`36e80741`  
> 耗时：584.2 秒

## 一、来源

- 启用来源：9 个
- 成功：9 个
- 失败：0 个

| 源 | 状态 | 抓取 | 错误 |
|---|---|---|---|
| ruk1ng001 | ✅ | 372 | — |
| ermaozi | ✅ | 316 | — |
| pawdroid | ✅ | 0 | — |
| anaer | ✅ | 1795 | — |
| barabama | ✅ | 351 | — |
| w1770946466 | ✅ | 188 | — |
| mahdibland | ✅ | 124 | — |
| peasoft | ✅ | 0 | — |
| ripaojiedian | ✅ | 11 | — |

## 二、漏斗

| 阶段 | 数量 | 占候选 |
|---|---|---|
| 候选池 | 3157 | 100% |
| 解析成功 | 3157 | 100% |
| 去重后 | 3157 | 100% |
| 安全通过 | 2762 | 87% |
| TCP 可达 | 699 | 25% |
| 握手成功 | 309 | 11% |
| 代理请求成功 | 305 | 11% |
| 测速成功 | 303 | 11% |

## 三、安全

- 拒绝：395 个

| 拒绝码 | 数量 |
|---|---|
| `dns_unresolved` | 308 |
| `ip_literal_sni` | 46 |
| `protocol_not_allowed` | 22 |
| `denied_ip:loopback` | 11 |
| `invalid_domain` | 8 |

- 丢弃未知字段：`{"servername": 27, "tls": 96, "username": 3, "x-toolall-mihomo": 157, "encryption": 149, "sub_tag": 102, "sni": 4, "skip-cert-verify": 21, "auth": 4, "country": 4, "delay": 1, "http-opts": 7, "xhttp-opts": 71, "alpn": 2, "security": 11, "headerType": 7, "ech-opts": 9, "allowInsecure": 4, "fp": 4, "ech": 2, "insecure": 4, "network": 3}`
- 强制改写字段：`{"skip-cert-verify": 1634}`

## 四、性能

### 延迟（实测）

- 样本：309
- 最小 / 中位 / 最大：9 / 132 / 2619 ms

| 区间 | 数量 |
|---|---|
| <100ms | 100 |
| 100-300ms | 168 |
| 300-800ms | 31 |
| >=800ms | 10 |

### 下载速度（实测）

- 样本：303
- 最小 / 最大：0.04 / 7.29 Mbps

| 区间 | 数量 |
|---|---|
| <0.5 | 90 |
| 0.5-2 | 134 |
| 2-5 | 76 |
| >=5 | 3 |

## 五、协议分布

| 协议 | 数量 |
|---|---|
| http | 104 |
| vless | 80 |
| ss | 60 |
| socks5 | 34 |
| vmess | 22 |
| anytls | 4 |
| trojan | 1 |

## 六、订阅发布

| 文件 | 节点数 | 状态 |
|---|---|---|
| `mobile.yaml` | 305 | ✅ |
| `desktop.yaml` | 305 | ✅ |
| `fast.yaml` | 155 | ✅ |
| `stable.yaml` | 267 | ✅ |
| `mobile-compat.yaml` | 221 | ✅ |
| `desktop-compat.yaml` | 221 | ✅ |

---

**说明**：以上数据全部来自本次真实运行。「TCP 可达」仅表示端口能连上，不代表代理可用；「握手成功」「代理请求成功」「测速成功」才是真实可用性的分级证据。
