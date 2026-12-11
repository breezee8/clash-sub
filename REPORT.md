# REPORT

> 生成时间：2026-12-11T13:15:30Z  
> 运行 ID：`48788543150`  
> Commit：`cfc64179`  
> 耗时：604.2 秒

## 一、来源

- 启用来源：9 个
- 成功：9 个
- 失败：0 个

| 源 | 状态 | 抓取 | 错误 |
|---|---|---|---|
| ruk1ng001 | ✅ | 320 | — |
| ermaozi | ✅ | 270 | — |
| pawdroid | ✅ | 0 | — |
| anaer | ✅ | 2320 | — |
| barabama | ✅ | 360 | — |
| w1770946466 | ✅ | 188 | — |
| mahdibland | ✅ | 100 | — |
| peasoft | ✅ | 0 | — |
| ripaojiedian | ✅ | 12 | — |

## 二、漏斗

| 阶段 | 数量 | 占候选 |
|---|---|---|
| 候选池 | 3570 | 100% |
| 解析成功 | 3570 | 100% |
| 去重后 | 3570 | 100% |
| 安全通过 | 3368 | 94% |
| TCP 可达 | 696 | 21% |
| 握手成功 | 248 | 7% |
| 代理请求成功 | 245 | 7% |
| 测速成功 | 242 | 7% |

## 三、安全

- 拒绝：202 个

| 拒绝码 | 数量 |
|---|---|
| `dns_unresolved` | 115 |
| `ip_literal_sni` | 59 |
| `protocol_not_allowed` | 12 |
| `denied_ip:loopback` | 10 |
| `invalid_domain` | 6 |

- 丢弃未知字段：`{"x-toolall-mihomo": 148, "encryption": 140, "http-opts": 5, "sub_tag": 112, "delay": 3, "tls": 93, "sni": 5, "country": 2, "client-fingerprint": 1, "auth": 8, "xhttp-opts": 39, "security": 11, "headerType": 7, "ech-opts": 9, "servername": 23, "allowInsecure": 4, "fp": 4, "ech": 2, "insecure": 4, "network": 1, "skip-cert-verify": 15, "alpn": 1}`
- 强制改写字段：`{"skip-cert-verify": 1986}`

## 四、性能

### 延迟（实测）

- 样本：248
- 最小 / 中位 / 最大：7 / 115 / 2418 ms

| 区间 | 数量 |
|---|---|
| <100ms | 99 |
| 100-300ms | 104 |
| 300-800ms | 37 |
| >=800ms | 8 |

### 下载速度（实测）

- 样本：242
- 最小 / 最大：0.05 / 11.98 Mbps

| 区间 | 数量 |
|---|---|
| <0.5 | 76 |
| 0.5-2 | 107 |
| 2-5 | 15 |
| >=5 | 44 |

## 五、协议分布

| 协议 | 数量 |
|---|---|
| vless | 73 |
| http | 71 |
| ss | 66 |
| socks5 | 23 |
| vmess | 10 |
| trojan | 1 |
| anytls | 1 |

## 六、订阅发布

| 文件 | 节点数 | 状态 |
|---|---|---|
| `mobile.yaml` | 245 | ✅ |
| `desktop.yaml` | 245 | ✅ |
| `fast.yaml` | 138 | ✅ |
| `stable.yaml` | 216 | ✅ |
| `mobile-compat.yaml` | 171 | ✅ |
| `desktop-compat.yaml` | 171 | ✅ |

---

**说明**：以上数据全部来自本次真实运行。「TCP 可达」仅表示端口能连上，不代表代理可用；「握手成功」「代理请求成功」「测速成功」才是真实可用性的分级证据。
