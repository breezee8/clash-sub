# REPORT

> 生成时间：2026-12-08T07:02:25Z  
> 运行 ID：`48005945681`  
> Commit：`28fb99fc`  
> 耗时：536.9 秒

## 一、来源

- 启用来源：9 个
- 成功：9 个
- 失败：0 个

| 源 | 状态 | 抓取 | 错误 |
|---|---|---|---|
| ruk1ng001 | ✅ | 34 | — |
| ermaozi | ✅ | 373 | — |
| pawdroid | ✅ | 0 | — |
| anaer | ✅ | 2335 | — |
| barabama | ✅ | 354 | — |
| w1770946466 | ✅ | 188 | — |
| mahdibland | ✅ | 110 | — |
| peasoft | ✅ | 0 | — |
| ripaojiedian | ✅ | 10 | — |

## 二、漏斗

| 阶段 | 数量 | 占候选 |
|---|---|---|
| 候选池 | 3404 | 100% |
| 解析成功 | 3404 | 100% |
| 去重后 | 3404 | 100% |
| 安全通过 | 3217 | 95% |
| TCP 可达 | 697 | 22% |
| 握手成功 | 159 | 5% |
| 代理请求成功 | 155 | 5% |
| 测速成功 | 150 | 5% |

## 三、安全

- 拒绝：187 个

| 拒绝码 | 数量 |
|---|---|
| `dns_unresolved` | 114 |
| `ip_literal_sni` | 43 |
| `protocol_not_allowed` | 14 |
| `denied_ip:loopback` | 10 |
| `invalid_domain` | 6 |

- 丢弃未知字段：`{"x-toolall-mihomo": 12, "skip-cert-verify": 16, "tls": 97, "servername": 30, "sni": 6, "encryption": 141, "xhttp-opts": 29, "alpn": 3, "username": 2, "auth": 13, "security": 11, "headerType": 7, "ech-opts": 9, "allowInsecure": 4, "fp": 4, "ech": 2, "insecure": 4, "http-opts": 4, "network": 1, "sub_tag": 88}`
- 强制改写字段：`{"skip-cert-verify": 1829}`

## 四、性能

### 延迟（实测）

- 样本：159
- 最小 / 中位 / 最大：6 / 153 / 1370 ms

| 区间 | 数量 |
|---|---|
| <100ms | 34 |
| 100-300ms | 112 |
| 300-800ms | 9 |
| >=800ms | 4 |

### 下载速度（实测）

- 样本：150
- 最小 / 最大：0.05 / 8.14 Mbps

| 区间 | 数量 |
|---|---|
| <0.5 | 29 |
| 0.5-2 | 98 |
| 2-5 | 19 |
| >=5 | 4 |

## 五、协议分布

| 协议 | 数量 |
|---|---|
| ss | 68 |
| vless | 32 |
| vmess | 28 |
| socks5 | 10 |
| http | 8 |
| anytls | 7 |
| trojan | 2 |

## 六、订阅发布

| 文件 | 节点数 | 状态 |
|---|---|---|
| `mobile.yaml` | 155 | ✅ |
| `desktop.yaml` | 155 | ✅ |
| `fast.yaml` | 54 | ✅ |
| `stable.yaml` | 146 | ✅ |
| `mobile-compat.yaml` | 116 | ✅ |
| `desktop-compat.yaml` | 116 | ✅ |

---

**说明**：以上数据全部来自本次真实运行。「TCP 可达」仅表示端口能连上，不代表代理可用；「握手成功」「代理请求成功」「测速成功」才是真实可用性的分级证据。
