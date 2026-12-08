---
name: source-annotation
enabled: true
event: file
pattern: docs/prd/.*/output\.md
---

PRD 中每个业务规则、边界条件、异常场景必须有溯源标注 `[from:xxx]`。没有明确来源的内容必须标记为 `⚠️ [需确认:产品]`。

**合法的溯源标注：**
- `[from:原始文档]` — 直接来自输入材料
- `[from:PM确认]` — 来自 PM 追问回答
- `[from:Constitution#N]` — 来自业务宪法第 N 条
- `[from:learned-rule-NNN]` — 来自已学习规则
- `[from:客服QA]` — 来自客服 QA 数据
- `[from:历史PRD]` — 来自历史 PRD
- `[from:codegraph]` — codegraph 代码分析验证
- `[ref:竞品-{name}]` — 竞品参考
- `[ref:会议 YYYY-MM-DD]` — 会议纪要参考
- `⚠️ [需确认:产品]` — 无来源，待确认

**禁止：**
- 没有任何标注的业务规则
- 编造来源（如凭推断标注 `[from:PM确认]`）
