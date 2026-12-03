# REPORT

> 生成时间：2026-12-03T01:50:49Z  
> 运行 ID：`47014184646`  
> Commit：`1076c579`  
> 耗时：319.6 秒

## 一、来源

- 启用来源：9 个
- 成功：9 个
- 失败：0 个

| 源 | 状态 | 抓取 | 错误 |
|---|---|---|---|
| ruk1ng001 | ✅ | 41 | — |
| ermaozi | ✅ | 406 | — |
| pawdroid | ✅ | 0 | — |
| anaer | ✅ | 2117 | — |
| barabama | ✅ | 713 | — |
| w1770946466 | ✅ | 185 | — |
| mahdibland | ✅ | 80 | — |
| peasoft | ✅ | 2 | — |
| ripaojiedian | ✅ | 14 | — |

## 二、漏斗

| 阶段 | 数量 | 占候选 |
|---|---|---|
| 候选池 | 3558 | 100% |
| 解析成功 | 3558 | 100% |
| 去重后 | 3558 | 100% |
| 安全通过 | 3353 | 94% |
| TCP 可达 | 698 | 21% |
| 握手成功 | 168 | 5% |
| 代理请求成功 | 168 | 5% |
| 测速成功 | 167 | 5% |

## 三、安全

- 拒绝：205 个

| 拒绝码 | 数量 |
|---|---|
| `dns_unresolved` | 121 |
| `ip_literal_sni` | 60 |
| `protocol_not_allowed` | 10 |
| `denied_ip:loopback` | 10 |
| `invalid_domain` | 3 |
| `ss_plugin_present` | 1 |

- 丢弃未知字段：`{"x-toolall-mihomo": 24, "skip-cert-verify": 97, "tls": 166, "sni": 7, "servername": 17, "encryption": 149, "username": 1, "xhttp-opts": 53, "auth": 2, "alpn": 7, "http-opts": 8, "security": 11, "headerType": 7, "ech-opts": 9, "allowInsecure": 4, "fp": 4, "ech": 2, "insecure": 4, "network": 1, "sub_tag": 361, "country": 1, "delay": 1}`
- 强制改写字段：`{"skip-cert-verify": 2220}`

## 四、性能

### 延迟（实测）

- 样本：168
- 最小 / 中位 / 最大：9 / 103 / 694 ms

| 区间 | 数量 |
|---|---|
| <100ms | 71 |
| 100-300ms | 90 |
| 300-800ms | 7 |
| >=800ms | 0 |

### 下载速度（实测）

- 样本：167
- 最小 / 最大：0.1 / 10.08 Mbps

| 区间 | 数量 |
|---|---|
| <0.5 | 21 |
| 0.5-2 | 119 |
| 2-5 | 15 |
| >=5 | 12 |

## 五、协议分布

| 协议 | 数量 |
|---|---|
| ss | 75 |
| vless | 52 |
| vmess | 22 |
| socks5 | 14 |
| http | 3 |
| trojan | 2 |

## 六、订阅发布

| 文件 | 节点数 | 状态 |
|---|---|---|
| `mobile.yaml` | 168 | ✅ |
| `desktop.yaml` | 168 | ✅ |
| `fast.yaml` | 108 | ✅ |
| `stable.yaml` | 163 | ✅ |
| `mobile-compat.yaml` | 116 | ✅ |
| `desktop-compat.yaml` | 116 | ✅ |

---

**说明**：以上数据全部来自本次真实运行。「TCP 可达」仅表示端口能连上，不代表代理可用；「握手成功」「代理请求成功」「测速成功」才是真实可用性的分级证据。
