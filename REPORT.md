# REPORT

> 生成时间：2026-11-29T12:26:55Z  
> 运行 ID：`local`  
> Commit：`unknown`  
> 耗时：8.6 秒

## 一、来源

- 启用来源：10 个
- 成功：9 个
- 失败：1 个

| 源 | 状态 | 抓取 | 错误 |
|---|---|---|---|
| ruk1ng001 | ✅ | 47 | — |
| ermaozi | ✅ | 319 | — |
| pawdroid | ✅ | 0 | — |
| anaer | ✅ | 1795 | — |
| barabama | ✅ | 723 | — |
| w1770946466 | ✅ | 185 | — |
| mahdibland | ✅ | 80 | — |
| peasoft | ✅ | 0 | — |
| ripaojiedian | ✅ | 14 | — |
| freefq | ❌ | 0 | yaml_not_mapping |

## 二、漏斗

| 阶段 | 数量 | 占候选 |
|---|---|---|
| 候选池 | 3163 | 100% |
| 解析成功 | 3163 | 100% |
| 去重后 | 3163 | 100% |
| 安全通过 | 2774 | 88% |
| TCP 可达 | 0 | 0% |
| 握手成功 | 0 | 0% |
| 代理请求成功 | 0 | 0% |
| 测速成功 | 0 | 0% |

## 三、安全

- 拒绝：389 个

| 拒绝码 | 数量 |
|---|---|
| `dns_unresolved` | 309 |
| `ip_literal_sni` | 51 |
| `denied_ip:loopback` | 11 |
| `protocol_not_allowed` | 9 |
| `invalid_domain` | 8 |
| `ss_plugin_present` | 1 |

- 丢弃未知字段：`{"x-toolall-mihomo": 29, "tls": 164, "servername": 20, "sni": 5, "skip-cert-verify": 98, "auth": 5, "client-fingerprint": 1, "encryption": 145, "xhttp-opts": 33, "http-opts": 7, "alpn": 6, "security": 11, "headerType": 7, "ech-opts": 9, "allowInsecure": 4, "fp": 4, "ech": 2, "insecure": 4, "network": 3, "sub_tag": 370, "country": 1, "delay": 1}`
- 强制改写字段：`{"skip-cert-verify": 1699}`

## 四、性能

### 延迟（实测）

- 样本：0
- 最小 / 中位 / 最大：None / None / None ms

| 区间 | 数量 |
|---|---|
| <100ms | 0 |
| 100-300ms | 0 |
| 300-800ms | 0 |
| >=800ms | 0 |

### 下载速度（实测）

- 样本：0
- 最小 / 最大：None / None Mbps

| 区间 | 数量 |
|---|---|
| <0.5 | 0 |
| 0.5-2 | 0 |
| 2-5 | 0 |
| >=5 | 0 |

## 五、协议分布

| 协议 | 数量 |
|---|---|

## 六、订阅发布

| 文件 | 节点数 | 状态 |
|---|---|---|

## 七、未测试项

- 真实代理测试：被 --no-proxy-test 显式跳过

---

**说明**：以上数据全部来自本次真实运行。「TCP 可达」仅表示端口能连上，不代表代理可用；「握手成功」「代理请求成功」「测速成功」才是真实可用性的分级证据。
