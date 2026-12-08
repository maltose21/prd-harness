---
name: source-annotation
enabled: true
event: file
pattern: docs/prd/.*/draft/v[0-9]+\.md
---

draft 版 PRD 中每个业务规则、边界条件、异常场景必须有溯源标注 `[from:xxx]`。deliver/final.md 按交付版要求去掉来源标注，不套本规则。没有明确来源时先过自决闸：能自决的标 `⚠️ [代拍决策:产品]` 并附依据，真不可自决且进入唯一产品问题的才标 `⚠️ [需确认:产品]`。

**新鲜度约束：** 来源命中 knowledge-loader「新鲜度告警」或 `_meta/kb-status.md` 状态列的 `TTL到期/过期/stale/expired/需 /sync-core/需 /ground-check/可能过期` 时，只能作为待复核线索。若正文要写“现状/已支持/复用现有/已确认”，必须补 `origin/release`、codegraph 或真实前端证据；补不了就标 `⚠️ [过期知识待复核]` 或转待产研讨论，不能写成普通 `[from:core]` 已确认。

**合法的溯源标注：**
- `[from:原始文档]` — 直接来自输入材料
- `[from:PM确认]` — 来自 PM 追问回答
- `[from:Constitution#N]` — 来自业务宪法第 N 条
- `[from:learned-rule-NNN]` — 来自已学习规则
- `[from:codegraph]` — codegraph 代码分析验证
- `[from:客服QA]` — 来自客服 QA 数据
- `[from:历史PRD]` — 来自历史 PRD
- `[ref:竞品-{name}]` — 竞品参考
- `[ref:会议 YYYY-MM-DD]` — 会议纪要参考
- `[from:jd-sep代码]` — 来自 jd-sep 仓库代码分析
- `[from:fin-point-mall代码]` — 来自 fin-point-mall 仓库代码分析
- `⚠️ [代拍决策:产品]` — 无外部来源，但已按自决闸给默认决策（附依据 + "不对就改"）
- `⚠️ [需确认:产品]` — 无法自决、且进入全流程唯一产品问题

**禁止：**
- 没有任何标注的业务规则
- 编造来源（如凭推断标注 `[from:PM确认]`）
- 把过期/待复核来源当已确认事实
