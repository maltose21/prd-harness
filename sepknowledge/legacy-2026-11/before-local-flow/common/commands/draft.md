---
description: Phase 2 产品PRD — 基于 extract 收敛结果生成含分析+来源的产品级PRD，迭代收敛至纠错清零
argument-hint: PRD ID 或留空使用当前 session
allowed-tools: ["Read", "Write", "Edit", "Grep", "Glob", "Bash", "Agent", "AskUserQuestion", "TodoWrite", "Skill"]
---

# /draft — Phase 2 产品PRD

基于已收敛的 extract 结果，生成产品级 PRD（含分析过程和溯源标注），迭代收敛至纠错清零。

**北极星：更少纠错 + 更准确PRD。**

**前置条件**：/extract 阶段产品阻塞已收敛（唯一 `[产品]` 当场问题已回答，或无够格问题；其余产品事项已列代拍决策）。`[业务]`/`[研发]`/`🔧`/`🏗️` 可带入 draft 对应章节，不阻塞起草。

## 写正文前的前置条件（不满足会被硬拦）

`docs/prd/{prd_id}/process/source-lookup-record.md` 必须已存在、且第 1 部分有真实数据行。这份清单由 `/extract` 阶段边查知识库边产出，模板在 `common/templates/source-lookup-record-template.md`。

缺它或只有模板占位，`draft/v{N}.md` 和 `deliver/final.md` 的写入会被 BLOCK。**正确做法是回到 `/extract` 把查找记录补全，不是绕过门禁或临时补一份凑数**——标「查到」的文件必须在读取账本里有访问记录，倒着填会被挡住。

自检：`python3 common/hooks/check_source_lookup.py docs/prd/{prd_id}/draft/v1.md`

## 启动流程

### Step 1: 加载 extract 结果
读取 docs/prd/{prd_id}/extract/ 最新版本 + answers.md + **「〇-1 需求成立性」表 + `process/route.json` 的 `shape`**。
**`shape=integration` → Writer 走 `common/templates/prd-integration-template.md`（五节封顶、目标 60 行内），不走维度分解/功能点蓝图/字段来源表/因子锚点/多条验收**；`shape=mixed` 只对改造部分走全套。extract 没有「〇-1 需求成立性」表 → 先回 /extract 补 Step 0.5，不要在未验证的前提上起草。
若 extract 未标注"可进入 Phase 2" → 先核对是否仍有未处理的 `[产品]` 阻塞；只有产品阻塞未收敛才提示先完成 /extract，非阻塞的 `[业务]`/`[研发]`/`🔧`/`🏗️` 直接带入 draft。

### Step 2: 加载知识
调用 sep-knowledge-loader skill（`common/skills/sep-knowledge-loader/`）加载产品认知（system-overview + learned-rules + product-scope + glossary + 模块 + 架构 + 思维框架 + PRD 标准）。
必须把 loader 输出的「新鲜度告警」传给 Writer / Reviewer：过期的代码/架构/前端来源不得支撑“现状/已支持/已确认”表述，除非补了 `~/jd-repos/<repo>` + `origin/release` 实时取证或 `/sync-core` 复核结论；否则只能写成待复核/待产研讨论或代拍默认。

### Step 3: 执行 Writer-Reviewer loop
调用 sep-prd-writer skill（`common/skills/sep-prd-writer/`）写正文、sep-prd-reviewer skill（`domains/finance/skills/sep-prd-reviewer/`）独立反向验证，执行 7层知识接地→功能点蓝图→能力贯通线拼装→Writer-Reviewer loop（L0/L1/L2 分层质量 + D7/D8/D9）。写最多 3 轮、独立评审最多 2 轮；D9 在 draft 阶段前移检查字段级可开工度、集合化/批处理/扩量专项；Writer 交稿前必须过 G1-G9 高频坑 Gate（含现状/已确认声明闸 + 金额资损自决闸）。

### Step 4: 迭代
PM 审阅纠错录入 draft/corrections.md → 重新生成 → 直到纠错清零且 Reviewer >= L1，标注可进入 Phase 3。

## 关键约束
- 此阶段不写入知识库
- **Reviewer 的 D-1 上游前提复核先于 L0**：独立取证需求成立性与形态判定，判错直接 L0-未通过、不跑 D0-D9（在错前提上审出的 findings 全部作废）
- 正文不替研发选方案（调哪条链路、改配置还是改代码由研发判）；不写本方验收不了的验收标准；待确认只留真正需要外部答复的
- 全文业务语言，每个字段有溯源标注 + 置信度
- 无来源字段先过自决闸：能自决写 `⚠️ [代拍决策:产品]` + 依据 + “不对就改”；真不可自决且挤进唯一名额才写 `⚠️ [需确认:产品]`
- 涉及双仓库的需求明确实现边界
- 单条→批量、定时/周期、后台 job、放开查询、提频扩量必须落集合化专项 6 项：批次/集合键、原子性+单条基线语义守恒（部分插入失败时整批回滚还是可见部分成功，避免半批成功+批次号不全）、幂等/重跑、资源复核、并发竞态、特殊路径自查（分片热点、青绿/父子、伊藤外部库存）
- “现状/已支持/复用现有/已确认”必须证明同一动作、同一时机、同一对象、同一分支方向；证明不了就写“现状只证明 X，本需求新增/待研发确认 Y”
