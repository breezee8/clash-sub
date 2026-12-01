# REPORT

> 生成时间：2026-12-01T01:02:45Z  
> 运行 ID：`46549230193`  
> Commit：`ae331b9c`  
> 耗时：396.1 秒

## 一、来源

- 启用来源：9 个
- 成功：9 个
- 失败：0 个

| 源 | 状态 | 抓取 | 错误 |
|---|---|---|---|
| ruk1ng001 | ✅ | 43 | — |
| ermaozi | ✅ | 341 | — |
| pawdroid | ✅ | 0 | — |
| anaer | ✅ | 2058 | — |
| barabama | ✅ | 713 | — |
| w1770946466 | ✅ | 185 | — |
| mahdibland | ✅ | 67 | — |
| peasoft | ✅ | 0 | — |
| ripaojiedian | ✅ | 15 | — |

## 二、漏斗

| 阶段 | 数量 | 占候选 |
|---|---|---|
| 候选池 | 3422 | 100% |
| 解析成功 | 3422 | 100% |
| 去重后 | 3422 | 100% |
| 安全通过 | 3222 | 94% |
| TCP 可达 | 698 | 22% |
| 握手成功 | 162 | 5% |
| 代理请求成功 | 161 | 5% |
| 测速成功 | 158 | 5% |

## 三、安全

- 拒绝：200 个

| 拒绝码 | 数量 |
|---|---|
| `dns_unresolved` | 119 |
| `ip_literal_sni` | 59 |
| `denied_ip:loopback` | 10 |
| `protocol_not_allowed` | 7 |
| `invalid_domain` | 3 |
| `dns_points_to_denied:private` | 2 |

- 丢弃未知字段：`{"x-toolall-mihomo": 17, "tls": 162, "servername": 20, "sni": 6, "skip-cert-verify": 93, "encryption": 140, "alpn": 6, "xhttp-opts": 58, "security": 11, "headerType": 7, "ech-opts": 9, "allowInsecure": 4, "fp": 4, "ech": 2, "insecure": 4, "http-opts": 6, "network": 1, "sub_tag": 361, "country": 1, "delay": 1}`
- 强制改写字段：`{"skip-cert-verify": 2143}`

## 四、性能

### 延迟（实测）

- 样本：162
- 最小 / 中位 / 最大：22 / 134 / 2793 ms

| 区间 | 数量 |
|---|---|
| <100ms | 31 |
| 100-300ms | 120 |
| 300-800ms | 8 |
| >=800ms | 3 |

### 下载速度（实测）

- 样本：158
- 最小 / 最大：0.04 / 5.3 Mbps

| 区间 | 数量 |
|---|---|
| <0.5 | 29 |
| 0.5-2 | 106 |
| 2-5 | 22 |
| >=5 | 1 |

## 五、协议分布

| 协议 | 数量 |
|---|---|
| ss | 69 |
| vless | 51 |
| vmess | 28 |
| http | 5 |
| socks5 | 5 |
| trojan | 3 |

## 六、订阅发布

| 文件 | 节点数 | 状态 |
|---|---|---|
| `mobile.yaml` | 161 | ✅ |
| `desktop.yaml` | 161 | ✅ |
| `fast.yaml` | 67 | ✅ |
| `stable.yaml` | 151 | ✅ |
| `mobile-compat.yaml` | 110 | ✅ |
| `desktop-compat.yaml` | 110 | ✅ |

---

**说明**：以上数据全部来自本次真实运行。「TCP 可达」仅表示端口能连上，不代表代理可用；「握手成功」「代理请求成功」「测速成功」才是真实可用性的分级证据。
