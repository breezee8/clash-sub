# REPORT

> 生成时间：2026-12-13T01:18:08Z  
> 运行 ID：`49049203825`  
> Commit：`0b0946f7`  
> 耗时：743.8 秒

## 一、来源

- 启用来源：9 个
- 成功：9 个
- 失败：0 个

| 源 | 状态 | 抓取 | 错误 |
|---|---|---|---|
| ruk1ng001 | ✅ | 320 | — |
| ermaozi | ✅ | 305 | — |
| pawdroid | ✅ | 0 | — |
| anaer | ✅ | 1795 | — |
| barabama | ✅ | 358 | — |
| w1770946466 | ✅ | 188 | — |
| mahdibland | ✅ | 121 | — |
| peasoft | ✅ | 0 | — |
| ripaojiedian | ✅ | 12 | — |

## 二、漏斗

| 阶段 | 数量 | 占候选 |
|---|---|---|
| 候选池 | 3099 | 100% |
| 解析成功 | 3099 | 100% |
| 去重后 | 3099 | 100% |
| 安全通过 | 2714 | 88% |
| TCP 可达 | 697 | 26% |
| 握手成功 | 263 | 10% |
| 代理请求成功 | 262 | 10% |
| 测速成功 | 255 | 9% |

## 三、安全

- 拒绝：385 个

| 拒绝码 | 数量 |
|---|---|
| `dns_unresolved` | 306 |
| `ip_literal_sni` | 48 |
| `protocol_not_allowed` | 12 |
| `denied_ip:loopback` | 11 |
| `invalid_domain` | 8 |

- 丢弃未知字段：`{"x-toolall-mihomo": 147, "encryption": 148, "http-opts": 7, "sub_tag": 110, "delay": 3, "tls": 93, "sni": 5, "country": 2, "client-fingerprint": 2, "auth": 9, "xhttp-opts": 71, "request-timeout": 1, "security": 11, "headerType": 7, "ech-opts": 9, "servername": 23, "allowInsecure": 4, "fp": 4, "ech": 2, "insecure": 4, "network": 3, "skip-cert-verify": 17, "alpn": 1}`
- 强制改写字段：`{"skip-cert-verify": 1573}`

## 四、性能

### 延迟（实测）

- 样本：263
- 最小 / 中位 / 最大：11 / 146 / 744 ms

| 区间 | 数量 |
|---|---|
| <100ms | 65 |
| 100-300ms | 164 |
| 300-800ms | 34 |
| >=800ms | 0 |

### 下载速度（实测）

- 样本：255
- 最小 / 最大：0.04 / 10.89 Mbps

| 区间 | 数量 |
|---|---|
| <0.5 | 84 |
| 0.5-2 | 119 |
| 2-5 | 39 |
| >=5 | 13 |

## 五、协议分布

| 协议 | 数量 |
|---|---|
| ss | 100 |
| vless | 76 |
| http | 50 |
| socks5 | 23 |
| vmess | 10 |
| trojan | 3 |

## 六、订阅发布

| 文件 | 节点数 | 状态 |
|---|---|---|
| `mobile.yaml` | 262 | ✅ |
| `desktop.yaml` | 262 | ✅ |
| `fast.yaml` | 109 | ✅ |
| `stable.yaml` | 245 | ✅ |
| `mobile-compat.yaml` | 186 | ✅ |
| `desktop-compat.yaml` | 186 | ✅ |

---

**说明**：以上数据全部来自本次真实运行。「TCP 可达」仅表示端口能连上，不代表代理可用；「握手成功」「代理请求成功」「测速成功」才是真实可用性的分级证据。
