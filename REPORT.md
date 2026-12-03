# REPORT

> 生成时间：2026-12-03T08:08:02Z  
> 运行 ID：`47062656094`  
> Commit：`2c5a92b4`  
> 耗时：453.0 秒

## 一、来源

- 启用来源：9 个
- 成功：9 个
- 失败：0 个

| 源 | 状态 | 抓取 | 错误 |
|---|---|---|---|
| ruk1ng001 | ✅ | 32 | — |
| ermaozi | ✅ | 412 | — |
| pawdroid | ✅ | 0 | — |
| anaer | ✅ | 2117 | — |
| barabama | ✅ | 303 | — |
| w1770946466 | ✅ | 188 | — |
| mahdibland | ✅ | 117 | — |
| peasoft | ✅ | 2 | — |
| ripaojiedian | ✅ | 14 | — |

## 二、漏斗

| 阶段 | 数量 | 占候选 |
|---|---|---|
| 候选池 | 3185 | 100% |
| 解析成功 | 3185 | 100% |
| 去重后 | 3185 | 100% |
| 安全通过 | 3011 | 95% |
| TCP 可达 | 696 | 23% |
| 握手成功 | 139 | 5% |
| 代理请求成功 | 139 | 5% |
| 测速成功 | 138 | 5% |

## 三、安全

- 拒绝：174 个

| 拒绝码 | 数量 |
|---|---|
| `dns_unresolved` | 111 |
| `ip_literal_sni` | 40 |
| `protocol_not_allowed` | 10 |
| `denied_ip:loopback` | 10 |
| `invalid_domain` | 3 |

- 丢弃未知字段：`{"x-toolall-mihomo": 14, "skip-cert-verify": 11, "tls": 81, "sni": 7, "servername": 20, "encryption": 142, "username": 1, "xhttp-opts": 52, "auth": 2, "alpn": 3, "http-opts": 8, "security": 11, "headerType": 7, "ech-opts": 9, "allowInsecure": 4, "fp": 4, "ech": 2, "insecure": 4, "network": 1, "sub_tag": 55}`
- 强制改写字段：`{"skip-cert-verify": 1862}`

## 四、性能

### 延迟（实测）

- 样本：139
- 最小 / 中位 / 最大：18 / 131 / 2236 ms

| 区间 | 数量 |
|---|---|
| <100ms | 31 |
| 100-300ms | 94 |
| 300-800ms | 10 |
| >=800ms | 4 |

### 下载速度（实测）

- 样本：138
- 最小 / 最大：0.04 / 4.9 Mbps

| 区间 | 数量 |
|---|---|
| <0.5 | 34 |
| 0.5-2 | 88 |
| 2-5 | 16 |
| >=5 | 0 |

## 五、协议分布

| 协议 | 数量 |
|---|---|
| ss | 67 |
| vless | 33 |
| vmess | 20 |
| socks5 | 15 |
| http | 3 |
| trojan | 1 |

## 六、订阅发布

| 文件 | 节点数 | 状态 |
|---|---|---|
| `mobile.yaml` | 139 | ✅ |
| `desktop.yaml` | 139 | ✅ |
| `fast.yaml` | 87 | ✅ |
| `stable.yaml` | 131 | ✅ |
| `mobile-compat.yaml` | 106 | ✅ |
| `desktop-compat.yaml` | 106 | ✅ |

---

**说明**：以上数据全部来自本次真实运行。「TCP 可达」仅表示端口能连上，不代表代理可用；「握手成功」「代理请求成功」「测速成功」才是真实可用性的分级证据。
