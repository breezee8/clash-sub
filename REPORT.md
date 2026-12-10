# REPORT

> 生成时间：2026-12-10T07:36:00Z  
> 运行 ID：`48495744045`  
> Commit：`482be3ea`  
> 耗时：526.4 秒

## 一、来源

- 启用来源：9 个
- 成功：9 个
- 失败：0 个

| 源 | 状态 | 抓取 | 错误 |
|---|---|---|---|
| ruk1ng001 | ✅ | 344 | — |
| ermaozi | ✅ | 280 | — |
| pawdroid | ✅ | 0 | — |
| anaer | ✅ | 2303 | — |
| barabama | ✅ | 356 | — |
| w1770946466 | ✅ | 188 | — |
| mahdibland | ✅ | 84 | — |
| peasoft | ✅ | 3 | — |
| ripaojiedian | ✅ | 14 | — |

## 二、漏斗

| 阶段 | 数量 | 占候选 |
|---|---|---|
| 候选池 | 3572 | 100% |
| 解析成功 | 3572 | 100% |
| 去重后 | 3572 | 100% |
| 安全通过 | 3384 | 95% |
| TCP 可达 | 696 | 21% |
| 握手成功 | 281 | 8% |
| 代理请求成功 | 280 | 8% |
| 测速成功 | 276 | 8% |

## 三、安全

- 拒绝：188 个

| 拒绝码 | 数量 |
|---|---|
| `dns_unresolved` | 115 |
| `ip_literal_sni` | 52 |
| `denied_ip:loopback` | 10 |
| `invalid_domain` | 6 |
| `protocol_not_allowed` | 5 |

- 丢弃未知字段：`{"x-toolall-mihomo": 155, "skip-cert-verify": 18, "tls": 95, "sub_tag": 101, "country": 3, "http-opts": 6, "delay": 1, "sni": 6, "auth": 6, "encryption": 141, "xhttp-opts": 68, "security": 11, "headerType": 7, "ech-opts": 9, "servername": 23, "allowInsecure": 4, "fp": 4, "ech": 2, "insecure": 4, "network": 1, "alpn": 1}`
- 强制改写字段：`{"skip-cert-verify": 2052}`

## 四、性能

### 延迟（实测）

- 样本：281
- 最小 / 中位 / 最大：11 / 103 / 1338 ms

| 区间 | 数量 |
|---|---|
| <100ms | 128 |
| 100-300ms | 118 |
| 300-800ms | 32 |
| >=800ms | 3 |

### 下载速度（实测）

- 样本：276
- 最小 / 最大：0.09 / 7.36 Mbps

| 区间 | 数量 |
|---|---|
| <0.5 | 76 |
| 0.5-2 | 141 |
| 2-5 | 14 |
| >=5 | 45 |

## 五、协议分布

| 协议 | 数量 |
|---|---|
| http | 86 |
| vless | 81 |
| ss | 58 |
| socks5 | 34 |
| vmess | 18 |
| anytls | 2 |
| trojan | 1 |

## 六、订阅发布

| 文件 | 节点数 | 状态 |
|---|---|---|
| `mobile.yaml` | 280 | ✅ |
| `desktop.yaml` | 280 | ✅ |
| `fast.yaml` | 163 | ✅ |
| `stable.yaml` | 255 | ✅ |
| `mobile-compat.yaml` | 197 | ✅ |
| `desktop-compat.yaml` | 197 | ✅ |

---

**说明**：以上数据全部来自本次真实运行。「TCP 可达」仅表示端口能连上，不代表代理可用；「握手成功」「代理请求成功」「测速成功」才是真实可用性的分级证据。
