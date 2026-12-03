# Clash 订阅

**每 6 小时自动更新的免费节点订阅。复制链接 → 粘进 Clash → 完事。**

[![Update Nodes](https://github.com/breezee8/clash-sub/actions/workflows/update-nodes.yml/badge.svg)](https://github.com/breezee8/clash-sub/actions/workflows/update-nodes.yml)
[![Last Commit](https://img.shields.io/github/last-commit/breezee8/clash-sub?label=最近更新)](https://github.com/breezee8/clash-sub/commits/main)
[![Stars](https://img.shields.io/github/stars/breezee8/clash-sub)](https://github.com/breezee8/clash-sub/stargazers)
[![License](https://img.shields.io/github/license/breezee8/clash-sub)](https://github.com/breezee8/clash-sub/blob/main/LICENSE)

> 只发布**真实测试能上网**的节点 · 国内网站走直连不绕路 · 旧地址 `breezee6/clash-sub` 已停用

---

## 📑 目录

| 我想… | 跳到 |
|---|---|
| 马上用起来 | [30 秒开始](#-30-秒开始) |
| 看怎么导入 | [导入步骤](#-导入步骤) |
| 搞懂它怎么工作 | [工作原理](#-工作原理) |
| 看现在跑成什么样 | [运行数据](#-运行数据) |
| 维护这个仓库 | [日常维护](#-日常维护) |
| 加 WARP 兜底 | [自己生成含 WARP 的订阅](#可选自己生成一份含-warp-的订阅) |
| 调后端脚本 | [USAGE.md](USAGE.md) |
| 改配置 | [配置手册](#-配置手册) |
| 出问题了 | [故障排查](#-故障排查) |

---

## 🚀 30 秒开始

```mermaid
flowchart TD
    A{"你的设备？"} -->|"📱 手机"| B["mobile.yaml"]
    A -->|"💻 电脑"| C["desktop.yaml"]
    B --> D{"导入报错<br/>unsupported proxy type？"}
    C --> D
    D -->|"是"| E["换 *-compat.yaml"]
    D -->|"否"| F["✅ 完成"]
```

复制对应的一条：

| 设备 | 链接 |
|---|---|
| 📱 **手机** | `https://cdn.jsdelivr.net/gh/breezee8/clash-sub@main/mobile.yaml` |
| 💻 **电脑** | `https://cdn.jsdelivr.net/gh/breezee8/clash-sub@main/desktop.yaml` |
| ⚡ **只要快的** | `https://cdn.jsdelivr.net/gh/breezee8/clash-sub@main/fast.yaml` |
| 🛡️ **只要稳的** | `https://cdn.jsdelivr.net/gh/breezee8/clash-sub@main/stable.yaml` |
| 🕰️ **老客户端** | `https://cdn.jsdelivr.net/gh/breezee8/clash-sub@main/mobile-compat.yaml` |

> jsDelivr 偶尔拿不到最新版本，换成 `https://raw.githubusercontent.com/breezee8/clash-sub/main/mobile.yaml` 即可。

---

## 📥 导入步骤

<details open>
<summary><b>📱 安卓 · Clash Meta for Android</b></summary>

```
1. 打开 App，点「配置 / Profiles」
2. 右下角 + 号 → 「从 URL 导入」
3. 粘贴链接 → 确定
4. 等几秒下载完 → 点一下启用
5. 弹出 VPN 权限 → 允许
```
</details>

<details>
<summary><b>🍎 iOS · Stash</b></summary>

```
1. 打开 App → 配置 / Configuration
2. 右上角 + → Download from URL
3. 粘贴链接 → 保存
4. 点一下启用
```
</details>

<details>
<summary><b>🍎 iOS · Shadowrocket（小火箭）</b></summary>

```
1. 右上角 + → 类型选 Subscribe
2. URL 栏粘贴「老客户端」那条链接
3. 完成 → 回首页下拉刷新
```
</details>

<details>
<summary><b>💻 电脑 · Clash Verge / Mihomo Party</b></summary>

```
1. 打开客户端 → 配置 / Profiles
2. 新建 → 从 URL 导入 / Remote
3. 粘贴电脑版链接
4. 下载完点一下启用
```
</details>

> ⚠️ 电脑上**不要**用手机版链接。手机版会开 TUN 模式，桌面客户端可能要求管理员权限或导致网络异常。

---

## 📦 订阅怎么选

| 文件 | 内容 | 适合谁 |
|---|---|---|
| `mobile.yaml` | 全部合格节点 + TUN | 📱 手机 |
| `desktop.yaml` | 全部合格节点，不开 TUN | 💻 电脑 |
| `fast.yaml` | 评分 ≥70 且延迟 ≤300ms | ⚡ 追求速度 |
| `stable.yaml` | 成功率 100% 且评分达标 | 🛡️ 追求稳定 |
| `mobile-compat.yaml` | 只保留老协议 + TUN | 🕰️ 老客户端 |
| `desktop-compat.yaml` | 只保留老协议，不开 TUN | 🕰️ 老客户端 |

具体节点数以 [REPORT.md](REPORT.md) 为准 —— 每轮都变，本文档不写死数字。

`fast` / `stable` 是**精选**：节点不够时会保留上一版并在报告里标明，不会拿全量冒充精选。

---

## 🔬 工作原理

```mermaid
flowchart TD
    Start(["⏰ 每 6 小时自动触发"]) --> Fetch["🔍 抓取 9 个公开源<br/>约 3000 个候选"]
    Fetch --> Dedupe["♻️ 去重<br/>凭证指纹 + 传输指纹"]
    Dedupe --> Sec{"🛡️ 安全检查<br/>协议白名单 / 强制 TLS<br/>拦内网 / 防 DNS 重绑定"}
    Sec -->|"拒绝约 5%"| Drop(["🗑️ 丢弃"])
    Sec -->|"通过"| TCP["📡 TCP 预筛<br/>只筛 TCP 协议"]
    TCP --> Test["🔬 四层真实测试"]
    Test --> Score["📊 评分排序"]
    Score --> Gate{"🚦 发布门槛"}
    Gate -->|"节点太少"| Keep["🛟 保留上一版"]
    Gate -->|"达标"| Gen["📦 生成 6 份订阅"]
    Gen --> Push["🚀 提交 GitHub"]
    Push --> CDN(["🌐 CDN 分发"])
    Keep --> CDN

    style Sec fill:#fff3cd,stroke:#d39e00
    style Test fill:#d1ecf1,stroke:#0c5460
    style Gen fill:#d4edda,stroke:#28a745
```

### 四层测试：为什么「端口能连」不等于「能用」

```mermaid
flowchart LR
    L1["L1 端口能连<br/>TCP 握手"] --> L2["L2 协议握手<br/>认证通过"]
    L2 --> L3["L3 真的能上网<br/>访问 gstatic 204"]
    L3 --> L4["L4 下载测速<br/>实测 Mbps"]
    L4 --> OK(["发布"])

    L1 -.-> X(["淘汰"])
    L2 -.-> X
    L3 -.-> X

    style L3 fill:#d4edda,stroke:#28a745
    style OK fill:#d4edda,stroke:#28a745
```

**关键点：** 很多免费订阅把「端口能连」的全发出来，实际可用率很低。这里只发**真正跑通第 3 层**的。四层是分开统计的，`latency_ms` 有值不代表能用。

### 分流怎么走

**一句话：国内资源一律直连，境外资源一律走代理，判定顺序决定谁先说话。**

| # | 规则 | 目标 | 说明 |
|---|---|---|---|
| 1~2 | `DOMAIN-SUFFIX,lan` / `local` | 直连 | 局域网域名 |
| 3~6 | `IP-CIDR` 私网段 | 直连 | 带 `no-resolve`，不触发解析 |
| 7 | `DOMAIN-SUFFIX,cn` | 直连 | 覆盖 `.cn` 顶级域 |
| 8 | `GEOSITE,cn` | 直连 | **按域名判国内，不依赖解析**（11 万条记录） |
| 9~17 | `DOMAIN-SUFFIX,<AI 域名>` | 🤖 AI 专用 | 境外业务规则，**必须早于 `GEOIP`** |
| 18 | `GEOIP,CN` | 直连 | 按 IP 兜底，只兜「直接连 IP」的流量 |
| 19 | `MATCH` | 🐟 漏网之鱼 | 其余全部，走代理 |

三条顺序约束，缺一个就会出错：

**① `GEOSITE,cn` 必须早于 `MATCH`。** 只留 `GEOIP,CN` 的话，fake-ip 模式下域名判定拿不到真实 IP，除 `.cn` 以外的国内站点（`douyin.com`、`bdurl.net`、`zjcdn.com` 这类）会一路掉到 `MATCH` 被送进代理，表现就是「开了代理国内网站反而变慢」。

**② 境外域名规则必须早于 `GEOIP,CN`。** 这条不直观但很重要：国内 DNS 会把境外服务解析到国内 IP——

```
chatgpt.com   -> 59.24.3.173
www.bing.com  -> 202.89.233.100 / 202.89.233.101
```

`GEOIP,CN` 在前的话，这些服务命中 `GeoIP/cn` 就被送去直连，结果是「规则看着对，网站打不开」。实测修复前 `www.anthropic.com` 正是这个症状，日志里是 `dial 🎯 全球直连 (match GeoIP/cn) --> www.anthropic.com:443 error: context deadline exceeded`。域名级规则不依赖解析，必须优先。

**③ 规则引用的分组必须由生成器自己建。** mihomo 遇到悬空引用会**整份配置拒绝加载**（`proxy group: '🤖 AI 专用' not found`），不是静默降级。`🤖 AI 专用` 这个组由 `build_config()` 直接生成，不依赖任何客户端脚本——否则公开订阅的下载者拿到规则却缺分组，内核起不来。

`tests/test_pipeline.py` 里三条都有对应用例守着（`test_cn_traffic_matched_by_domain_before_match`、`test_overseas_domain_rules_precede_geoip`、`test_every_rule_target_group_exists`）。

### DNS 怎么配

订阅里的 DNS 段是「UDP 优先 + DoH 兜底」：

```yaml
dns:
  enhanced-mode: fake-ip
  default-nameserver: [223.5.5.5, 119.29.29.29]      # 只用来解析下面 DoH 的域名
  nameserver:
    - 223.5.5.5
    - 119.29.29.29
    - https://dns.alidns.com/dns-query               # 兜底，防污染
  proxy-server-nameserver: [223.5.5.5, 119.29.29.29]
  nameserver-policy:
    'geosite:cn': [223.5.5.5, 119.29.29.29]          # 国内域名不绕 DoH
  fake-ip-filter:
    - '*.lan'
    - '*.local'
    - 'localhost'
    - '*.lencr.org'                                  # 证书校验/OCSP 回源
```

**为什么纯 UDP 放前面。** 只用 DoH 时，第一次解析要先跟 `dns.alidns.com:443` 做一次 TLS 握手，而这个握手本身又得先解析域名，冷启动或网络抖动时很容易出现：

```
[TCP] dial 🎯 全球直连 (match GeoSite/cn) --> www.douyin.com:443
      error: dns resolve failed: context deadline exceeded
```

日志上规则明明判对了（`match GeoSite/cn`），但连接建不起来——这种「判定对、连不上」比走错代理更难查。纯 UDP 一发一回，没有握手环节；DoH 留在最后当兜底。

**为什么 `lencr.org` 要进 `fake-ip-filter`。** 这是 Let's Encrypt 的 OCSP/证书链回源域名。fake-ip 会把它映射到 `198.18.x.x`，证书校验时拿不到真实 IP，表现为部分站点偶发证书错误。这类基础设施域名不适合 fake-ip。

### 客户端侧的两个坑

订阅配置对，客户端仍可能不生效，这两个是实测踩到的：

1. **「🎯 全球直连」组被手动切成节点**。规则判到直连、链路却挂着节点名，等于没直连。这个组是 `Selector`，`store-selected` 会记住手动选择，换订阅也不会重置。
2. **`GEOSITE` 规则生效但 `geosite.dat` 缺失**。配置直接加载失败，内核起不来——不是静默降级，是硬报错。


### 评分怎么算

```mermaid
pie title 综合得分权重
    "延迟" : 40
    "成功率" : 30
    "速度" : 20
    "历史在线率" : 10
```

| 项 | 满分线 | 零分线 | 说明 |
|---|---|---|---|
| 延迟 | ≤50ms | ≥1500ms | 对数衰减，低延迟区间更敏感 |
| 速度 | ≥20Mbps | ≤0.5Mbps | 对数衰减 |
| 成功率 | 1.0 | 0 | 探针成功率 |
| 历史在线率 | — | — | 首次出现的节点给 50 分中性值 |

分级：`fast` 需评分 ≥70 且延迟 ≤300ms；`stable` 需评分 ≥55 且成功率 100%。**没测到真实请求的节点不给分级**（落在 `pool`），不会进精选订阅。

### 发布是整批事务

四份必需订阅（mobile / desktop / 两份 compat）**要么全写、要么全不写**。任何一份生成失败就整批回滚、保留上一版，避免出现「主订阅已更新、兼容版还是旧节点」的混搭状态。

两道门槛，都在配置里：

| 门槛 | 位置 | 默认值 | 作用 |
|---|---|---|---|
| 整体发布 | `security.yaml` → `publish.min_publish_nodes` | 15 | 合格节点少于这个数，整轮不发布 |
| 保留比例 | `security.yaml` → `publish.min_retain_ratio` | 0.3 | 比上轮掉太多就跳过，防止源大面积失效时把订阅写空 |
| 单份订阅 | `subscriptions.yaml` → `publication.min_optional_nodes` | 10 | 某一份订阅节点不足时单独跳过（CI 读同一个值） |

---

## 📊 运行数据

每轮结束后写进 [REPORT.md](REPORT.md) 和 [docs/index.html](docs/index.html)（可挂 Pages 当监控页）。最近一轮（2026-12-03 21:52 北京时间 / UTC 13:52）：

| 阶段 | 数量 | 占候选 |
|---|---|---|
| 候选（9 个源） | 3058 | 100% |
| 安全通过 | 2878 | 94% |
| TCP 可达 | 694 | 23% |
| 协议握手成功 | 136 | 4.4% |
| 代理真的能上网 | 135 | 4.4% |
| 测速成功 | 133 | 4.3% |

延迟中位数 118ms（最小 3ms，最大 967ms），协议分布 ss 68 / vless 31 / vmess 17 / socks5 11 / http 6 / anytls 2。安全层这一轮拒收 180 个：DNS 解析不到 115、SNI 直接写 IP 35、协议不在白名单 17、指向环回地址 10、域名非法 3。

数字每轮都在变，以 [REPORT.md](REPORT.md) 为准。

**更新节奏**：`cron: 0 */6 * * *`（UTC），对应北京时间 08:00 / 14:00 / 20:00 / 02:00。GitHub 免费 runner 有排队延迟，实际提交时间通常比整点晚 1~2 小时，属于正常现象。

---

## 🔧 日常维护

### 正常情况下什么都不用做

定时任务每 6 小时自动跑，跑完自己 commit。想看它有没有在跑：

```bash
# 最近几次自动提交（有 auto: refresh nodes 就是在跑）
git log --oneline -8

# 最近一轮的完整结果
curl -s https://raw.githubusercontent.com/breezee8/clash-sub/main/REPORT.json
```

### 手动跑一次

Actions → `Update Nodes` → `Run workflow` → 选 `main` → 绿色按钮 → 等 5~10 分钟。
只想看结果不提交？把 `dry_run` 填 `true`。

### 改配置

```bash
# 改 config/*.yaml → 校验 → 提交，等下一轮生效
python scripts/validate_configuration.py
```

**⚠️ 不要手改根目录的 `*.yaml`** —— 那些是自动生成的，下次运行就被覆盖。

### 本地跑一遍

```bash
git clone https://github.com/breezee8/clash-sub.git
cd clash-sub
pip install -r requirements.txt              # 只有 PyYAML

python scripts/validate_configuration.py    # 离线自检，改完配置先跑这个
python tests/run_all.py                     # 26 个用例，不联网

python scripts/fetch_nodes.py               # 完整流程（需要 mihomo）
python scripts/fetch_nodes.py --no-proxy-test   # 只抓取分析，不发布
```

<details>
<summary><b>mihomo 内核怎么放（Windows 特别注意）</b></summary>

内核查找顺序：`$MIHOMO_BIN` → PATH 里的 `mihomo` → `bin/mihomo` → `bin/mihomo-windows-amd64-compatible.exe`。

```powershell
# Windows
$ver = "1.19.24"
curl.exe -L -o bin\m.exe "https://github.com/MetaCubeX/mihomo/releases/download/v$ver/mihomo-windows-amd64-compatible-v$ver.zip"
Expand-Archive bin\m.exe -DestinationPath bin -Force
Rename-Item bin\mihomo-windows-amd64-compatible-v$ver.exe mihomo-windows-amd64-compatible.exe
$env:MIHOMO_BIN = "$PWD\bin\mihomo-windows-amd64-compatible.exe"
```

> ⚠️ **不要命名成 `bin/mihomo.exe`** —— 代码不认这个名字。放错的后果不是报错，而是「未找到 mihomo → 仅分析不发布」，你会误以为今天节点质量差。
>
> 跑 `mihomo -t` 校验生成的订阅、以及客户端实际运行时，都需要 `geoip.metadb` 和 `geosite.dat`——订阅里有 `GEOSITE,cn` 规则，缺 `geosite.dat` 会导致整份配置加载失败。两个文件一起放进 `bin/`。

</details>

<details>
<summary><b>私有源怎么配（不上传到公开仓库）</b></summary>

地址不要写进仓库，用 `url_env` 指向环境变量：

```yaml
# config/sources.yaml
- id: myairport
  name: 我的机场
  url_env: MY_SUB_URL     # 从环境变量读，不落盘
  private: true           # 必须标，否则会被当公开源发布
  enabled: true
  format: auto
```

变量写在仓库根目录的 **`.env.private`**（不是 `.env`，也不是 `security.yaml`），或者直接设环境变量：

```bash
echo 'MY_SUB_URL=https://example.com/sub' > .env.private
```

`private: true` 的节点只进本地生成的 `private-desktop.yaml` / `private-mobile.yaml`，这两个文件已在 `.gitignore` 里，不会上传。`validate_configuration.py` 会检查「私有源配了明文 url」这种泄露。

</details>

### 把最新节点合进本机私有订阅

`private-desktop.yaml` 只在本地跑完整流水线时才会重新生成。本地网络测不了速（出站被封、或没装 mihomo）时，它会一直停在旧快照：公开节点慢慢失效，私有节点又舍不得丢。

用 `merge_private.py` 把 CI 已经测好的公开节点合进来，私有节点原样保留：

```bash
python scripts/merge_private.py --dry-run   # 先看合并结果，不写盘
python scripts/merge_private.py             # 默认读 desktop.yaml，写 private-desktop.yaml
```

输出是「公开 + 私有」两份节点、分组结构不变（`💎 我的机场` / `🆓 免费节点` / `🚀 节点选择`），原文件自动备份为 `.bak-时间戳`，写盘前用 `validate_config` 校验。之后让客户端重新加载即可（ClashTool 用户：`clash update`）。

### 可选：自己生成一份含 WARP 的订阅

仓库里发布的 `.yaml` 都不含 Cloudflare WARP —— WARP 节点必须写注册私钥，私钥不能进公开仓库。想要「节点全挂时 WARP 兜底」的话，在本地自己生成：

**1. 准备 `warp.json`**

用 `wgcf` 或 `warp-cli` 注册一个 WARP 账号并导出，字段需要 `private_key`、`endpoint_pub_key`、`endpoint_v4`、`ipv4`、`ipv6`。放在仓库根目录（已在 `.gitignore` 里），或者设置环境变量 `WARP_JSON` 指向它：

```bash
export WARP_JSON=/path/to/warp.json     # Windows: $env:WARP_JSON="D:\path\warp.json"
```

**2. 保证仓库根有最新的公开订阅**

脚本读的是根目录的 `mobile.yaml` / `desktop.yaml`，先 `git pull`，或本地跑一遍完整流水线（见上一节）。

**3. 生成**

```bash
python scripts/build_warp_sub.py
```

产物在 `deploy-pages/`：

| 文件 | 用途 |
|---|---|
| `mobile-warp.yaml` | 手机（含 TUN） |
| `desktop-warp.yaml` | 电脑（不开 TUN） |

脚本做的事：插一个 `☁️ WARP` 节点（`masque` 协议）、建一个 `☁️ WARP 专用` 分组并加进 `🚀 节点选择`、给 `🤖 AI 专用` 组补 WARP 兜底，以及把 AI 域名规则插到 `GEOIP,CN` **之前**（老订阅里没有这些规则时才补）。

**4. 部署**

`deploy-pages/` 里除了 warp 版，通常还放一份公开订阅的副本（`index.html` 会链到 `mobile.yaml`、`mobile-compat.yaml`）。**这两份也要跟着 `git pull` 更新**，否则页面上拿到的还是上一轮的旧规则——那是「代码改了但订阅没变」最常见的来源：

```bash
cp mobile.yaml mobile-compat.yaml desktop.yaml desktop-compat.yaml deploy-pages/
```

然后整个目录推到 Cloudflare Pages，手机订阅地址即 `https://<你的域名>/mobile-warp.yaml`：

```bash
npx wrangler pages deploy deploy-pages --project-name=<项目名>
```

`deploy-pages/*.yaml`（含私钥）和 `deploy-pages/.wrangler/`（含 Cloudflare 账号缓存）都在 `.gitignore` 里；只有 `index.html`、`mobile-console.html` 这类页面源码会进仓库。

### 回滚

```bash
git log --oneline -- desktop.yaml       # 找到上一个正常版本
git checkout <commit> -- desktop.yaml mobile.yaml mobile-compat.yaml desktop-compat.yaml
git commit -m "rollback: 恢复到 <commit> 的节点"
git push
```

---

## ⚙️ 配置手册

所有可调参数都在 `config/` 目录，改完都要跑 `validate_configuration.py`。

| 想改什么 | 文件 | 关键项 |
|---|---|---|
| 抓哪些节点站 | `sources.yaml` | `sources[].enabled`、`url_env` |
| 安全规则 | `security.yaml` | `allowed_protocols`、`forced_values`、`publish.min_publish_nodes` |
| 并发和超时 | `runtime.yaml` | `fetch.timeout`、`proxy_test.max_workers` |
| 评分和分级 | `score.yaml` | `weights`、`benchmark`、`tiers` |
| 客户端配置 | `subscriptions.yaml` | `client`、`dns`、`rules_prepend`、`publication` |

<details>
<summary><b>加一个节点源（点击展开）</b></summary>

在 `config/sources.yaml` 的 `sources:` 下面加：

```yaml
  - id: mysource              # 唯一标识，不能重复
    name: 我的源               # 显示名
    url: https://example.com/clash.yaml
    enabled: true
    format: auto              # auto / clash / base64
    max_bytes: 4194304
    timeout: 40
    retries: 2
```
</details>

<details>
<summary><b>校验脚本能拦住哪些错误（点击展开）</b></summary>

```
✗ 键名拼错        max_worker 少了 s
✗ 数字越界        端口写成 80
✗ 权重之和不对    四项加起来不是 1.0
✗ 私有源泄露      地址直接写在 url 里（应该用 url_env）
✗ 规则指向不存在  rules_prepend 指向了没有的分组
```

注意：它只校验**已知键**的类型和范围。写了个全新但拼错的键，可能放过。
</details>

---

## 🩺 故障排查

```mermaid
flowchart TD
    A["订阅出问题"] --> B{"拉得下来吗？"}
    B -->|"拉不下来"| C["换网络 / 换 raw.githubusercontent.com<br/>/ 挂梯子"]
    B -->|"拉下来了"| D{"节点全超时？"}
    D -->|"是"| E["看 Actions 最近一次成功没<br/>超 12 小时就手动跑"]
    D -->|"否"| F{"导入报错？"}
    F -->|"unsupported proxy type"| G["换 *-compat.yaml"]
    F -->|"其他"| H{"国内正常国外不行？"}
    H -->|"是"| I["检查系统代理开关"]
    H -->|"否"| J["清 CDN 缓存<br/>purge.jsdelivr.net"]
```

<details>
<summary><b>维护者排查：Actions 失败怎么定位（点击展开）</b></summary>

去 artifact 下载 `run-output`，看 `data/sources_status.json` 的 `summary.reason`：

| reason | 含义 | 怎么办 |
|---|---|---|
| `below_min_publish` | 合格节点太少 | 正常保护，等下一轮或加源 |
| `retain_ratio_too_low` | 比上轮掉太多 | 检查是不是源大面积挂了 |
| `publish_not_committed` | 必需订阅没生成全 | 看日志里哪份失败 |
| `analysis_only` | 没找到 mihomo | 检查下载步骤 / 内核文件名 |

本地跑出 `analysis_only` 八成是内核文件名不对，见上面「mihomo 内核怎么放」。
</details>

<details>
<summary><b>CDN 缓存没刷新（点击展开）</b></summary>

```
https://purge.jsdelivr.net/gh/breezee8/clash-sub@main/mobile.yaml
```
</details>

---

## 🛡️ 安全边界

### ✅ 做到了

| 项目 | 说明 |
|---|---|
| 强制校验证书 | `skip-cert-verify` 一律改回 `false`，证书不对就拒绝 |
| 拒收可疑配置 | 带 SIP003 插件的 ss、SNI 写 IP 的节点，直接丢 |
| 拦截内网地址 | 环回、私网、保留地址、CGNAT 全部拒绝 |
| 字段白名单 | 只保留已知字段，`x-toolall-mihomo` 之类透传字段一律丢弃 |
| 不泄露凭证 | 报告和历史里只有脱敏指纹，没有密码/UUID |
| 私钥不进仓库 | WARP 私钥（`warp.json`、`deploy-pages/*-warp.yaml`）与 Cloudflare 账号缓存都在 `.gitignore` 里 |

### ⚠️ 做不到

**这些节点不是我运营的**，来自公开免费节点池，运营方匿名。

| 风险 | 说明 |
|---|---|
| 能看到你访问的域名 | 但看不到内容（HTTPS 加密） |
| 可能记录连接日志 | 免费节点靠什么赚钱，没人知道 |
| 出口是机房 IP | 流媒体、AI 服务容易风控 |

### 🚫 别用来做这些

```
❌ 登录网银、支付宝
❌ 登录公司邮箱、内部系统
❌ 登录有二次验证的主账号
❌ 在 http:// 网站输入密码（明文传输）
```

日常刷网页、看视频、查资料没问题。国内网站（百度、淘宝、B站、微信）走 `GEOSITE,cn` / `GEOIP,CN` 直连，不经过节点。

**实测（2026-12-03，从代理端口发起，模拟浏览器走系统代理）：**

| 类别 | 样本 | 结果 |
|---|---|---|
| 国内资源 | 29 个（门户/电商/视频/社交/政务/云/CDN） | **28 直连**，末跳 `DIRECT <- 🎯 全球直连` |
| 境外资源 | 16 个（Google/YouTube/X/GitHub/AI/Telegram…） | **16 走代理**，0 误判直连 |

国内耗时：抖音 85ms、B站 62ms、淘宝 32ms。走代理的只有 `status.rapidssl.com`、`ocsp.digicert.com` 这类**国外**证书吊销查询服务——它们不是国内资源，走代理正确。

---

## 📁 目录结构

```
clash-sub/
├── README.md                 ← 你在看的这个
├── ARCHITECTURE.md           流程原理（给改代码的人）
├── USAGE.md                  后端脚本调用手册
├── REPORT.md / REPORT.json   最近一次运行报告（每轮生成）
├── config/                   ⚙️ 所有可调参数（改这里）
│   ├── sources.yaml            抓哪些站
│   ├── security.yaml           安全规则与发布门槛
│   ├── runtime.yaml            并发/超时/去重/保留期
│   ├── score.yaml              评分权重与分级阈值
│   └── subscriptions.yaml      客户端模板与 publication 门槛
├── scripts/                  🔧 12 个模块
│   ├── fetch_nodes.py          主流程（8 阶段）
│   ├── validate_configuration.py  配置校验
│   ├── merge_private.py        公开节点 + 本机私有节点合并
│   ├── build_warp_sub.py       本地注入 WARP 私钥，生成 warp 版订阅
│   └── ...                     抓取/安全/测速/评分/生成/报告
├── tests/                    ✅ 26 个用例（离线）
│   ├── test_security.py
│   ├── test_pipeline.py
│   ├── test_warp_sub.py        WARP 注入的规则顺序与分组闭合
│   └── run_all.py
├── docs/
│   ├── index.html              监控页（读 REPORT.json）
│   ├── REPORT.json             页面数据（每轮生成）
│   └── 手机局域网连mihomo面板-大白话版.md
├── deploy-pages/             ☁️ warp 订阅的 Pages 目录（yaml 与 .wrangler 不入库）
│   ├── index.html              订阅导航页
│   └── mobile-console.html     手机控制台页
├── data/                     来源健康与节点历史（每轮生成）
├── .github/workflows/update-nodes.yml   定时任务
└── *.yaml                    📦 6 份订阅（自动生成，别手改）
```

`private-*.yaml`、`.env.private`、`warp.json`、`bin/`、`live.yaml`、`deploy-pages/*.yaml`、`deploy-pages/.wrangler/` 都在 `.gitignore` 里，不会上传——它们要么含自购机场节点，要么含 WARP 注册私钥，要么含 Cloudflare 账号缓存。

---

## 一句话总结

> **复制链接 → 粘进 Clash → 完事。**
>
> 每 6 小时自动换新的，只发真正能用的，国内网站不绕路。
>
> 免费节点有风险，别用来登重要账号。
