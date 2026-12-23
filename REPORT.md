# REPORT

> 生成时间：2026-12-23T06:49:35Z  
> 运行 ID：`51267505358`  
> Commit：`b8f9e6bc`  
> 耗时：751.7 秒

## 一、来源

- 启用来源：9 个
- 成功：9 个
- 失败：0 个

| 源 | 状态 | 抓取 | 错误 |
|---|---|---|---|
| ruk1ng001 | ✅ | 319 | — |
| ermaozi | ✅ | 380 | — |
| pawdroid | ✅ | 0 | — |
| anaer | ✅ | 1795 | — |
| barabama | ✅ | 2411 | — |
| w1770946466 | ✅ | 184 | — |
| mahdibland | ✅ | 17 | — |
| peasoft | ✅ | 13 | — |
| ripaojiedian | ✅ | 16 | — |

## 二、漏斗

| 阶段 | 数量 | 占候选 |
|---|---|---|
| 候选池 | 5135 | 100% |
| 解析成功 | 5135 | 100% |
| 去重后 | 5135 | 100% |
| 安全通过 | 4700 | 92% |
| TCP 可达 | 697 | 15% |
| 握手成功 | 362 | 8% |
| 代理请求成功 | 358 | 8% |
| 测速成功 | 349 | 7% |

## 三、安全

- 拒绝：435 个

| 拒绝码 | 数量 |
|---|---|
| `dns_unresolved` | 312 |
| `ip_literal_sni` | 59 |
| `protocol_not_allowed` | 44 |
| `denied_ip:loopback` | 11 |
| `invalid_domain` | 8 |
| `dns_points_to_denied:loopback` | 1 |

- 丢弃未知字段：`{"servername": 32, "tls": 95, "x-toolall-mihomo": 140, "sub_tag": 2070, "sni": 67, "country": 1, "delay": 1, "username": 1, "alterId": 1, "http-opts": 7, "xhttp-opts": 44, "encryption": 266, "auth": 2, "security": 11, "headerType": 7, "ech-opts": 9, "allowInsecure": 4, "fp": 4, "ech": 2, "insecure": 4, "network": 3, "skip-cert-verify": 32, "alpn": 20}`
- 强制改写字段：`{"skip-cert-verify": 3036}`

## 四、性能

### 延迟（实测）

- 样本：362
- 最小 / 中位 / 最大：8 / 147 / 1153 ms

| 区间 | 数量 |
|---|---|
| <100ms | 68 |
| 100-300ms | 271 |
| 300-800ms | 20 |
| >=800ms | 3 |

### 下载速度（实测）

- 样本：349
- 最小 / 最大：0.05 / 13.57 Mbps

| 区间 | 数量 |
|---|---|
| <0.5 | 75 |
| 0.5-2 | 231 |
| 2-5 | 33 |
| >=5 | 10 |

## 五、协议分布

| 协议 | 数量 |
|---|---|
| ss | 158 |
| vmess | 70 |
| socks5 | 52 |
| vless | 46 |
| http | 28 |
| anytls | 2 |
| trojan | 2 |

## 六、订阅发布

| 文件 | 节点数 | 状态 |
|---|---|---|
| `mobile.yaml` | 358 | ✅ |
| `desktop.yaml` | 358 | ✅ |
| `fast.yaml` | 165 | ✅ |
| `stable.yaml` | 343 | ✅ |
| `mobile-compat.yaml` | 310 | ✅ |
| `desktop-compat.yaml` | 310 | ✅ |

---

**说明**：以上数据全部来自本次真实运行。「TCP 可达」仅表示端口能连上，不代表代理可用；「握手成功」「代理请求成功」「测速成功」才是真实可用性的分级证据。
