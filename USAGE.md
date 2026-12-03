# 后端调用手册

仓库里 `scripts/` 下每个脚本都能单独跑。这份文档说明**每个脚本怎么调、参数是什么、什么时候该单独调**。

---

## 目录

- [环境准备](#环境准备)
- [主入口：一条命令跑完整流程](#主入口一条命令跑完整流程)
- [分阶段调用](#分阶段调用)
- [环境变量](#环境变量)
- [配置文件](#配置文件)
- [CI 里是怎么跑的](#ci-里是怎么跑的)
- [调试场景](#调试场景)

---

## 环境准备

```bash
git clone https://github.com/breezee8/clash-sub.git
cd clash-sub

pip install -r requirements.txt     # 只有 PyYAML
```

跑真实测试还需要 **mihomo 内核**：

```bash
# Linux / macOS
mkdir -p bin
curl -L -o bin/mihomo https://github.com/MetaCubeX/mihomo/releases/latest/download/mihomo-linux-amd64-v1.19.24.gz
# 解压后 chmod +x bin/mihomo

# Windows：下 mihomo-windows-amd64.exe，重命名成 bin/mihomo.exe
```

脚本会按这个顺序找内核：

1. 环境变量 `MIHOMO_BIN`
2. `bin/mihomo`（Linux/macOS）
3. `bin/mihomo.exe`（Windows）
4. 系统 PATH 里的 `mihomo`

找不到就跳过测试阶段，不会崩，但**发布门槛会拦住**——因为没测过的节点不允许发布。

---

## 主入口：一条命令跑完整流程

```bash
python scripts/fetch_nodes.py
```

这是**唯一需要你记住的命令**。它按顺序跑完 8 个阶段：

```
[1] 载入源清单        config/sources.yaml
[2] 抓取解析去重      dedupe 键含凭证/传输指纹
[3] 安全过滤          security_check.py
[4] 生成脱敏指纹      fingerprint.py
[5] 四层真实代理测试  test_nodes.py
[6] 评分 + 历史        score_nodes.py + history.py
[7] 分级订阅 + 发布    generate_subscriptions.py
[8] 报告              generate_report.py
```

### 参数

| 参数 | 作用 |
|---|---|
| 无 | 完整流程，测完才发布 |
| `--no-proxy-test` | 跳过代理测试，只抓取分析。**不会发布** |

```bash
python scripts/fetch_nodes.py                  # 正式跑
python scripts/fetch_nodes.py --no-proxy-test  # 调试：看能抓到多少节点
```

> `--no-proxy-test` 产出的订阅**不会写入磁盘**。这是故意的：没测过的节点不该被发布。
> 想只要抓取结果，去看 `REPORT.md` 和 `REPORT.json`。

### 退出码

| 码 | 含义 |
|---|---|
| 0 | 成功，订阅已发布 |
| 非 0 | 失败，看最后的报错和 `REPORT.md` |

### 产物

| 文件 | 说明 |
|---|---|
| `mobile.yaml` | 手机订阅（TUN 优化） |
| `desktop.yaml` | 电脑订阅 |
| `mobile-compat.yaml` | 手机兼容版（老客户端） |
| `desktop-compat.yaml` | 电脑兼容版 |
| `REPORT.md` | 人看的报告 |
| `REPORT.json` | 机器读的报告 |
| `history.json` | 节点历史（在线率） |
| `docs/` | 图表数据 |

**四个订阅是一个事务**：只要有一个没生成成功，四个都不写盘。不会出现"手机能导入、电脑导入报错"的情况。

---

## 分阶段调用

### 1. 校验配置（最快的自检）

```bash
python scripts/validate_configuration.py
python scripts/validate_configuration.py --quiet   # 只输出错误
```

不需要网络，不需要内核，纯离线。**改完任何配置文件先跑这个**。

能查出来的问题：

- 键名拼错（`score.yaml` 里写了 `wieghts`）
- 数字越界（`mixed_port: 99999`）
- 布尔值写成字符串（`allow_lan: "false"`）
- 权重加起来不等于 1.0
- `latency_best_ms > latency_worst_ms`（写反了）
- 私有源配了 `url`（会导致私有节点被公开）
- `rules_prepend` 指向不存在的分组

退出码 0 = 全过，1 = 有错。

### 2. 单元测试

```bash
python tests/run_all.py
```

跑 `test_security.py` + `test_pipeline.py`，共 19 个用例。不联网。

覆盖的是**容易被改坏又不容易发现**的逻辑：名称去重、发布事务、评分分级、历史里 `None` 的处理、配置加载。

### 3. 只测节点（不抓取、不发布）

```bash
python scripts/test_nodes.py mobile-compat.yaml 20
#                                ↑文件路径        ↑测前 20 个
```

参数：

| 位置 | 默认 | 说明 |
|---|---|---|
| `$1` | `mobile-compat.yaml` | 要测的 yaml 文件 |
| `$2` | `20` | 最多测几个 |

会起 6 个 mihomo 实例并发测，输出按延迟排序：

```
测试 20 个节点（并发 6 实例）
耗时 47s  代理可用 14/20  测速成功 9
  004-http-fan.571589.xyz           89ms   12.4Mbps  OK
  003-http-fan.571589.xyz          112ms    8.1Mbps  OK
  008-ss-202.50.253.45            1042ms      -     OK
  015-ss-xxx                        -        -      tcp_timeout
```

**四层是分开统计的**，`latency_ms` 有值不代表能用：

| 层 | 字段 | 含义 |
|---|---|---|
| L1 | `tcp_reachable` | 端口能连上 |
| L2 | `handshake_ok` | 协议握手通过 |
| L3 | `proxy_request_ok` | 经代理真的能访问 HTTPS |
| L4 | `download_mbps` | 有限下载测速 |

`failure_reason` 会写清楚卡在哪层。

### 4. 只生成订阅（不测、不发布）

订阅生成是 `generate_subscriptions.py` 里的 `generate()`，没有独立 CLI。要在代码里调：

```python
import sys
sys.path.insert(0, 'scripts')
import generate_subscriptions as subgen

# scored 是 score_batch 的返回值：每个元素要有 name/type/server/port 等字段
res = subgen.generate(scored, out_dir=".", on_progress=print)

for name, info in res.items():
    print(name, info.get('published'), info.get('count'), info.get('error'))
```

返回结构是 `{文件名: {count, ok, error, published}}`。

`published` 为 `False` 就表示**这个文件没写盘**——要么它自己生成失败，要么同批里有别的必需文件失败了（整批事务回滚）。

想用自定义客户端模板：

```python
tpl = subgen.load_template('config/subscriptions.yaml')
res = subgen.generate(scored, out_dir=".", template=tpl)
```

### 5. 只跑评分

```python
import sys
sys.path.insert(0, 'scripts')
from score_nodes import score_batch, load_score_config

cfg = load_score_config('config/score.yaml')
scored = score_batch(tested_nodes, config=cfg)
# 每项多了 score / tier / components 三个字段
```

`score.yaml` 里的 `weights` / `benchmark` / `tiers` 都会被真正读取——不是摆设。

### 6. 探测节点源（选源用）

```bash
python scripts/probe_sources.py
```

扫一遍内置的候选源，报告每个源：能不能访问、有多少节点、协议分布、地区分布。

**这个脚本走 `127.0.0.1:7890` 代理**（硬编码）。没有本地代理就先改掉第 8 行的 `PROXY`。

只在**挑源**的时候用，日常流水线不调它。

### 7. 合并私有节点（本地私有订阅）

`private-desktop.yaml` 是「私有 + 公开」的合并产物，但它只在本地跑完整流水线时才会重新生成。
本地网络测不了速时，用这个脚本把 CI 已经测好的公开节点合进来，私有节点（名字带 `💎` 前缀）原样保留：

```bash
python scripts/merge_private.py --dry-run    # 只看结果，不写盘
python scripts/merge_private.py              # 默认 desktop.yaml -> private-desktop.yaml
```

参数：

| 参数 | 默认 | 说明 |
|---|---|---|
| `--base` | `./desktop.yaml` | 公开节点来源，本地文件或 http(s) URL |
| `--keep-private-from` | 与 `--out` 相同 | 从哪个文件里取 💎 私有节点 |
| `--out` | `./private-desktop.yaml` | 输出路径 |
| `--tun` | `auto` | `auto` 跟随输出文件现有设置；`on` / `off` 强制 |
| `--min-nodes` | `10` | 合并后少于这个数就不写盘 |
| `--dry-run` | — | 只打印，不写盘 |
| `--no-backup` | — | 不生成 `.bak-时间戳` 备份 |

行为要点：

- 按 `(type, server, port)` 去重，同一个端点只保留公开那条
- 复用 `generate_subscriptions.build_config()` 重建分组，结构和流水线产物一致
- 写盘前跑 `validate_config()`，不通过就不动原文件
- 原子写入（tmp + fsync + replace）

合并完让客户端重新加载即可（ClashTool 用户：`clash update`）。

### 8. 生成含 WARP 的订阅（本地）

公开订阅里不能有 WARP 节点——它必须写注册私钥。这个脚本在本地把 WARP 注入进去：

```bash
export WARP_JSON=/path/to/warp.json   # 不给就读仓库根 warp.json
python scripts/build_warp_sub.py
```

| 输入（仓库根） | 输出 | 说明 |
|---|---|---|
| `mobile.yaml` | `deploy-pages/mobile-warp.yaml` | 手机用，开 TUN |
| `desktop.yaml` | `deploy-pages/desktop-warp.yaml` | 电脑用，不开 TUN |

读的是仓库根的 `mobile.yaml` / `desktop.yaml`，跑之前先 `git pull`。

脚本做的事：最前面插一个 `☁️ WARP`（`masque`）节点、新建 `☁️ WARP 专用` 分组并挂进 `🚀 节点选择`、给 `🤖 AI 专用` 组补 WARP 兜底；订阅里缺 AI 规则时还会把它们插到 `GEOIP,CN` **之前**（老订阅才需要，新生成的已经有了）。

`deploy-pages/*.yaml` 与 `deploy-pages/.wrangler/` 已在 `.gitignore` 里，别用 `git add -f` 强行加。

---

## 环境变量

| 变量 | 谁读 | 作用 |
|---|---|---|
| `MIHOMO_BIN` | `test_nodes.py` | 指定内核路径，优先级最高 |
| `WARP_JSON` | `build_warp_sub.py` | WARP 凭证文件位置，默认仓库根 `warp.json` |
| `GITHUB_RUN_ID` | `fetch_nodes.py` | 写进报告，标记哪次 CI 跑的 |
| `GITHUB_SHA` | `fetch_nodes.py` | 同上，记录 commit |

源地址支持环境变量占位。`config/sources.yaml` 里写：

```yaml
- id: my-private
  url: ${MY_SUB_URL}
```

脚本会先读环境变量，读不到再读 `.env` 文件。

```bash
# 本地
export MY_SUB_URL="https://example.com/sub"

# 或写 .env
echo 'MY_SUB_URL=https://example.com/sub' > .env
```

> 私有源必须在 `security.yaml` 里标 `private: true`，否则会被当成公开源发布出去。
> `validate_configuration.py` 会检查这一条。

---

## 配置文件

全部在 `config/`，改完都要跑 `validate_configuration.py`。

| 文件 | 管什么 |
|---|---|
| `sources.yaml` | 从哪些地址抓节点 |
| `security.yaml` | 白名单、地址黑名单、发布门槛、私有源标记 |
| `score.yaml` | 评分权重、基准值、分级阈值 |
| `subscriptions.yaml` | 生成订阅时的客户端模板（端口、DNS、TUN、分组、前置规则） |
| `runtime.yaml` | 并发数、超时、去重键开关 |

### 常见的三处改动

**加一个节点源**

```yaml
# config/sources.yaml
- id: my-source
  name: 我的源
  url: https://example.com/clash.yaml
  enabled: true
```

**调严发布门槛**（宁可少发，不发垃圾）

```yaml
# config/security.yaml
publish:
  min_success_rate: 0.8      # 三轮请求至少成功 80%
  max_latency_ms: 1500
```

**改评分权重**

```yaml
# config/score.yaml
weights:
  latency: 0.4
  speed: 0.4
  stability: 0.2      # 三个加起来必须 ≈ 1.0，否则校验报错
```

---

## CI 里是怎么跑的

`.github/workflows/update-nodes.yml`，每 6 小时一次，也可以手动触发。

```
1. checkout
2. setup python 3.11
3. pip install
4. 缓存 / 下载 mihomo + geodata
5. export MIHOMO_BIN
6. python scripts/validate_configuration.py    ← 配置错就停
7. python tests/run_all.py                     ← 测试挂就停
8. python scripts/fetch_nodes.py               ← 主流程
9. 逐个 mihomo -t 校验生成的四个 yaml           ← 内核说不合法就停
10. 检查 published 标志
11. 上传 artifact（失败也上传，方便查）
12. git commit（只提交白名单里的文件）
```

手动触发时可以勾 `dry_run`，跑完不提交。

**提交用的是文件白名单**，不是 `git add -A`。这样临时文件、日志、`.env` 不会被误提交。

---

## 调试场景

### 抓不到节点 / 节点很少

```bash
python scripts/fetch_nodes.py --no-proxy-test
cat REPORT.md | head -60
```

报告里每个源都会列出状态和错误原因（`timeout` / `yaml_parse` / `proxies_not_list`）。哪个源挂了看得一清二楚。

### 抓到了但全测不通

先确认内核本身能跑：

```bash
./bin/mihomo -t -d . -f mobile-compat.yaml
```

再手动测一个：

```bash
./bin/mihomo -d . -f mobile-compat.yaml &
curl --noproxy "" -x http://127.0.0.1:7890 -o /dev/null -w "%{http_code}\n" \
     https://www.gstatic.com/generate_204
# 期望 204
```

> **必须禁用 `NO_PROXY`**。环境里设了 `NO_PROXY` 时，curl 会绕过 `-x`，你测出来的是**直连**速度，看着"全都能用"，实际全是假的。
>
> 写法按 shell 区分：
>
> ```bash
> # bash / Git Bash：空格形式传空字符串
> curl --noproxy "" -x http://127.0.0.1:7890 ...
> ```
>
> ```powershell
> # PowerShell：等号形式（PS 5.1 会吞掉空格形式的空参数）
> curl.exe --noproxy= -x http://127.0.0.1:7890 ...
> ```
>
> **别写 `--noproxy "*"`。** `*` 表示"所有主机都是例外"，等于**全部直连**，
> 和目的正好相反。而且 `gstatic.com/generate_204` 国内能直连、返回 204，
> 看起来像"代理通了"，其实测的是本地宽带。
>
> 判断代理是否真生效，看**出口 IP**：
>
> ```bash
> curl -s --noproxy "" -x http://127.0.0.1:7890 https://api.ipify.org
> # 返回节点 IP 才对
> ```
>
> 脚本内部用 `subprocess` 传 list，参数精确传递，`--noproxy ""` 是安全的，不受 shell 影响。

### 生成的配置导入报错

```bash
./bin/mihomo -t -d . -f desktop.yaml
```

内核会指出哪一行不合法。最常见是协议不被支持——用 `*-compat.yaml`。

### 改了配置但没生效

```bash
python scripts/validate_configuration.py   # 先确认键名没写错
```

校验器会拦下拼错的键。注意：**它不检查你不知道的键**，只检查已知键的类型和范围，以及已知键的拼写近似——写了个全新但拼错的键，它可能放过。

### 想确认发布为什么没发生

```bash
python -c "import json;d=json.load(open('REPORT.json'));print(d.get('publish'))"
```

看 `published` 字段和 `reason`。常见原因：

- 通过测试的节点数少于 `min_nodes`
- 某个必需订阅生成失败（整批事务回滚）
- 安全过滤把所有节点都拦了

---

## 一句话

日常只需要两条：

```bash
python scripts/validate_configuration.py && python scripts/fetch_nodes.py
```

其余脚本都是排错时才单独调。
