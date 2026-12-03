# ARCHITECTURE.md — 流程原理

本文说明这个仓库**怎么运转**、每个环节**为什么这样设计**。

## 一、项目定位

一个自动维护的 Clash 节点聚合系统。核心主张：

> **只发布真正能用的节点。**「端口能连」不算能用，必须经代理实际访问成功才算。

所以整条流水线的重心不是「抓多少」，而是「筛掉多少」。当前实测：3187 个候选 → 193 个可用，**94% 被淘汰**。

## 二、整体架构

```
                    ┌─────────────────────────────┐
                    │   GitHub Actions (每 6h)     │
                    └──────────────┬──────────────┘
                                   │
        ┌──────────────────────────┼──────────────────────────┐
        ▼                          ▼                          ▼
   config/sources.yaml      config/security.yaml       config/runtime.yaml
   （抓哪些源）              （安全规则）                （工程参数）
        │                          │                          │
        └──────────────────────────┼──────────────────────────┘
                                   ▼
        ┌──────────────────────────────────────────────────────┐
        │  scripts/fetch_nodes.py  —  8 阶段编排                │
        └──────────────────────────────────────────────────────┘
                                   │
   ┌───────────┬───────────┬───────┴───────┬───────────┬──────────┐
   ▼           ▼           ▼               ▼           ▼          ▼
[1]抓取     [2]去重    [3]安全过滤     [4]指纹    [5]实测    [6]评分
 fetch      dedupe    security_check  fingerprint  test_nodes  score
   │           │           │               │           │          │
   └───────────┴───────────┴───────┬───────┴───────────┴──────────┘
                                   ▼
                    ┌──────────────┴──────────────┐
                    ▼                             ▼
              [7]分级订阅                   [8]报告
              generate_subscriptions       generate_report
                    │                             │
        ┌───────────┼───────────┐                 │
        ▼           ▼           ▼                 ▼
   mobile.yaml  fast.yaml  mobile-compat.yaml   REPORT.md
   desktop.yaml stable.yaml desktop-compat.yaml REPORT.json
        │                                         │
        └────────────────┬────────────────────────┘
                         ▼
              git commit + push (仅 main)
                         ▼
        ┌────────────────┴────────────────┐
        ▼                                 ▼
   jsDelivr CDN                    GitHub Pages
   cdn.jsdelivr.net/gh/...         docs/index.html
   （用户订阅）                     （监控面板）
```

## 三、8 阶段详解

### [1] 抓取 — 多源并发

**输入**：`config/sources.yaml` 的源清单
**输出**：原始节点字典列表

关键设计：

| 参数 | 作用 |
|---|---|
| `enabled` | false 时完全跳过，已失效的源保留记录便于复核 |
| `format` | `clash` / `base64` / `auto`，自动判断响应格式 |
| `max_bytes` | 响应大小上限，防止超大响应拖垮 runner |
| `timeout` / `retries` | 单源超时与重试，失败不阻塞其他源 |

每个源的抓取结果写入 `data/sources_status.json`：

```json
{"ruk1ng001": {"ok": true, "items": 47, "bytes": 36100, "attempts": 1}}
```

**为什么这样设计**：源会死。`aiboboxx` 在审计时就已 404，但旧代码只是静默跳过，没人知道。现在健康状态是结构化数据，报告里能看到。

### [2] 去重 — 指纹键

```python
去重键 = (协议, 服务器, 端口, 凭证指纹, 传输指纹)
```

凭证指纹 = `sha256(password|uuid|username|cipher)[:12]`
传输指纹 = `sha256(network|sni|plugin|ws_path|ws_host|grpc)[:8]`

**为什么不用 (协议, 服务器, 端口)**：同一台服务器的同一个端口，可能挂多个不同凭证/不同 WS 路径的节点。只按三元组去重会误删。

**为什么用哈希**：凭证不能落明文，但又要参与去重，所以用不可逆指纹。

### [3] 安全过滤 — 硬门槛

这是整个系统最重要的环节。**它与评分完全解耦**：一个节点即使延迟 10ms、速度 100Mbps，只要违反安全规则就直接隔离，没有任何商量余地。

六道检查：

```
① 协议白名单      ss / vmess / trojan / socks5 / http / hysteria2 / vless / tuic / anytls
② 字段白名单      白名单外的字段一律丢弃（如 x-toolall-mihomo、sub_tag）
③ 强制改写        skip-cert-verify → false（永远不允许关闭证书验证）
④ 地址校验        用 ipaddress 全覆盖：环回/私有/链路本地/保留/多播/CGNAT/文档段
⑤ DNS 校验        域名节点的所有解析结果都必须过 ④，防 DNS Rebinding
⑥ 危险字段        ss+plugin（SIP003 插件）、sni 为 IP 字面量
```

**检查顺序很重要**：③④⑤ 这类「读原始值」的检查必须在 ② 之前。否则字段先被白名单剥掉，检查就失效了 —— 这是实际踩过的坑（见 2026-11-29 的 2.0 迁移提交）。

拒绝结果按 code 统计：

```
protocol_not_allowed      212
dns_unresolved            127
ip_literal_sni             51
denied_ip:loopback         11
ss_plugin_present           1
```

### [4] 指纹 — 历史追踪的基础

```python
node_fingerprint = sha256("v1" | 协议 | 服务器 | 端口 | sha256(凭证)[:16])[:12]
```

只存指纹，不存凭证。历史文件里看到的是 `00e5e9cc1e0b` 这样的字符串。

### [5] 真实代理测试 — 四层分离

**这是与旧版最大的差异。**

旧版：`socket.create_connection()` 成功就当可用。
新版：四层独立记录，缺一层都不算通过。

```
L1  tcp_reachable     端口能连上              ← 仅此一项不代表任何可用性
L2  handshake_ok      协议握手/认证通过        ← 经 mihomo REST API 的 delay 测试
L3  proxy_request_ok  经代理访问 HTTPS 成功    ← 真的能上网
L4  download_mbps     有限下载测速            ← 真的能跑流量
```

实测差距：

```
TCP 可达      698
握手成功      193   ← 只有 27.6% 的「端口能连」是真的能用
代理请求成功  193
测速成功      193
```

**并发策略**：mihomo 的 selector 是全局切换，单实例无法并行测多节点。所以起 N 个实例（不同端口），每个负责一组。

踩过的坑：**并发不能太高**。10 个实例时可用率从 23% 掉到 6.4%（CPU/网络竞争导致超时误判）。最终定在 7 个。

**下载目标**：`speed.cloudflare.com` 在多数免费 HTTP 代理上不可达（实测 100% 失败）。改用候选列表：

```
1. https://www.gstatic.com/firebasejs/10.7.1/firebase-app.js   （94KB，快）
2. https://proof.ovh.net/files/1Mb.dat                         （1MB，准）
```

### [6] 评分 — 0~100，仅用于排序

```
score = latency×0.40 + success×0.30 + speed×0.20 + history×0.10
```

延迟和速度用**对数衰减**（不是线性），因为 50ms→100ms 的差异比 500ms→1000ms 主观上更明显。

| 项 | 满分条件 | 零分条件 |
|---|---|---|
| latency | ≤50ms | ≥1500ms |
| success | 100% | 0% |
| speed | ≥20Mbps | ≤0.5Mbps |
| history | 在线率 100% | 在线率 0%（首见给 50 分中性值） |

权重在 `config/score.yaml`，改配置不用改代码。

**评分不是安全认证。** 安全不合格的节点在第 3 阶段就被隔离了，根本到不了这里。

### [7] 分级订阅

按协议兼容性分两层：

| 文件 | 协议范围 | 目标客户端 |
|---|---|---|
| `mobile.yaml` / `desktop.yaml` | 全部（含 hysteria2/vless/tuic/anytls） | mihomo ≥1.19、Clash Meta for Android 新版 |
| `fast.yaml` | 全部 | 同上，只要低延迟 |
| `stable.yaml` | 全部 | 同上，只要成功率 100% |
| **`mobile-compat.yaml`** / **`desktop-compat.yaml`** | **仅 ss/vmess/trojan/socks5/http** | 老内核、Shadowrocket、Clash for Windows |

**为什么分两层**：hysteria2 和 vless 更快，但需要新内核。老客户端遇到不认识的 `type` 会直接报错，整个配置都加载不了。所以兼容订阅必须剔掉新协议。

旧地址 `mobile-compat.yaml` / `desktop-compat.yaml` 保持不变 —— 已经订阅的用户不会因为升级而失效。

### [8] 报告

`REPORT.md`（人读）+ `REPORT.json`（机器读）+ `docs/REPORT.json`（Pages 用）。

数据要求：
- 全部来自本次真实运行，不编造
- 明确区分「实测」「未测试」
- 不出现 password / uuid / 完整 URI

## 四、发布门槛

三道闸，任何一道不通过就**保留旧订阅**，退出码 1：

```
① 合格节点数 < min_publish_nodes (15)        → 拒绝
② 本次 < 上份 × min_retain_ratio (0.5)       → 拒绝（首次切换场景除外）
③ 生成后结构校验失败（节点数/重名/悬空引用/skip-cert-verify）→ 拒绝
```

**为什么需要**：源站集体故障时会产出 0 个节点，若无保护会用空文件覆盖掉还能用的订阅。

**「首次切换」例外**：从「仅 TCP 探测」切到「真实代理测试」时，可用数会从 166 掉到 25，这是正常的质量提升，不是异常。所以通过 `data/sources_status.json` 判断上一份是否是真实测试结果，决定是否跳过比例检查。

## 五、GitHub Actions 机制

```yaml
触发：cron '0 */6 * * *'（UTC 0/6/12/18）+ workflow_dispatch
权限：contents: read（默认只读，提交那步才注入 token）
并发：concurrency: update-nodes（同时只跑一个）
超时：20 分钟（实测约 5 分钟）
```

执行顺序：

```
1. Checkout              跟随触发分支，不写死 main
2. Setup Python          3.11 + pip 缓存
3. Install deps          requirements.txt
4. Cache mihomo          actions/cache（约 40MB，命中后省 30 秒）
5. Download mihomo       + geoip.metadb + geosite.dat
6. Point MIHOMO_BIN      环境变量指向二进制
7. Validate config       三个 yaml 可解析
8. Fetch and build       8 阶段流水线
9. Validate subs         全订阅校验（节点数/skip-cert/分组引用）
10. Upload artifacts     订阅 + 报告 + 数据
11. Commit and push      仅 main 分支执行
12. Report               分支运行打印提示，不提交
```

### 分支 vs main

| 触发分支 | 行为 |
|---|---|
| `main` | 完整跑 + 提交推送 |
| `feature/*` | 完整跑 + 上传 artifact，**不提交** |

这符合「先在分支验证，授权后再合并」的约束。分支运行的结果可以在 Actions 页面的 artifact 里下载审阅。

### 为什么固定 Actions SHA

```yaml
uses: actions/checkout@fbc6f3992d24b796d5a048ff273f7fcc4a7b6c09  # v5.1.0
```

tag 可以被上游移动（供应链攻击面），SHA 不会变。

## 六、数据文件

| 文件 | 内容 | 是否含凭证 |
|---|---|---|
| `data/sources_status.json` | 每源健康状态 + 本次运行摘要 | 否 |
| `data/history.json` | 节点指纹、首次发现、在线率、最近延迟/速度 | **否** |
| `REPORT.md` / `REPORT.json` | 运行报告 | **否** |
| `docs/REPORT.json` | Pages 数据源 | **否** |
| `*.yaml` 订阅 | 完整节点配置 | **是**（必须，否则连不上） |

历史文件 30 天 TTL，5MB 上限，损坏时从空开始且不阻塞主流程。

## 七、本地运行

```bash
pip install -r requirements.txt
python scripts/fetch_nodes.py                    # 完整流程
python scripts/fetch_nodes.py --no-proxy-test    # 跳过代理测试（调试用）
python tests/run_all.py                          # 单元测试
python scripts/probe_sources.py                  # 探测候选源可用性
```

本地需要 mihomo 二进制，放 `bin/mihomo`（或设 `MIHOMO_BIN` 环境变量）。缺二进制时会降级为仅 TCP 探测，报告会标注「未测试」。

## 八、扩展指南

| 想做什么 | 改哪里 |
|---|---|
| 加节点源 | `config/sources.yaml` |
| 允许新协议 | `security.yaml` 的 `allowed_protocols` + `allowed_fields` |
| 调整地址拦截 | `security.yaml` 的 `address` |
| 改发布门槛 | `security.yaml` 的 `publish` |
| 改评分权重 | `config/score.yaml` |
| 改并发/超时/测试量 | `config/runtime.yaml` |
| 改 DNS / 分流规则 | `fetch_nodes.py` 的 `build_config()` |
| 改监控页面 | `docs/index.html`（读 `REPORT.json`） |

## 九、已知限制

1. **免费节点会死**。可用率约 6%（相对候选池），每天都有变化。这是免费资源的固有属性，不是系统缺陷。
2. **本地测试结果不代表云端**。国内网络到海外节点链路差，本地可用率远低于 GitHub Actions（38 vs 193）。
3. **`data/*.json` 每轮都变**，会产生频繁提交。介意的话可以改成阈值触发。
4. **hysteria2/vless 需要新内核**。老客户端请用 compat 订阅。
5. **不做流媒体解锁检测**。系统只验证「能不能上网」，不验证「能不能看 Netflix」。
