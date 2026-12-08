---
name: thinking-model-framework
description: 从7份已上线PRD提炼的18个产品思维模式(M1-M17+M4a)+7元特征+颗粒度等级公式，用于指导PRD撰写和review
metadata: 
  node_type: memory
  type: project
  originSessionId: 244996f2-eedc-4d67-b5bc-88c0ca8eeed5
---

从 7 份已上线 PRD 深度分析提炼出**产品思维模式框架 v3**，已融入 PRD 生成流程。⚠️ 框架升级：M1-M17 偏决策类（推卡），现已套在**需求类型路由**之上——见 [[requirement-type-routing]]。

**Why:** PM 的隐性思维方式（如何拆分需求、如何写边界、如何描述系统协同）散落在每份 PRD 里，未被系统化。框架将这些提炼为可检查的模式，让 AI 在生成 PRD 时自动应用。

**How to apply:**
- 写 PRD 时：prd-writer agent **先判需求类型**，通用骨架 Step0/1/5/6/7 一样，Step2-3 按类型分流（Rule 4）。决策类才走 M4/M6/M7；状态流转/消费/展示类走 SM/CN/DISP（见 [[requirement-type-routing]]）
- Review 时：prd-reviewer agent 用 D7 思维完整性维度（类型感知严重度）+ checklist 检查
- 模板中：draft-template.md 已融入写法要求 + 结构化输出块模板（状态转移表/抵扣顺序表/字段来源表）
- 参考 [[prd-quality-four-principles]] 质量标准做等级判定

**核心文件**：
- 完整框架：`docs/prd-sources/thinking-patterns-framework.md`
- Reviewer Checklist：`knowledge/process/thinking-model-checklist.md`
- PRD 模板（已融入）：`knowledge/templates/draft-template.md`

**PM 强弱项**：
- 强项（靠直觉）：M1场景分治★5、M4反向穷举★5、M12显式不变★4、M13显式不做★4
- 弱项（需模板强制）：M9职责归属★2、M10透传加工★2、M11依赖★2、M16复用声明★1
- 全局盲区：M6选取四要素中的"并列处理"——7份PRD零完整命中
