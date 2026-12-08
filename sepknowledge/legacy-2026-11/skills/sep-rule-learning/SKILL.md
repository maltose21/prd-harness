---
name: sep-rule-learning
description: 从当前对话（PM 确认/纠正/决策/补充/关联信号）+ 批扫 design reasoning 的未收敛🔁候选中提取可复用业务规则，分类路由、PM 确认后写入知识库，写完自动触发 rule-graduation 晋升检查。/learn 命令、PRD 分析 session 结束、或用户说"记住这条规则"时用。从对话/文件提取规则（不从外部聊天截图，那是 chat-intake；不从终版 PRD，那是 /harvest）。
when_to_use: |
  - /learn 命令，或 PRD 分析 session 结束时沉淀本轮 PM 确认的规则
  - 用户明确说"记住这条/别再这样/以后涉及X要Y"，需要固化成规则
  - 批扫 design 方案未收敛落盘的🔁规则候选，回流沉淀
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
- 例：PM 说"赠金查询必须过风控" → 触发概念="赠金查询"，必须关联="风控校验"

### 不收敛回流信号（批扫文件，非对话）
- **来源不同于以上五类**：以上扫"当前对话"，本类**批扫磁盘文件** `find docs/prd -path '*/design/*.reasoning.md' -exec grep -Hn "🔁 规则候选" {} + 2>/dev/null | grep -v "\[已采集\]"`（find 驱动，避免 zsh glob 零匹配报错）里未采集的候选（design 方案设计达 MAX 3 轮未收敛时落盘的，见 solution-design 降级出口）。
- 每条 `🔁 规则候选` = 一句"这类需求下次怎么少卡一轮"，多为历史决策/架构决策类。
- **采集后去重**：在该行**行尾**追加 ` [已采集]` 标记（**不能用 `✅🔁` 前缀**——`✅🔁 规则候选` 含子串 `🔁 规则候选`，会被 grep 一并捞回，去重失效）。
- **晋升门槛特例**：不收敛是尾部低频事件，**1 次即可建议晋升**（不套"同类2次"门槛——一次跑满3轮+人工升级的信号强度≥两次随手纠正）。

## 分类规则

提取后按以下类型分类，确定写入目标：

| 类型 | 写入位置 | 判断标准 |
|------|---------|---------|
| 不可违反原则 | domains/finance/knowledge/constitution.md（权威落点）；system-overview 只保留代码事实引用，不直接写 PM 口述原则 | 绝对性约束，跨模块适用 |
| 模块业务规则 | applications/exchange/knowledge/business-rules.md / applications/ware-stock/knowledge/business-rules.md / applications/point-pay/knowledge/business-rules.md | 特定模块的确认规则 |
| 术语修正 | domains/finance/knowledge/glossary.md（权威落点）；system-overview 的核心概念只随 code/sync-core 事实更新 | 术语定义或易混淆点 |
| 历史决策 | domains/finance/knowledge/product-scope.md "关键历史决策" | 方案选择及理由（product-scope 是决策的权威落点；system-overview 是代码事实层，勿写会被 sync-core 覆盖）|
| 踩坑记录 | applications/exchange/knowledge/common-risks.md / applications/ware-stock/knowledge/common-risks.md / applications/point-pay/knowledge/common-risks.md | 试过不行的方案 |
| 架构决策 | domains/finance/knowledge/architecture/overview.md 或 capability-map.md 或 migration-status.md | 涉及 jd-sep/fin-point-mall 职责划分、迁移策略、跨系统协作的决策 |
| 关联触发规则 | domains/finance/knowledge/learned-rules.md | PM 指出"涉及 A 时必须考虑 B"的隐式关联 |

### 架构决策路由细则

| 子类型 | 写入文件 | 示例 |
|--------|---------|------|
| 系统职责划分 | domains/finance/knowledge/architecture/capability-map.md | "库存管理以老系统为主" |
| 迁移策略 | domains/finance/knowledge/architecture/migration-status.md | "商品管理暂不迁移" |
| 跨系统调用变更 | domains/finance/knowledge/architecture/cross-calls.md | "新增 MQ 同步通道" |
| 架构原则/模式 | domains/finance/knowledge/architecture/overview.md | "新系统不做 PaaS 层" |

## 规则格式

每条规则必须包含：
- **规则 ID**：写入 learned-rules.md 时用 `LR-NNN`（顺延现有编号，见文件内 LR-001~）
- **规则**：具体的规则描述
- **来源**：`[来源:PM确认 YYYY-MM-DD]`
- **适用场景**：哪些场景生效
- **最后引用**：初始为写入日期（rule-graduation 的过期/晋升判定依赖此字段）

对于架构决策，额外包含：
- **影响系统**：用 `[arch:]` 标注（jd-sep/fin-point-mall/point-shop-sep/jifen-soa/jingbean-core/both）
- **关联能力**：对应 capability-map.md 中的能力项

对于关联触发规则，额外包含：
- **类型**：关联触发（必填，区分于普通规则）
- **触发概念**：PRD 中出现此概念时触发检查
- **必须关联**：触发后检查 PRD 是否包含此概念
- **原因**：解释为什么两者必须关联

## 写入流程

1. 展示提议列表，按类型分组：
   ```
   📋 本轮提取的规则：

   【不可违反原则】
   1. {rule} → domains/finance/knowledge/constitution.md

   【模块业务规则】
   2. {rule} → applications/exchange/knowledge/business-rules.md
   3. {rule} → applications/point-pay/knowledge/business-rules.md

   【架构决策】
   4. {rule} → domains/finance/knowledge/architecture/capability-map.md

   【术语修正】
   5. {rule} → domains/finance/knowledge/glossary.md

   请选择：[全部写入] / [逐条确认] / [跳过]
   ```

2. PM 选择 [全部写入] / [逐条确认] / [跳过]
3. 写入前检查去重（已存在的规则不重复写入）
4. 写入后更新 `_meta/evolution-log.md` 的变更记录
5. 如涉及架构决策，同步更新 `_meta/graph.md` 的架构层映射

## 约束

- **禁止静默写入** — 必须经 PM 确认
- 被拒绝的规则不写入
- 规则内容用业务语言，不含技术细节（代码级信息存入 code-context）
- 架构决策必须标注影响系统（`[arch:jd-sep]` / `[arch:fin-point-mall]` / `[arch:point-shop-sep]` / `[arch:jifen-soa]` / `[arch:jingbean-core]` / `[arch:both]` 等 KB 已登记值），不能退回“两系统”模型
- `domains/finance/knowledge/system-overview.md` 是代码事实层，PM 口述/主观决策不直接写入；如确需全景摘要变化，先确认其有代码/架构事实依据，并同步更新对应权威文件

## 晋升检查（写入后自动触发）

每次通过 /learn 成功写入规则后，自动执行 rule-graduation 晋升检查：

1. **Check memory → learned-rules**：扫描 auto-memory 目录（全局 `~/.claude/projects/<项目>/memory/`）是否有同主题的重复纠正（同类 2+ 次）
2. **Check1b design reasoning 🔁候选 → learned-rules**：批扫 design reasoning 未采集🔁候选，**1 次即建议晋升**（尾部低频，单独一路不混 Check memory）
3. **Check learned-rules → rules/**：统计 learned-rules.md 各规则被引用次数（grep PRD 输出 + evolution-log 实际出现，≥ 3 处），达标建议晋升

如有晋升建议，展示给 PM 确认。
