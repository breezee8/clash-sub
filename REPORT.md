# REPORT

> 生成时间：2026-12-05T00:57:21Z  
> 运行 ID：`47457298282`  
> Commit：`9b41966f`  
> 耗时：383.4 秒

## 一、来源

- 启用来源：9 个
- 成功：9 个
- 失败：0 个

| 源 | 状态 | 抓取 | 错误 |
|---|---|---|---|
| ruk1ng001 | ✅ | 32 | — |
| ermaozi | ✅ | 330 | — |
| pawdroid | ✅ | 0 | — |
| anaer | ✅ | 2057 | — |
| barabama | ✅ | 306 | — |
| w1770946466 | ✅ | 188 | — |
| mahdibland | ✅ | 113 | — |
| peasoft | ✅ | 0 | — |
| ripaojiedian | ✅ | 17 | — |

## 二、漏斗

| 阶段 | 数量 | 占候选 |
|---|---|---|
| 候选池 | 3043 | 100% |
| 解析成功 | 3043 | 100% |
| 去重后 | 3043 | 100% |
| 安全通过 | 2872 | 94% |
| TCP 可达 | 697 | 24% |
| 握手成功 | 172 | 6% |
| 代理请求成功 | 168 | 6% |
| 测速成功 | 168 | 6% |

## 三、安全

- 拒绝：171 个

| 拒绝码 | 数量 |
|---|---|
| `dns_unresolved` | 114 |
| `ip_literal_sni` | 32 |
| `protocol_not_allowed` | 12 |
| `denied_ip:loopback` | 10 |
| `invalid_domain` | 3 |

- 丢弃未知字段：`{"x-toolall-mihomo": 13, "skip-cert-verify": 9, "tls": 70, "servername": 22, "sni": 6, "client-fingerprint": 1, "encryption": 136, "xhttp-opts": 31, "alpn": 10, "auth": 7, "security": 11, "headerType": 7, "ech-opts": 9, "allowInsecure": 4, "fp": 4, "ech": 2, "insecure": 4, "http-opts": 6, "network": 1, "sub_tag": 54}`
- 强制改写字段：`{"skip-cert-verify": 1791}`

## 四、性能

### 延迟（实测）

- 样本：172
- 最小 / 中位 / 最大：8 / 156 / 794 ms

| 区间 | 数量 |
|---|---|
| <100ms | 50 |
| 100-300ms | 105 |
| 300-800ms | 17 |
| >=800ms | 0 |

### 下载速度（实测）

- 样本：168
- 最小 / 最大：0.09 / 7.8 Mbps

| 区间 | 数量 |
|---|---|
| <0.5 | 34 |
| 0.5-2 | 108 |
| 2-5 | 15 |
| >=5 | 11 |

## 五、协议分布

| 协议 | 数量 |
|---|---|
| ss | 64 |
| vless | 57 |
| vmess | 28 |
| socks5 | 11 |
| http | 6 |
| trojan | 2 |

## 六、订阅发布

| 文件 | 节点数 | 状态 |
|---|---|---|
| `mobile.yaml` | 168 | ✅ |
| `desktop.yaml` | 168 | ✅ |
| `fast.yaml` | 56 | ✅ |
| `stable.yaml` | 154 | ✅ |
| `mobile-compat.yaml` | 111 | ✅ |
| `desktop-compat.yaml` | 111 | ✅ |

---

**说明**：以上数据全部来自本次真实运行。「TCP 可达」仅表示端口能连上，不代表代理可用；「握手成功」「代理请求成功」「测速成功」才是真实可用性的分级证据。
