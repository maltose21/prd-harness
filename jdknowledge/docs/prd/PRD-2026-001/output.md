---
prd_id: PRD-2026-001
title: 退款退豆按剩余有效期降序优先退回
type: feature
domain: 京豆消费/逆向退豆
status: draft
created: 2026-06-12
sources:
  - sources/01-requirement-refund-bean-priority.md
knowledge_used:
  - knowledge/modules/global.md
  - knowledge/modules/consume.md
  - knowledge/modules/balance.md
  - knowledge/domain/business-rules.md
  - knowledge/domain/constitution.md
  - knowledge/domain/glossary.md
  - knowledge/code-context/consume.md
  - knowledge/code-context/balance.md
  - MarketingBeanDetailMapper.xml (SQL 分析)
  - ChargeBackServiceImpl.java (同步退豆逻辑)
  - SingleChargeBackTaskNewServiceImpl.java (异步退豆-计算阶段)
  - SingleChargeBackTaskIncomeServiceImpl.java (异步退豆-发放阶段)
  - SingleChargeBackTaskAdapter.java (新旧逻辑路由)
  - AbstractService.fillEndTimeForDetail (endTime补填逻辑)
---

# 退款退豆按剩余有效期降序优先退回

## 1. 背景与动机

用户下单使用京豆抵扣后，退款退货时系统需要退还京豆。现行退豆流程分为两个阶段 [from:代码验证]：

**阶段一（计算）**：遍历该笔订单消费时扣减的营销豆批次明细（按记录 ID 升序，即消费扣减时的写入顺序），逐笔判断是否过期。未过期的按到期日聚合到 dayData（`TreeMap<日期, 金额>`），过期的记入过期金额。此阶段不发豆，只更新明细退回状态。

**阶段二（发放）**：读取阶段一产出的 dayData，按到期日逐笔新发营销豆，每笔保持原有效期。TreeMap 自然按日期升序排列，即先发到期日近的、再发到期日远的。

**核心问题**：在部分退款场景下，阶段一按 ID 升序遍历决定了哪些批次被选中退回。如果先遍历到的是快过期的批次，这些批次被优先选中退回，而有效期长的批次因退款额度用尽而本次不退。后续退款时，长有效期批次可能已过期，用户实际损失京豆。[from:推断]

本次改动将阶段一的遍历顺序从"按 ID 升序"改为"按营销豆到期日（endTime）降序"，使剩余有效期长的批次优先被选中退回。[from:PM确认]

## 2. 用户故事

- 作为用户，我退款时希望系统优先退回有效期长的京豆，以便我有更充裕的时间使用退回的京豆 [from:PM确认]

## 3. 功能需求

### 3.1 营销豆退款退豆排序策略变更

- **用户场景**：用户下单时使用京豆抵扣（含多批不同有效期的营销豆），订单完成后发起退款/退货 → 聚宝盆（退款系统）从台账获取应退京豆数额 → 调用京豆系统 reverseChargeback 接口 → 京豆系统异步处理：先计算各批次退回/过期金额，再按到期日逐笔发放退回 [from:consume.md + 代码验证]

- **功能简述**：退豆计算阶段遍历消费扣减的营销豆批次明细时，将遍历顺序从当前的"按记录 ID 升序"改为"按该批次营销豆的到期日（endTime）降序"。到期日越远的批次越先被选中退回。发放阶段逻辑不变，仍按 dayData 中的到期日逐笔发放。[from:PM确认 + 代码验证]

- **业务规则**：
  - 仅影响**营销豆**的退回选中顺序，普通豆的退款处置规则不变（仍按 BR-CSM-006 转为 90 天有效期营销豆） [from:PM确认]
  - 每批营销豆的退回金额计算逻辑不变：该批次消费金额 − 已退还金额 = 可退金额 [from:代码验证]
  - 已过期批次（endTime < 当前时间）仍按现行规则不退，记入过期金额 [from:代码验证]
  - 退回时仍按原有效期发放（保持 BR-CSM-005 规则），仅改变计算阶段的遍历选中顺序 [from:PM确认]

- **边界条件**：
  - 包含：异步退豆新版路径（SingleChargeBackTaskNewServiceImpl，通过 newTaskFlag="1" 路由）需改造计算阶段的查询排序 [from:代码验证]
  - 包含：异步退豆旧版路径（SingleChargeBackTaskServiceImpl）同样需改造 [from:代码验证]
  - 包含：同步退豆路径（ChargeBackServiceImpl.normalProcess）同样需改造 [from:代码验证]
  - 包含：部分退款场景——退豆金额不足以覆盖所有批次时，剩余有效期短的批次本次不被选中，留待后续退款处理 [from:PM确认]
  - 排除：普通豆退款逻辑（不受本次变更影响） [from:PM确认]
  - 排除：降级开关打开时的退豆逻辑（降级模式下不走批次计算，直接发一笔 180 天营销豆） [from:代码验证]

- **异常场景**：
  - 多批营销豆到期日相同：按记录 ID 升序作为次级排序（保持确定性） [from:PM确认]
  - 部分退款后剩余批次在后续退款前过期：该批次在后续退款时按现行规则记入过期金额，不退回 [from:PM确认]

## 4. 验收标准（业务语言）

### 功能验收
- [ ] 用户下单消费了 A 批次（到期日 2026-12-31，100 豆）和 B 批次（到期日 2026-07-31，50 豆），退款 120 豆时，系统先选中 A 批次退回 100 豆，再选中 B 批次退回 20 豆
- [ ] 退回的营销豆仍保持原有效期（A 批次退回的 100 豆有效期仍为 2026-12-31，B 批次退回的 20 豆有效期仍为 2026-07-31）

### 异常场景验收
- [ ] 用户下单消费了 A 批次（到期日 2026-12-31，100 豆）和 B 批次（已过期，50 豆），退款 150 豆时，A 批次退回 100 豆，B 批次 50 豆记为已过期不退回，用户实际收到 100 豆
- [ ] 部分退款 80 豆：A 批次（到期日远）被选中退回 80 豆，B 批次（到期日近）本次不选中；后续再退 70 豆时，从 A 批次剩余 20 豆开始，再选中 B 批次 50 豆

### 边界条件验收
- [ ] 两批营销豆到期日完全相同时，退豆行为确定、不随机
- [ ] 降级开关打开时，退豆逻辑不受本次变更影响（直接发一笔 180 天营销豆，不走批次计算）
- [ ] 异步退豆新版路径和旧版路径、同步退豆路径的排序行为一致

## 5. 非功能需求（业务视角）

### 用户体验
- 退豆结果用户感知不变（用户仍看到"退还 XX 京豆，YY 京豆已过期"），仅退回的具体批次构成有变化

### 数据
- 退豆明细记录（chargeBackDetail、beanExpiredDetail）继续按现有规则写入，不影响对账
- dayData（按到期日聚合的退回金额）内容可能因选中批次不同而变化，但格式和后续发放流程不变

## 6. 🔧 待产研讨论

| # | 风险点 | 来源 | 对产品方案的可能影响 |
|---|--------|------|---------------------|
| D1 | 查询未退还营销豆明细的 SQL（queryNotChargeBackMarketingBeanDetailByPage）当前按 `order by id, create_time` 排序，需改为按 endTime 降序。marketing_bean_detail 表已有 end_time 字段（部分历史数据可能为空，新版逻辑中 fillEndTimeForDetail 会补填），SQL 改排序可行但需验证索引覆盖情况 | 代码分析 | 若无合适索引，大数据量下分页查询性能可能下降，需评估是否加索引 |
| D2 | 同步路径 chargeBack（ChargeBackServiceImpl）中的 queryMarketingBeanDetail 无分页且无显式排序，改造时需同步加排序逻辑 | 代码分析 | 同步路径的使用场景和数据量需确认，是否仍有流量 |
| D3 | 新旧版本异步路径通过 newTaskFlag 路由（SingleChargeBackTaskAdapter），两个版本都需改造以保证行为一致 | 代码分析 | 需确认旧版路径是否还有流量，如无流量可只改新版 |

## 7. 待确认事项

### [产品] 已回答 ✅

| # | 问题 | 回答 | 来源 |
|---|------|------|------|
| P1 | "有效期长"定义 | 剩余有效期长（离到期日远的先退） | PM确认 Round 1 |
| P2 | 适用豆种 | 仅营销豆 | PM确认 Round 1 |
| P3 | 与现行规则的关系 | 现行计算阶段按 ID 升序遍历，改为按 endTime 降序 | 代码验证 + PM确认 Round 1 |
| P4 | 部分退款时短有效期不退 | 符合预期，后续退款时再处理 | PM确认 Round 1 |
| P5 | 隐含需求（展示/对账/追溯） | 均不涉及 | PM确认 Round 1 |

### [业务] 待业务方确认

无

### [研发] 待研发确认

无

## 8. 溯源记录

| 章节 | 字段 | 来源 | 原始文本摘要 |
|------|------|------|-------------|
| 1 | 现行退豆两阶段架构 | 代码验证 | 阶段一：calculateMarketingBeanExpiredAndIncomeAmount 按 ID 升序遍历明细，聚合到 dayData；阶段二：calculateChargeBackIncome 读 dayData 逐笔发放 |
| 1 | 计算阶段 SQL 排序 | 代码验证 | queryNotChargeBackMarketingBeanDetailByPage: `order by id, create_time` |
| 1 | dayData 结构 | 代码验证 | TreeMap<String(日期), Integer(金额)>，自然按日期升序 |
| 1 | 变更动机 | PM确认 | "先退回有效期长的" |
| 3.1 | 调用链路 | consume.md + 代码验证 | 聚宝盆→reverseChargeback→异步 task（新版 SingleChargeBackTaskNewServiceImpl / 旧版 SingleChargeBackTaskServiceImpl）→ SingleChargeBackTaskIncomeServiceImpl 发放 |
| 3.1 | 新旧版路由 | 代码验证 | SingleChargeBackTaskAdapter 通过 newTaskFlag="1" 路由到新版 |
| 3.1 | endTime 字段 | 代码验证 | marketing_bean_detail 表已有 end_time 列；历史数据可能为空，新版逻辑中 fillEndTimeForDetail 会从 marketing_bean 主表补填 |
| 3.1 | 仅营销豆 | PM确认 Round 1 | "只改营销豆的退回逻辑" |
| 3.1 | 部分退款行为 | PM确认 Round 1 | "对，后面再退的时候可能退不回" |
| 3.1 | 降级逻辑 | 代码验证 | 降级开关开启时直接发一笔 180 天营销豆，不走批次计算 |
| 3.1 | 营销豆退豆基础规则 | BR-CSM-005 | 按原有效期聚合逐笔发回，已过期的不退 |
| 3.1 | 普通豆退款处置 | BR-CSM-006 | 普通豆退款转为 90 天有效期营销豆 |

## 9. 知识库变更提议

跳过（知识库只以代码抽取蒸馏为准，不写入 PRD 需求内容）
