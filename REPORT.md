# REPORT

> 生成时间：2026-12-05T18:42:01Z  
> 运行 ID：`47554457598`  
> Commit：`172950cb`  
> 耗时：482.7 秒

## 一、来源

- 启用来源：9 个
- 成功：9 个
- 失败：0 个

| 源 | 状态 | 抓取 | 错误 |
|---|---|---|---|
| ruk1ng001 | ✅ | 36 | — |
| ermaozi | ✅ | 293 | — |
| pawdroid | ✅ | 0 | — |
| anaer | ✅ | 2066 | — |
| barabama | ✅ | 306 | — |
| w1770946466 | ✅ | 188 | — |
| mahdibland | ✅ | 119 | — |
| peasoft | ✅ | 68 | — |
| ripaojiedian | ✅ | 12 | — |

## 二、漏斗

| 阶段 | 数量 | 占候选 |
|---|---|---|
| 候选池 | 3088 | 100% |
| 解析成功 | 3088 | 100% |
| 去重后 | 3088 | 100% |
| 安全通过 | 2921 | 95% |
| TCP 可达 | 692 | 24% |
| 握手成功 | 117 | 4% |
| 代理请求成功 | 116 | 4% |
| 测速成功 | 114 | 4% |

## 三、安全

- 拒绝：167 个

| 拒绝码 | 数量 |
|---|---|
| `dns_unresolved` | 112 |
| `ip_literal_sni` | 35 |
| `denied_ip:loopback` | 10 |
| `protocol_not_allowed` | 6 |
| `invalid_domain` | 3 |
| `ss_plugin_present` | 1 |

- 丢弃未知字段：`{"x-toolall-mihomo": 10, "tls": 79, "servername": 20, "sni": 6, "skip-cert-verify": 11, "client-fingerprint": 1, "encryption": 139, "auth": 7, "xhttp-opts": 30, "alpn": 17, "security": 11, "headerType": 7, "ech-opts": 9, "allowInsecure": 4, "fp": 4, "ech": 2, "insecure": 4, "http-opts": 6, "network": 1, "sub_tag": 75}`
- 强制改写字段：`{"skip-cert-verify": 1857}`

## 四、性能

### 延迟（实测）

- 样本：117
- 最小 / 中位 / 最大：4 / 116 / 2146 ms

| 区间 | 数量 |
|---|---|
| <100ms | 41 |
| 100-300ms | 60 |
| 300-800ms | 8 |
| >=800ms | 8 |

### 下载速度（实测）

- 样本：114
- 最小 / 最大：0.04 / 24.26 Mbps

| 区间 | 数量 |
|---|---|
| <0.5 | 41 |
| 0.5-2 | 64 |
| 2-5 | 5 |
| >=5 | 4 |

## 五、协议分布

| 协议 | 数量 |
|---|---|
| ss | 57 |
| vless | 30 |
| vmess | 19 |
| http | 3 |
| socks5 | 3 |
| trojan | 2 |
| anytls | 2 |

## 六、订阅发布

| 文件 | 节点数 | 状态 |
|---|---|---|
| `mobile.yaml` | 116 | ✅ |
| `desktop.yaml` | 116 | ✅ |
| `fast.yaml` | 63 | ✅ |
| `stable.yaml` | 100 | ✅ |
| `mobile-compat.yaml` | 84 | ✅ |
| `desktop-compat.yaml` | 84 | ✅ |

---

**说明**：以上数据全部来自本次真实运行。「TCP 可达」仅表示端口能连上，不代表代理可用；「握手成功」「代理请求成功」「测速成功」才是真实可用性的分级证据。
