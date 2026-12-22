# REPORT

> 生成时间：2026-12-22T06:48:20Z  
> 运行 ID：`50991781553`  
> Commit：`d3387351`  
> 耗时：730.0 秒

## 一、来源

- 启用来源：9 个
- 成功：9 个
- 失败：0 个

| 源 | 状态 | 抓取 | 错误 |
|---|---|---|---|
| ruk1ng001 | ✅ | 362 | — |
| ermaozi | ✅ | 369 | — |
| pawdroid | ✅ | 0 | — |
| anaer | ✅ | 2498 | — |
| barabama | ✅ | 2866 | — |
| w1770946466 | ✅ | 184 | — |
| mahdibland | ✅ | 14 | — |
| peasoft | ✅ | 32 | — |
| ripaojiedian | ✅ | 15 | — |

## 二、漏斗

| 阶段 | 数量 | 占候选 |
|---|---|---|
| 候选池 | 6340 | 100% |
| 解析成功 | 6340 | 100% |
| 去重后 | 6340 | 100% |
| 安全通过 | 6085 | 96% |
| TCP 可达 | 696 | 11% |
| 握手成功 | 408 | 7% |
| 代理请求成功 | 401 | 7% |
| 测速成功 | 394 | 6% |

## 三、安全

- 拒绝：255 个

| 拒绝码 | 数量 |
|---|---|
| `dns_unresolved` | 118 |
| `ip_literal_sni` | 91 |
| `protocol_not_allowed` | 28 |
| `denied_ip:loopback` | 10 |
| `invalid_domain` | 7 |
| `dns_points_to_denied:loopback` | 1 |

- 丢弃未知字段：`{"x-toolall-mihomo": 189, "tls": 106, "sub_tag": 2483, "username": 1, "country": 5, "delay": 4, "http-opts": 10, "servername": 33, "encryption": 267, "xhttp-opts": 65, "auth": 6, "security": 11, "headerType": 7, "ech-opts": 9, "allowInsecure": 4, "fp": 4, "ech": 2, "insecure": 4, "network": 1, "skip-cert-verify": 39, "sni": 69, "reality-opts": 1, "alpn": 13}`
- 强制改写字段：`{"skip-cert-verify": 4153}`

## 四、性能

### 延迟（实测）

- 样本：408
- 最小 / 中位 / 最大：4 / 102 / 1408 ms

| 区间 | 数量 |
|---|---|
| <100ms | 189 |
| 100-300ms | 200 |
| 300-800ms | 15 |
| >=800ms | 4 |

### 下载速度（实测）

- 样本：394
- 最小 / 最大：0.04 / 20.95 Mbps

| 区间 | 数量 |
|---|---|
| <0.5 | 82 |
| 0.5-2 | 257 |
| 2-5 | 44 |
| >=5 | 11 |

## 五、协议分布

| 协议 | 数量 |
|---|---|
| ss | 161 |
| vmess | 115 |
| socks5 | 52 |
| vless | 46 |
| http | 26 |
| trojan | 1 |

## 六、订阅发布

| 文件 | 节点数 | 状态 |
|---|---|---|
| `mobile.yaml` | 401 | ✅ |
| `desktop.yaml` | 401 | ✅ |
| `fast.yaml` | 264 | ✅ |
| `stable.yaml` | 387 | ✅ |
| `mobile-compat.yaml` | 355 | ✅ |
| `desktop-compat.yaml` | 355 | ✅ |

---

**说明**：以上数据全部来自本次真实运行。「TCP 可达」仅表示端口能连上，不代表代理可用；「握手成功」「代理请求成功」「测速成功」才是真实可用性的分级证据。
