# 过程记录

## Round 0 — 2026-06-15

### 材料
- 类型：需求描述片段
- 来源：`sources/01-requirement-refund-bean-priority.md`

### 系统判断
- 输入为短文本需求描述（< 50 字），信息密度低，缺少多个维度
- 涉及模块：京豆消费（consume）+ 余额与台账（balance）
- 核心改动：退款退豆的批次选中优先级策略变更

## Round 1 — 2026-06-15

### 追问
Q1（[产品] 关于 R-1）：豆种范围？仅营销豆还是普通豆也涉及？
Q2（已纠正 — 不应追问）：退豆路径覆盖范围？→ PM 纠正：应从代码知识自行分析
Q3（[产品] 关于 R-1）：部分退款时短有效期批次不退，后续可能过期退不回，是否符合预期？
Q4（已纠正 — 应从代码分析）：同到期日次级排序？→ PM 指示：按线上规则
Q5（[产品] 关于隐含需求）：H2/H3 用户展示和对账是否需要调整？

### PM 回答
A1: A — 仅营销豆
A2: PM纠正 — 技术路径覆盖范围应从代码自行分析，不该追问 PM
A3: A — 符合预期，这正是改动的目的
A4: PM指示 — 按线上规则（系统分析：现行 id 升序作为次级排序）
A5: A — 都不涉及，只改排序

### 系统判断 → 代码分析
- Q2 代码分析结论：
  - 同步 chargeBack（ChargeBackServiceImpl.normalProcess）：涉及营销豆批次遍历，需改造排序
  - 异步 reverseChargeback 新版（SingleChargeBackTaskNewServiceImpl）：queryNotChargeBackMarketingBeanDetailByPage SQL order by id,create_time，需改造
  - 异步 reverseChargeback 旧版（SingleChargeBackTaskServiceImpl）：同样涉及批次遍历，需改造
  - Refund 退并转（SingleRefundTaskNewServiceImpl）：计算阶段逻辑类似，也涉及批次遍历排序，需改造
  - 结论：**四条路径都需改造**（同步 chargeBack + 异步新旧版 reverseChargeback + Refund 退并转）
- Q4 代码分析结论：现行 SQL `order by id, create_time`，改为 endTime 降序后，同到期日保留 id 升序作为次级排序

### 反馈学习
- [feedback] 技术路径覆盖范围（哪些代码路径需改造）应从代码知识库自行分析，不追问 PM → 已写入 memory

## Round 2 — 2026-06-15（Writer-Reviewer Loop）

### Writer
- 动作：首轮写入
- 产出：draft/v1.md
- 功能点：4 个（异步新版、异步旧版、同步、退并转）

### Reviewer
- 发现：严重 0 / 一般 0 / 提醒 3
- 判定：L1 通过（L2 缺口 3 项）
- Finding #1: 纯普通豆退豆路径未显式排除 → 已采纳
- Finding #2: R5 改发普通豆与普通豆停发政策矛盾 → 已采纳，新增 D6
- Finding #3: Core vs Modules 有效期不一致（180天 vs 90天）→ KB 维护提醒

### 修正
- 采纳 Finding #1: §1 影响范围补充"纯普通豆退豆路径不受影响"
- 采纳 Finding #2: §6 新增 D6 讨论项
- 最终质量：L1+（L2 遗漏已补齐）
