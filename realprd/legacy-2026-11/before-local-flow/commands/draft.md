---
description: Phase 2 产品PRD — 通过 Writer-Reviewer loop 生成含分析+来源的产品级PRD，迭代收敛至纠错清零
argument-hint: PRD ID 或留空使用当前 session
allowed-tools: ["Read", "Write", "Edit", "Grep", "Glob", "AskUserQuestion", "TodoWrite", "Skill"]
---

# /draft — Phase 2 产品PRD

通过 card-prd-writer 和 card-prd-reviewer 两个 skill 多轮协作，生成产品级 PRD（含分析过程和溯源标注），AI 内部 loop + PM 审阅双驱动收敛。

**北极星：更少纠错 + 更准确PRD。**

**前置条件**：/extract 阶段问题清零（可自决项已代拍并留否决，仍不可自决的 [产品] 问题已回答）+ /design 阶段 feature list 已审核收敛（标"✅ 可进入 Phase 2"）。draft 照 feature list 写正文，不自己拆功能点。

## 写正文前的前置条件（不满足会被硬拦）

`docs/prd/{prd_id}/process/source-lookup-record.md` 必须已存在、且第 1 部分有真实数据行。这份清单由 `/extract` 阶段边查知识库边产出，模板在 `knowledge/templates/source-lookup-record-template.md`。

缺它或只有模板占位，`draft/v{N}.md` 和 `deliver/final.md` 的写入会被 BLOCK。**正确做法是回到 `/extract` 把查找记录补全，不是绕过门禁或临时补一份凑数**——标「查到」的文件必须在读取账本里有访问记录，倒着填会被挡住。

自检：`python3 hooks/check_source_lookup.py docs/prd/{prd_id}/draft/v1.md`

## 启动流程

### Step 1: 调用 card-knowledge-loader skill
先调用 card-knowledge-loader skill（`skills/card-knowledge-loader/`）加载产品认知（global + 模块 + core 对应层），再由下方 Writer-Reviewer loop 写正文；禁止先自行读写文件或“参照知识库手写”。

### Step 2: 加载 design feature list + extract 结果
读取 docs/prd/{prd_id}/design/ 最新 feature-list（功能点骨架，权威）+ docs/prd/{prd_id}/extract/ 最新版本 + answers.md。若 design 未标注"✅ 可进入 Phase 2" → 提示先完成 /design；若 extract 仍有 [产品] 阻塞 → 提示先完成 /extract。

### Step 3: BRD 充分性评估
按 `knowledge/process/requirements-dimensions.md` 执行：
- 加载模块的「需求分析必确认维度」
- 逐维度检查 → 未覆盖的生成追问 → 等 PM 确认
- 确认后输出组合矩阵

### Step 4: 执行 Writer-Reviewer Loop
1. **知识接地**：6层查询 + 冲突检测 + 隐式关联扫描
2. **Writer 撰写**：card-prd-writer skill（`skills/card-prd-writer/`）照 design feature list 骨架、基于知识和 extract 结果输出 PRD v1（不重新拆功能点）
3. **Reviewer 审查**：card-prd-reviewer skill（`skills/card-prd-reviewer/`）独立从 KB 出发反向验证
4. **Loop**：Writer 修正 → Reviewer 复验 → 写最多 3 轮、独立评审最多 2 轮；三轮未收敛时进入诊断闸，逐条区分不可降级阻塞项与可降级确认项
5. **输出**：draft/v{N}.md + review-log.md

### Step 5: PM 审阅迭代
PM 审阅 draft 最终版 → 纠错录入 → 重新进入 Writer-Reviewer Loop → 直到纠错清零且 reviewer 全 pass → 标注可进入 Phase 3。

## 关键约束
- 此阶段不写入知识库
- 全文业务语言；§3-§5 中每条业务规则、关键输出业务信息、验收标准和非功能条目都有溯源标注或确认标记
- Writer 和 Reviewer 独立指令，共享知识库
- AI loop 写最多 3 轮、独立评审最多 2 轮；三轮不是交付捷径。L0 阻断、Core 事实冲突、Constitution 违规、需求类型拆分错、资损/逆向路径漏判不得升级成 PM 追问后交付，必须停在 draft 修复或输出阻塞诊断
