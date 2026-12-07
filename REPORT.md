# REPORT

> 生成时间：2026-12-07T07:13:08Z  
> 运行 ID：`47768985472`  
> Commit：`5269c42e`  
> 耗时：454.2 秒

## 一、来源

- 启用来源：9 个
- 成功：9 个
- 失败：0 个

| 源 | 状态 | 抓取 | 错误 |
|---|---|---|---|
| ruk1ng001 | ✅ | 34 | — |
| ermaozi | ✅ | 379 | — |
| pawdroid | ✅ | 0 | — |
| anaer | ✅ | 2353 | — |
| barabama | ✅ | 350 | — |
| w1770946466 | ✅ | 188 | — |
| mahdibland | ✅ | 122 | — |
| peasoft | ✅ | 3 | — |
| ripaojiedian | ✅ | 13 | — |

## 二、漏斗

| 阶段 | 数量 | 占候选 |
|---|---|---|
| 候选池 | 3442 | 100% |
| 解析成功 | 3442 | 100% |
| 去重后 | 3442 | 100% |
| 安全通过 | 3257 | 95% |
| TCP 可达 | 692 | 21% |
| 握手成功 | 137 | 4% |
| 代理请求成功 | 135 | 4% |
| 测速成功 | 133 | 4% |

## 三、安全

- 拒绝：185 个

| 拒绝码 | 数量 |
|---|---|
| `dns_unresolved` | 114 |
| `ip_literal_sni` | 46 |
| `denied_ip:loopback` | 10 |
| `protocol_not_allowed` | 9 |
| `invalid_domain` | 6 |

- 丢弃未知字段：`{"x-toolall-mihomo": 13, "skip-cert-verify": 16, "tls": 127, "servername": 25, "sni": 7, "auth": 36, "client-fingerprint": 1, "encryption": 141, "username": 2, "xhttp-opts": 30, "alpn": 3, "security": 11, "headerType": 7, "ech-opts": 9, "allowInsecure": 4, "fp": 4, "ech": 2, "insecure": 4, "http-opts": 4, "network": 1, "sub_tag": 86}`
- 强制改写字段：`{"skip-cert-verify": 1885}`

## 四、性能

### 延迟（实测）

- 样本：137
- 最小 / 中位 / 最大：9 / 102 / 1687 ms

| 区间 | 数量 |
|---|---|
| <100ms | 51 |
| 100-300ms | 71 |
| 300-800ms | 13 |
| >=800ms | 2 |

### 下载速度（实测）

- 样本：133
- 最小 / 最大：0.13 / 10.03 Mbps

| 区间 | 数量 |
|---|---|
| <0.5 | 26 |
| 0.5-2 | 88 |
| 2-5 | 9 |
| >=5 | 10 |

## 五、协议分布

| 协议 | 数量 |
|---|---|
| ss | 58 |
| vless | 37 |
| vmess | 21 |
| socks5 | 9 |
| http | 6 |
| trojan | 3 |
| anytls | 1 |

## 六、订阅发布

| 文件 | 节点数 | 状态 |
|---|---|---|
| `mobile.yaml` | 135 | ✅ |
| `desktop.yaml` | 135 | ✅ |
| `fast.yaml` | 88 | ✅ |
| `stable.yaml` | 127 | ✅ |
| `mobile-compat.yaml` | 97 | ✅ |
| `desktop-compat.yaml` | 97 | ✅ |

---

**说明**：以上数据全部来自本次真实运行。「TCP 可达」仅表示端口能连上，不代表代理可用；「握手成功」「代理请求成功」「测速成功」才是真实可用性的分级证据。
