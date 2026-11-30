# Clash 订阅

一个**每 6 小时自动更新的免费节点订阅**。复制一条链接粘进 Clash 就能用。

只发布**真实测试能上网**的节点，国内网站走直连不绕路。

> 只维护 `breezee8/clash-sub`。旧地址 `breezee6/clash-sub` 已停用。

---

## 一、30 秒开始用

复制对应平台的一条链接：

| 你的设备 | 用这条链接 |
|---|---|
| 📱 手机 | `https://cdn.jsdelivr.net/gh/breezee8/clash-sub@main/mobile.yaml` |
| 💻 电脑 | `https://cdn.jsdelivr.net/gh/breezee8/clash-sub@main/desktop.yaml` |
| 🕰️ 老客户端 | `https://cdn.jsdelivr.net/gh/breezee8/clash-sub@main/mobile-compat.yaml` |

然后按下一节导入。**不知道选哪条就先用手机/电脑那条**，报错了再换 compat 版。

---

## 二、导入步骤

### 📱 安卓 · Clash Meta for Android

```
1. 打开 App，点「配置 / Profiles」
2. 右下角 + 号 → 「从 URL 导入」
3. 粘贴链接 → 确定
4. 等几秒下载完 → 点一下启用
5. 弹出 VPN 权限 → 允许
```

### 🍎 iOS · Stash

```
1. 打开 App → 配置 / Configuration
2. 右上角 + → Download from URL
3. 粘贴链接 → 保存
4. 点一下启用
```

### 🍎 iOS · Shadowrocket（小火箭）

```
1. 右上角 + → 类型选 Subscribe
2. URL 栏粘贴「老客户端」那条链接
3. 完成 → 回首页下拉刷新
```

### 💻 电脑 · Clash Verge / Mihomo Party

```
1. 打开客户端 → 配置 / Profiles
2. 新建 → 从 URL 导入 / Remote
3. 粘贴电脑版链接
4. 下载完点一下启用
```

> ⚠️ 电脑上**不要**用手机版链接。手机版会开 TUN 模式，桌面客户端可能要求管理员权限或导致网络异常。

---

## 三、订阅怎么选

| 文件 | 内容 | 适合谁 |
|---|---|---|
| `mobile.yaml` | 全部合格节点 + TUN | 📱 手机 |
| `desktop.yaml` | 全部合格节点，不开 TUN | 💻 电脑 |
| `fast.yaml` | 只要延迟 ≤300ms 的快线 | ⚡ 追求速度 |
| `stable.yaml` | 只要成功率 100% 的 | 🛡️ 追求稳定 |
| `mobile-compat.yaml` | 只保留老协议 | 🕰️ 老客户端 |
| `desktop-compat.yaml` | 只保留老协议，不开 TUN | 🕰️ 老客户端 |

**报错 `unsupported proxy type` 怎么办？**
说明客户端不认识 `vless` / `hysteria2` / `anytls`，换成 `*-compat.yaml` 即可。

具体节点数以 [REPORT.md](REPORT.md) 为准（每次运行都会变，本文档不写死数字）。

---

## 四、日常维护（仓库主人看这里）

### 4.1 正常情况下什么都不用做

GitHub Actions 每 6 小时自动跑一次：

```
抓取 → 安全过滤 → 真实代理测试 → 评分 → 生成订阅 → 提交
```

推送时间大约在 **2:00 / 8:00 / 14:00 / 20:00**（北京时间）。

### 4.2 手动更新一次

```
1. 打开 https://github.com/breezee8/clash-sub/actions
2. 左侧点「Update Nodes」
3. 右侧「Run workflow」→ 分支选 main → 绿色按钮
4. 等 5~10 分钟，看绿勾
```

想先看看结果不提交？把 `dry_run` 填 `true`，产物只在 artifact 里，不会推送。

### 4.3 改配置

**所有可调参数都在 `config/` 目录，不要手改根目录的 `*.yaml`**——那些是自动生成的，下次运行就被覆盖。

| 想改什么 | 改这个文件 | 关键项 |
|---|---|---|
| 抓哪些节点站 | `config/sources.yaml` | `sources[].enabled` |
| 安全规则 | `config/security.yaml` | `allowed_protocols`、`forced_values` |
| 并发和超时 | `config/runtime.yaml` | `fetch.timeout`、`proxy_test.max_workers` |
| 评分和分级 | `config/score.yaml` | `weights`、`benchmark`、`tiers` |
| 客户端配置 | `config/subscriptions.yaml` | `client`、`dns`、`rules_prepend` |

改完必须**跑一次校验**，能在本地就发现写错：

```bash
python scripts/validate_configuration.py
```

校验会拦住这些常见错误：

- 键名拼错（`max_worker` 少了 s）
- 数字越界（端口写成 80）
- 权重之和不是 1.0
- 私有源地址直接写在 `url` 里（应该用 `url_env`）
- `rules_prepend` 指向了不存在的分组

### 4.4 加一个节点源

在 `config/sources.yaml` 的 `sources:` 下面加一段：

```yaml
  - id: mysource              # 唯一标识，不能重复
    name: 我的源               # 显示名
    url: https://example.com/clash.yaml
    enabled: true
    format: auto              # auto / clash / base64
    max_bytes: 4194304
    timeout: 40
    retries: 2
    note: 备注
```

保存后跑一次 `python scripts/validate_configuration.py` 确认没写错。

### 4.5 本地跑一遍

```bash
pip install -r requirements.txt

python scripts/validate_configuration.py    # 先校验配置
python tests/run_all.py                     # 跑单元测试

python scripts/fetch_nodes.py               # 完整流程（需要 mihomo）
python scripts/fetch_nodes.py --no-proxy-test   # 只抓取分析，不发布
```

本地跑不会推送到 GitHub，产物只在你电脑上。

### 4.6 出问题怎么回滚

订阅文件都是 Git 管理的，直接回退：

```bash
git log --oneline -- desktop.yaml       # 找到上一个正常版本
git checkout <commit> -- desktop.yaml mobile.yaml mobile-compat.yaml desktop-compat.yaml
git commit -m "rollback: 恢复到 <commit> 的节点"
git push
```

---

## 五、这一版做了哪些可靠性改进

如果你是从旧版升级过来的，这些变化值得知道：

| 问题 | 以前 | 现在 |
|---|---|---|
| 测速可能测到直连 | 内核用 `global` 模式，但只切了测试组，请求实际走直连，坏节点被误判为好节点 | 改成 `rule` 模式 + `MATCH,T`，请求真的走被测节点 |
| UDP 节点被误杀 | 所有节点都做 TCP 预筛，hysteria2/tuic 全部判死 | 只对 TCP 协议预筛，UDP 直接进 L2 |
| 测速被系统代理干扰 | 环境里有 `NO_PROXY` 时 curl 会绕过 `-x` | 显式 `--noproxy ""`，并检查 curl 退出码 |
| 同名节点串结果 | 按名字索引测速结果，重名会互相覆盖 | 测速前强制去重命名 |
| 订阅半新半旧 | 逐份写入，某份失败就跳过，可能新旧混搭 | 整批事务：必需 4 份全成功才写，否则一个都不动 |
| 配置改了没用 | `benchmark` / `tiers` 没被读取 | 全部生效，并有单测覆盖 |
| 历史在线率失真 | 未测到的节点被当成失败 | `None` 不计入，只有真失败才拉低 |
| 失败没有诊断 | 失败时 artifact 不上传 | `always()` 上传，能看到中间产物 |

---

## 六、出问题了怎么办

```
订阅拉不下来？
├─ 换网络试试（WiFi ↔ 4G）
├─ 换备用地址：把 cdn.jsdelivr.net 换成 raw.githubusercontent.com
│    https://raw.githubusercontent.com/breezee8/clash-sub/main/mobile.yaml
└─ 都不行 → jsDelivr 在你那边被墙，先挂个梯子

─────────────────────────────────────────

拉下来了，但节点全超时？
├─ 免费节点几天就死一批，这是常态
├─ 去 Actions 看最近一次更新成功没有
├─ 超过 12 小时没更新 → 手动 Run workflow
└─ 刚更新过还是全挂 → 这批源质量差，等下一轮

─────────────────────────────────────────

导入报 unsupported proxy type？
└─ 换 compat 版（见第三节）

─────────────────────────────────────────

国内正常，国外打不开？
├─ 检查系统代理是否被关掉
│    Windows：设置 → 网络和 Internet → 代理
└─ 客户端里确认节点已选中

─────────────────────────────────────────

改了配置但 Clash 里没变化？
└─ CDN 缓存。刷新一下：
   https://purge.jsdelivr.net/gh/breezee8/clash-sub@main/mobile.yaml
```

**维护者排查**：Actions 失败时，先去 artifact 里下载 `run-output`，看 `data/sources_status.json` 的 `summary.reason`：

| reason | 含义 | 怎么办 |
|---|---|---|
| `below_min_publish` | 合格节点太少 | 正常保护，等下一轮或加源 |
| `retain_ratio_too_low` | 比上轮掉太多 | 检查是不是源大面积挂了 |
| `publish_not_committed` | 必需订阅没生成全 | 看日志里哪份失败 |
| `analysis_only` | 没找到 mihomo | 检查下载步骤 |

---

## 七、安全边界

### ✅ 做到了

| 项目 | 说明 |
|---|---|
| 强制校验证书 | `skip-cert-verify` 一律改回 `false`，证书不对就拒绝 |
| 拒收可疑配置 | 带 SIP003 插件的 ss、SNI 写 IP 的节点，直接丢 |
| 拦截内网地址 | 环回、私网、保留地址全部拒绝 |
| 不泄露凭证 | 报告和历史里只有脱敏指纹，没有密码/UUID |
| 公开可审计 | 全部代码在这，抓什么筛什么都能查 |

### ⚠️ 做不到

**这些节点不是我的**，来自公开免费节点池，运营方匿名。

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

日常刷网页、看视频、查资料没问题。敏感操作请关掉代理。

国内网站（百度、淘宝、B站、微信）走 `GEOIP,CN` 直连，不经过节点。

---

## 八、它是怎么工作的

```
每 6 小时
    ↓
从 10 个公开源抓 3000+ 候选
    ↓
安全检查（协议白名单 / 字段白名单 / 强制 TLS / 拦内网 / 防 DNS 重绑定）
    ↓
TCP 预筛（只筛 TCP 协议，UDP 节点直接放行）
    ↓
四层真实代理测试
    L1 端口能连 → L2 协议握手 → L3 真的访问成功 → L4 下载测速
    ↓
评分排序（延迟 40% + 成功率 30% + 速度 20% + 历史 10%）
    ↓
分级生成 6 份订阅（整批事务，要么全成要么不动）
    ↓
提交到 GitHub
```

**关键点：端口能连 ≠ 能用。** 很多免费订阅把「端口能连」的全发出来，实际可用率很低。这里只发真正能跑通 L3 的。

详细原理见 [ARCHITECTURE.md](ARCHITECTURE.md)。

---

## 九、目录结构

```
clash-sub/
├── README.md                 ← 你在看的这个
├── ARCHITECTURE.md           流程原理
├── UPGRADE_REPORT.md         升级记录
├── REPORT.md / REPORT.json   最近一次运行报告
├── config/                   所有可调参数（改这里）
│   ├── sources.yaml            抓哪些站
│   ├── security.yaml           安全规则
│   ├── runtime.yaml            并发/超时
│   ├── score.yaml              评分权重与分级
│   └── subscriptions.yaml      客户端配置模板
├── scripts/                  9 个模块
│   ├── fetch_nodes.py          主流程
│   ├── validate_configuration.py  配置校验
│   └── ...
├── tests/                    单元测试
├── docs/                     监控页面
└── *.yaml                    6 份订阅（自动生成，别手改）
```

---

## 十、一句话总结

> **复制链接 → 粘进 Clash → 完事。**
>
> 每 6 小时自动换新的，只发真正能用的，国内网站不绕路。
>
> 免费节点有风险，别用来登重要账号。
