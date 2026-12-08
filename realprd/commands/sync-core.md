---
description: 从代码库同步最新代码事实到 Core 层知识库
argument-hint: 模块名（如 recommendation）或留空全量同步
allowed-tools: ["Read", "Write", "Edit", "Grep", "Bash", "AskUserQuestion", "TodoWrite", "Skill"]
---

# /sync-core — Core 层知识同步命令

定期从代码库获取最新代码分析结果，更新 `knowledge/core/` 层。

## 触发场景

- 研发提供了新版代码或文档
- Core 层知识过期（超过 30 天未更新）
- `/ground-check` 报告 Core-Product 不一致

## 流程

### Step 1: 使用 card-distill-extractor 维护手册

先读取维护手册 `legacy-2026-11/skills/card-distill-extractor/SKILL.md`，传入“Core 层代码事实同步 / $ARGUMENTS”，由 skill 指引代码事实抽取口径；禁止先自行改 Core 或“参照代码手写知识”。随后所有读取、diff、提取和写入确认都必须按本命令闸门执行。

### Step 2: 确认同步范围

- **$ARGUMENTS 有内容**：解析为目标模块名（如 `recommendation`）
- **$ARGUMENTS 为空**：全量同步所有 8 个业务模块（claim-fund/meal-card/my-cards/recharge/recommendation/settlement/shop-display/transfer-gift）+ global（Step 7 单列更新）

### Step 3: 检查代码库状态（自动拉最新）

1. 检查 `knowledge/code-context/virtual-card-sdk/` 是否存在（git 仓，remote `git@coding.jd.com:app/virtual-card-sdk.git`）
2. **自动获取远端状态并对比 commit**：在该目录执行 `git fetch --prune`，再用 `git rev-parse HEAD` 记录当前快照，用 `git rev-parse @{u}`（无上游时改用明确的远端分支，如 `origin/master` 或 `origin/main`）记录远端最新 commit；同时用 `git log -1 --format="%h %ci" HEAD` 和远端 commit 输出时间，避免只看本地 `HEAD` 误判为最新：
   - 拉取成功且远端有新 commit → 记录 `旧commit → 新commit` 的 diff 范围，供 Step 4 定向抽取
   - **拉取失败**（内网 git 不可达，如在无 VPN 环境）→ 明确告诉 PM"代码库无法自动更新，当前快照 {commit} {date}，落后 N 天，请本地 `git pull` 后重跑"，**不静默用旧快照当最新**；默认停止写入流程，不更新 Core、不更新 freshness、不把旧快照标记为 fresh。若用户明确要求用当前快照做临时对照，只输出“非最新快照分析报告”，不得落库。
3. 检查 `knowledge/code-context/dev-docs/` 研发文档是否有更新

### Step 4: 提取代码事实（抽到"判断可用"的粒度）

对每个目标模块：
1. 读取 `knowledge/code-context/dev-docs/` 中相关文档
2. 读取 `knowledge/code-context/virtual-card-sdk/` 中相关代码；**若 Step 2 有 diff 范围，优先看 diff 命中的文件**
3. 按维护手册 `legacy-2026-11/skills/card-distill-extractor/SKILL.md` 执行，指定只提取代码事实（接口、策略类、状态机、数据模型、依赖等）
4. **粒度要求（下钻，非停在概括）**：对"计算/选取/精度/枚举"类事实，抽到**能支撑三档定性判断**的细度——不是"有 additionAmount 留余量"，而是"additionAmount 是加法（+固定值）不是乘法，赠金 round 到元（setScale(0)）"。判据：抽出来的事实，能不能直接回答 card-reality-gap-checker 的"BRD 要 X，现状有没有"。抽不到就下钻到具体那行。
5. 输出按 Core 层格式标注 `[core:代码分析 YYYY-MM]` 或 `[core:dev-docs]`，附文件:行

### Step 5: 对比现有 Core 层

对每个模块，对比新提取结果与 `knowledge/core/{module}.md` 现有内容：
- **新增条目**：标记为 `[新增]`
- **变更条目**：展示 diff（旧 → 新）
- **删除条目**：原有但新代码中不再存在的，标记为 `[可能已废弃]`
- **无变化**：跳过

### Step 6: 写入确认

展示变更摘要，必须得到用户确认后才能写入 Core 层：
- **纯代码事实变更**（接口名变更、新增策略类等）→ 可作为一个变更包批量确认，但不得静默写入
- **涉及业务语义变更**（规则逻辑变化、流程重构等）→ 逐条确认
- **可能已废弃的条目** → 逐条确认是否移除
- 用户未确认或无法判断 → 只输出同步建议，不写任何知识库文件

### Step 7: 写入 Core 层

1. 更新 `knowledge/core/{module}.md`
2. 更新 `knowledge/core/global.md`（如有全局变更）
3. 更新 `knowledge/index.md` 的 Core 层更新时间
4. 更新 `knowledge/_meta/evolution-log.md`
5. **更新 `knowledge/_meta/freshness.yaml`**：把同步的模块 `code_ref` 更新为新 commit、状态置 `fresh`、记录同步日期。（现状问题：code-context 更新后 freshness 常忘了跟着更，导致机制在、状态不转——此步强制补上）

### Step 8: Cross-Layer 冲突扫描

Core 更新后，自动扫描对应 `knowledge/product-facts/{module}.md`：
- 如果 Core 变更导致与 Product 层出现新冲突 → 输出告警
- 建议 PM 决定是否同步更新 Product 层

### Step 9: 判断卡失效扫描

Core 更新后，扫描 `knowledge/judgment-cards/` 中引用了本次变更模块的卡：
- 卡的"来源快照 commit" ≠ 新 commit，且变更命中卡里引用的文件:行 → 标记该卡 `⚠️ 可能过时`，提示 PM 下次判断时回源码复核
- 判断卡是判断依据，过时的卡会误导定性——比 Core 过时更危险，必须提示

### Step 10: 写后确定性校验

完成任何 Core/freshness/index/evolution-log 写入后，必须运行：
- `hooks/check-knowledge-format.sh`：确认 Core 标题、来源、更新时间、Core/Product 配对没有新增格式风险（advisory 但必须纳入报告）
- `hooks/check-knowledge-boundary.sh`：确认本次写入没有新增 Core 混入 PM/Product 来源、Product 技术口径或陈旧命令引用风险（advisory 但必须纳入报告）
- `hooks/validate-knowledge-graph.sh`：确认图谱引用无悬空、无旧 ID
- `hooks/check-knowledge-session.sh`：确认 Core 同步状态和保鲜提示符合预期（该脚本为 advisory，异常需在报告中说明）

确定性硬失败（如图谱校验失败）→ 不宣称同步成功，输出失败项和需修复文件；advisory 扫描出现风险 → 同步报告中必须列出告警分流和 owning command，不得静默忽略或刷新 metadata 掩盖问题。

## 约束

- Core 层只接受代码可验证的事实，不接受主观判断
- 每条写入必须有代码文件/行号或研发文档的溯源
- 知识库变更必须先确认；即使是纯代码事实，也只能在用户确认变更包后写入
- 不修改 Product 层（`modules/`），只报告冲突
