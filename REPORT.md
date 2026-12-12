# REPORT

> 生成时间：2026-12-12T07:13:42Z  
> 运行 ID：`48944961562`  
> Commit：`71926a5c`  
> 耗时：552.4 秒

## 一、来源

- 启用来源：9 个
- 成功：9 个
- 失败：0 个

| 源 | 状态 | 抓取 | 错误 |
|---|---|---|---|
| ruk1ng001 | ✅ | 320 | — |
| ermaozi | ✅ | 274 | — |
| pawdroid | ✅ | 0 | — |
| anaer | ✅ | 1795 | — |
| barabama | ✅ | 360 | — |
| w1770946466 | ✅ | 188 | — |
| mahdibland | ✅ | 123 | — |
| peasoft | ✅ | 30 | — |
| ripaojiedian | ✅ | 12 | — |

## 二、漏斗

| 阶段 | 数量 | 占候选 |
|---|---|---|
| 候选池 | 3102 | 100% |
| 解析成功 | 3102 | 100% |
| 去重后 | 3102 | 100% |
| 安全通过 | 2718 | 88% |
| TCP 可达 | 696 | 26% |
| 握手成功 | 219 | 8% |
| 代理请求成功 | 217 | 8% |
| 测速成功 | 211 | 8% |

## 三、安全

- 拒绝：384 个

| 拒绝码 | 数量 |
|---|---|
| `dns_unresolved` | 306 |
| `ip_literal_sni` | 49 |
| `denied_ip:loopback` | 11 |
| `protocol_not_allowed` | 10 |
| `invalid_domain` | 8 |

- 丢弃未知字段：`{"x-toolall-mihomo": 147, "encryption": 140, "http-opts": 8, "sub_tag": 112, "delay": 3, "tls": 93, "sni": 5, "country": 2, "client-fingerprint": 1, "auth": 3, "xhttp-opts": 60, "security": 11, "headerType": 7, "ech-opts": 9, "servername": 23, "allowInsecure": 4, "fp": 4, "ech": 2, "insecure": 4, "network": 3, "skip-cert-verify": 17, "alpn": 1}`
- 强制改写字段：`{"skip-cert-verify": 1573}`

## 四、性能

### 延迟（实测）

- 样本：219
- 最小 / 中位 / 最大：12 / 103 / 1539 ms

| 区间 | 数量 |
|---|---|
| <100ms | 90 |
| 100-300ms | 101 |
| 300-800ms | 25 |
| >=800ms | 3 |

### 下载速度（实测）

- 样本：211
- 最小 / 最大：0.07 / 6.61 Mbps

| 区间 | 数量 |
|---|---|
| <0.5 | 65 |
| 0.5-2 | 102 |
| 2-5 | 20 |
| >=5 | 24 |

## 五、协议分布

| 协议 | 数量 |
|---|---|
| ss | 67 |
| vless | 58 |
| http | 56 |
| socks5 | 23 |
| vmess | 11 |
| anytls | 1 |
| trojan | 1 |

## 六、订阅发布

| 文件 | 节点数 | 状态 |
|---|---|---|
| `mobile.yaml` | 217 | ✅ |
| `desktop.yaml` | 217 | ✅ |
| `fast.yaml` | 128 | ✅ |
| `stable.yaml` | 200 | ✅ |
| `mobile-compat.yaml` | 158 | ✅ |
| `desktop-compat.yaml` | 158 | ✅ |

---

**说明**：以上数据全部来自本次真实运行。「TCP 可达」仅表示端口能连上，不代表代理可用；「握手成功」「代理请求成功」「测速成功」才是真实可用性的分级证据。
