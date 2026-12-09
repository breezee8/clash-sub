# REPORT

> 生成时间：2026-12-09T00:57:14Z  
> 运行 ID：`48199474515`  
> Commit：`69043947`  
> 耗时：428.5 秒

## 一、来源

- 启用来源：9 个
- 成功：9 个
- 失败：0 个

| 源 | 状态 | 抓取 | 错误 |
|---|---|---|---|
| ruk1ng001 | ✅ | 34 | — |
| ermaozi | ✅ | 371 | — |
| pawdroid | ✅ | 0 | — |
| anaer | ✅ | 1795 | — |
| barabama | ✅ | 362 | — |
| w1770946466 | ✅ | 188 | — |
| mahdibland | ✅ | 124 | — |
| peasoft | ✅ | 0 | — |
| ripaojiedian | ✅ | 11 | — |

## 二、漏斗

| 阶段 | 数量 | 占候选 |
|---|---|---|
| 候选池 | 2885 | 100% |
| 解析成功 | 2885 | 100% |
| 去重后 | 2885 | 100% |
| 安全通过 | 2506 | 87% |
| TCP 可达 | 698 | 28% |
| 握手成功 | 162 | 6% |
| 代理请求成功 | 161 | 6% |
| 测速成功 | 156 | 6% |

## 三、安全

- 拒绝：379 个

| 拒绝码 | 数量 |
|---|---|
| `dns_unresolved` | 308 |
| `ip_literal_sni` | 38 |
| `protocol_not_allowed` | 14 |
| `denied_ip:loopback` | 11 |
| `invalid_domain` | 8 |

- 丢弃未知字段：`{"x-toolall-mihomo": 13, "skip-cert-verify": 15, "tls": 87, "auth": 4, "encryption": 148, "xhttp-opts": 71, "alpn": 2, "username": 1, "servername": 23, "http-opts": 6, "security": 11, "headerType": 7, "ech-opts": 9, "allowInsecure": 4, "fp": 4, "ech": 2, "insecure": 4, "network": 3, "sni": 4, "sub_tag": 89}`
- 强制改写字段：`{"skip-cert-verify": 1385}`

## 四、性能

### 延迟（实测）

- 样本：162
- 最小 / 中位 / 最大：12 / 164 / 1191 ms

| 区间 | 数量 |
|---|---|
| <100ms | 40 |
| 100-300ms | 112 |
| 300-800ms | 7 |
| >=800ms | 3 |

### 下载速度（实测）

- 样本：156
- 最小 / 最大：0.06 / 11.39 Mbps

| 区间 | 数量 |
|---|---|
| <0.5 | 30 |
| 0.5-2 | 95 |
| 2-5 | 13 |
| >=5 | 18 |

## 五、协议分布

| 协议 | 数量 |
|---|---|
| ss | 69 |
| vless | 60 |
| vmess | 13 |
| socks5 | 11 |
| anytls | 4 |
| trojan | 2 |
| http | 2 |

## 六、订阅发布

| 文件 | 节点数 | 状态 |
|---|---|---|
| `mobile.yaml` | 161 | ✅ |
| `desktop.yaml` | 161 | ✅ |
| `fast.yaml` | 50 | ✅ |
| `stable.yaml` | 153 | ✅ |
| `mobile-compat.yaml` | 97 | ✅ |
| `desktop-compat.yaml` | 97 | ✅ |

---

**说明**：以上数据全部来自本次真实运行。「TCP 可达」仅表示端口能连上，不代表代理可用；「握手成功」「代理请求成功」「测速成功」才是真实可用性的分级证据。
