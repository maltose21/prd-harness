---
description: 从代码库增量提取最新代码事实，确认后同步到 code-context / applications 代码来源知识层
argument-hint: 仓库名或模块名（如 jd-sep / exchange）或留空全量同步
allowed-tools: ["Read", "Write", "Edit", "Grep", "Bash", "Agent", "AskUserQuestion", "TodoWrite", "Skill"]
---

# /sync-core — 代码来源知识同步命令

从本地已 clone 的仓库获取最新代码事实，增量更新 `domains/finance/knowledge/architecture/code-context/` 与 `applications/*/knowledge/` 的**代码唯一来源**知识层。

> 定位：本命令是「代码 → 知识库」的固化载体，与 `/distill`（通用蒸馏，含 PM 口述/纪要/竞品）不同——sync-core **只接受代码可验证的事实**，每条写入必须有 file:line 或 `git show origin/release:` 溯源。

## 触发场景

- 研发合入新版代码（release/feature 分支有增量）
- code-context 知识过期（超过 30 天未更新，见 `_meta/freshness.yaml`）
- `/ground-check` 报告 code-context 与业务规则不一致
- 阶段性「四仓源码重读」任务（见 plan）

## 核心约束（不可违反）

1. **release 优先双基线** — 业务变动主要在 `release`/`feature` 分支，master 几乎不动。必须 `master vs origin/release` diff，只读 master 会漏大量功能。release-only 代码用 `git show origin/release:<path>` 读取。本地工作区固定 master。
2. **代码事实 only** — 只写代码可验证的事实（枚举/状态机/策略路由/数据模型/调用链），不写主观判断、不写 PM 口述（那走 `/distill`）。
3. **每条溯源** — 每条写入带 `[from:代码]` + 仓库:file:line，或 `git show origin/release:<path>` 出处。
4. **业务语言摘要** — code-context 是「代码的业务语言摘要」，供验证业务规则/分析影响面用，不直接输出到 PRD 正文。

## 本地仓库位置

```
~/jd-repos/<repo>          # 23 仓京豆/积分生态 clone，codegraph 已索引
~/jd-repos/_clone_manifest.tsv   # clone 清单（dir/git_url/domain/note）
```
⚠️ 禁止使用冻结的 `.repos/<repo>` 副本：该副本的 `origin/release` 可能停在旧 commit，`git show origin/release:<path>` 会静默读到旧代码不报错。所有 release 双基线取证统一在 `~/jd-repos/<repo>` 执行。
核心 4 仓：`jd-sep`（191 release 增量）、`fin-point-mall`（26 增量）、`point-shop-sep`（仅 master）、`point-shop-sep-score`（仅 master）。基线 commit 见 `code-context/index.md`。

## 流程

### Step 1: 确认同步范围

- **$ARGUMENTS 有内容**：解析为仓库名（如 `jd-sep`）或模块名（如 `exchange`，映射到关联仓库）
- **$ARGUMENTS 为空**：询问同步哪个仓库，或全量同步核心 4 仓

### Step 2: 检查代码库状态

对每个目标仓库：
1. 确认 `~/jd-repos/<repo>` 存在（不存在 → 提醒 PM 先 clone，标 ⚠️[待补]）
2. `git -C ~/jd-repos/<repo> fetch origin --quiet`
3. `git -C ~/jd-repos/<repo> rev-list --count master..origin/release`（有 release 才继续 diff；无 release 的低频仓直接读 master HEAD）
4. 记录当前基线 commit，与 `code-context/index.md` 记录的上次基线对比

### Step 3: 提取代码事实（release 双基线）

对每个目标仓库：
1. `git -C ~/jd-repos/<repo> log master..origin/release --name-only` 定位变更集中的模块
2. 变更文件用 `git show origin/release:<path>` 读源码 + 注释（不 checkout，工作区保持 master）
3. 调用 sep-distill-extractor skill（common pack，`legacy-2026-11/skills/sep-distill-extractor/`），指定只提取代码事实：枚举值/状态机/策略路由/数据模型/调用链/幂等键/扣减顺序
4. 输出按 code-context 格式标注 `[from:代码]` + 仓库:file:line 或 `git show origin/release:<path>`

### Step 4: 对比现有 code-context

对每个仓库，对比新提取结果与 `code-context/<repo>.md` 现有内容：
- **新增条目** → 标 `[新增]`
- **变更条目** → 展示 diff（旧 → 新）
- **可能已废弃** → 原有但新代码不再存在的，标 `[可能已废弃]`（如注释移除的枚举值）
- **无变化** → 跳过

### Step 5: 写入确认与裁决

展示变更摘要，写入前必须获得本次同步确认；按 AGENTS.md/CLAUDE.md 铁律分流：
- **纯代码事实变更**（枚举新增、策略类改名、状态迁移）→ 不需要 PM 裁业务语义，但仍需确认本次 diff 写入
- **涉及业务语义/架构归属变更**（能力落 jd-sep vs fin-point-mall 变化、职责边界迁移）→ 逐条 PM 确认
- **可能已废弃条目** → PM 决定是否移除

### Step 6: 写入代码来源知识层

确认写入后：
1. 更新 `domains/finance/knowledge/architecture/code-context/<repo>.md`
2. 涉及模块业务事实 → 更新 `applications/{module}/knowledge/`（responsibilities/business-rules/common-risks，系统归属行内标注核对）
3. 涉及横切（调用链/配置玩法）→ 更新 `domains/finance/knowledge/architecture/_aggregate/`（派生视图，带指针回溯）
4. 更新 `code-context/index.md` 的基线 commit + 同步时间
5. 涉及架构口径 → 核对 `architecture/subsystem-registry.md`（23 仓口径）
6. 记录到 `_meta/evolution-log.md` + 更新 `_meta/freshness.yaml`

### Step 7: 一致性冲突扫描

code-context 更新后，自动扫描：
- 新代码事实是否与 `business-rules.md` / `glossary.md` / `system-overview.md` 出现冲突 → 输出告警到 `_meta/conflicts.md`
- 是否与架构注册表系统归属矛盾 → 告警
- **能力贯通线断链检测（capability-graph 防腐）**：code-context/*.md 或 frontend-context/*.md 的**标题被改名/章节被删/关键业务词被改**会让 `capability-graph.yaml` 的两段式指针断链（锚段或定位符 grep 不到）。本步跑 `python3 domains/finance/knowledge/architecture/scripts/validate-capability-graph.py`：
  - **exit 0（0 hard error）** → 指针全通，无需处理（warning 是既有 ⚠️[待补/待建]，正常）。
  - **exit 1（有 hard error=假锚/断链）** → 本次 code-context 改动打断了 graph 指针。逐条读脚本报的 `[cap] 定位符不存在/锚标题不存在`，在 `capability-graph.yaml` 对应节点把断链指针改指新标题/新定位符（顺 Step 4 的 diff 找改名后的真锚），或该事实确已删除则标 `⚠️[待补]`。**改完重跑脚本至 0 hard error 才算同步完成**。
  - 断链修复记录追加到 `_meta/evolution-log.md`（"sync-core 触发 graph 指针订正：<cap> <旧锚→新锚>"）。
- 建议 PM 决定是否同步订正业务规则层

## 与其他命令的边界

| 命令 | 输入 | 写什么 |
|------|------|--------|
| `/sync-core` | **代码**（release 双基线） | code-context + applications 代码事实，**溯源到 file:line** |
| `/distill` | PM 口述/纪要/PRD/竞品 | 产品认知（system-overview/applications 业务规则） |
| `/harvest` | 终版 PRD | 从 PRD 采集沉淀知识 |
| `/ground-check` | 现有知识库 | 只读检查，不写 |
