---
schema_version: 1
id: COMMON-RULE-062
type: business-rule
title: 'prd-standard · L1-7: §3A 交互规格达字段级…'
domain: common
tags:
- prd-standard
- 'L1-7: §3A 交互规格达字段级（涉'
- common
- 'common:prd-standard.md#L1-7: §3A 交互规格达字段级（涉交互必满足）'
summary: 'L1-7: §3A 交互规格达字段级（涉交互必满足）'
confidence: tentative
source_refs:
- 'common/knowledge/prd-standard.md#L1-7: §3A 交互规格达字段级（涉交互必满足）'
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: 'common:prd-standard.md#L1-7: §3A 交互规格达字段级（涉交互必满足）'
  legacy_type: section
  legacy_path: common/knowledge/prd-standard.md
  legacy_line: 105
  legacy_end_line: 115
  last_verified_basis: legacy_index_generated_at
  rule_type: section
  trigger: 'L1-7: §3A 交互规格达字段级（涉交互必满足）'
  conclusion: 'L1-7: §3A 交互规格达字段级（涉交互必满足）'
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# prd-standard · L1-7: §3A 交互规格达字段级…

## 定义
L1-7: §3A 交互规格达字段级（涉交互必满足）

## 结构
##### L1-7: §3A 交互规格达字段级（涉交互必满足）
- **判据触发**：本方明确新增页面／控件／弹窗／表单／入口时，§3A须字段级投影且有真实原型。复用现有UI、仅改文案或仅返回字段，本条not-applicable，不要求造§3A或豁免章节；本方真实修改的字段与规则仍必须写清。
- **规则**：§3A 每个交互元素按下面两类给全规格——
  - **输入项**（表单控件）：控件类型 / 格式 / 必填or选填 / 默认值 / **取值范围·约束** / 校验不通过提示文案。六项缺"取值范围"或"校验"即判 fail（这两项最易漏、最需从代码抽）。
  - **数据展示**（列表/结果）：每列的 字段含义 / 值来源 / 空态显示 / 状态标记语义。
- **取值范围/校验须接地**：输入项的取值范围（上下限、格式、枚举）优先从真实代码抽（前端组件 rules + 后端 checkParam），写进 PRD 翻译成业务语言（如"正整数，上限 9999 万"非"int max 99999999"）；代码确无、按体验推断的，draft 可暂标 `⚠️[推断]` 供审查，deliver 前必须坐实为确定值或移入待确认事项。
- **复用锚点**：展示聚合类的**字段来源表**（见 L1-6 + `requirement-type-spines.md`）就是数据展示部分的字段级形态，§3A 展示类直接引用/对齐它，不另造。
- **验证方式**：Reviewer 检查 §3A 每个输入项是否含取值范围+校验、每个展示是否含字段来源+空态；draft 抽查取值范围是否接地（有代码依据或标⚠️推断），deliver 扫全文不得残留 `⚠️[推断]` / `推断文案` / `推断展示`。
- **边界条件**：控件规格代码里确实没有（如全新控件）、按体验推断并在 draft 标 `⚠️[推断]` 可进入审查；交付版必须改成确定业务口径，真未定项移入 §6 待确认事项并标明确认对象。
- **不满足时降级**：Writer 回真实前端组件+后端校验抽规格补全（prototype 阶段截图时顺带抽，最省）；实在抽不到的，draft 先标 `⚠️[推断]` 触发审查，deliver 前按自决闸坐实默认值或移入待确认事项。**根因备忘**：§3A 此前只要求"入口/控件/流转"流程级，导致交付版交互写不透、前端无法照做——本条把"够不够细"固化为判据，别再靠临场记得。

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `common/knowledge/prd-standard.md#L1-7: §3A 交互规格达字段级（涉交互必满足）` |
