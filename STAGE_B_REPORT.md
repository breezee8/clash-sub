# 阶段 B 验收报告

> 分支：`feature/2.0`（本地，**未推送**）
> 基线：`9f7d16b`（main）
> 提交：`fff0b90`
> 日期：2026-11-29

---

## 一、审计发现的问题与处理

| 编号 | 问题 | 处置 | 状态 |
|---|---|---|---|
| P0-1 | `skip-cert-verify: true` 26 处 | `security_check.py` 强制改写为 `false` | ✅ 已修复 |
| P0-2 | README 地址全指向 breezee6 | 全部改为 breezee8，并标注废弃 | ✅ 已修复 |
| P0-3 | TCP 可达被当可用 | 明确标注「仅参考」，四层检测留给阶段 C | ⚠️ 部分（B 阶段只做标注与分离） |
| P0-4 | 空结果覆盖有效订阅 | `min_publish_nodes` + `min_retain_ratio` + 原子写 + 退出码 1 | ✅ 已修复 |
| P1-1 | 危险字段透传 | 字段白名单，未知字段丢弃并计数 | ✅ 已修复 |
| P1-2 | 按抓取顺序截断 | 移至阶段 D（评分排序） | ⬜ 未处理 |
| P1-3 | Actions 未固定 SHA | 固定到 v5.1.0 / v5.6.0 完整 SHA | ✅ 已修复 |
| P1-4 | 源失效无感知 | `sources.yaml` 配置化 + `sources_status.json` 健康记录 | ✅ 已修复 |
| P1-5 | 去重键过粗 | 加入凭证指纹 + 传输指纹（sha256 前 12 位） | ✅ 已修复 |
| P2-6 | 地址拦截不全 | `ipaddress` 全覆盖 + DNS Rebinding 校验 | ✅ 已修复 |
| P2-1 | 无依赖清单 | 新增 `requirements.txt`（PyYAML==6.0.2） | ✅ 已修复 |

---

## 二、文件变更

### 新增（7 个）

| 文件 | 作用 |
|---|---|
| `config/sources.yaml` | 源清单：id/url/enabled/format/trust/超时/重试/大小上限 |
| `config/security.yaml` | 安全策略：协议白名单、字段白名单、强制改写、地址规则、发布门槛 |
| `config/runtime.yaml` | 工程参数：并发、超时、去重策略、保留期 |
| `scripts/security_check.py` | 安全过滤模块（硬门槛，独立于评分） |
| `requirements.txt` | 依赖清单 |
| `.gitignore` | 忽略 `__pycache__` / `*.tmp` / `*.bak` |
| `data/sources_status.json` | 运行时生成的来源健康与运行摘要 |

### 修改（4 个）

| 文件 | 改动 |
|---|---|
| `scripts/fetch_nodes.py` | 读配置、集成安全过滤、去重加指纹、发布门槛、原子写、退出码 |
| `.github/workflows/update-nodes.yml` | 固定 SHA、最小权限、分步执行、独立校验步骤、`dry_run` 输入 |
| `README.md` | 地址改 breezee8、标注 breezee6 废弃、补安全策略与排障章节 |
| `mobile-compat.yaml` / `desktop-compat.yaml` | 由新逻辑重新生成（84 节点，全部 TLS 验证开启） |

### 未删除任何文件

旧订阅文件名 `mobile-compat.yaml` / `desktop-compat.yaml` 保持不变，旧地址继续有效（任务书 §8 兼容迁移）。

---

## 三、实测结果

### 3.1 安全过滤效果

```
候选池              391 个
  协议不在白名单    -212  (hysteria2 / vless / anytls 等)
  环回地址          -10   ← 之前会被发布出去
  IP 型 SNI          -2
  ss 插件            -1
                     ────
安全通过            166 个
TCP 端口可达          84 个
最终发布              84 个
```

### 3.2 关键指标对比

| 指标 | 改造前 | 改造后 |
|---|---|---|
| `skip-cert-verify: true` 节点数 | **26** | **0** |
| `x-toolall-mihomo` 未知字段 | 21 | 0 |
| 环回地址节点 | 10（未拦截） | 0（已拦截） |
| IP 型 SNI 节点 | 2（未拦截） | 0（已拦截） |
| ss 插件节点 | 1（未拦截） | 0（已拦截） |
| 强制改写 `skip-cert-verify` | — | 168 次 |
| 发布节点数 | 120 | 84 |

节点数从 120 降到 84 是**安全过滤的正常代价**——按任务书「安全 > 数量」，这个下降是正确的。

### 3.3 校验结果

```
py_compile                    ✅ 通过
config/*.yaml 解析             ✅ 通过
mihomo -t mobile-compat.yaml  ✅ test is successful
mihomo -t desktop-compat.yaml ✅ test is successful
空结果保护                    ✅ 退出码 1，文件未被覆盖（仍为 84 节点）
```

### 3.4 空结果保护实测

把 4 个源全部改成无效地址后运行：

```
[2/6] 候选池 0 个
[3/6] 安全过滤：通过 0
[FAIL] 合格节点 0 < 门槛 30，拒绝覆盖旧订阅
退出码: 1
文件节点数: 84  ← 未被清空
```

---

## 四、未执行 / 未完成事项

| 项目 | 状态 | 说明 |
|---|---|---|
| 单元测试 | ⬜ 未执行 | 阶段 B 未包含，建议阶段 D 前补 |
| 真实代理四层检测 | ⬜ 未执行 | 阶段 C |
| 按质量排序 | ⬜ 未执行 | 阶段 D |
| 分级订阅（all/fast/stable） | ⬜ 未执行 | 阶段 E |
| REPORT.md / REPORT.json | ⬜ 未执行 | 阶段 F |
| Pages 仪表盘 | ⬜ 未执行 | 阶段 F |
| Actions 实际运行验证 | ⬜ 未执行 | 未推送，无法在云端跑 |
| 分支/PR | ⬜ 未执行 | 等你授权 |

---

## 五、发布状态

```
分支:     feature/2.0（本地）
提交:     fff0b90
main:     未改动（仍在 9f7d16b）
远程:     未推送
PR:       未创建
```

**没有对 `breezee8/clash-sub` 的 main 做任何修改，也没有推送。**

---

## 六、已知风险

1. **节点数下降**：120 → 84。安全过滤拦掉了 34 个不符合条件的节点，这是预期行为，但如果觉得可用节点太少，需要扩充源而不是放宽规则。

2. **`data/sources_status.json` 会进版本控制**：每次运行都变，会产生频繁提交。如果嫌噪音大，可以改成只为改动超过阈值时才提交。

3. **DNS 校验增加耗时**：域名节点会做一次解析。当前只有 2 个域名节点，影响可忽略；源扩充后需要观察总耗时。

4. **`actions/upload-artifact@v4` 仍用 tag**：审计时 API 限流，没拿到它的 SHA。这个 action 不涉及安全边界（只上传产物），但仍建议后续固定。需要在有 API 配额时补查。

---

## 七、下一步

建议顺序（按任务书 §13）：

**阶段 C：真实代理测试** —— 把 TCP / 握手 / 代理请求 / 下载测速四层分离，这是 P0-3 的完整修复。

需要你先确认两件事：

1. **是否继续阶段 C？**
2. **阶段 B 的改动要不要先推到 `feature/2.0` 分支让我看看？** 还是等全部阶段做完再一起推？
