# REPORT

> 生成时间：2026-12-02T01:31:44Z  
> 运行 ID：`46787014214`  
> Commit：`1b064e83`  
> 耗时：381.3 秒

## 一、来源

- 启用来源：9 个
- 成功：9 个
- 失败：0 个

| 源 | 状态 | 抓取 | 错误 |
|---|---|---|---|
| ruk1ng001 | ✅ | 50 | — |
| ermaozi | ✅ | 370 | — |
| pawdroid | ✅ | 0 | — |
| anaer | ✅ | 2073 | — |
| barabama | ✅ | 708 | — |
| w1770946466 | ✅ | 185 | — |
| mahdibland | ✅ | 84 | — |
| peasoft | ✅ | 4 | — |
| ripaojiedian | ✅ | 15 | — |

## 二、漏斗

| 阶段 | 数量 | 占候选 |
|---|---|---|
| 候选池 | 3489 | 100% |
| 解析成功 | 3489 | 100% |
| 去重后 | 3489 | 100% |
| 安全通过 | 3284 | 94% |
| TCP 可达 | 699 | 21% |
| 握手成功 | 155 | 5% |
| 代理请求成功 | 154 | 5% |
| 测速成功 | 154 | 5% |

## 三、安全

- 拒绝：205 个

| 拒绝码 | 数量 |
|---|---|
| `dns_unresolved` | 121 |
| `ip_literal_sni` | 61 |
| `denied_ip:loopback` | 10 |
| `protocol_not_allowed` | 7 |
| `invalid_domain` | 3 |
| `dns_points_to_denied:private` | 2 |
| `ss_plugin_present` | 1 |

- 丢弃未知字段：`{"x-toolall-mihomo": 24, "skip-cert-verify": 93, "tls": 175, "servername": 17, "sni": 5, "encryption": 141, "xhttp-opts": 48, "auth": 3, "http-opts": 7, "alpn": 7, "security": 11, "headerType": 7, "ech-opts": 9, "allowInsecure": 4, "fp": 4, "ech": 2, "insecure": 4, "network": 1, "sub_tag": 361, "country": 1, "delay": 1}`
- 强制改写字段：`{"skip-cert-verify": 2198}`

## 四、性能

### 延迟（实测）

- 样本：155
- 最小 / 中位 / 最大：11 / 162 / 1456 ms

| 区间 | 数量 |
|---|---|
| <100ms | 41 |
| 100-300ms | 105 |
| 300-800ms | 7 |
| >=800ms | 2 |

### 下载速度（实测）

- 样本：154
- 最小 / 最大：0.11 / 10.38 Mbps

| 区间 | 数量 |
|---|---|
| <0.5 | 27 |
| 0.5-2 | 105 |
| 2-5 | 15 |
| >=5 | 7 |

## 五、协议分布

| 协议 | 数量 |
|---|---|
| ss | 68 |
| vless | 51 |
| vmess | 22 |
| socks5 | 8 |
| http | 3 |
| trojan | 2 |

## 六、订阅发布

| 文件 | 节点数 | 状态 |
|---|---|---|
| `mobile.yaml` | 154 | ✅ |
| `desktop.yaml` | 154 | ✅ |
| `fast.yaml` | 49 | ✅ |
| `stable.yaml` | 147 | ✅ |
| `mobile-compat.yaml` | 103 | ✅ |
| `desktop-compat.yaml` | 103 | ✅ |

---

**说明**：以上数据全部来自本次真实运行。「TCP 可达」仅表示端口能连上，不代表代理可用；「握手成功」「代理请求成功」「测速成功」才是真实可用性的分级证据。
