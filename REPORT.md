# REPORT

> 生成时间：2026-12-24T00:41:03Z  
> 运行 ID：`51472796340`  
> Commit：`32440028`  
> 耗时：920.8 秒

## 一、来源

- 启用来源：9 个
- 成功：9 个
- 失败：0 个

| 源 | 状态 | 抓取 | 错误 |
|---|---|---|---|
| ruk1ng001 | ✅ | 319 | — |
| ermaozi | ✅ | 285 | — |
| pawdroid | ✅ | 0 | — |
| anaer | ✅ | 2422 | — |
| barabama | ✅ | 2406 | — |
| w1770946466 | ✅ | 184 | — |
| mahdibland | ✅ | 22 | — |
| peasoft | ✅ | 0 | — |
| ripaojiedian | ✅ | 16 | — |

## 二、漏斗

| 阶段 | 数量 | 占候选 |
|---|---|---|
| 候选池 | 5654 | 100% |
| 解析成功 | 5654 | 100% |
| 去重后 | 5654 | 100% |
| 安全通过 | 5424 | 96% |
| TCP 可达 | 697 | 13% |
| 握手成功 | 305 | 6% |
| 代理请求成功 | 303 | 6% |
| 测速成功 | 291 | 5% |

## 三、安全

- 拒绝：230 个

| 拒绝码 | 数量 |
|---|---|
| `dns_unresolved` | 117 |
| `ip_literal_sni` | 58 |
| `protocol_not_allowed` | 38 |
| `denied_ip:loopback` | 10 |
| `invalid_domain` | 6 |
| `dns_points_to_denied:loopback` | 1 |

- 丢弃未知字段：`{"servername": 32, "tls": 101, "x-toolall-mihomo": 139, "sub_tag": 2063, "sni": 67, "country": 1, "delay": 3, "username": 1, "alterId": 1, "http-opts": 6, "encryption": 258, "xhttp-opts": 41, "security": 11, "headerType": 7, "ech-opts": 9, "allowInsecure": 4, "fp": 4, "ech": 2, "insecure": 4, "network": 2, "skip-cert-verify": 33, "alpn": 20}`
- 强制改写字段：`{"skip-cert-verify": 3680}`

## 四、性能

### 延迟（实测）

- 样本：305
- 最小 / 中位 / 最大：9 / 156 / 1501 ms

| 区间 | 数量 |
|---|---|
| <100ms | 56 |
| 100-300ms | 235 |
| 300-800ms | 12 |
| >=800ms | 2 |

### 下载速度（实测）

- 样本：291
- 最小 / 最大：0.09 / 10.29 Mbps

| 区间 | 数量 |
|---|---|
| <0.5 | 67 |
| 0.5-2 | 192 |
| 2-5 | 26 |
| >=5 | 6 |

## 五、协议分布

| 协议 | 数量 |
|---|---|
| ss | 146 |
| socks5 | 53 |
| vless | 39 |
| vmess | 35 |
| http | 24 |
| trojan | 4 |
| anytls | 2 |

## 六、订阅发布

| 文件 | 节点数 | 状态 |
|---|---|---|
| `mobile.yaml` | 303 | ✅ |
| `desktop.yaml` | 303 | ✅ |
| `fast.yaml` | 104 | ✅ |
| `stable.yaml` | 290 | ✅ |
| `mobile-compat.yaml` | 262 | ✅ |
| `desktop-compat.yaml` | 262 | ✅ |

---

**说明**：以上数据全部来自本次真实运行。「TCP 可达」仅表示端口能连上，不代表代理可用；「握手成功」「代理请求成功」「测速成功」才是真实可用性的分级证据。
