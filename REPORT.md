# REPORT

> 生成时间：2026-12-02T13:48:01Z  
> 运行 ID：`46894166921`  
> Commit：`1a4ee664`  
> 耗时：388.5 秒

## 一、来源

- 启用来源：9 个
- 成功：9 个
- 失败：0 个

| 源 | 状态 | 抓取 | 错误 |
|---|---|---|---|
| ruk1ng001 | ✅ | 41 | — |
| ermaozi | ✅ | 407 | — |
| pawdroid | ✅ | 0 | — |
| anaer | ✅ | 2117 | — |
| barabama | ✅ | 713 | — |
| w1770946466 | ✅ | 185 | — |
| mahdibland | ✅ | 80 | — |
| peasoft | ✅ | 0 | — |
| ripaojiedian | ✅ | 14 | — |

## 二、漏斗

| 阶段 | 数量 | 占候选 |
|---|---|---|
| 候选池 | 3557 | 100% |
| 解析成功 | 3557 | 100% |
| 去重后 | 3557 | 100% |
| 安全通过 | 3351 | 94% |
| TCP 可达 | 695 | 21% |
| 握手成功 | 123 | 4% |
| 代理请求成功 | 121 | 4% |
| 测速成功 | 120 | 4% |

## 三、安全

- 拒绝：206 个

| 拒绝码 | 数量 |
|---|---|
| `dns_unresolved` | 121 |
| `ip_literal_sni` | 59 |
| `protocol_not_allowed` | 10 |
| `denied_ip:loopback` | 10 |
| `invalid_domain` | 3 |
| `dns_points_to_denied:private` | 2 |
| `ss_plugin_present` | 1 |

- 丢弃未知字段：`{"x-toolall-mihomo": 24, "skip-cert-verify": 97, "tls": 166, "sni": 7, "servername": 17, "encryption": 150, "username": 1, "xhttp-opts": 42, "auth": 8, "alpn": 7, "security": 11, "headerType": 7, "ech-opts": 9, "allowInsecure": 4, "fp": 4, "ech": 2, "insecure": 4, "http-opts": 6, "network": 1, "sub_tag": 362, "country": 1, "delay": 1}`
- 强制改写字段：`{"skip-cert-verify": 2217}`

## 四、性能

### 延迟（实测）

- 样本：123
- 最小 / 中位 / 最大：12 / 103 / 1161 ms

| 区间 | 数量 |
|---|---|
| <100ms | 53 |
| 100-300ms | 64 |
| 300-800ms | 5 |
| >=800ms | 1 |

### 下载速度（实测）

- 样本：120
- 最小 / 最大：0.08 / 7.29 Mbps

| 区间 | 数量 |
|---|---|
| <0.5 | 24 |
| 0.5-2 | 79 |
| 2-5 | 13 |
| >=5 | 4 |

## 五、协议分布

| 协议 | 数量 |
|---|---|
| ss | 62 |
| vmess | 22 |
| vless | 22 |
| socks5 | 13 |
| http | 2 |

## 六、订阅发布

| 文件 | 节点数 | 状态 |
|---|---|---|
| `mobile.yaml` | 121 | ✅ |
| `desktop.yaml` | 121 | ✅ |
| `fast.yaml` | 80 | ✅ |
| `stable.yaml` | 116 | ✅ |
| `mobile-compat.yaml` | 99 | ✅ |
| `desktop-compat.yaml` | 99 | ✅ |

---

**说明**：以上数据全部来自本次真实运行。「TCP 可达」仅表示端口能连上，不代表代理可用；「握手成功」「代理请求成功」「测速成功」才是真实可用性的分级证据。
