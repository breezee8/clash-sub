# REPORT

> 生成时间：2026-12-12T01:04:44Z  
> 运行 ID：`48909280459`  
> Commit：`0ba20c8f`  
> 耗时：539.7 秒

## 一、来源

- 启用来源：9 个
- 成功：9 个
- 失败：0 个

| 源 | 状态 | 抓取 | 错误 |
|---|---|---|---|
| ruk1ng001 | ✅ | 320 | — |
| ermaozi | ✅ | 274 | — |
| pawdroid | ✅ | 0 | — |
| anaer | ✅ | 2320 | — |
| barabama | ✅ | 360 | — |
| w1770946466 | ✅ | 188 | — |
| mahdibland | ✅ | 100 | — |
| peasoft | ✅ | 0 | — |
| ripaojiedian | ✅ | 12 | — |

## 二、漏斗

| 阶段 | 数量 | 占候选 |
|---|---|---|
| 候选池 | 3574 | 100% |
| 解析成功 | 3574 | 100% |
| 去重后 | 3574 | 100% |
| 安全通过 | 3372 | 94% |
| TCP 可达 | 698 | 21% |
| 握手成功 | 266 | 8% |
| 代理请求成功 | 265 | 8% |
| 测速成功 | 260 | 8% |

## 三、安全

- 拒绝：202 个

| 拒绝码 | 数量 |
|---|---|
| `dns_unresolved` | 116 |
| `ip_literal_sni` | 60 |
| `protocol_not_allowed` | 10 |
| `denied_ip:loopback` | 10 |
| `invalid_domain` | 6 |

- 丢弃未知字段：`{"x-toolall-mihomo": 147, "encryption": 139, "http-opts": 8, "sub_tag": 112, "delay": 3, "tls": 93, "sni": 5, "country": 2, "client-fingerprint": 1, "auth": 3, "xhttp-opts": 60, "security": 11, "headerType": 7, "ech-opts": 9, "servername": 23, "allowInsecure": 4, "fp": 4, "ech": 2, "insecure": 4, "network": 1, "skip-cert-verify": 15, "alpn": 1}`
- 强制改写字段：`{"skip-cert-verify": 1990}`

## 四、性能

### 延迟（实测）

- 样本：266
- 最小 / 中位 / 最大：12 / 106 / 782 ms

| 区间 | 数量 |
|---|---|
| <100ms | 109 |
| 100-300ms | 128 |
| 300-800ms | 29 |
| >=800ms | 0 |

### 下载速度（实测）

- 样本：260
- 最小 / 最大：0.05 / 6.81 Mbps

| 区间 | 数量 |
|---|---|
| <0.5 | 66 |
| 0.5-2 | 141 |
| 2-5 | 46 |
| >=5 | 7 |

## 五、协议分布

| 协议 | 数量 |
|---|---|
| vless | 94 |
| ss | 70 |
| http | 55 |
| socks5 | 24 |
| vmess | 17 |
| trojan | 4 |
| anytls | 1 |

## 六、订阅发布

| 文件 | 节点数 | 状态 |
|---|---|---|
| `mobile.yaml` | 265 | ✅ |
| `desktop.yaml` | 265 | ✅ |
| `fast.yaml` | 160 | ✅ |
| `stable.yaml` | 252 | ✅ |
| `mobile-compat.yaml` | 170 | ✅ |
| `desktop-compat.yaml` | 170 | ✅ |

---

**说明**：以上数据全部来自本次真实运行。「TCP 可达」仅表示端口能连上，不代表代理可用；「握手成功」「代理请求成功」「测速成功」才是真实可用性的分级证据。
