# REPORT

> 生成时间：2026-12-26T00:34:21Z  
> 运行 ID：`51870494744`  
> Commit：`ceade661`  
> 耗时：562.9 秒

## 一、来源

- 启用来源：9 个
- 成功：9 个
- 失败：0 个

| 源 | 状态 | 抓取 | 错误 |
|---|---|---|---|
| ruk1ng001 | ✅ | 309 | — |
| ermaozi | ✅ | 460 | — |
| pawdroid | ✅ | 0 | — |
| anaer | ✅ | 2406 | — |
| barabama | ✅ | 2409 | — |
| w1770946466 | ✅ | 184 | — |
| mahdibland | ✅ | 23 | — |
| peasoft | ✅ | 0 | — |
| ripaojiedian | ✅ | 17 | — |

## 二、漏斗

| 阶段 | 数量 | 占候选 |
|---|---|---|
| 候选池 | 5808 | 100% |
| 解析成功 | 5808 | 100% |
| 去重后 | 5808 | 100% |
| 安全通过 | 5558 | 96% |
| TCP 可达 | 698 | 13% |
| 握手成功 | 317 | 6% |
| 代理请求成功 | 310 | 6% |
| 测速成功 | 303 | 5% |

## 三、安全

- 拒绝：250 个

| 拒绝码 | 数量 |
|---|---|
| `dns_unresolved` | 127 |
| `ip_literal_sni` | 63 |
| `protocol_not_allowed` | 43 |
| `denied_ip:loopback` | 10 |
| `invalid_domain` | 6 |
| `dns_points_to_denied:loopback` | 1 |

- 丢弃未知字段：`{"x-toolall-mihomo": 135, "sub_tag": 2061, "tls": 97, "encryption": 253, "servername": 26, "xhttp-opts": 46, "http-opts": 6, "alpn": 18, "delay": 1, "security": 11, "headerType": 7, "ech-opts": 9, "allowInsecure": 4, "fp": 4, "ech": 2, "insecure": 4, "network": 1, "skip-cert-verify": 33, "sni": 66}`
- 强制改写字段：`{"skip-cert-verify": 3800}`

## 四、性能

### 延迟（实测）

- 样本：317
- 最小 / 中位 / 最大：7 / 106 / 2216 ms

| 区间 | 数量 |
|---|---|
| <100ms | 132 |
| 100-300ms | 169 |
| 300-800ms | 15 |
| >=800ms | 1 |

### 下载速度（实测）

- 样本：303
- 最小 / 最大：0.06 / 18.5 Mbps

| 区间 | 数量 |
|---|---|
| <0.5 | 62 |
| 0.5-2 | 210 |
| 2-5 | 20 |
| >=5 | 11 |

## 五、协议分布

| 协议 | 数量 |
|---|---|
| ss | 154 |
| vless | 62 |
| socks5 | 38 |
| vmess | 27 |
| http | 23 |
| trojan | 4 |
| anytls | 2 |

## 六、订阅发布

| 文件 | 节点数 | 状态 |
|---|---|---|
| `mobile.yaml` | 310 | ✅ |
| `desktop.yaml` | 310 | ✅ |
| `fast.yaml` | 207 | ✅ |
| `stable.yaml` | 300 | ✅ |
| `mobile-compat.yaml` | 246 | ✅ |
| `desktop-compat.yaml` | 246 | ✅ |

---

**说明**：以上数据全部来自本次真实运行。「TCP 可达」仅表示端口能连上，不代表代理可用；「握手成功」「代理请求成功」「测速成功」才是真实可用性的分级证据。
