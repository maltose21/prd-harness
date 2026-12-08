# 过程记录

## Round 0 — 2026-06-12

### 材料
- 类型：需求描述片段
- 来源：`sources/01-requirement-refund-bean-priority.md`

### 系统判断
- 输入为短文本需求描述（< 50 字），信息密度低，缺少多个维度
- 涉及模块：京豆消费（consume） + 余额与台账（balance）
- 核心改动：退款退豆的优先级策略变更

## Round 1 — 2026-06-12

### 追问
Q1（[产品] 关于 R-1）："有效期长"具体指什么？
Q2（[产品] 关于 R-1）：适用豆种？
Q3（[产品] 关于 R-1）：与现行退豆规则的关系？
Q4（[产品] 关于 R-1）：部分退款时短有效期的可能不退，是否期望？
Q5（[产品] 关于隐含需求）：H1/H2/H3 是否纳入？

### PM 回答
A1: A — 剩余有效期长的优先退回
A2: A — 只改营销豆的退回逻辑
A3: 让系统分析代码现行规则
A4: 对，后面再退的时候可能退不回
A5: 都不涉及

### 系统判断 → PM 确认/纠正
- 代码分析结论（Q3）：
  - chargeBack（同步退豆）：normalProcess → calculateMarketingBeanExpiredAndIncomeAmount，遍历 marketingBeanDetailVoList（来自 queryMarketingBeanDetail，无排序 order by）按插入顺序遍历
  - reverseChargeback（异步退豆）：SingleChargeBackTaskServiceImpl.repeatedlyNormalProcess → queryNotChargeBackMarketingBeanDetailByPage，SQL `order by id,create_time` 按插入顺序遍历
  - 结论：**现行多笔退豆遍历顺序为"按消费扣减时的记录顺序（id升序）"，无有效期优先级**
  - 需求变更点：将 SQL 排序从 `order by id,create_time` 改为按关联营销豆的 endTime 降序（剩余有效期长的优先退回）
