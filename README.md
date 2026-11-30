# Clash 订阅

**每 6 小时自动更新的免费节点订阅。复制链接 → 粘进 Clash → 完事。**

[![Update Nodes](https://github.com/breezee8/clash-sub/actions/workflows/update-nodes.yml/badge.svg)](https://github.com/breezee8/clash-sub/actions/workflows/update-nodes.yml)
[![Last Commit](https://img.shields.io/github/last-commit/breezee8/clash-sub?label=最近更新)](https://github.com/breezee8/clash-sub/commits/main)
[![Stars](https://img.shields.io/github/stars/breezee8/clash-sub)](https://github.com/breezee8/clash-sub/stargazers)
[![License](https://img.shields.io/github/license/breezee8/clash-sub)](https://github.com/breezee8/clash-sub)

> 只发布**真实测试能上网**的节点 · 国内网站走直连不绕路 · 旧地址 `breezee6/clash-sub` 已停用

---

## 📑 目录

| 我想… | 跳到 |
|---|---|
| 马上用起来 | [30 秒开始](#-30-秒开始) |
| 看怎么导入 | [导入步骤](#-导入步骤) |
| 搞懂它怎么工作 | [工作原理](#-工作原理) |
| 维护这个仓库 | [日常维护](#-日常维护) |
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
| 🕰️ **老客户端** | `https://cdn.jsdelivr.net/gh/breezee8/clash-sub@main/mobile-compat.yaml` |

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
| `fast.yaml` | 只要延迟 ≤300ms 的 | ⚡ 追求速度 |
| `stable.yaml` | 只要成功率 100% 的 | 🛡️ 追求稳定 |
| `mobile-compat.yaml` | 只保留老协议 + TUN | 🕰️ 老客户端 |
| `desktop-compat.yaml` | 只保留老协议，不开 TUN | 🕰️ 老客户端 |

具体节点数以 [REPORT.md](REPORT.md) 为准（每次运行都变，文档不写死数字）。

---

## 🔬 工作原理

```mermaid
flowchart TD
    Start(["⏰ 每 6 小时自动触发"]) --> Fetch["🔍 抓取 10 个公开源<br/>约 3000 个候选"]
    Fetch --> Dedupe["♻️ 去重<br/>凭证指纹 + 传输指纹"]
    Dedupe --> Sec{"🛡️ 安全检查<br/>协议白名单 / 强制 TLS<br/>拦内网 / 防 DNS 重绑定"}
    Sec -->|"拒绝约 13%"| Drop(["🗑️ 丢弃"])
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

**关键点：** 很多免费订阅把「端口能连」的全发出来，实际可用率很低。这里只发**真正跑通第 3 层**的。

### 评分怎么算

```mermaid
pie title 综合得分权重
    "延迟" : 40
    "成功率" : 30
    "速度" : 20
    "历史在线率" : 10
```

### 发布是整批事务

```mermaid
flowchart TD
    A["生成 mobile / desktop<br/>mobile-compat / desktop-compat"] --> B{"4 份全部成功？"}
    B -->|"是"| C["✅ 整批写入"]
    B -->|"否"| D["❌ 一个都不写<br/>保留上一版"]

    style C fill:#d4edda,stroke:#28a745
    style D fill:#f8d7da,stroke:#dc3545
```

避免出现「主订阅已更新、兼容版还是旧节点」的混搭状态。

---

## 🔧 日常维护

### 正常情况下什么都不用做

定时任务每 6 小时自动跑：**2:00 / 8:00 / 14:00 / 20:00**（北京时间）

### 手动跑一次

```mermaid
flowchart LR
    A["打开 Actions"] --> B["点 Update Nodes"] --> C["Run workflow"] --> D["选 main"] --> E["绿色按钮"] --> F["等 5~10 分钟"]
```

> 想只看结果不提交？把 `dry_run` 填 `true`。

### 改配置

```mermaid
flowchart LR
    A["改 config/*.yaml"] --> B["python scripts/validate_configuration.py"] --> C{"通过？"}
    C -->|"是"| D["提交，等下次运行"]
    C -->|"否"| E["按报错改回来"]

    style C fill:#fff3cd,stroke:#d39e00
```

**⚠️ 不要手改根目录的 `*.yaml`** —— 那些是自动生成的，下次运行就被覆盖。

### 本地跑一遍

```bash
pip install -r requirements.txt

python scripts/validate_configuration.py    # 先校验配置
python tests/run_all.py                     # 跑单元测试

python scripts/fetch_nodes.py               # 完整流程（需要 mihomo）
python scripts/fetch_nodes.py --no-proxy-test   # 只抓取分析，不发布
```

每个脚本的参数、环境变量、单独调用方式 → **[后端调用手册 USAGE.md](USAGE.md)**

### 回滚

```bash
git log --oneline -- desktop.yaml       # 找到上一个正常版本
git checkout <commit> -- desktop.yaml mobile.yaml mobile-compat.yaml desktop-compat.yaml
git commit -m "rollback: 恢复到 <commit> 的节点"
git push
```

---

## ⚙️ 配置手册

所有可调参数都在 `config/` 目录。

| 想改什么 | 文件 | 关键项 |
|---|---|---|
| 抓哪些节点站 | `sources.yaml` | `sources[].enabled` |
| 安全规则 | `security.yaml` | `allowed_protocols`、`forced_values` |
| 并发和超时 | `runtime.yaml` | `fetch.timeout`、`proxy_test.max_workers` |
| 评分和分级 | `score.yaml` | `weights`、`benchmark`、`tiers` |
| 客户端配置 | `subscriptions.yaml` | `client`、`dns`、`rules_prepend` |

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
✗ 规则指向不存在   rules_prepend 指向了没有的分组
```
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
| `analysis_only` | 没找到 mihomo | 检查下载步骤 |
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
| 拦截内网地址 | 环回、私网、保留地址全部拒绝 |
| 不泄露凭证 | 报告和历史里只有脱敏指纹，没有密码/UUID |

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

日常刷网页、看视频、查资料没问题。国内网站（百度、淘宝、B站、微信）走 `GEOIP,CN` 直连，不经过节点。

---

## 📁 目录结构

```
clash-sub/
├── README.md                 ← 你在看的这个
├── ARCHITECTURE.md           流程原理
├── REPORT.md / REPORT.json   最近一次运行报告
├── config/                   ⚙️ 所有可调参数（改这里）
│   ├── sources.yaml            抓哪些站
│   ├── security.yaml           安全规则
│   ├── runtime.yaml            并发/超时
│   ├── score.yaml              评分权重与分级
│   └── subscriptions.yaml      客户端配置模板
├── scripts/                  🔧 9 个模块
│   ├── fetch_nodes.py          主流程
│   ├── validate_configuration.py  配置校验
│   └── ...
├── tests/                    ✅ 单元测试
├── docs/                     📊 监控页面
└── *.yaml                    📦 6 份订阅（自动生成，别手改）
```

---

## 一句话总结

> **复制链接 → 粘进 Clash → 完事。**
>
> 每 6 小时自动换新的，只发真正能用的，国内网站不绕路。
>
> 免费节点有风险，别用来登重要账号。
