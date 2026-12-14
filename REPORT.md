# REPORT

> 生成时间：2026-12-14T07:59:02Z  
> 运行 ID：`49238097105`  
> Commit：`f6b72b27`  
> 耗时：735.5 秒

## 一、来源

- 启用来源：9 个
- 成功：9 个
- 失败：0 个

| 源 | 状态 | 抓取 | 错误 |
|---|---|---|---|
| ruk1ng001 | ✅ | 446 | — |
| ermaozi | ✅ | 283 | — |
| pawdroid | ✅ | 0 | — |
| anaer | ✅ | 1797 | — |
| barabama | ✅ | 355 | — |
| w1770946466 | ✅ | 188 | — |
| mahdibland | ✅ | 111 | — |
| peasoft | ✅ | 2 | — |
| ripaojiedian | ✅ | 13 | — |

## 二、漏斗

| 阶段 | 数量 | 占候选 |
|---|---|---|
| 候选池 | 3195 | 100% |
| 解析成功 | 3195 | 100% |
| 去重后 | 3195 | 100% |
| 安全通过 | 2802 | 88% |
| TCP 可达 | 694 | 25% |
| 握手成功 | 328 | 12% |
| 代理请求成功 | 318 | 11% |
| 测速成功 | 312 | 11% |

## 三、安全

- 拒绝：393 个

| 拒绝码 | 数量 |
|---|---|
| `dns_unresolved` | 304 |
| `ip_literal_sni` | 56 |
| `protocol_not_allowed` | 14 |
| `denied_ip:loopback` | 11 |
| `invalid_domain` | 8 |

- 丢弃未知字段：`{"x-toolall-mihomo": 263, "tls": 93, "servername": 29, "encryption": 143, "sub_tag": 180, "delay": 4, "auth": 6, "xhttp-opts": 56, "http-opts": 6, "security": 11, "headerType": 7, "ech-opts": 9, "allowInsecure": 4, "fp": 4, "ech": 2, "insecure": 4, "network": 3, "skip-cert-verify": 17, "sni": 5, "alpn": 1}`
- 强制改写字段：`{"skip-cert-verify": 1668}`

## 四、性能

### 延迟（实测）

- 样本：328
- 最小 / 中位 / 最大：10 / 174 / 1908 ms

| 区间 | 数量 |
|---|---|
| <100ms | 58 |
| 100-300ms | 200 |
| 300-800ms | 66 |
| >=800ms | 4 |

### 下载速度（实测）

- 样本：312
- 最小 / 最大：0.04 / 5.44 Mbps

| 区间 | 数量 |
|---|---|
| <0.5 | 137 |
| 0.5-2 | 138 |
| 2-5 | 24 |
| >=5 | 13 |

## 五、协议分布

| 协议 | 数量 |
|---|---|
| vless | 96 |
| ss | 78 |
| socks5 | 68 |
| http | 65 |
| vmess | 6 |
| trojan | 4 |
| anytls | 1 |

## 六、订阅发布

| 文件 | 节点数 | 状态 |
|---|---|---|
| `mobile.yaml` | 318 | ✅ |
| `desktop.yaml` | 318 | ✅ |
| `fast.yaml` | 130 | ✅ |
| `stable.yaml` | 267 | ✅ |
| `mobile-compat.yaml` | 221 | ✅ |
| `desktop-compat.yaml` | 221 | ✅ |

---

**说明**：以上数据全部来自本次真实运行。「TCP 可达」仅表示端口能连上，不代表代理可用；「握手成功」「代理请求成功」「测速成功」才是真实可用性的分级证据。
