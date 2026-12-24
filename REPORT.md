# REPORT

> 生成时间：2026-12-24T12:43:41Z  
> 运行 ID：`51585624538`  
> Commit：`87baa66e`  
> 耗时：694.5 秒

## 一、来源

- 启用来源：9 个
- 成功：9 个
- 失败：0 个

| 源 | 状态 | 抓取 | 错误 |
|---|---|---|---|
| ruk1ng001 | ✅ | 329 | — |
| ermaozi | ✅ | 333 | — |
| pawdroid | ✅ | 0 | — |
| anaer | ✅ | 2424 | — |
| barabama | ✅ | 2404 | — |
| w1770946466 | ✅ | 184 | — |
| mahdibland | ✅ | 20 | — |
| peasoft | ✅ | 0 | — |
| ripaojiedian | ✅ | 16 | — |

## 二、漏斗

| 阶段 | 数量 | 占候选 |
|---|---|---|
| 候选池 | 5710 | 100% |
| 解析成功 | 5710 | 100% |
| 去重后 | 5710 | 100% |
| 安全通过 | 5472 | 96% |
| TCP 可达 | 695 | 13% |
| 握手成功 | 309 | 6% |
| 代理请求成功 | 302 | 6% |
| 测速成功 | 295 | 5% |

## 三、安全

- 拒绝：238 个

| 拒绝码 | 数量 |
|---|---|
| `dns_unresolved` | 117 |
| `ip_literal_sni` | 60 |
| `protocol_not_allowed` | 44 |
| `denied_ip:loopback` | 10 |
| `invalid_domain` | 6 |
| `dns_points_to_denied:loopback` | 1 |

- 丢弃未知字段：`{"x-toolall-mihomo": 145, "sub_tag": 2061, "sni": 67, "username": 1, "country": 1, "tls": 98, "xhttp-opts": 46, "auth": 2, "alpn": 21, "encryption": 258, "delay": 2, "security": 11, "headerType": 7, "ech-opts": 9, "servername": 30, "allowInsecure": 4, "fp": 4, "ech": 2, "insecure": 4, "http-opts": 5, "network": 2, "skip-cert-verify": 33}`
- 强制改写字段：`{"skip-cert-verify": 3730}`

## 四、性能

### 延迟（实测）

- 样本：309
- 最小 / 中位 / 最大：12 / 136 / 2447 ms

| 区间 | 数量 |
|---|---|
| <100ms | 48 |
| 100-300ms | 245 |
| 300-800ms | 14 |
| >=800ms | 2 |

### 下载速度（实测）

- 样本：295
- 最小 / 最大：0.04 / 7.73 Mbps

| 区间 | 数量 |
|---|---|
| <0.5 | 82 |
| 0.5-2 | 178 |
| 2-5 | 34 |
| >=5 | 1 |

## 五、协议分布

| 协议 | 数量 |
|---|---|
| ss | 149 |
| socks5 | 59 |
| vless | 40 |
| http | 26 |
| vmess | 26 |
| anytls | 1 |
| trojan | 1 |

## 六、订阅发布

| 文件 | 节点数 | 状态 |
|---|---|---|
| `mobile.yaml` | 302 | ✅ |
| `desktop.yaml` | 302 | ✅ |
| `fast.yaml` | 161 | ✅ |
| `stable.yaml` | 290 | ✅ |
| `mobile-compat.yaml` | 261 | ✅ |
| `desktop-compat.yaml` | 261 | ✅ |

---

**说明**：以上数据全部来自本次真实运行。「TCP 可达」仅表示端口能连上，不代表代理可用；「握手成功」「代理请求成功」「测速成功」才是真实可用性的分级证据。
