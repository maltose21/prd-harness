---
description: 从当前对话中提取可沉淀的业务规则写入知识库
argument-hint: 留空自动分析，或描述要沉淀的规则
allowed-tools: ["Read", "Write", "Edit", "Grep", "AskUserQuestion", "Skill"]
---

# /learn — 规则学习命令

分析 PM 的确认和纠正，提取可复用的业务规则，经 PM 确认后沉淀到知识库。PRD 写作阶段的纠错默认只作为候选来源，不代表可直接落库。

> **信号定义、分类规则、写入路由、规则格式的单一真相源是 `card-rule-learning` skill（`legacy-2026-11/skills/card-rule-learning/`）**。本命令负责编排流程，不重复定义这些细节——执行时加载 card-rule-learning skill 并遵循其定义，避免双写漂移。

## 流程

### Step 0: 使用 card-rule-learning 维护手册

先读取维护手册 `legacy-2026-11/skills/card-rule-learning/SKILL.md`，把 $ARGUMENTS 原样传入，由 skill 指引来源扫描、信号分类、路由、冲突裁决和写入边界；禁止先自行扫描/写入或“参照知识库手写”。

### Step 1: 来源扫描

不要只扫当前对话。按 card-rule-learning skill「Step 0：来源扫描」加载持久化纠正来源（`docs/prd/{id}/draft/corrections.md`、`docs/prd/{id}/extract/answers.md`、`docs/prd/_self-eval/results.md`），文件不存在则跳过。**扫描只生成候选**：单份 PRD 中间产物里的业务事实纠错留在该 PRD 的 corrections/answers 中，不直接写知识库；只有脱离单份 PRD 仍成立、且 PM 明确确认可沉淀的规则才进入写入提议。置信度分层：对话单次纠正=weak；自进化评估跨轮复现≥2=confirmed。

### Step 2: 分析信号

按 card-rule-learning skill「提取信号」段扫描全部来源，识别六类信号：确认 / 纠正 / 决策 / 补充 / 关联 / **PRD分析方法论**（最高价值，最易漏——纠正宾语指向 AI 的分析产物，常无通用纠正词）。

### Step 3: 生成沉淀提议

先过 card-rule-learning skill 的**二轴判别器**定性（轴1 宾语=业务事实还是分析产物 / 轴2 操作类型），再按 skill「双层写入路由」表分类。方法论规则路由到 `knowledge/domain/learned-rules.md`「卡中台 — PRD分析方法」组，并填"适用环节"字段。**关联触发规则**（PM 指出"涉及 A 时必须考虑 B"的隐式关联）同样路由到 `knowledge/domain/learned-rules.md`，并填「触发概念 / 必须关联 / 原因」字段。

> **注意**：PM 规则写入 product 层（`knowledge/product-facts/`）。写入前自动交叉检查 core 层（`knowledge/core/`）是否存在冲突 — 如果 PM 规则与 core 层的系统能力描述矛盾，标记为 `⚠️ [与core层冲突:需裁决]` 并展示双方内容；**裁决前不写 Product/Core，也不写冲突元数据**。只有 PM 明确选择记录待裁决或确认 Core 过时后，才按 card-rule-learning 的冲突路由写入。

### Step 4: PM 确认

展示提议列表，PM 选择：
- **[全部写入]** — 所有规则写入对应文件
- **[逐条确认]** — 每条分别确认
- **[跳过]** — 不沉淀

### Step 5: 写入

PM 确认后写入对应的知识库文件。每条规则附带来源标注 `[来源:PM确认 {date}]`。仅对本次实际新增/修改的条目更新 `knowledge/index.md` 的对应文件时间；被拒绝、已存在、只记录冲突、只记录 Core 待同步的项不刷新模块知识更新时间。

写入 `knowledge/` 后会由写入后 hook 触发 `hooks/check-knowledge-postwrite.sh` 做写后健康检查（advisory）：汇总格式、Product/Core 边界、图谱一致性和 session 新鲜度风险。最终摘要必须同步该检查结果；如有 advisory，不得直接声称“完全成功”，需说明修复路由（Core 走 `/sync-core`，Product/Domain 走 `/learn`、`/distill`、`/intake` 或 `/harvest`）。

## 约束

- **禁止静默写入** — 必须经 PM 确认
- **PRD 中间产物边界** — `/extract`、`/design`、`/draft`、`/deliver` 阶段的纠错不自动写入知识库；单份 PRD 的稳定产品事实等评审通过且上线落地后走 `/harvest`
- 被拒绝的规则标记为"仅本次有效"，不写入知识库
- 已存在的规则不重复写入，提示"该规则已存在于 {file}"

### Step 6: 晋升检查

写入完成后，自动触发 card-rule-graduation 晋升检查。**按规则类型分叉**：
- **业务/关联规则**：被引用 ≥3 次（grep `docs/prd/` 的 `[from:learned-rule-NNN]` 脚印）→ 建议晋升 `rules/*.local.md`
- **PRD分析方法论**：不留 PRD 脚印，改判"≥2 个 session 重复纠正或 self-eval 命中"→ 建议固化到 skill 指令(card-prd-writer/card-prd-reviewer) 或过程文件，**不走 rules/**

触发条件：仅当本次实际新增/修改 `knowledge/domain/learned-rules.md` 规则时执行；只更新 `knowledge/product-facts/`、`knowledge/modules/global.md`、只记录冲突/待同步、或全部去重跳过时不执行。

详见 card-rule-graduation skill（`legacy-2026-11/skills/card-rule-graduation/`）。
