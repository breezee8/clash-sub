# REPORT

> 生成时间：2026-12-16T18:34:48Z  
> 运行 ID：`49871256087`  
> Commit：`cd0823ea`  
> 耗时：645.0 秒

## 一、来源

- 启用来源：9 个
- 成功：9 个
- 失败：0 个

| 源 | 状态 | 抓取 | 错误 |
|---|---|---|---|
| ruk1ng001 | ✅ | 404 | — |
| ermaozi | ✅ | 370 | — |
| pawdroid | ✅ | 0 | — |
| anaer | ✅ | 1798 | — |
| barabama | ✅ | 1290 | — |
| w1770946466 | ✅ | 186 | — |
| mahdibland | ✅ | 59 | — |
| peasoft | ✅ | 0 | — |
| ripaojiedian | ✅ | 13 | — |

## 二、漏斗

| 阶段 | 数量 | 占候选 |
|---|---|---|
| 候选池 | 4120 | 100% |
| 解析成功 | 4120 | 100% |
| 去重后 | 4120 | 100% |
| 安全通过 | 3703 | 90% |
| TCP 可达 | 694 | 19% |
| 握手成功 | 340 | 9% |
| 代理请求成功 | 330 | 9% |
| 测速成功 | 325 | 9% |

## 三、安全

- 拒绝：417 个

| 拒绝码 | 数量 |
|---|---|
| `dns_unresolved` | 308 |
| `ip_literal_sni` | 75 |
| `protocol_not_allowed` | 14 |
| `denied_ip:loopback` | 11 |
| `invalid_domain` | 8 |
| `dns_points_to_denied:loopback` | 1 |

- 丢弃未知字段：`{"servername": 28, "tls": 84, "x-toolall-mihomo": 246, "sub_tag": 1115, "delay": 4, "skip-cert-verify": 13, "country": 2, "encryption": 347, "auth": 2, "xhttp-opts": 58, "security": 11, "headerType": 7, "ech-opts": 9, "allowInsecure": 4, "fp": 4, "ech": 2, "insecure": 4, "http-opts": 10, "network": 3, "sni": 4, "alpn": 25}`
- 强制改写字段：`{"skip-cert-verify": 2427}`

## 四、性能

### 延迟（实测）

- 样本：340
- 最小 / 中位 / 最大：3 / 150 / 1443 ms

| 区间 | 数量 |
|---|---|
| <100ms | 109 |
| 100-300ms | 185 |
| 300-800ms | 41 |
| >=800ms | 5 |

### 下载速度（实测）

- 样本：325
- 最小 / 最大：0.09 / 21.98 Mbps

| 区间 | 数量 |
|---|---|
| <0.5 | 119 |
| 0.5-2 | 159 |
| 2-5 | 31 |
| >=5 | 16 |

## 五、协议分布

| 协议 | 数量 |
|---|---|
| ss | 129 |
| vless | 74 |
| socks5 | 56 |
| vmess | 41 |
| http | 24 |
| trojan | 4 |
| anytls | 2 |

## 六、订阅发布

| 文件 | 节点数 | 状态 |
|---|---|---|
| `mobile.yaml` | 330 | ✅ |
| `desktop.yaml` | 330 | ✅ |
| `fast.yaml` | 169 | ✅ |
| `stable.yaml` | 306 | ✅ |
| `mobile-compat.yaml` | 254 | ✅ |
| `desktop-compat.yaml` | 254 | ✅ |

---

**说明**：以上数据全部来自本次真实运行。「TCP 可达」仅表示端口能连上，不代表代理可用；「握手成功」「代理请求成功」「测速成功」才是真实可用性的分级证据。
