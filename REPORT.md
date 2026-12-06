# REPORT

> 生成时间：2026-12-06T18:38:05Z  
> 运行 ID：`47685662669`  
> Commit：`1dedf432`  
> 耗时：456.1 秒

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
| barabama | ✅ | 355 | — |
| w1770946466 | ✅ | 188 | — |
| mahdibland | ✅ | 121 | — |
| peasoft | ✅ | 13 | — |
| ripaojiedian | ✅ | 12 | — |

## 二、漏斗

| 阶段 | 数量 | 占候选 |
|---|---|---|
| 候选池 | 2882 | 100% |
| 解析成功 | 2882 | 100% |
| 去重后 | 2882 | 100% |
| 安全通过 | 2512 | 87% |
| TCP 可达 | 693 | 28% |
| 握手成功 | 99 | 4% |
| 代理请求成功 | 97 | 4% |
| 测速成功 | 95 | 4% |

## 三、安全

- 拒绝：370 个

| 拒绝码 | 数量 |
|---|---|
| `dns_unresolved` | 306 |
| `ip_literal_sni` | 37 |
| `denied_ip:loopback` | 11 |
| `invalid_domain` | 8 |
| `protocol_not_allowed` | 7 |
| `ss_plugin_present` | 1 |

- 丢弃未知字段：`{"x-toolall-mihomo": 15, "tls": 102, "skip-cert-verify": 17, "servername": 25, "sni": 7, "client-fingerprint": 1, "encryption": 143, "auth": 47, "xhttp-opts": 26, "alpn": 3, "username": 1, "security": 11, "headerType": 7, "ech-opts": 9, "allowInsecure": 4, "fp": 4, "ech": 2, "insecure": 4, "http-opts": 4, "network": 3, "sub_tag": 87}`
- 强制改写字段：`{"skip-cert-verify": 1410}`

## 四、性能

### 延迟（实测）

- 样本：99
- 最小 / 中位 / 最大：22 / 137 / 1458 ms

| 区间 | 数量 |
|---|---|
| <100ms | 11 |
| 100-300ms | 75 |
| 300-800ms | 10 |
| >=800ms | 3 |

### 下载速度（实测）

- 样本：95
- 最小 / 最大：0.04 / 4.79 Mbps

| 区间 | 数量 |
|---|---|
| <0.5 | 27 |
| 0.5-2 | 59 |
| 2-5 | 9 |
| >=5 | 0 |

## 五、协议分布

| 协议 | 数量 |
|---|---|
| ss | 57 |
| vless | 16 |
| vmess | 15 |
| socks5 | 4 |
| http | 3 |
| anytls | 1 |
| trojan | 1 |

## 六、订阅发布

| 文件 | 节点数 | 状态 |
|---|---|---|
| `mobile.yaml` | 97 | ✅ |
| `desktop.yaml` | 97 | ✅ |
| `fast.yaml` | 52 | ✅ |
| `stable.yaml` | 88 | ✅ |
| `mobile-compat.yaml` | 80 | ✅ |
| `desktop-compat.yaml` | 80 | ✅ |

---

**说明**：以上数据全部来自本次真实运行。「TCP 可达」仅表示端口能连上，不代表代理可用；「握手成功」「代理请求成功」「测速成功」才是真实可用性的分级证据。
