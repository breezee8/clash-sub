# Clash 订阅

自动更新的 Clash 节点订阅。每 6 小时抓取公开节点源，筛选后重新生成配置。

## 订阅地址

### 手机

```
https://cdn.jsdelivr.net/gh/breezee6/clash-sub@main/mobile-compat.yaml
```

### 电脑

```
https://cdn.jsdelivr.net/gh/breezee6/clash-sub@main/desktop-compat.yaml
```

两个文件的区别只有一个：手机版带 `tun` 段（Android/iOS 靠它接管流量），电脑版不带（TUN 由客户端自己的开关控制）。

### 备用地址

jsDelivr 抽风的时候用 GitHub 直连：

```
https://raw.githubusercontent.com/breezee6/clash-sub/main/mobile-compat.yaml
https://raw.githubusercontent.com/breezee6/clash-sub/main/desktop-compat.yaml
```

## 导入方法

### Android — Clash Meta for Android

1. 打开 App，进**配置**
2. 右下角 `+` → **从 URL 导入**
3. 粘贴手机版地址
4. 下载完点一下启用，允许 VPN 权限

### iOS — Stash

1. 进**配置**
2. 右上角 `+` → **Download from URL**
3. 粘贴地址，保存

### iOS — Shadowrocket

1. 右上角 `+` → 类型选 **Subscribe**
2. 粘贴地址
3. 回到首页下拉刷新

### 电脑 — Clash Plus / Clash Verge

**Clash Plus**：配置 → 添加 → 从 URL → 粘贴电脑版地址

**Clash Verge Rev**：配置 → 新建 → 远程 → 粘贴地址

> 用桌面版（`desktop-compat.yaml`），不要用手机版。手机版里的 `tun.enable: true` 在某些桌面客户端上会强制开启 TUN，可能导致需要管理员权限或网络异常。

## 这个订阅里有什么

```
节点:   ~120 个（每次更新数量浮动）
协议:   ss / http / socks5 / vmess / trojan
分组:   🚀 节点选择 / ♻️ 自动选择 / 🎯 全球直连 / 🛑 全球拦截 / 🐟 漏网之鱼
规则:   局域网 + 国内域名/IP 直连，其余走代理
```

`♻️ 自动选择` 是 `url-test` 类型，每 300 秒测一次，自动切换到最快的节点。平时不用手动选。

## 自动更新是怎么跑的

```
每 6 小时（UTC 0/6/12/18 点，北京时间 8/14/20/2 点）
        ↓
GitHub Actions 执行 scripts/fetch_nodes.py
        ↓
抓取 4 个公开节点源
        ↓
过滤：只保留通用协议，剔除占位 IP（192.0.2.x 等）
        ↓
按 (类型, 服务器, 端口) 去重
        ↓
TCP 探测，2.5 秒内连不上的丢弃
        ↓
生成 mobile-compat.yaml 和 desktop-compat.yaml
        ↓
自动 commit + push
```

工作流文件在 `.github/workflows/update-nodes.yml`，加了并发锁，同一时间只跑一个实例。

### 手动触发一次

仓库页面 → **Actions** → 左侧 **Update Nodes** → 右侧 **Run workflow** → **Run workflow**。

或者命令行：

```bash
curl -X POST \
  -H "Authorization: token <你的token>" \
  -H "Accept: application/vnd.github+json" \
  https://api.github.com/repos/breezee6/clash-sub/actions/workflows/update-nodes.yml/dispatches \
  -d '{"ref":"main"}'
```

### 本地跑一次看看

```bash
pip install pyyaml
python scripts/fetch_nodes.py
```

会在当前目录生成两个 yaml。

## 出问题怎么查

### 订阅拉不下来

按顺序排查：

```bash
# 1. jsDelivr 通不通
curl -I https://cdn.jsdelivr.net/gh/breezee6/clash-sub@main/mobile-compat.yaml

# 2. GitHub 直连通不通
curl -I https://raw.githubusercontent.com/breezee6/clash-sub/main/mobile-compat.yaml
```

两个都不通 → 换网络（切移动数据试试），或者挂代理。

### 拉到了但节点全超时

**这是正常现象。** 免费公共节点寿命很短，几天到几周就死一批。

配置里 `♻️ 自动选择` 会自动挑最快的，但前提是池子里还有活的。如果全部超时：

1. 去仓库看最近一次自动更新是什么时候
2. 如果超过 12 小时没更新，Actions 可能挂了 → 手动触发一次
3. 如果刚更新过还是全超时，说明这批源本身质量差 → 等下一轮

### 改了配置但 Clash 没变

jsDelivr 有缓存，推完不会立刻生效。三个办法：

```bash
# ① 主动刷缓存
curl https://purge.jsdelivr.net/gh/breezee6/clash-sub@main/mobile-compat.yaml

# ② 用 commit hash 代替 main（绕开缓存）
https://cdn.jsdelivr.net/gh/breezee6/clash-sub@<commit-sha>/mobile-compat.yaml

# ③ 直接用 raw 地址
https://raw.githubusercontent.com/breezee6/clash-sub/main/mobile-compat.yaml
```

### Actions 报错失败

去 **Actions** 页面点开失败的那次运行，展开 **Commit if changed** 这一步看日志。

最常见的是两种：

- **push 冲突**：已经加了并发锁和 rebase 重试，理论上不会再出。真出了就手动 Run workflow 一次
- **抓取源挂了**：某个节点源 404 或改格式了，改 `scripts/fetch_nodes.py` 里的 `SOURCES` 列表

## 安全提示

- 这个仓库是**公开**的，所以里面**不放任何私密东西**：没有 WARP 私钥、没有付费机场的凭证
- 节点来自公开的免费节点池，安全性无法保证。**不要用这些节点登录网银、邮箱、公司系统**
- 免费节点的出口 IP 是机房 IP，大部分会被流媒体和 AI 服务风控

如果只是临时用一下、测测连通性，够了。日常稳定使用建议用付费机场或自建。

## 修改配置

改 `scripts/fetch_nodes.py`：

| 想改什么 | 改哪里 |
|---|---|
| 加节点源 | `SOURCES` 列表 |
| 支持更多协议 | `KEEP_TYPES` 集合 |
| 每次保留多少节点 | `final = alive[:120]` 里的 120 |
| 探测超时 | `tcp_ok()` 的 `timeout=2.5` |
| DNS 设置 | 生成的 `cfg["dns"]` |
| 分流规则 | 生成的 `cfg["rules"]` |

改完推上去，下一轮自动更新就会用新逻辑。想立刻生效就手动 Run workflow。
