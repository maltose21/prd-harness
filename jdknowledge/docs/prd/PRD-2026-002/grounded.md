# 接地结果（PRD-2026-002）

> 来自 prd-structurizer Phase 2，2026-06-15
> 标识：衔接模式 — Phase 0-2 由 prd-structurizer 完成

## 已接地内容

### PM 确认
- 豆种范围：仅营销豆 [from:PM确认]
- 部分退款：短有效期不退，符合预期 [from:PM确认]
- 展示/对账：不涉及 [from:PM确认]

### 代码分析
- 退豆路径覆盖：同步 chargeBack + 异步新旧版 reverseChargeback + Refund 退并转，四条路径全需改造 [from:代码分析]
- 次级排序：同到期日按 ID 升序 [from:代码分析]
- 降级开关：不受影响 [from:BR-CSM-011]

### 知识库匹配
- BR-CSM-005/007/009/010/011/012/013/014 均已匹配

### 🔧 待产研讨论
- D1: SQL 索引覆盖
- D2: 同步路径排序+流量
- D3: 新旧版路由
- D4: Refund 退并转一并改造
- D5: fillEndTimeForDetail 补填
