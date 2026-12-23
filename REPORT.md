# REPORT

> 生成时间：2026-12-23T18:44:25Z  
> 运行 ID：`51407115902`  
> Commit：`023a281e`  
> 耗时：888.7 秒

## 一、来源

- 启用来源：9 个
- 成功：9 个
- 失败：0 个

| 源 | 状态 | 抓取 | 错误 |
|---|---|---|---|
| ruk1ng001 | ✅ | 319 | — |
| ermaozi | ✅ | 369 | — |
| pawdroid | ✅ | 0 | — |
| anaer | ✅ | 2400 | — |
| barabama | ✅ | 2405 | — |
| w1770946466 | ✅ | 184 | — |
| mahdibland | ✅ | 18 | — |
| peasoft | ✅ | 0 | — |
| ripaojiedian | ✅ | 16 | — |

## 二、漏斗

| 阶段 | 数量 | 占候选 |
|---|---|---|
| 候选池 | 5711 | 100% |
| 解析成功 | 5711 | 100% |
| 去重后 | 5711 | 100% |
| 安全通过 | 5465 | 96% |
| TCP 可达 | 696 | 13% |
| 握手成功 | 330 | 6% |
| 代理请求成功 | 327 | 6% |
| 测速成功 | 318 | 6% |

## 三、安全

- 拒绝：246 个

| 拒绝码 | 数量 |
|---|---|
| `dns_unresolved` | 117 |
| `ip_literal_sni` | 68 |
| `protocol_not_allowed` | 44 |
| `denied_ip:loopback` | 10 |
| `invalid_domain` | 6 |
| `dns_points_to_denied:loopback` | 1 |

- 丢弃未知字段：`{"servername": 32, "tls": 99, "x-toolall-mihomo": 141, "sub_tag": 2063, "sni": 67, "country": 1, "delay": 3, "username": 1, "alterId": 1, "http-opts": 6, "xhttp-opts": 48, "encryption": 262, "auth": 3, "security": 11, "headerType": 7, "ech-opts": 9, "allowInsecure": 4, "fp": 4, "ech": 2, "insecure": 4, "network": 2, "skip-cert-verify": 32, "alpn": 20}`
- 强制改写字段：`{"skip-cert-verify": 3717}`

## 四、性能

### 延迟（实测）

- 样本：330
- 最小 / 中位 / 最大：9 / 132 / 955 ms

| 区间 | 数量 |
|---|---|
| <100ms | 65 |
| 100-300ms | 241 |
| 300-800ms | 22 |
| >=800ms | 2 |

### 下载速度（实测）

- 样本：318
- 最小 / 最大：0.05 / 8.31 Mbps

| 区间 | 数量 |
|---|---|
| <0.5 | 73 |
| 0.5-2 | 194 |
| 2-5 | 47 |
| >=5 | 4 |

## 五、协议分布

| 协议 | 数量 |
|---|---|
| ss | 154 |
| vmess | 53 |
| socks5 | 53 |
| vless | 37 |
| http | 25 |
| trojan | 3 |
| anytls | 2 |

## 六、订阅发布

| 文件 | 节点数 | 状态 |
|---|---|---|
| `mobile.yaml` | 327 | ✅ |
| `desktop.yaml` | 327 | ✅ |
| `fast.yaml` | 197 | ✅ |
| `stable.yaml` | 314 | ✅ |
| `mobile-compat.yaml` | 288 | ✅ |
| `desktop-compat.yaml` | 288 | ✅ |

---

**说明**：以上数据全部来自本次真实运行。「TCP 可达」仅表示端口能连上，不代表代理可用；「握手成功」「代理请求成功」「测速成功」才是真实可用性的分级证据。
