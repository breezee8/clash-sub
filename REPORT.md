# REPORT

> 生成时间：2026-12-07T00:41:16Z  
> 运行 ID：`47723307478`  
> Commit：`fe5c7cea`  
> 耗时：392.4 秒

## 一、来源

- 启用来源：9 个
- 成功：9 个
- 失败：0 个

| 源 | 状态 | 抓取 | 错误 |
|---|---|---|---|
| ruk1ng001 | ✅ | 41 | — |
| ermaozi | ✅ | 375 | — |
| pawdroid | ✅ | 0 | — |
| anaer | ✅ | 2353 | — |
| barabama | ✅ | 350 | — |
| w1770946466 | ✅ | 188 | — |
| mahdibland | ✅ | 122 | — |
| peasoft | ✅ | 0 | — |
| ripaojiedian | ✅ | 13 | — |

## 二、漏斗

| 阶段 | 数量 | 占候选 |
|---|---|---|
| 候选池 | 3442 | 100% |
| 解析成功 | 3442 | 100% |
| 去重后 | 3442 | 100% |
| 安全通过 | 3255 | 95% |
| TCP 可达 | 697 | 21% |
| 握手成功 | 176 | 5% |
| 代理请求成功 | 174 | 5% |
| 测速成功 | 174 | 5% |

## 三、安全

- 拒绝：187 个

| 拒绝码 | 数量 |
|---|---|
| `dns_unresolved` | 115 |
| `ip_literal_sni` | 46 |
| `denied_ip:loopback` | 10 |
| `protocol_not_allowed` | 9 |
| `invalid_domain` | 6 |
| `ss_plugin_present` | 1 |

- 丢弃未知字段：`{"x-toolall-mihomo": 15, "tls": 126, "skip-cert-verify": 15, "servername": 25, "sni": 7, "auth": 36, "client-fingerprint": 1, "encryption": 141, "username": 2, "xhttp-opts": 30, "alpn": 3, "security": 11, "headerType": 7, "ech-opts": 9, "allowInsecure": 4, "fp": 4, "ech": 2, "insecure": 4, "http-opts": 4, "network": 1, "sub_tag": 86}`
- 强制改写字段：`{"skip-cert-verify": 1883}`

## 四、性能

### 延迟（实测）

- 样本：176
- 最小 / 中位 / 最大：11 / 154 / 1548 ms

| 区间 | 数量 |
|---|---|
| <100ms | 41 |
| 100-300ms | 122 |
| 300-800ms | 11 |
| >=800ms | 2 |

### 下载速度（实测）

- 样本：174
- 最小 / 最大：0.11 / 8.27 Mbps

| 区间 | 数量 |
|---|---|
| <0.5 | 33 |
| 0.5-2 | 113 |
| 2-5 | 10 |
| >=5 | 18 |

## 五、协议分布

| 协议 | 数量 |
|---|---|
| ss | 69 |
| vless | 56 |
| vmess | 24 |
| socks5 | 10 |
| http | 8 |
| anytls | 4 |
| trojan | 3 |

## 六、订阅发布

| 文件 | 节点数 | 状态 |
|---|---|---|
| `mobile.yaml` | 174 | ✅ |
| `desktop.yaml` | 174 | ✅ |
| `fast.yaml` | 57 | ✅ |
| `stable.yaml` | 163 | ✅ |
| `mobile-compat.yaml` | 114 | ✅ |
| `desktop-compat.yaml` | 114 | ✅ |

---

**说明**：以上数据全部来自本次真实运行。「TCP 可达」仅表示端口能连上，不代表代理可用；「握手成功」「代理请求成功」「测速成功」才是真实可用性的分级证据。
