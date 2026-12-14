# REPORT

> 生成时间：2026-12-14T01:10:52Z  
> 运行 ID：`49188340172`  
> Commit：`a177186c`  
> 耗时：829.5 秒

## 一、来源

- 启用来源：9 个
- 成功：9 个
- 失败：0 个

| 源 | 状态 | 抓取 | 错误 |
|---|---|---|---|
| ruk1ng001 | ✅ | 301 | — |
| ermaozi | ✅ | 281 | — |
| pawdroid | ✅ | 0 | — |
| anaer | ✅ | 2370 | — |
| barabama | ✅ | 360 | — |
| w1770946466 | ✅ | 188 | — |
| mahdibland | ✅ | 100 | — |
| peasoft | ✅ | 3 | — |
| ripaojiedian | ✅ | 15 | — |

## 二、漏斗

| 阶段 | 数量 | 占候选 |
|---|---|---|
| 候选池 | 3618 | 100% |
| 解析成功 | 3618 | 100% |
| 去重后 | 3618 | 100% |
| 安全通过 | 3426 | 95% |
| TCP 可达 | 695 | 20% |
| 握手成功 | 276 | 8% |
| 代理请求成功 | 273 | 8% |
| 测速成功 | 263 | 8% |

## 三、安全

- 拒绝：192 个

| 拒绝码 | 数量 |
|---|---|
| `dns_unresolved` | 119 |
| `ip_literal_sni` | 51 |
| `denied_ip:loopback` | 10 |
| `protocol_not_allowed` | 6 |
| `invalid_domain` | 6 |

- 丢弃未知字段：`{"x-toolall-mihomo": 154, "servername": 27, "tls": 89, "sub_tag": 103, "request-timeout": 1, "alpn": 2, "skip-cert-verify": 16, "encryption": 143, "http-opts": 8, "country": 2, "auth": 5, "xhttp-opts": 57, "security": 11, "headerType": 7, "ech-opts": 9, "allowInsecure": 4, "fp": 4, "ech": 2, "insecure": 4, "network": 1, "sni": 5}`
- 强制改写字段：`{"skip-cert-verify": 2026}`

## 四、性能

### 延迟（实测）

- 样本：276
- 最小 / 中位 / 最大：8 / 170 / 1506 ms

| 区间 | 数量 |
|---|---|
| <100ms | 45 |
| 100-300ms | 184 |
| 300-800ms | 40 |
| >=800ms | 7 |

### 下载速度（实测）

- 样本：263
- 最小 / 最大：0.05 / 8.75 Mbps

| 区间 | 数量 |
|---|---|
| <0.5 | 97 |
| 0.5-2 | 132 |
| 2-5 | 21 |
| >=5 | 13 |

## 五、协议分布

| 协议 | 数量 |
|---|---|
| vless | 99 |
| ss | 95 |
| http | 36 |
| socks5 | 29 |
| vmess | 6 |
| trojan | 5 |
| anytls | 3 |

## 六、订阅发布

| 文件 | 节点数 | 状态 |
|---|---|---|
| `mobile.yaml` | 273 | ✅ |
| `desktop.yaml` | 273 | ✅ |
| `fast.yaml` | 62 | ✅ |
| `stable.yaml` | 244 | ✅ |
| `mobile-compat.yaml` | 171 | ✅ |
| `desktop-compat.yaml` | 171 | ✅ |

---

**说明**：以上数据全部来自本次真实运行。「TCP 可达」仅表示端口能连上，不代表代理可用；「握手成功」「代理请求成功」「测速成功」才是真实可用性的分级证据。
