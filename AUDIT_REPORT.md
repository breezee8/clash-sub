# AUDIT_REPORT.md — breezee8/clash-sub 现状审计

> 审计时间：2026-11-29 18:5x (UTC+8)
> 审计对象：https://github.com/breezee8/clash-sub @ `9f7d16b`（main）
> 审计方式：克隆实际代码 + 静态审查 + 实测探测，不依赖历史报告
> 本报告**未对仓库做任何修改**

---

## 一、当前架构

### 1.1 文件清单（实际，共 5 个文件 / 76 KB）

```
clash-sub/
├── README.md                        8 KB    使用说明
├── mobile-compat.yaml              28 KB    手机订阅（带 TUN），120 节点
├── desktop-compat.yaml             28 KB    电脑订阅（无 TUN），120 节点
├── scripts/
│   └── fetch_nodes.py               8 KB    抓取+解析+去重+TCP探测+生成，单文件 216 行
└── .github/
    └── workflows/
        └── update-nodes.yml         1.3 KB   每 6 小时定时任务
```

### 1.2 数据流

```
4 个公开源（raw.githubusercontent.com）
    ↓ fetch_nodes.py:fetch()        urllib 直连，超时 30s
    ↓ parse / yaml.safe_load        YAML 直接透传 / base64 链接手工解析
    ↓ KEEP_TYPES 白名单             只按 type 过滤
    ↓ bad_server()                  仅字符串前缀匹配 5 个网段
    ↓ 去重 key=(type,server,port)
    ↓ tcp_ok()                      socket.create_connection 2.5s
    ↓ final = alive[:120]           ← 按抓取顺序截断
    ↓ 注入固定分组/规则
    ↓ 写 mobile-compat.yaml + desktop-compat.yaml（直接覆盖）
    ↓ git commit + push
```

### 1.3 提交与分支

- 分支：`main`（唯一，无 develop / 无 PR 流程）
- 近期提交 15 条，最近 4 条均为 `auto: refresh nodes`
- **无回滚点标记，无 tag，无 release**

### 1.4 当前发布内容实测

```
节点总数        120
类型分布        ss 73 / http 30 / trojan 10 / vmess 5 / socks5 2
启用 TLS        31 个
指定 SNI        14 个
纯 IP 节点      118 个
域名节点        2 个
端口范围        80 - 62000
```

---

## 二、问题清单（按严重度排序）

### P0 — 严重，违反任务书硬性约束

#### P0-1 `skip-cert-verify: true` 全局透传，共 26 处

**证据**

```
$ grep -c 'skip-cert-verify: true' mobile-compat.yaml
26
```

分布位置（mobile-compat.yaml 行号）：25, 34, 43, 52, 68, 78, 88, 98, 107, 114, 130, 137, 144, 152, 160, 168 …

**原因**：`fetch_nodes.py` 第 128-143 行只按 `type` 过滤，节点字典**原样进入发布结果**，源里带的 `skip-cert-verify: true` 没有任何拦截。

**风险**：违反任务书 §4.1「不得全局设置 skip-cert-verify: true」。26 个节点的 TLS 证书验证被关闭，中间人无法被识别。这 26 个节点占发布量 21.7%。

**修复**：安全审查阶段逐字段重写，`skip-cert-verify` 一律置为 `false`（或删除该字段，让内核走默认验证）；若源节点依赖关闭验证才能用，则该节点降级到隔离区，不进优质/稳定订阅。

---

#### P0-2 README 中所有订阅地址指向 `breezee6`，与实际仓库 `breezee8` 不符

**证据**

```
$ grep -o 'breezee[0-9]' README.md | sort -u
breezee6

$ grep -n 'breezee6' README.md
README.md:10:https://cdn.jsdelivr.net/gh/breezee6/clash-sub@main/mobile-compat.yaml
README.md:16:https://cdn.jsdelivr.net/gh/breezee6/clash-sub@main/desktop-compat.yaml
README.md:26:https://raw.githubusercontent.com/breezee6/clash-sub/main/mobile-compat.yaml
README.md:27:https://raw.githubusercontent.com/breezee6/clash-sub/main/desktop-compat.yaml
README.md:102:  https://api.github.com/repos/breezee6/clash-sub/actions/...
```

**风险**：用户照 README 订阅，拉到的是**另一个账号的仓库**（`breezee6` 确实存在且有内容）。当前 `breezee8` 仓库实际无人能订阅到——所有文档地址都是错的。这属于任务书 §2 点名的「breezee6 与 breezee8 旧仓库地址残留」。

**修复**：全局替换为新仓库地址；同时确认 `breezee6` 是否应废弃（若是，建议归档或加 README 跳转说明，避免已订阅用户突然失效）。

---

#### P0-3 「端口可达」被当作「节点可用」，无任何真实代理测试

**证据**

```python
# fetch_nodes.py:99-105
def tcp_ok(server, port, timeout=2.5):
    try:
        s = socket.create_connection((server, int(port)), timeout=timeout)
        s.close()
        return True
    except Exception:
        return False
```

全脚本只有这一个检测手段，`TCP 可达 120 个` 直接被当作发布依据。

**实测反证**：TCP 能连上但代理不可用是常态。例如审计期间实测本机节点池（同一批源生成）：

```
TCP 可达:      67 个
真实 HTTP 204: 只跑通部分，且 5 秒内超时的高达 1/3
```

**风险**：直接违反任务书 §5「TCP 端口可连接不等于代理可用」「必须把端口可达、握手成功、代理请求成功、下载测速分别统计」和 §16「不把 TCP 端口可达等同于代理可用」。

**修复**：改造为四层检测（TCP → 协议握手 → 经代理 HTTPS 请求 → 有限下载测速），四个字段独立记录，缺测留空。

---

#### P0-4 生成过程无失败保护，空结果会覆盖最后一份有效订阅

**证据**

```python
# fetch_nodes.py:203-211
for fname, drop_tun in (("mobile-compat.yaml", False), ("desktop-compat.yaml", True)):
    c = dict(cfg)
    ...
    with open(fname, "w", encoding="utf-8") as f:
        f.write(head)
        yaml.safe_dump(...)
```

`final` 为空（全部源失效／全部探测失败）时，仍然以 `开放模式 "w"` 覆盖写出 0 节点配置，随后 workflow 第 38-43 行照常 `git add` + `commit` + `push`。

**风险**：违反任务书 §8「生成失败时不得用空文件覆盖最后一份有效订阅」和 §9「测试或生成失败时保留旧的有效订阅」。一次源站集体故障就会把订阅清空。

**修复**：写出前校验 `len(final) >= MIN_PUBLISH`（建议 30），不达标则 `sys.exit(1)` 且**不触碰**已有文件；workflow 侧再加一层「文件行数/节点数校验」。

---

### P1 — 高，安全与稳定性缺口

#### P1-1 危险字段未做白名单，源内容原样透传

**证据** — 当前发布配置中出现的字段：

```
name, password, port, server, type, udp, username, cipher, uuid, alterId
skip-cert-verify(26), tls(31), sni(14), servername(5), network(5)
ws-opts(5), client-fingerprint(3), plugin(1), plugin-opts(1)
udp-over-tcp(1), udp-over-tcp-version(1), x-toolall-mihomo(21)
```

对照白名单，以下属于**不该无审查透传**的字段：

| 字段 | 数量 | 风险 |
|---|---|---|
| `skip-cert-verify` | 26 | 见 P0-1 |
| `plugin` / `plugin-opts` | 1 | 可指定 SIP003 插件（如 `v2ray-plugin`），等于让客户端加载外部参数 |
| `ws-opts` | 5 | 含 `path` / `headers`，可注入任意 Host 头 |
| `sni` | 14 | 含一个**IP 字面量**作为 SNI（`sni: 138.199.35.219`），异常 |
| `x-toolall-mihomo` | 21 | 未知私有字段，来源不明 |

**风险**：违反任务书 §4.2「采用协议字段白名单和类型校验；拒绝未知或不必要的危险字段」。

**修复**：建立 `ALLOWED_FIELDS` 白名单（按协议分别定义），未知字段一律丢弃并计数上报。

---

#### P1-2 按抓取顺序截断，不是按质量排序

**证据**

```python
# fetch_nodes.py:154-158
final = alive[:120]          # ← 顺序 = 源出现顺序
for i, p in enumerate(final, 1):
    p["name"] = f"{i:03d}-{p.get('type')}-{p.get('server')}"[:60]
```

**风险**：违反任务书 §2「检查是否按抓取顺序截取前 N 个节点，而非按实测质量排序」和 §6「按评分排序，不得按采集顺序直接截取前 N 个」。第一个源的节点无条件全部入选，后面的源被系统性歧视。

**修复**：引入评分（延迟/成功率/速度/在线历史），按分数降序取前 N。

---

#### P1-3 第三方 Actions 未固定到 Commit SHA

**证据**

```yaml
# .github/workflows/update-nodes.yml:20,24
- uses: actions/checkout@v4
- uses: actions/setup-python@v5
```

**风险**：违反任务书 §9「第三方 Actions 固定到审核过的完整 Commit SHA」。tag 可被上游移动（供应链攻击面）。

**修复**：改为 `actions/checkout@<40位SHA> # v4.x.x`、`actions/setup-python@<40位SHA>`。

---

#### P1-4 源健康状态无记录，已失效源仍在列表里静默失败

**实测四个源**（经代理，2026-11-29）：

| 源 | HTTP | 大小 | 状态 |
|---|---|---|---|
| `Ruk1ng001/freeSub` | 200 | 36,100 B | 正常 |
| `ermaozi/get_subscribe` | 200 | 177,966 B | 正常 |
| `aiboboxx/clashfree` | **404** | 14 B | **已失效** |
| `Pawdroid/Free-servers` | 200 | 4,008 B | 正常但内容极少 |

`aiboboxx` 的 404 只在日志里留下 `[skip] aiboboxx: HTTPError`，无任何告警、无健康记录、不进报告。

**风险**：违反任务书 §3「来源清单统一配置，记录来源名称、地址、启用状态、最近成功时间和错误摘要」。

**修复**：`sources.yaml` 配置文件 + 每次运行写 `sources_status.json`，连续 N 次失败自动禁用并告警。

---

#### P1-5 去重键过粗，可能误删有效节点

**证据**

```python
key = (t, str(srv), int(port))   # fetch_nodes.py:136
```

**风险**：同一服务器同一端口上的**不同凭证/不同路径**（如 ws path 不同）会被判为重复而丢弃。审计时实测去重键唯一性 `True (120 vs 120)`，当前未触发实际丢失，但逻辑有隐患。

**修复**：去重键加入凭证指纹（`sha256(password/uuid)[:8]` + 关键传输参数），而非明文。

---

### P2 — 中，工程完备性

| 编号 | 问题 | 证据 | 影响 |
|---|---|---|---|
| P2-1 | 无依赖清单 | 无 `requirements.txt` / `pyproject.toml`；workflow 里硬编码 `pip install pyyaml` | 版本不可复现，本地与 CI 可能不一致 |
| P2-2 | 无任何测试 | 无 `tests/`，无 `test_*.py` | 任务书 §12 要求的单元/安全测试全部缺失 |
| P2-3 | 无评分与分级 | 只有单一订阅，无 all/fast/stable 分级 | 违反 §6、§8 的四订阅要求 |
| P2-4 | 无报告体系 | 无 `REPORT.md` / `REPORT.json` / `HISTORY.md`，运行结果只在 Actions 日志里 | 违反 §10 |
| P2-5 | 无 Pages 监控 | 无 `index.html` / `docs/` | 违反 §11（可选项，但任务书列为目标） |
| P2-6 | `bad_server()` 覆盖不全 | 只匹配 5 个字符串前缀（`192.0.2.` 等），未用 `ipaddress` 覆盖 IPv6/私有/链路本地 | 只挡住了文档示例 IP，`fd00::/8`、`169.254.`、`100.64.` 等未拦 |
| P2-7 | 无历史数据 | 无指纹库、无在线率、无首次发现时间 | 节点无法跨轮次跟踪，无法判断稳定性 |

**P2-6 补充证据**

```python
# fetch_nodes.py:24
BAD_NETS = ("192.0.2.", "198.51.100.", "203.0.113.", "0.0.0.0", "127.")
# 缺失：10.、172.16-31.、192.168.、169.254.、100.64.、::1、fc00::/7、fe80::/10
```

审计实测当前 120 个节点**危险地址 0 个**（碰巧没有），但这是运气，不是防护。

---

### P3 — 低，可维护性

| 编号 | 问题 | 说明 |
|---|---|---|
| P3-1 | 日志无时间戳/运行 ID | 无法与 Actions run 对应 |
| P3-2 | 超时/并发/重试全部硬编码 | `timeout=30`、`max_workers=50`、`2.5s` 散落在代码里 |
| P3-3 | 单文件 216 行承担全部职责 | 采集/解析/去重/测试/生成耦合，无法单独测试 |
| P3-4 | 无 `--dry-run` / `--limit` 等调试开关 | 本地验证不便 |

---

## 三、凭证与日志审计（§4.4）

### 3.1 日志现状

```python
print(f"  [skip] {url.split('/')[3]}: {type(e).__name__}")     # 只打源站域名 + 异常类型
print(f"  [ok] {url.split('/')[3]}: +{got}")
print(f"写入 {fname}")
```

**结论：当前日志不泄露节点 URI / 密码 / UUID / Token。** 这点是合格的。

### 3.2 但订阅文件本身含凭证

发布出去的 `mobile-compat.yaml` 含：

```
password   102 个
username    17 个
uuid         5 个
cipher      78 个
```

这是**订阅的必需内容**（否则无法连接），不构成违规；但意味着：

- **报告 / Pages / 日志中绝不能出现这些字段**
- 历史数据只存脱敏指纹

### 3.3 仓库历史

15 条提交，未发现硬编码私钥（`warptool/warp-config.json`、机场 token 均不在本仓库）。**无需改写历史。**

> 注：本次对话中出现过两个 GitHub PAT，属会话层泄露风险，与本仓库无关，另行处理。

---

## 四、与任务书要求的差距总表

| 任务书要求 | 现状 | 差距 |
|---|---|---|
| §3 多源采集、来源清单配置化 | 4 个源硬编码在 `SOURCES` 列表 | ❌ 无配置、无健康记录 |
| §3 指纹去重 | 只用 (type,server,port) | ⚠️ 过粗，非稳定指纹 |
| §3 候选池 3000~10000 | 4 源合计约 150~200 | ⚠️ 数量远低于目标（但不得为凑数放宽） |
| §4.1 TLS 默认验证 | 26 处 `skip-cert-verify: true` | ❌ 严重违反 |
| §4.2 字段白名单 | 无，原样透传 | ❌ 缺失 |
| §4.3 私有/保留地址拦截 | 5 个字符串前缀 | ⚠️ 覆盖不全 |
| §4.3 DNS Rebinding 防护 | 无（不做 DNS 校验） | ❌ 缺失 |
| §4.4 日志脱敏 | 合格 | ✅ |
| §5 四层检测 | 只有第 1 层 TCP | ❌ 严重缺失 |
| §5 多轮复测/成功率 | 无 | ❌ 缺失 |
| §6 0~100 评分 | 无 | ❌ 缺失 |
| §6 安全独立硬门槛 | 无 | ❌ 缺失 |
| §7 历史存储 | 无 | ❌ 缺失 |
| §8 四种订阅 | 只有 2 种（mobile/desktop） | ⚠️ 缺 all/fast/stable 分级 |
| §8 失败保护 | 无 | ❌ 缺失 |
| §9 分步执行 | 单一步骤 | ⚠️ 无法定位失败环节 |
| §9 SHA 固定 | 用 tag | ❌ 缺失 |
| §9 PR 流程 | 直接 push main | ⚠️ 违反"先分支验证" |
| §10 报告 | 无 | ❌ 缺失 |
| §11 Pages | 无 | ❌ 缺失 |
| §12 测试 | 无 | ❌ 缺失 |
| §16 不降安全门槛 | 已因 skip-cert-verify 违反 | ❌ |

---

## 五、修复建议与实施顺序

严格按任务书 §13 的 A→G 顺序，**每阶段完成后等授权再进下一阶段**。

### 阶段 A：审计与备份（本次完成）

- ✅ 本报告
- ⬜ 建立回滚点：当前 `9f7d16b` 打 tag `pre-2.0`
- ⬜ 记录当前线上订阅地址与内容快照（`snapshot-20261129.yaml`）

### 阶段 B：安全修复（优先级最高，不依赖后续模块）

| 动作 | 涉及文件 |
|---|---|
| B1 建立 `config/sources.yaml` 源清单 | 新增 |
| B2 建立 `config/security.yaml`（白名单、禁用字段、地址规则） | 新增 |
| B3 字段白名单 + `skip-cert-verify` 强制 false | `scripts/security_check.py` 新增 |
| B4 `ipaddress` 全覆盖私有/保留/链路本地/IPv6 拦截 | 同上 |
| B5 生成失败保护（MIN_PUBLISH 门槛 + 不覆盖） | `fetch_nodes.py` |
| B6 README 地址 breezee6 → breezee8 | `README.md` |
| B7 Actions 固定 SHA + 最小权限 + 分步 | `update-nodes.yml` |

**阶段 B 完成后的可测指标**：`skip-cert-verify: true` 数量 = 0；危险字段 = 0；空结果不覆盖。

### 阶段 C：真实代理测试

| 动作 | 涉及文件 |
|---|---|
| C1 四层检测分离（tcp / handshake / proxy_request / download） | `scripts/test_nodes.py` 新增 |
| C2 受控测试目标白名单 | `config/test_targets.yaml` |
| C3 并发/超时/重试可配置 | `config/runtime.yaml` |
| C4 多轮复测 + 成功率 | 同上 |

### 阶段 D：评分与历史

| 动作 | 涉及文件 |
|---|---|
| D1 指纹生成（脱敏 sha256） | `scripts/fingerprint.py` |
| D2 评分模型（可配权重） | `scripts/score_nodes.py` |
| D3 历史库（JSON 或 SQLite） | `data/history.json` |
| D4 安全独立门槛（不合格直接隔离） | `security_check.py` |

### 阶段 E：分级订阅

| 动作 | 涉及文件 |
|---|---|
| E1 all / fast / stable / mobile 四订阅 | `scripts/generate_subscriptions.py` |
| E2 保留 `mobile-compat.yaml` / `desktop-compat.yaml` 旧地址兼容 | 同上 |
| E3 生成前后 YAML + Mihomo 结构校验 | 同上 |

### 阶段 F：报告与监控

| 动作 | 涉及文件 |
|---|---|
| F1 `REPORT.md` + `REPORT.json` | `scripts/generate_report.py` |
| F2 Pages 仪表盘（脱敏） | `docs/index.html` |

### 阶段 G：灰度发布

- 在 `feature/2.0` 分支跑 ≥3 轮
- 比对节点数、通过率、失败类别与新逻辑是否符合预期
- **用户授权后**才合并 main

---

## 六、未执行事项（按 §12 要求如实标注）

| 项目 | 状态 | 原因 |
|---|---|---|
| 单元测试 | 未执行 | 仓库无测试，本次仅审计 |
| Actions 实际运行验证 | 未执行 | 不修改仓库，未触发 |
| 代理四层检测 | 未执行 | 功能不存在 |
| Pages 验证 | 未执行 | 无 Pages |
| 订阅兼容性测试 | 未执行 | 需在改动后验证 |
| 发布失败保护验证 | 未执行 | 功能不存在 |

---

## 七、总体结论

当前仓库是一个**能跑通但缺少安全与质量门槛的最小原型**：

- ✅ 骨架正确：定时抓取 → 生成 → 自动提交 → CDN 分发，链路完整
- ✅ 日志无凭证泄露
- ❌ **26 个节点关闭了 TLS 验证**（P0-1）
- ❌ **README 所有地址指向错误账号**（P0-2）
- ❌ **TCP 可达 = 可用**（P0-3）
- ❌ **空结果会覆盖有效订阅**（P0-4）
- ⚠️ 无评分、无分级、无报告、无测试、无历史

按任务书优先级 **安全 > 稳定性 > 速度 > 数量**，阶段 B（安全修复）是必须先做的，且**不依赖** C~F 任何模块——可以立刻开工并独立验收。

节点数量目标 3000~10000 目前约 150~200（4 源合计），差距主要来自源太少、无递归抓取。**不建议**通过放宽过滤来补数量。

---

**下一步需要你的明确授权**：是否按阶段 B 开始修改？修改会在 `feature/2.0` 分支进行，不推送 main。
