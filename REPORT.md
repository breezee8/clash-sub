# REPORT

> 生成时间：2026-12-22T18:38:51Z  
> 运行 ID：`51136044208`  
> Commit：`187eefb9`  
> 耗时：681.2 秒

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
| mahdibland | ✅ | 10 | — |
| peasoft | ✅ | 18 | — |
| ripaojiedian | ✅ | 15 | — |

## 二、漏斗

| 阶段 | 数量 | 占候选 |
|---|---|---|
| 候选池 | 5145 | 100% |
| 解析成功 | 5145 | 100% |
| 去重后 | 5145 | 100% |
| 安全通过 | 4719 | 92% |
| TCP 可达 | 696 | 15% |
| 握手成功 | 375 | 8% |
| 代理请求成功 | 369 | 8% |
| 测速成功 | 364 | 8% |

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
- 强制改写字段：`{"skip-cert-verify": 3055}`

## 四、性能

### 延迟（实测）

- 样本：375
- 最小 / 中位 / 最大：8 / 104 / 1832 ms

| 区间 | 数量 |
|---|---|
| <100ms | 164 |
| 100-300ms | 185 |
| 300-800ms | 21 |
| >=800ms | 5 |

### 下载速度（实测）

- 样本：364
- 最小 / 最大：0.04 / 12.46 Mbps

| 区间 | 数量 |
|---|---|
| <0.5 | 82 |
| 0.5-2 | 229 |
| 2-5 | 49 |
| >=5 | 4 |

## 五、协议分布

| 协议 | 数量 |
|---|---|
| ss | 155 |
| vmess | 95 |
| socks5 | 49 |
| vless | 41 |
| http | 27 |
| anytls | 1 |
| trojan | 1 |

## 六、订阅发布

| 文件 | 节点数 | 状态 |
|---|---|---|
| `mobile.yaml` | 369 | ✅ |
| `desktop.yaml` | 369 | ✅ |
| `fast.yaml` | 244 | ✅ |
| `stable.yaml` | 357 | ✅ |
| `mobile-compat.yaml` | 327 | ✅ |
| `desktop-compat.yaml` | 327 | ✅ |

---

**说明**：以上数据全部来自本次真实运行。「TCP 可达」仅表示端口能连上，不代表代理可用；「握手成功」「代理请求成功」「测速成功」才是真实可用性的分级证据。
