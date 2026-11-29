# Clash 订阅（2.0）

自动更新 + 安全过滤的 Clash 节点订阅。每 6 小时抓取公开节点源，经安全审查后生成配置。

> **仓库迁移说明**：本项目曾用 `breezee6/clash-sub`，该账号已废弃停用。
> 现在唯一有效地址是 `breezee8/clash-sub`。旧地址请尽快更换，不再维护。

## 订阅地址

### 手机

```
https://cdn.jsdelivr.net/gh/breezee8/clash-sub@main/mobile-compat.yaml
```

### 电脑

```
https://cdn.jsdelivr.net/gh/breezee8/clash-sub@main/desktop-compat.yaml
```

两个文件只有一个区别：手机版带 `tun` 段（Android/iOS 靠它接管流量），电脑版不带（TUN 由客户端自己的开关控制）。

### 备用地址

jsDelivr 抽风时用 GitHub 直连：

```
https://raw.githubusercontent.com/breezee8/clash-sub/main/mobile-compat.yaml
https://raw.githubusercontent.com/breezee8/clash-sub/main/desktop-compat.yaml
```

## 导入方法

### Android — Clash Meta for Android

1. 打开 App，进**配置**
2. 右下角 `+` → **从 URL 导入**
3. 粘贴手机版地址
4. 下载完点一下启用，允许 VPN 权限

### iOS — Stash

配置 → 右上角 `+` → **Download from URL** → 粘贴 → 保存

### iOS — Shadowrocket

右上角 `+` → 类型选 **Subscribe** → 粘贴 → 回首页下拉刷新

### 电脑 — Clash Plus / Clash Verge

**Clash Plus**：配置 → 添加 → 从 URL → 粘贴电脑版地址

**Clash Verge Rev**：配置 → 新建 → 远程 → 粘贴地址

> 用桌面版，不要用手机版。手机版的 `tun.enable: true` 在某些桌面客户端上会强制开启 TUN，可能需要管理员权限或导致网络异常。

## 这个订阅里有什么

```
节点:   实际数量见文件首行注释（随源质量浮动，通常 60~150）
协议:   ss / vmess / trojan / socks5 / http
分组:   🚀 节点选择 / ♻️ 自动选择 / 🎯 全球直连 / 🛑 全球拦截 / 🐟 漏网之鱼
规则:   局域网 + 国内域名/IP 直连，其余走代理
```

`♻️ 自动选择` 是 `url-test` 类型，每 300 秒测一次，自动切到最快的节点。

## 安全策略

这是 2.0 版本的重点。所有节点发布前必须通过 `scripts/security_check.py` 的硬门槛：

| 检查项 | 规则 |
|---|---|
| **协议白名单** | 只收 `ss` / `vmess` / `trojan` / `socks5` / `http`，其余丢弃 |
| **字段白名单** | 按协议定义允许字段，白名单外一律丢弃（如 `x-toolall-mihomo` 这类私有字段） |
| **TLS 验证** | `skip-cert-verify` **强制改写为 `false`**，不允许关闭证书验证后发布 |
| **地址校验** | 用 `ipaddress` 模块全覆盖：环回、私有、链路本地、保留、多播、CGNAT、文档段，IPv4 + IPv6 都查 |
| **DNS 校验** | 域名节点的所有解析结果都必须通过地址规则，防 DNS Rebinding |
| **危险字段** | 拒绝带 SIP003 插件的 ss 节点、拒绝 SNI 为 IP 字面量的节点 |
| **端口范围** | 只接受 1~65535 |

安全过滤是**独立硬门槛**，与延迟、速度评分完全解耦。任何节点只要触发硬拒绝规则，无论速度多快都不会进入订阅。

### 发布保护

- 合格节点少于 30 个 → **拒绝发布**，保留上一份有效订阅，退出码 1
- 本次数量低于上一份的 50% → **拒绝覆盖**
- 生成前后各做一次 YAML + Mihomo 结构校验
- 写文件用「临时文件 + 原子替换」，避免写一半留下坏文件

### 关于 TLS 验证的说明

`skip-cert-verify: false` 能让客户端验证代理端点的证书身份，**但它不能证明代理运营者是可信的**，也无法阻止运营者记录你的连接元数据（你访问了哪些域名、什么时间）。

免费公共节点的运营方是匿名的。**不要用这些节点登录网银、邮箱、公司系统或任何有二次验证的主账号。**

## 自动更新

```
每 6 小时（UTC 0/6/12/18 点，北京时间 8/14/20/2 点）
        ↓
GitHub Actions 执行 scripts/fetch_nodes.py
        ↓
读 config/sources.yaml 的源清单，逐个抓取（超时/重试/大小上限可配）
        ↓
解析 → 去重（键含凭证指纹，不落明文）
        ↓
security_check.py 安全过滤（白名单 + 地址校验 + 强制改写）
        ↓
TCP 端口探测（仅参考，不代表代理可用）
        ↓
发布门槛校验 → 生成 YAML → 结构校验 → 原子写
        ↓
自动 commit + push
```

工作流文件 `.github/workflows/update-nodes.yml`，特点：

- 第三方 Actions **固定到完整 Commit SHA**（`actions/checkout` v5.1.0、`actions/setup-python` v5.6.0）
- `GITHUB_TOKEN` 最小权限，只在提交那一步用 `x-access-token` 注入
- `concurrency` 锁，同一时间只跑一个实例
- 总超时 20 分钟
- 提交前有独立的 YAML 校验步骤，含 `skip-cert-verify: true` 硬检查
- 失败时旧订阅保留，不会清空

### 手动触发

仓库页面 → **Actions** → 左侧 **Update Nodes** → **Run workflow**

支持 `dry_run` 输入：填 `true` 则只生成不提交。

## 配置说明

### `config/sources.yaml` — 源清单

```yaml
sources:
  - id: ruk1ng001            # 稳定标识，改动会导致健康记录断裂
    name: Ruk1ng001/freeSub
    url: https://...
    enabled: true             # false 则跳过
    format: clash             # clash | base64 | auto
    trust: medium             # 仅用于报告展示，不参与安全判定
    max_bytes: 4194304
    timeout: 30
    retries: 2
```

新增源时确认：该源允许聚合与再分发、不需要绕过访问控制、不做高频轮询。

### `config/security.yaml` — 安全策略

所有安全判断的唯一来源，改这个文件即可调整策略，不用改代码。

主要段落：

- `allowed_protocols` / `allowed_fields` — 协议与字段白名单
- `forced_values` — 强制改写（`skip-cert-verify: false`）
- `hard_reject` — 硬拒绝开关
- `address.deny_categories` / `deny_extra_cidrs` — 地址规则
- `limits` — 长度、端口、候选池上限
- `publish.min_publish_nodes` / `min_retain_ratio` — 发布门槛

### `config/runtime.yaml` — 工程参数

并发、超时、重试、去重策略、历史保留期。

## 出问题怎么查

### 订阅拉不下来

```bash
curl -I https://cdn.jsdelivr.net/gh/breezee8/clash-sub@main/mobile-compat.yaml
curl -I https://raw.githubusercontent.com/breezee8/clash-sub/main/mobile-compat.yaml
```

两个都不通 → 换网络，或挂代理。

### 拉到了但节点全超时

**正常现象。** 免费公共节点寿命短，几天到几周死一批。

配置里 `♻️ 自动选择` 会自动挑最快的，但池子里得还有活的。全超时的话：

1. 看仓库最近一次自动更新是什么时候
2. 超过 12 小时没更新 → Actions 可能挂了 → 手动触发
3. 刚更新过还是全超时 → 这批源质量差，等下一轮

### 节点数突然变少很多

看 `data/sources_status.json` 里的 `reject_by_code`：

| 拒绝码 | 含义 |
|---|---|
| `protocol_not_allowed` | 源里改用新协议了，需要扩白名单 |
| `denied_ip:*` | 源里混入了私有/保留地址节点（防护生效） |
| `dns_points_to_denied:*` | 域名解析到内网地址（疑似 DNS Rebinding） |
| `ip_literal_sni` | SNI 用了 IP，配置异常 |
| `ss_plugin_present` | 带插件的 ss 节点，被视为不可信配置 |

### 改了配置但 Clash 没变

jsDelivr 有缓存，推完不会立刻生效：

```bash
# 主动刷缓存
curl https://purge.jsdelivr.net/gh/breezee8/clash-sub@main/mobile-compat.yaml

# 或用 commit hash 代替 main
https://cdn.jsdelivr.net/gh/breezee8/clash-sub@<commit-sha>/mobile-compat.yaml

# 或直接用 raw 地址（无缓存）
https://raw.githubusercontent.com/breezee8/clash-sub/main/mobile-compat.yaml
```

### Actions 报错

去 **Actions** 页面点开失败那次，依次看 **Fetch and build** 和 **Validate generated YAML**。

常见原因：

- **`below_min_publish`**：合格节点不足 30，源集体失效
- **`retain_ratio_too_low`**：本次数量骤降，被保护机制拦下
- **`yaml validation passed` 之前的 sys.exit**：出现了 `skip-cert-verify: true`

## 本地运行

```bash
pip install -r requirements.txt
python scripts/fetch_nodes.py
```

会在当前目录生成 `mobile-compat.yaml`、`desktop-compat.yaml`、`data/sources_status.json`。

## 目录结构

```
clash-sub/
├── README.md                      本文档
├── requirements.txt               依赖
├── mobile-compat.yaml             手机订阅（带 TUN）
├── desktop-compat.yaml            电脑订阅（无 TUN）
├── config/
│   ├── sources.yaml               源清单
│   ├── security.yaml              安全策略
│   └── runtime.yaml               工程参数
├── scripts/
│   ├── fetch_nodes.py             抓取 + 去重 + 生成
│   └── security_check.py          安全过滤（硬门槛）
├── data/
│   └── sources_status.json        来源健康与运行摘要（运行时生成）
└── .github/workflows/
    └── update-nodes.yml           定时任务
```

## 节点数量说明

任务书的候选池目标是 3000~10000，当前 4 个源实际能提供约 150~400 个候选，经安全过滤和连通性筛选后发布 60~150 个。

**不会为了凑数量放宽安全门槛。** 数量缺口要靠扩充源列表解决，不是靠降低标准。

## 修改配置

| 想改什么 | 改哪里 |
|---|---|
| 加节点源 | `config/sources.yaml` |
| 允许新协议 | `config/security.yaml` 的 `allowed_protocols` + `allowed_fields` |
| 调整地址拦截 | `config/security.yaml` 的 `address` |
| 改发布门槛 | `config/security.yaml` 的 `publish` |
| 改并发/超时 | `config/runtime.yaml` |
| 改 DNS / 分流规则 | `scripts/fetch_nodes.py` 的 `build_config()` |

改完推上去，下一轮自动更新就用新逻辑。想立刻生效就手动 Run workflow。
