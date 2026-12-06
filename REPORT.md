# REPORT

> 生成时间：2026-12-06T00:42:20Z  
> 运行 ID：`47588511153`  
> Commit：`e9ba259c`  
> 耗时：439.7 秒

## 一、来源

- 启用来源：9 个
- 成功：9 个
- 失败：0 个

| 源 | 状态 | 抓取 | 错误 |
|---|---|---|---|
| ruk1ng001 | ✅ | 36 | — |
| ermaozi | ✅ | 409 | — |
| pawdroid | ✅ | 0 | — |
| anaer | ✅ | 1795 | — |
| barabama | ✅ | 306 | — |
| w1770946466 | ✅ | 188 | — |
| mahdibland | ✅ | 123 | — |
| peasoft | ✅ | 0 | — |
| ripaojiedian | ✅ | 14 | — |

## 二、漏斗

| 阶段 | 数量 | 占候选 |
|---|---|---|
| 候选池 | 2871 | 100% |
| 解析成功 | 2871 | 100% |
| 去重后 | 2871 | 100% |
| 安全通过 | 2503 | 87% |
| TCP 可达 | 697 | 28% |
| 握手成功 | 205 | 8% |
| 代理请求成功 | 203 | 8% |
| 测速成功 | 201 | 8% |

## 三、安全

- 拒绝：368 个

| 拒绝码 | 数量 |
|---|---|
| `dns_unresolved` | 302 |
| `ip_literal_sni` | 34 |
| `protocol_not_allowed` | 12 |
| `denied_ip:loopback` | 11 |
| `invalid_domain` | 8 |
| `ss_plugin_present` | 1 |

- 丢弃未知字段：`{"x-toolall-mihomo": 12, "tls": 96, "skip-cert-verify": 15, "servername": 18, "sni": 6, "client-fingerprint": 5, "encryption": 146, "auth": 8, "xhttp-opts": 35, "http-opts": 8, "alpn": 3, "username": 1, "security": 11, "headerType": 7, "ech-opts": 9, "allowInsecure": 4, "fp": 4, "ech": 2, "insecure": 4, "network": 3, "sub_tag": 77}`
- 强制改写字段：`{"skip-cert-verify": 1435}`

## 四、性能

### 延迟（实测）

- 样本：205
- 最小 / 中位 / 最大：9 / 150 / 886 ms

| 区间 | 数量 |
|---|---|
| <100ms | 47 |
| 100-300ms | 130 |
| 300-800ms | 25 |
| >=800ms | 3 |

### 下载速度（实测）

- 样本：201
- 最小 / 最大：0.04 / 9.64 Mbps

| 区间 | 数量 |
|---|---|
| <0.5 | 49 |
| 0.5-2 | 122 |
| 2-5 | 13 |
| >=5 | 17 |

## 五、协议分布

| 协议 | 数量 |
|---|---|
| ss | 67 |
| vless | 52 |
| trojan | 41 |
| vmess | 18 |
| http | 12 |
| socks5 | 11 |
| anytls | 2 |

## 六、订阅发布

| 文件 | 节点数 | 状态 |
|---|---|---|
| `mobile.yaml` | 203 | ✅ |
| `desktop.yaml` | 203 | ✅ |
| `fast.yaml` | 72 | ✅ |
| `stable.yaml` | 179 | ✅ |
| `mobile-compat.yaml` | 149 | ✅ |
| `desktop-compat.yaml` | 149 | ✅ |

---

**说明**：以上数据全部来自本次真实运行。「TCP 可达」仅表示端口能连上，不代表代理可用；「握手成功」「代理请求成功」「测速成功」才是真实可用性的分级证据。
