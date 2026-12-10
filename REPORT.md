# REPORT

> 生成时间：2026-12-10T01:09:12Z  
> 运行 ID：`48444727564`  
> Commit：`06fac057`  
> 耗时：502.2 秒

## 一、来源

- 启用来源：9 个
- 成功：9 个
- 失败：0 个

| 源 | 状态 | 抓取 | 错误 |
|---|---|---|---|
| ruk1ng001 | ✅ | 295 | — |
| ermaozi | ✅ | 293 | — |
| pawdroid | ✅ | 0 | — |
| anaer | ✅ | 2302 | — |
| barabama | ✅ | 358 | — |
| w1770946466 | ✅ | 188 | — |
| mahdibland | ✅ | 84 | — |
| peasoft | ✅ | 0 | — |
| ripaojiedian | ✅ | 15 | — |

## 二、漏斗

| 阶段 | 数量 | 占候选 |
|---|---|---|
| 候选池 | 3535 | 100% |
| 解析成功 | 3535 | 100% |
| 去重后 | 3535 | 100% |
| 安全通过 | 3348 | 95% |
| TCP 可达 | 698 | 21% |
| 握手成功 | 298 | 9% |
| 代理请求成功 | 296 | 9% |
| 测速成功 | 294 | 9% |

## 三、安全

- 拒绝：187 个

| 拒绝码 | 数量 |
|---|---|
| `dns_unresolved` | 115 |
| `ip_literal_sni` | 46 |
| `protocol_not_allowed` | 10 |
| `denied_ip:loopback` | 10 |
| `invalid_domain` | 6 |

- 丢弃未知字段：`{"x-toolall-mihomo": 114, "sub_tag": 107, "delay": 3, "skip-cert-verify": 15, "tls": 92, "country": 2, "alterId": 1, "encryption": 142, "http-opts": 6, "servername": 23, "auth": 6, "xhttp-opts": 68, "security": 11, "headerType": 7, "ech-opts": 9, "allowInsecure": 4, "fp": 4, "ech": 2, "insecure": 4, "network": 1, "sni": 4, "alpn": 1}`
- 强制改写字段：`{"skip-cert-verify": 2021}`

## 四、性能

### 延迟（实测）

- 样本：298
- 最小 / 中位 / 最大：7 / 161 / 1089 ms

| 区间 | 数量 |
|---|---|
| <100ms | 81 |
| 100-300ms | 177 |
| 300-800ms | 35 |
| >=800ms | 5 |

### 下载速度（实测）

- 样本：294
- 最小 / 最大：0.05 / 11.28 Mbps

| 区间 | 数量 |
|---|---|
| <0.5 | 64 |
| 0.5-2 | 208 |
| 2-5 | 3 |
| >=5 | 19 |

## 五、协议分布

| 协议 | 数量 |
|---|---|
| http | 120 |
| vless | 90 |
| ss | 63 |
| socks5 | 16 |
| trojan | 4 |
| vmess | 2 |
| anytls | 1 |

## 六、订阅发布

| 文件 | 节点数 | 状态 |
|---|---|---|
| `mobile.yaml` | 296 | ✅ |
| `desktop.yaml` | 296 | ✅ |
| `fast.yaml` | 104 | ✅ |
| `stable.yaml` | 270 | ✅ |
| `mobile-compat.yaml` | 205 | ✅ |
| `desktop-compat.yaml` | 205 | ✅ |

---

**说明**：以上数据全部来自本次真实运行。「TCP 可达」仅表示端口能连上，不代表代理可用；「握手成功」「代理请求成功」「测速成功」才是真实可用性的分级证据。
