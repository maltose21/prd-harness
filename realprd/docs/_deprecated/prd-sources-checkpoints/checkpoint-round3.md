# 第三遍 70 轮任务 checkpoint

> 保存时间：2026-06-18
> 核心方向：通用性，防止对 7 份卡中台 PRD 过拟合

## 过拟合风险分析

当前框架的过拟合迹象：
1. **因子举例全部来自卡中台** — C1 举的是"赠金取整"、S2 举的是"档位向上取最近"，换一个业务域（如支付、物流、营销）时举例无法迁移
2. **触发概念词汇偏卡中台** — "档位""赠金""贴边""推卡"等术语硬编码在因子描述中
3. **思维模式的"颗粒度标准"是从卡中台PRD总结的** — M4的"按用户/商品/金额/状态四维度穷举"中，"商品维度"是卡中台特有的
4. **cross-module-rules 完全是卡中台内部模块** — 推荐域/结算域/充值域是特定系统的模块
5. **checklist 盲区（B1-B10）基于 7 份PRD的零覆盖统计** — 换一批PRD，盲区可能完全不同

## 第三遍应做的通用化处理

### Phase A: 知识库通用化 20 轮
- thinking-factors.md: 将因子的"追问形式"拆为"通用追问"和"卡中台特化追问"两层
- cross-module-rules.md: 提炼出"跨模块联动规则"的通用模板，卡中台实例作为参考
- thinking-model-checklist.md: 盲区从"统计型"（基于7份PRD）改为"逻辑型"（基于因子重要性）
- writer-step-checklist.md: Step 中的 thinking-factors 引用改为"按场景触发"而非"固定引用"

### Phase B: Skill 通用化 10 轮
- prd-thinking-extractor: 移除卡中台特有的举例，改为"领域无关"的通用描述+卡中台实例
- 量化达标标准: 确保 checklist 项不依赖卡中台特定概念

### Phase C: PRD 抽取通用化 20 轮
- 从"卡中台7份PRD总结"视角转为"产品PRD通用方法论"视角
- 检查每个模式M1-M17的定义是否对其他业务域也适用
- 检查每个元特征是否是通用的PM思维习惯（而非卡中台PM的个人习惯）

### Phase D: PRD 生成通用化 20 轮
- Writer 流水线: 确保 Step 0-7 在任何业务域都可用
- Reviewer D7: 确保检查标准不绑定卡中台
- 模板写法要求: 检查"反向穷举按用户/商品/金额/状态四维度"是否太窄

## 关键文件（来自前两遍）
| 文件 | 行数 | 主要风险 |
|------|------|---------|
| thinking-factors.md | 331 | 举例全来自卡中台，追问形式偏专 |
| thinking-model-grading.md | 121 | checklist项较通用但举例偏专 |
| writer-step-checklist.md | 72 | 因子引用固定，非按场景触发 |
| cross-module-rules.md | 97 | 完全是卡中台特化 |
| thinking-model-checklist.md | 68 | B1-B10统计型盲区 |
| prd-thinking-extractor SKILL.md | 292 | M4的穷举维度偏卡中台 |
| draft-template.md | 较长 | 写法要求中部分偏卡中台 |
