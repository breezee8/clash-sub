# REPORT

> 生成时间：2026-11-30T00:40:43Z  
> 运行 ID：`46329898204`  
> Commit：`f3789031`  
> 耗时：251.2 秒

## 一、来源

- 启用来源：9 个
- 成功：9 个
- 失败：0 个

| 源 | 状态 | 抓取 | 错误 |
|---|---|---|---|
| ruk1ng001 | ✅ | 47 | — |
| ermaozi | ✅ | 347 | — |
| pawdroid | ✅ | 0 | — |
| anaer | ✅ | 2068 | — |
| barabama | ✅ | 710 | — |
| w1770946466 | ✅ | 185 | — |
| mahdibland | ✅ | 69 | — |
| peasoft | ✅ | 0 | — |
| ripaojiedian | ✅ | 14 | — |

## 二、漏斗

| 阶段 | 数量 | 占候选 |
|---|---|---|
| 候选池 | 3440 | 100% |
| 解析成功 | 3440 | 100% |
| 去重后 | 3440 | 100% |
| 安全通过 | 3239 | 94% |
| TCP 可达 | 694 | 21% |
| 握手成功 | 173 | 5% |
| 代理请求成功 | 173 | 5% |
| 测速成功 | 173 | 5% |

## 三、安全

- 拒绝：201 个

| 拒绝码 | 数量 |
|---|---|
| `dns_unresolved` | 115 |
| `ip_literal_sni` | 60 |
| `denied_ip:loopback` | 10 |
| `protocol_not_allowed` | 9 |
| `invalid_domain` | 3 |
| `ss_plugin_present` | 2 |
| `dns_points_to_denied:private` | 2 |

- 丢弃未知字段：`{"x-toolall-mihomo": 29, "tls": 166, "servername": 20, "sni": 5, "skip-cert-verify": 96, "auth": 5, "encryption": 142, "http-opts": 7, "xhttp-opts": 52, "security": 11, "headerType": 7, "ech-opts": 9, "allowInsecure": 4, "fp": 4, "ech": 2, "insecure": 4, "network": 1, "sub_tag": 363, "alpn": 5, "country": 1, "delay": 1}`
- 强制改写字段：`{"skip-cert-verify": 2152}`

## 四、性能

### 延迟（实测）

- 样本：173
- 最小 / 中位 / 最大：19 / 134 / 770 ms

| 区间 | 数量 |
|---|---|
| <100ms | 36 |
| 100-300ms | 125 |
| 300-800ms | 12 |
| >=800ms | 0 |

### 下载速度（实测）

- 样本：173
- 最小 / 最大：2.75 / 13.84 Mbps

| 区间 | 数量 |
|---|---|
| <0.5 | 0 |
| 0.5-2 | 0 |
| 2-5 | 4 |
| >=5 | 169 |

## 五、协议分布

| 协议 | 数量 |
|---|---|
| ss | 70 |
| vless | 63 |
| vmess | 23 |
| socks5 | 6 |
| http | 5 |
| hysteria2 | 3 |
| anytls | 2 |
| trojan | 1 |

## 六、订阅发布

| 文件 | 节点数 | 状态 |
|---|---|---|
| `mobile.yaml` | 173 | ✅ |
| `desktop.yaml` | 173 | ✅ |
| `fast.yaml` | 157 | ✅ |
| `stable.yaml` | 173 | ✅ |
| `mobile-compat.yaml` | 105 | ✅ |
| `desktop-compat.yaml` | 105 | ✅ |

---

**说明**：以上数据全部来自本次真实运行。「TCP 可达」仅表示端口能连上，不代表代理可用；「握手成功」「代理请求成功」「测速成功」才是真实可用性的分级证据。
