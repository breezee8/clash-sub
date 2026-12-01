# 手机连电脑，用手机切节点（大白话版）

> 一句话：手机和电脑待在同一个局域网，手机浏览器打开电脑上的一个网址，输一次密钥，就能在手机上切节点、看延迟，不用跑到电脑前点鼠标。

---

## 一、先纠正三个最容易搞错的地方

很多教程（包括这个仓库的旧版本）在这三件事上是错的，照着做会绕很多弯路。

| 常见说法 | 实际情况 |
|---|---|
| 「必须把 `allow-lan` 改成 true」 | **不需要**。`allow-lan` 打开的是 7890 代理端口，那是一个**没有密码**的开放代理。手机要开的是**控制面板**，走的是 `external-controller` 端口（默认 9090），跟 `allow-lan` 没关系 |
| 「再跑一个 `python -m http.server 8080` 放面板」 | **不需要**。mihomo 自带静态面板托管，配 `external-ui` 后直接访问 `http://电脑IP:9090/ui/`，一个端口搞定 |
| 「面板用 github.io 那个在线版」 | **不建议**。在线版是 https，连 `http://...:9090` 会被浏览器按「混合内容」拦掉，填了也连不上 |

所以正确的最小配置只有两条：

```yaml
external-controller: 0.0.0.0:9090   # 从「只允许本机」改成「允许局域网」
secret: '一个足够长的随机密码'        # 对外监听必须设，否则同网段谁都能接管
```

```mermaid
flowchart LR
    P["📱 手机浏览器<br/>http://电脑IP:9090/ui/"] -->|"带密钥的 API 请求"| C["🖥️ mihomo 控制端口 9090"]
    C --> N["节点池"]
    C --> G["分组 / 规则"]
    X["allow-lan<br/>（7890 代理端口）"] -.->|"只有想让手机流量<br/>也走电脑节点时才需要"| P

    style C fill:#d1ecf1,stroke:#0c5460
    style X fill:#f8d7da,stroke:#dc3545
```

---

## 二、电脑上要做的三件事

### 1. 打开「后台门」，并且上锁

编辑 mihomo 的配置文件（ClashTool 用户改 `config.json` 里的 `controllerHost` / `controllerSecret`，然后重建配置）：

```yaml
external-controller: 0.0.0.0:9090
secret: 'Xk9mQ2vT7pLr4sBn'
external-ui: ui                     # 面板目录，相对 -d 指定的目录
```

- `0.0.0.0` = 任何设备都能连；`127.0.0.1` = 只有本机能连。
- `secret` 一定要设。设了之后所有 API 请求都要带 `Authorization: Bearer <secret>`。
- 改完**重启内核**。

### 2. 放行防火墙

Windows 默认不让外面连进来。用**管理员** PowerShell：

```powershell
New-NetFirewallRule -DisplayName "Mihomo-9090" -Direction Inbound `
  -Action Allow -Protocol TCP -LocalPort 9090 -Profile Any
```

> 如果第一次运行 mihomo 时点过「允许访问」，系统已经建了一条 `mihomo.exe` 的应用规则。
> 但那条规则通常只覆盖**当时那个网络类型**（比如只有「公用」）。换了网络就不生效，
> 所以按端口建一条 `-Profile Any` 的更稳。

### 3. 确认真的在监听

```powershell
Get-NetTCPConnection -LocalPort 9090 -State Listen
```

`LocalAddress` 显示 `0.0.0.0` 或 `::` 才对；显示 `127.0.0.1` 说明还是只允许本机。

---

## 三、手机怎么和电脑进同一个网络

| 方式 | 电脑地址 | 适合 | 注意 |
|---|---|---|---|
| **电脑开热点** | `192.168.137.1`（固定） | 最稳，推荐 | 设置 → 网络和 Internet → 移动热点 |
| **同一 WiFi** | `ipconfig` 查到的那个 | 家里/办公室 | 手机别用流量 |
| **USB 共享** | 通常是 `192.168.42.x` | 没有 WiFi 时 | 手机开「USB 网络共享」 |
| **组网工具** | `100.x.x.x` | 人和电脑不在一个地方 | Tailscale / ZeroTier，手机装同款 |

查电脑地址：

```powershell
Get-NetIPAddress -AddressFamily IPv4 |
  Where-Object { $_.IPAddress -notlike '127.*' -and $_.IPAddress -notlike '169.254.*' } |
  Select-Object IPAddress, InterfaceAlias
```

> `169.254.x.x` 是「没连上」的假地址，别用。

---

## 四、手机上具体怎么操作

```mermaid
flowchart TD
    A["1️⃣ 手机连上同一个网络"] --> B["2️⃣ 浏览器打开<br/>http://电脑IP:9090/ui/"]
    B --> C{"面板要求填后端？"}
    C -->|"是"| D["后端地址 http://电脑IP:9090<br/>密钥 就是 secret 那一串"]
    C -->|"否，已自动连上"| E["3️⃣ 进「代理」页"]
    D --> E
    E --> F["点 🚀 节点选择 → 选节点"]
    F --> G["✅ 变蓝即生效"]

    style G fill:#d4edda,stroke:#28a745
```

地址示例：

```
http://192.168.137.1:9090/ui/        ← 热点模式
http://10.70.177.109:9090/ui/        ← 同 WiFi，换成你自己的 IP
```

想省掉手填，可以直接把参数写进地址（面板会自动识别）：

```
http://192.168.137.1:9090/ui/?hostname=192.168.137.1&port=9090&secret=你的密钥&http=1
```

这条长地址在电脑上生成一次，用微信「文件传输助手」发到手机，点开就能用，不用在手机上敲密码。

---

## 五、最容易踩的坑

### 坑 1：后端地址填了 127.0.0.1

`127.0.0.1` 是「手机自己」。手机上填它永远连不上，必须填电脑的局域网 IP。

### 坑 2：提示「连接被阻止 / 混合内容」

手机打开的是 `https://` 页面，后端却是 `http://`，浏览器会拦。用 `http://电脑IP:9090/ui/` 这种全 HTTP 的地址。

### 坑 3：重启电脑/换了 WiFi 后又连不上

电脑的局域网 IP 变了。重新查一次地址，手机上改一下后端地址即可。热点模式地址固定是 `192.168.137.1`，所以更省事。

### 坑 4：控制台/图形界面一保存，后台门又被关上

有些图形客户端保存配置时会把 `external-controller` 和 `secret` 重置回去。
如果你用的是自己维护的脚本（比如 ClashTool），要确认它的配置生成逻辑是从配置文件读这两个值，
而不是写死 `127.0.0.1` + 空密钥——否则每次「更新订阅」都会把手机入口冲掉。

### 坑 5：设了密钥，本地脚本却连不上内核了

设密钥后，**所有** API 请求都要带请求头：

```powershell
Invoke-WebRequest 'http://127.0.0.1:9090/version' `
  -Headers @{ Authorization = 'Bearer 你的密钥' } -UseBasicParsing
```

不带就一律 401，表现是「内核明明在跑，脚本却说未就绪」。

### 坑 6：把 7890 也开了 `allow-lan`

那等于在局域网上开了一个**没有密码的代理**，同网段任何人都能拿来上网，出了事算你的。
只切节点的话，`allow-lan` 保持 `false`。

---

## 六、自查清单

- [ ] 内核在跑（任务管理器能看到 mihomo）
- [ ] `external-controller` 是 `0.0.0.0:9090`
- [ ] `secret` 设了，不是空的
- [ ] 防火墙放行了 9090
- [ ] `Get-NetTCPConnection -LocalPort 9090` 的 LocalAddress 是 `0.0.0.0` / `::`
- [ ] 手机和电脑在同一个局域网
- [ ] 手机打开的是 `http://电脑IP:9090/ui/`
- [ ] 后端地址填的是电脑 IP，不是 `127.0.0.1`
- [ ] `allow-lan` 保持 `false`（除非你确实要共享代理）

全部对上，手机就能当遥控器用了。

---

## 七、不用了记得关门

```yaml
external-controller: 127.0.0.1:9090
```

改回来重启，面板立刻回到只允许本机。密钥可以留着，不影响本地使用。
