# REPORT

> 生成时间：2026-12-25T00:39:18Z  
> 运行 ID：`51693822086`  
> Commit：`5466afff`  
> 耗时：750.4 秒

## 一、来源

- 启用来源：9 个
- 成功：9 个
- 失败：0 个

| 源 | 状态 | 抓取 | 错误 |
|---|---|---|---|
| ruk1ng001 | ✅ | 329 | — |
| ermaozi | ✅ | 376 | — |
| pawdroid | ✅ | 0 | — |
| anaer | ✅ | 2438 | — |
| barabama | ✅ | 2405 | — |
| w1770946466 | ✅ | 184 | — |
| mahdibland | ✅ | 19 | — |
| peasoft | ✅ | 0 | — |
| ripaojiedian | ✅ | 16 | — |

## 二、漏斗

| 阶段 | 数量 | 占候选 |
|---|---|---|
| 候选池 | 5767 | 100% |
| 解析成功 | 5767 | 100% |
| 去重后 | 5767 | 100% |
| 安全通过 | 5508 | 96% |
| TCP 可达 | 695 | 13% |
| 握手成功 | 359 | 7% |
| 代理请求成功 | 349 | 6% |
| 测速成功 | 342 | 6% |

## 三、安全

- 拒绝：259 个

| 拒绝码 | 数量 |
|---|---|
| `dns_unresolved` | 138 |
| `ip_literal_sni` | 58 |
| `protocol_not_allowed` | 46 |
| `denied_ip:loopback` | 10 |
| `invalid_domain` | 6 |
| `dns_points_to_denied:loopback` | 1 |

- 丢弃未知字段：`{"x-toolall-mihomo": 144, "sub_tag": 2060, "sni": 67, "username": 1, "country": 1, "tls": 98, "encryption": 251, "xhttp-opts": 35, "auth": 5, "http-opts": 6, "delay": 3, "security": 11, "headerType": 7, "ech-opts": 9, "servername": 30, "allowInsecure": 4, "fp": 4, "ech": 2, "insecure": 4, "network": 2, "skip-cert-verify": 34, "alpn": 18}`
- 强制改写字段：`{"skip-cert-verify": 3741}`

## 四、性能

### 延迟（实测）

- 样本：359
- 最小 / 中位 / 最大：12 / 166 / 1943 ms

| 区间 | 数量 |
|---|---|
| <100ms | 64 |
| 100-300ms | 274 |
| 300-800ms | 17 |
| >=800ms | 4 |

### 下载速度（实测）

- 样本：342
- 最小 / 最大：0.04 / 8.09 Mbps

| 区间 | 数量 |
|---|---|
| <0.5 | 71 |
| 0.5-2 | 232 |
| 2-5 | 35 |
| >=5 | 4 |

## 五、协议分布

| 协议 | 数量 |
|---|---|
| ss | 154 |
| vless | 83 |
| socks5 | 48 |
| vmess | 32 |
| http | 26 |
| trojan | 4 |
| anytls | 2 |

## 六、订阅发布

| 文件 | 节点数 | 状态 |
|---|---|---|
| `mobile.yaml` | 349 | ✅ |
| `desktop.yaml` | 349 | ✅ |
| `fast.yaml` | 97 | ✅ |
| `stable.yaml` | 334 | ✅ |
| `mobile-compat.yaml` | 264 | ✅ |
| `desktop-compat.yaml` | 264 | ✅ |

---

**说明**：以上数据全部来自本次真实运行。「TCP 可达」仅表示端口能连上，不代表代理可用；「握手成功」「代理请求成功」「测速成功」才是真实可用性的分级证据。
