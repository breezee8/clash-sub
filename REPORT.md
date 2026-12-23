# REPORT

> 生成时间：2026-12-23T00:34:24Z  
> 运行 ID：`51207474107`  
> Commit：`ced78d45`  
> 耗时：682.8 秒

## 一、来源

- 启用来源：9 个
- 成功：9 个
- 失败：0 个

| 源 | 状态 | 抓取 | 错误 |
|---|---|---|---|
| ruk1ng001 | ✅ | 362 | — |
| ermaozi | ✅ | 350 | — |
| pawdroid | ✅ | 0 | — |
| anaer | ✅ | 1795 | — |
| barabama | ✅ | 2411 | — |
| w1770946466 | ✅ | 184 | — |
| mahdibland | ✅ | 14 | — |
| peasoft | ✅ | 44 | — |
| ripaojiedian | ✅ | 15 | — |

## 二、漏斗

| 阶段 | 数量 | 占候选 |
|---|---|---|
| 候选池 | 5175 | 100% |
| 解析成功 | 5175 | 100% |
| 去重后 | 5175 | 100% |
| 安全通过 | 4749 | 92% |
| TCP 可达 | 697 | 15% |
| 握手成功 | 393 | 8% |
| 代理请求成功 | 389 | 8% |
| 测速成功 | 383 | 8% |

## 三、安全

- 拒绝：426 个

| 拒绝码 | 数量 |
|---|---|
| `dns_unresolved` | 315 |
| `ip_literal_sni` | 62 |
| `protocol_not_allowed` | 29 |
| `denied_ip:loopback` | 11 |
| `invalid_domain` | 8 |
| `dns_points_to_denied:loopback` | 1 |

- 丢弃未知字段：`{"x-toolall-mihomo": 180, "sub_tag": 2081, "username": 1, "country": 5, "delay": 4, "http-opts": 7, "servername": 31, "encryption": 267, "tls": 92, "auth": 2, "xhttp-opts": 41, "alpn": 21, "security": 11, "headerType": 7, "ech-opts": 9, "allowInsecure": 4, "fp": 4, "ech": 2, "insecure": 4, "network": 3, "skip-cert-verify": 31, "sni": 66}`
- 强制改写字段：`{"skip-cert-verify": 3084}`

## 四、性能

### 延迟（实测）

- 样本：393
- 最小 / 中位 / 最大：3 / 150 / 797 ms

| 区间 | 数量 |
|---|---|
| <100ms | 83 |
| 100-300ms | 291 |
| 300-800ms | 19 |
| >=800ms | 0 |

### 下载速度（实测）

- 样本：383
- 最小 / 最大：0.05 / 15.97 Mbps

| 区间 | 数量 |
|---|---|
| <0.5 | 73 |
| 0.5-2 | 252 |
| 2-5 | 35 |
| >=5 | 23 |

## 五、协议分布

| 协议 | 数量 |
|---|---|
| ss | 160 |
| vmess | 95 |
| vless | 52 |
| socks5 | 50 |
| http | 28 |
| trojan | 3 |
| anytls | 1 |

## 六、订阅发布

| 文件 | 节点数 | 状态 |
|---|---|---|
| `mobile.yaml` | 389 | ✅ |
| `desktop.yaml` | 389 | ✅ |
| `fast.yaml` | 163 | ✅ |
| `stable.yaml` | 379 | ✅ |
| `mobile-compat.yaml` | 336 | ✅ |
| `desktop-compat.yaml` | 336 | ✅ |

---

**说明**：以上数据全部来自本次真实运行。「TCP 可达」仅表示端口能连上，不代表代理可用；「握手成功」「代理请求成功」「测速成功」才是真实可用性的分级证据。
