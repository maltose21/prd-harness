---
name: jdbean-rule-learning
description: |
  从当前对话提取可复用业务规则/决策/关联触发规则并经 PM 确认沉淀到知识库。/learn 命令、PRD 分析 session 结束、或用户明确要求时调用。
  强 PM 交互(展示提议→选写入),需主对话上下文,不 fork。只写产品认知层+domains/finance,Core 只读。写入后自动触发 rule-graduation 晋升检查。
when_to_use: |
  - PRD 分析 session 结束、用户说"学习规则/沉淀这条/记住这个纠正"
  - 对话中出现确认/纠正/决策/补充/关联信号需固化为规则时
  - 不用于:代码事实写入(sync-core)、终版 PRD 采集(harvest)、对话材料解析(chat-parser)
effort: max
---

# Rule Learning — 规则学习流程

## 提取信号

扫描当前对话中 PM 的行为模式：

### 确认信号（提取被确认的规则）
- "对"、"是的"、"没错"、"就这样"、"perfect"
- 用户对非显而易见的方案表示认可

### 纠正信号（提取正确的规则）
- "不是"、"不对"、"应该是"、"别这样"、"不要"
- 用户否定后给出正确做法

### 决策信号（提取决策记录）
- "我们决定"、"确定了"、"就用这个方案"
- 在多个选项中做出选择

### 补充信号（提取新增知识）
- "还有"、"另外"、"补充一下"
- 用户主动提供额外信息

### 关联信号（提取隐式关联规则）
- "每次提到...都要..."、"凡是涉及...必须..."
- "...的时候别忘了..."、"这两个是绑定的"
- PM 纠正 PRD 中遗漏了某个与已有概念强绑定的约束
- 例：PM 说"京豆发放必须过预算校验" → 触发概念="京豆发放"，必须关联="预算校验"

## 分类规则

提取后按以下类型分类，确定写入目标：

| 类型 | 写入位置（匹配现有格式） | 判断标准 |
|------|---------|---------|
| 不可违反原则 | product-prd-framework/03_domain_packs/finance/01_scope_and_boundary.md 追加 bullet（带来源） | 绝对性约束，跨模块适用 |
| 应用业务规则 | product-prd-framework/03_domain_packs/<domain>/04_process_and_flows.md（流程性，bullet）或 05_decision_trees.md（决策类，表格行）；income/consume→jifen-soa；balance→marketingbeans；activity→jifen-soa；pop-bean→pop-bean | 特定应用的确认规则 |
| 术语修正 | product-prd-framework/03_domain_packs/finance/02_terms_and_concepts.md 追加表格行 | 术语定义或易混淆点 |
| 历史决策 | product-prd-framework/03_domain_packs/<domain>/11_feedback_and_retrospectives.md 追加复盘日志行（问题类型=关键决策） | 方案选择及理由 |
| 踩坑记录 | product-prd-framework/03_domain_packs/<domain>/09_common_mistakes.md 追加表格行（错误/破坏后果/如何发现/如何修正/来源） | 试过不行的方案 |
| 已学习规则 | product-prd-framework/03_domain_packs/finance/01_scope_and_boundary.md 追加 bullet | 跨场景可复用的产品约束 |
| 关联触发规则 | product-prd-framework/03_domain_packs/finance/11_feedback_and_retrospectives.md 追加复盘日志行（问题类型=关联触发） | PM 指出"涉及 A 时必须考虑 B"的隐式关联 |

## 能力 → 应用映射

| 能力 | 主应用 | 关键词 |
|------|------|--------|
| 京豆发放 | jifen-soa（台账段 marketingbeans） | 发放、收入、发京豆、送京豆 |
| 京豆消费 | jifen-soa（扣减/回滚 marketingbeans） | 消费、扣减、抵扣、使用京豆 |
| 余额与台账 | marketingbeans | 余额、台账、明细、过期、查询 |
| POP商家京豆 | pop-bean（审批 pop-bean-man） | 商家、POP、发放计划、商家账户 |
| 活动与营销 | jifen-soa | 活动、营销、兑换、文案 |

## 规则格式

每条规则必须包含：
- **规则内容**：具体的规则描述
- **来源**：`[来源:PM确认 YYYY-MM-DD]`
- **适用范围**：哪些场景生效

对于关联触发规则，额外包含：
- **类型**：关联触发（必填，区分于普通规则）
- **触发概念**：PRD 中出现此概念时触发检查
- **必须关联**：触发后检查 PRD 是否包含此概念
- **原因**：解释为什么两者必须关联

## 写入流程

1. 展示提议列表
2. PM 选择 [全部写入] / [逐条确认] / [跳过]
3. 写入前检查去重（已存在的规则不重复写入）
4. 写入后更新 `_meta/evolution-log.md`，必要时记录来源注册信息

## 约束

- **禁止静默写入** — 必须经 PM 确认
- 被拒绝的规则不写入
- 规则内容用业务语言，不含技术细节
- **Core 只读** — 训练/学习产出禁止写入 applications/<repo>/knowledge 的代码事实层（responsibilities/api/events/data-model/common-risks/business-rules 只来源于代码分析），只写产品认知层 + domains/finance

## 晋升检查（写入后自动触发）

每次通过 rule-learning 成功写入规则后，自动执行 rule-graduation 晋升检查：

1. **Check memory → learned-rules**：扫描 memory 目录是否有同主题的重复纠正
2. **Check learned-rules → standards/**：检查 learned-rules.md 中是否有规则引用计数 ≥ 3

如有晋升建议，展示给 PM 确认。
