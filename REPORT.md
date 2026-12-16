# REPORT

> 生成时间：2026-12-16T06:43:27Z  
> 运行 ID：`49735493147`  
> Commit：`02ca3396`  
> 耗时：734.5 秒

## 一、来源

- 启用来源：9 个
- 成功：9 个
- 失败：0 个

| 源 | 状态 | 抓取 | 错误 |
|---|---|---|---|
| ruk1ng001 | ✅ | 404 | — |
| ermaozi | ✅ | 356 | — |
| pawdroid | ✅ | 0 | — |
| anaer | ✅ | 1798 | — |
| barabama | ✅ | 1288 | — |
| w1770946466 | ✅ | 186 | — |
| mahdibland | ✅ | 59 | — |
| peasoft | ✅ | 0 | — |
| ripaojiedian | ✅ | 12 | — |

## 二、漏斗

| 阶段 | 数量 | 占候选 |
|---|---|---|
| 候选池 | 4103 | 100% |
| 解析成功 | 4103 | 100% |
| 去重后 | 4103 | 100% |
| 安全通过 | 3683 | 90% |
| TCP 可达 | 696 | 19% |
| 握手成功 | 322 | 9% |
| 代理请求成功 | 319 | 9% |
| 测速成功 | 312 | 8% |

## 三、安全

- 拒绝：420 个

| 拒绝码 | 数量 |
|---|---|
| `dns_unresolved` | 308 |
| `ip_literal_sni` | 77 |
| `protocol_not_allowed` | 16 |
| `denied_ip:loopback` | 11 |
| `invalid_domain` | 8 |

- 丢弃未知字段：`{"servername": 28, "tls": 81, "x-toolall-mihomo": 246, "sub_tag": 1113, "delay": 4, "skip-cert-verify": 13, "country": 2, "auth": 1, "encryption": 350, "xhttp-opts": 67, "security": 11, "headerType": 7, "ech-opts": 9, "allowInsecure": 4, "fp": 4, "ech": 2, "insecure": 4, "http-opts": 10, "network": 3, "sni": 4, "alpn": 25}`
- 强制改写字段：`{"skip-cert-verify": 2406}`

## 四、性能

### 延迟（实测）

- 样本：322
- 最小 / 中位 / 最大：8 / 176 / 1096 ms

| 区间 | 数量 |
|---|---|
| <100ms | 38 |
| 100-300ms | 245 |
| 300-800ms | 33 |
| >=800ms | 6 |

### 下载速度（实测）

- 样本：312
- 最小 / 最大：0.05 / 13.94 Mbps

| 区间 | 数量 |
|---|---|
| <0.5 | 128 |
| 0.5-2 | 165 |
| 2-5 | 13 |
| >=5 | 6 |

## 五、协议分布

| 协议 | 数量 |
|---|---|
| ss | 106 |
| vless | 75 |
| socks5 | 69 |
| vmess | 40 |
| http | 25 |
| trojan | 4 |

## 六、订阅发布

| 文件 | 节点数 | 状态 |
|---|---|---|
| `mobile.yaml` | 319 | ✅ |
| `desktop.yaml` | 319 | ✅ |
| `fast.yaml` | 58 | ✅ |
| `stable.yaml` | 293 | ✅ |
| `mobile-compat.yaml` | 244 | ✅ |
| `desktop-compat.yaml` | 244 | ✅ |

---

**说明**：以上数据全部来自本次真实运行。「TCP 可达」仅表示端口能连上，不代表代理可用；「握手成功」「代理请求成功」「测速成功」才是真实可用性的分级证据。
