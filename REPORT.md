# REPORT

> 生成时间：2026-12-08T00:52:19Z  
> 运行 ID：`47956427725`  
> Commit：`e2581ef6`  
> 耗时：468.3 秒

## 一、来源

- 启用来源：9 个
- 成功：9 个
- 失败：0 个

| 源 | 状态 | 抓取 | 错误 |
|---|---|---|---|
| ruk1ng001 | ✅ | 34 | — |
| ermaozi | ✅ | 373 | — |
| pawdroid | ✅ | 1 | — |
| anaer | ✅ | 2335 | — |
| barabama | ✅ | 353 | — |
| w1770946466 | ✅ | 188 | — |
| mahdibland | ✅ | 83 | — |
| peasoft | ✅ | 0 | — |
| ripaojiedian | ✅ | 5 | — |

## 二、漏斗

| 阶段 | 数量 | 占候选 |
|---|---|---|
| 候选池 | 3372 | 100% |
| 解析成功 | 3372 | 100% |
| 去重后 | 3372 | 100% |
| 安全通过 | 3186 | 94% |
| TCP 可达 | 698 | 22% |
| 握手成功 | 179 | 6% |
| 代理请求成功 | 177 | 6% |
| 测速成功 | 173 | 5% |

## 三、安全

- 拒绝：186 个

| 拒绝码 | 数量 |
|---|---|
| `dns_unresolved` | 112 |
| `ip_literal_sni` | 44 |
| `protocol_not_allowed` | 14 |
| `denied_ip:loopback` | 10 |
| `invalid_domain` | 6 |

- 丢弃未知字段：`{"x-toolall-mihomo": 12, "skip-cert-verify": 15, "tls": 96, "servername": 30, "sni": 7, "encryption": 141, "xhttp-opts": 29, "alpn": 3, "username": 2, "auth": 13, "security": 11, "headerType": 7, "ech-opts": 9, "allowInsecure": 4, "fp": 4, "ech": 2, "insecure": 4, "http-opts": 4, "network": 1, "sub_tag": 88}`
- 强制改写字段：`{"skip-cert-verify": 1824}`

## 四、性能

### 延迟（实测）

- 样本：179
- 最小 / 中位 / 最大：2 / 157 / 1236 ms

| 区间 | 数量 |
|---|---|
| <100ms | 40 |
| 100-300ms | 132 |
| 300-800ms | 5 |
| >=800ms | 2 |

### 下载速度（实测）

- 样本：173
- 最小 / 最大：0.04 / 16.68 Mbps

| 区间 | 数量 |
|---|---|
| <0.5 | 29 |
| 0.5-2 | 118 |
| 2-5 | 17 |
| >=5 | 9 |

## 五、协议分布

| 协议 | 数量 |
|---|---|
| ss | 74 |
| vless | 42 |
| vmess | 33 |
| http | 9 |
| socks5 | 9 |
| anytls | 7 |
| trojan | 3 |

## 六、订阅发布

| 文件 | 节点数 | 状态 |
|---|---|---|
| `mobile.yaml` | 177 | ✅ |
| `desktop.yaml` | 177 | ✅ |
| `fast.yaml` | 57 | ✅ |
| `stable.yaml` | 171 | ✅ |
| `mobile-compat.yaml` | 128 | ✅ |
| `desktop-compat.yaml` | 128 | ✅ |

---

**说明**：以上数据全部来自本次真实运行。「TCP 可达」仅表示端口能连上，不代表代理可用；「握手成功」「代理请求成功」「测速成功」才是真实可用性的分级证据。
