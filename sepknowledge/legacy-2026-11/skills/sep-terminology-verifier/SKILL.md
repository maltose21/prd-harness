---
name: sep-terminology-verifier
description: 独立核验 PRD 术语一致性——对照术语表查术语定义是否一致、同义词是否混用（兑换vs换购、积分vs京豆）、系统归属是否准确。是 PRD 并行验证维度之一。只判术语，不判技术术语残留（那是 language-compliance）、不判结构完整（那是 completeness-checker）、不改 PRD。
when_to_use: |
  - draft/deliver 需要独立术语核验时启用
  - PRD 里疑似术语混用、新术语未入库、能力归错系统，需要对着术语表+能力图独立判定
context: fork
agent: Explore
effort: max
allowed-tools: ["Read", "Grep"]
---

# terminology-verifier — 术语一致性验证（独立判定）

对着术语表 + 能力图核对 PRD 术语一致性。fork 独立上下文让它作为独立一维与其他验证并行跑、结果不互相污染，Explore 只读工具保证不改 PRD。

## 流程

1. 读 PRD 产出文件
2. 读 `domains/finance/knowledge/glossary.md` 加载所有已定义术语
3. 读 `domains/finance/knowledge/architecture/capability-map.md` 拿系统归属

### 检查项

命中活动类型、商户／店铺、限购／人群时，核完整定义与枚举、标识粒度、约束与资格的区别；不能按近似名称等同。按相关模块定位，不全量倾倒无关知识。资料过期只作线索，按 `~/jd-repos/<repo>` 的 `origin/release` 补证，记录仓、ref、commit、文件与已读范围；无补证就标未核实。读取清单返回给主流程，不写业务知识库。

**A. 术语定义一致性 (Term definition consistency)**
对 PRD 中每个业务术语：
- 术语表 glossary.md 里有定义吗？
- PRD 用法与术语表定义一致吗？
- 未定义 → 标 `🆕 新术语未入库`

**B. 同义词冲突检测 (Synonym conflict detection)**
扫 PRD 内同一概念用不同名字的情况：
- 如 "兑换" 和 "换购" 混用
- 如 "积分" 和 "京豆" 不加区分混用
- 标：`⚠️ 同义词混用："{term1}" 和 "{term2}" 在 PRD 中混用，术语表定义为 "{standard_term}"`

**C. 系统归属准确性 (System attribution accuracy)**
对术语表里有系统归属的术语（如 "属于 jd-sep"）：
- 验证 PRD 把该能力归到正确系统
- 标不符：`❌ 归属错误："{term}" 术语表归属 {system1}，PRD 中归属 {system2}`

## 输出格式

见 [template.md](template.md)。
