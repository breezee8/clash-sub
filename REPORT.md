# REPORT

> 生成时间：2026-12-14T19:20:21Z  
> 运行 ID：`49368387803`  
> Commit：`d52118ec`  
> 耗时：826.5 秒

## 一、来源

- 启用来源：9 个
- 成功：9 个
- 失败：0 个

| 源 | 状态 | 抓取 | 错误 |
|---|---|---|---|
| ruk1ng001 | ✅ | 446 | — |
| ermaozi | ✅ | 266 | — |
| pawdroid | ✅ | 0 | — |
| anaer | ✅ | 1797 | — |
| barabama | ✅ | 355 | — |
| w1770946466 | ✅ | 188 | — |
| mahdibland | ✅ | 112 | — |
| peasoft | ✅ | 4 | — |
| ripaojiedian | ✅ | 13 | — |

## 二、漏斗

| 阶段 | 数量 | 占候选 |
|---|---|---|
| 候选池 | 3181 | 100% |
| 解析成功 | 3181 | 100% |
| 去重后 | 3181 | 100% |
| 安全通过 | 2788 | 88% |
| TCP 可达 | 693 | 25% |
| 握手成功 | 297 | 11% |
| 代理请求成功 | 292 | 10% |
| 测速成功 | 284 | 10% |

## 三、安全

- 拒绝：393 个

| 拒绝码 | 数量 |
|---|---|
| `dns_unresolved` | 304 |
| `ip_literal_sni` | 54 |
| `protocol_not_allowed` | 16 |
| `denied_ip:loopback` | 11 |
| `invalid_domain` | 8 |

- 丢弃未知字段：`{"x-toolall-mihomo": 263, "tls": 84, "servername": 29, "encryption": 143, "sub_tag": 180, "delay": 4, "auth": 6, "xhttp-opts": 44, "http-opts": 5, "alpn": 2, "security": 11, "headerType": 7, "ech-opts": 9, "allowInsecure": 4, "fp": 4, "ech": 2, "insecure": 4, "network": 3, "skip-cert-verify": 17, "sni": 5}`
- 强制改写字段：`{"skip-cert-verify": 1653}`

## 四、性能

### 延迟（实测）

- 样本：297
- 最小 / 中位 / 最大：10 / 183 / 1797 ms

| 区间 | 数量 |
|---|---|
| <100ms | 42 |
| 100-300ms | 202 |
| 300-800ms | 49 |
| >=800ms | 4 |

### 下载速度（实测）

- 样本：284
- 最小 / 最大：0.05 / 5.35 Mbps

| 区间 | 数量 |
|---|---|
| <0.5 | 132 |
| 0.5-2 | 124 |
| 2-5 | 22 |
| >=5 | 6 |

## 五、协议分布

| 协议 | 数量 |
|---|---|
| vless | 84 |
| ss | 77 |
| socks5 | 66 |
| http | 53 |
| vmess | 6 |
| trojan | 4 |
| anytls | 2 |

## 六、订阅发布

| 文件 | 节点数 | 状态 |
|---|---|---|
| `mobile.yaml` | 292 | ✅ |
| `desktop.yaml` | 292 | ✅ |
| `fast.yaml` | 110 | ✅ |
| `stable.yaml` | 271 | ✅ |
| `mobile-compat.yaml` | 206 | ✅ |
| `desktop-compat.yaml` | 206 | ✅ |

---

**说明**：以上数据全部来自本次真实运行。「TCP 可达」仅表示端口能连上，不代表代理可用；「握手成功」「代理请求成功」「测速成功」才是真实可用性的分级证据。
