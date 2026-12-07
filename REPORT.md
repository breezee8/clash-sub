# REPORT

> 生成时间：2026-12-07T12:58:55Z  
> 运行 ID：`47824121116`  
> Commit：`529baf2b`  
> 耗时：525.9 秒

## 一、来源

- 启用来源：9 个
- 成功：9 个
- 失败：0 个

| 源 | 状态 | 抓取 | 错误 |
|---|---|---|---|
| ruk1ng001 | ✅ | 34 | — |
| ermaozi | ✅ | 318 | — |
| pawdroid | ✅ | 0 | — |
| anaer | ✅ | 2354 | — |
| barabama | ✅ | 350 | — |
| w1770946466 | ✅ | 188 | — |
| mahdibland | ✅ | 120 | — |
| peasoft | ✅ | 0 | — |
| ripaojiedian | ✅ | 5 | — |

## 二、漏斗

| 阶段 | 数量 | 占候选 |
|---|---|---|
| 候选池 | 3369 | 100% |
| 解析成功 | 3369 | 100% |
| 去重后 | 3369 | 100% |
| 安全通过 | 3188 | 95% |
| TCP 可达 | 697 | 22% |
| 握手成功 | 142 | 4% |
| 代理请求成功 | 140 | 4% |
| 测速成功 | 140 | 4% |

## 三、安全

- 拒绝：181 个

| 拒绝码 | 数量 |
|---|---|
| `dns_unresolved` | 115 |
| `ip_literal_sni` | 44 |
| `denied_ip:loopback` | 10 |
| `protocol_not_allowed` | 6 |
| `invalid_domain` | 6 |

- 丢弃未知字段：`{"x-toolall-mihomo": 11, "skip-cert-verify": 15, "tls": 99, "servername": 30, "sni": 7, "client-fingerprint": 1, "encryption": 139, "xhttp-opts": 27, "alpn": 2, "auth": 5, "http-opts": 5, "security": 11, "headerType": 7, "ech-opts": 9, "allowInsecure": 4, "fp": 4, "ech": 2, "insecure": 4, "network": 1, "sub_tag": 86}`
- 强制改写字段：`{"skip-cert-verify": 1818}`

## 四、性能

### 延迟（实测）

- 样本：142
- 最小 / 中位 / 最大：26 / 164 / 1610 ms

| 区间 | 数量 |
|---|---|
| <100ms | 23 |
| 100-300ms | 105 |
| 300-800ms | 10 |
| >=800ms | 4 |

### 下载速度（实测）

- 样本：140
- 最小 / 最大：0.08 / 3.62 Mbps

| 区间 | 数量 |
|---|---|
| <0.5 | 32 |
| 0.5-2 | 99 |
| 2-5 | 9 |
| >=5 | 0 |

## 五、协议分布

| 协议 | 数量 |
|---|---|
| ss | 73 |
| vless | 30 |
| vmess | 23 |
| anytls | 7 |
| http | 3 |
| socks5 | 3 |
| trojan | 1 |

## 六、订阅发布

| 文件 | 节点数 | 状态 |
|---|---|---|
| `mobile.yaml` | 140 | ✅ |
| `desktop.yaml` | 140 | ✅ |
| `fast.yaml` | 31 | ✅ |
| `stable.yaml` | 128 | ✅ |
| `mobile-compat.yaml` | 103 | ✅ |
| `desktop-compat.yaml` | 103 | ✅ |

---

**说明**：以上数据全部来自本次真实运行。「TCP 可达」仅表示端口能连上，不代表代理可用；「握手成功」「代理请求成功」「测速成功」才是真实可用性的分级证据。
