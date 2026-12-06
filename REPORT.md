# REPORT

> 生成时间：2026-12-06T12:48:23Z  
> 运行 ID：`47650679471`  
> Commit：`635bd544`  
> 耗时：414.5 秒

## 一、来源

- 启用来源：9 个
- 成功：9 个
- 失败：0 个

| 源 | 状态 | 抓取 | 错误 |
|---|---|---|---|
| ruk1ng001 | ✅ | 41 | — |
| ermaozi | ✅ | 357 | — |
| pawdroid | ✅ | 0 | — |
| anaer | ✅ | 1795 | — |
| barabama | ✅ | 305 | — |
| w1770946466 | ✅ | 188 | — |
| mahdibland | ✅ | 123 | — |
| peasoft | ✅ | 0 | — |
| ripaojiedian | ✅ | 12 | — |

## 二、漏斗

| 阶段 | 数量 | 占候选 |
|---|---|---|
| 候选池 | 2821 | 100% |
| 解析成功 | 2821 | 100% |
| 去重后 | 2821 | 100% |
| 安全通过 | 2459 | 87% |
| TCP 可达 | 696 | 28% |
| 握手成功 | 109 | 4% |
| 代理请求成功 | 106 | 4% |
| 测速成功 | 103 | 4% |

## 三、安全

- 拒绝：362 个

| 拒绝码 | 数量 |
|---|---|
| `dns_unresolved` | 302 |
| `ip_literal_sni` | 33 |
| `denied_ip:loopback` | 11 |
| `invalid_domain` | 8 |
| `protocol_not_allowed` | 7 |
| `ss_plugin_present` | 1 |

- 丢弃未知字段：`{"x-toolall-mihomo": 15, "tls": 94, "skip-cert-verify": 13, "servername": 18, "sni": 6, "client-fingerprint": 1, "encryption": 145, "auth": 47, "xhttp-opts": 25, "alpn": 4, "username": 1, "security": 11, "headerType": 7, "ech-opts": 9, "allowInsecure": 4, "fp": 4, "ech": 2, "insecure": 4, "http-opts": 6, "network": 3, "sub_tag": 75}`
- 强制改写字段：`{"skip-cert-verify": 1387}`

## 四、性能

### 延迟（实测）

- 样本：109
- 最小 / 中位 / 最大：3 / 102 / 1189 ms

| 区间 | 数量 |
|---|---|
| <100ms | 44 |
| 100-300ms | 55 |
| 300-800ms | 6 |
| >=800ms | 4 |

### 下载速度（实测）

- 样本：103
- 最小 / 最大：0.05 / 13.17 Mbps

| 区间 | 数量 |
|---|---|
| <0.5 | 26 |
| 0.5-2 | 66 |
| 2-5 | 7 |
| >=5 | 4 |

## 五、协议分布

| 协议 | 数量 |
|---|---|
| ss | 59 |
| vless | 19 |
| vmess | 15 |
| socks5 | 6 |
| anytls | 3 |
| http | 3 |
| trojan | 1 |

## 六、订阅发布

| 文件 | 节点数 | 状态 |
|---|---|---|
| `mobile.yaml` | 106 | ✅ |
| `desktop.yaml` | 106 | ✅ |
| `fast.yaml` | 69 | ✅ |
| `stable.yaml` | 98 | ✅ |
| `mobile-compat.yaml` | 84 | ✅ |
| `desktop-compat.yaml` | 84 | ✅ |

---

**说明**：以上数据全部来自本次真实运行。「TCP 可达」仅表示端口能连上，不代表代理可用；「握手成功」「代理请求成功」「测速成功」才是真实可用性的分级证据。
