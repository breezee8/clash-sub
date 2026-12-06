# REPORT

> 生成时间：2026-12-06T06:56:51Z  
> 运行 ID：`47619729844`  
> Commit：`9c0481dc`  
> 耗时：505.7 秒

## 一、来源

- 启用来源：9 个
- 成功：9 个
- 失败：0 个

| 源 | 状态 | 抓取 | 错误 |
|---|---|---|---|
| ruk1ng001 | ✅ | 41 | — |
| ermaozi | ✅ | 405 | — |
| pawdroid | ✅ | 0 | — |
| anaer | ✅ | 1795 | — |
| barabama | ✅ | 306 | — |
| w1770946466 | ✅ | 188 | — |
| mahdibland | ✅ | 123 | — |
| peasoft | ✅ | 7 | — |
| ripaojiedian | ✅ | 20 | — |

## 二、漏斗

| 阶段 | 数量 | 占候选 |
|---|---|---|
| 候选池 | 2885 | 100% |
| 解析成功 | 2885 | 100% |
| 去重后 | 2885 | 100% |
| 安全通过 | 2515 | 87% |
| TCP 可达 | 699 | 28% |
| 握手成功 | 187 | 7% |
| 代理请求成功 | 186 | 7% |
| 测速成功 | 183 | 7% |

## 三、安全

- 拒绝：370 个

| 拒绝码 | 数量 |
|---|---|
| `dns_unresolved` | 302 |
| `ip_literal_sni` | 36 |
| `protocol_not_allowed` | 12 |
| `denied_ip:loopback` | 11 |
| `invalid_domain` | 8 |
| `ss_plugin_present` | 1 |

- 丢弃未知字段：`{"x-toolall-mihomo": 15, "tls": 94, "skip-cert-verify": 13, "servername": 18, "sni": 6, "client-fingerprint": 5, "encryption": 146, "auth": 14, "xhttp-opts": 35, "http-opts": 8, "alpn": 5, "username": 1, "security": 11, "headerType": 7, "ech-opts": 9, "allowInsecure": 4, "fp": 4, "ech": 2, "insecure": 4, "network": 3, "sub_tag": 77}`
- 强制改写字段：`{"skip-cert-verify": 1446}`

## 四、性能

### 延迟（实测）

- 样本：187
- 最小 / 中位 / 最大：8 / 162 / 763 ms

| 区间 | 数量 |
|---|---|
| <100ms | 40 |
| 100-300ms | 120 |
| 300-800ms | 27 |
| >=800ms | 0 |

### 下载速度（实测）

- 样本：183
- 最小 / 最大：0.07 / 8.27 Mbps

| 区间 | 数量 |
|---|---|
| <0.5 | 59 |
| 0.5-2 | 108 |
| 2-5 | 12 |
| >=5 | 4 |

## 五、协议分布

| 协议 | 数量 |
|---|---|
| ss | 62 |
| trojan | 41 |
| vless | 40 |
| vmess | 17 |
| http | 12 |
| socks5 | 12 |
| anytls | 2 |

## 六、订阅发布

| 文件 | 节点数 | 状态 |
|---|---|---|
| `mobile.yaml` | 186 | ✅ |
| `desktop.yaml` | 186 | ✅ |
| `fast.yaml` | 49 | ✅ |
| `stable.yaml` | 175 | ✅ |
| `mobile-compat.yaml` | 144 | ✅ |
| `desktop-compat.yaml` | 144 | ✅ |

---

**说明**：以上数据全部来自本次真实运行。「TCP 可达」仅表示端口能连上，不代表代理可用；「握手成功」「代理请求成功」「测速成功」才是真实可用性的分级证据。
