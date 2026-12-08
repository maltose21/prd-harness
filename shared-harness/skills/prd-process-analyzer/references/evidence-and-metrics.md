# 原文证据、指标绑定与分母复核

适用于 process/full；综合评估还须使用 prd-eval 的准入闸。语义判断由运行技能的 AI 或复核人完成，脚本负责定位、版本、一致性和算术。旧账可重放，但不得冒充新契约已验证。

## 原文先于归因

不能从“用户纠正了什么”反推“AI 原来不知道什么”。逐事件回到反馈之前的真实会话、工作稿、来源材料，比较原判断和交付表达：

- 已采用错误规则或边界，后来改正：wrong_decision，prior_state=incorrect。
- 工作稿已知道正确规则，交付正文未表达清楚：ai_expression_corrected，prior_state=correct_but_not_presented。
- 方向正确但缺必需细节，补后完整：产物演进 incomplete_later；不能直接等同 fixed_later。
- 当前文件含答案但没有历史版本/写入时间证据：不足以证明反馈前已知，留待核。

过程事件分类与归因分开：纠正已采用的错误边界仍是 correction，即使根因或细分费用待核。整理记录可以复用，扣分依据须回原件查证；矛盾时修正整理记录，不能形成自我引用闭环。

process-judgements.json 的严格扩展：

```json
{
  "sources": [{"id":"S1","path":"source.txt","sha256":"原始字节SHA256"}],
  "evidence": [{"id":"E1","source_id":"S1","locator":{"lines":[1,3]},"quote":"该处实际原句"}],
  "judgements": [{
    "id":"P1","kind":"wrong_decision","evidence":"错误判断及修正的说明",
    "prior_state":"incorrect","evidence_refs":["E1","E2"],
    "before_evidence_refs":["E1"],"after_evidence_refs":["E2"],
    "support_review":{"verdict":"supported","rationale":"原句为何支持此结论","binding":"review_binding返回值"}
  }]
}
```

上例只展示形状，E2 和摘要须补成真实来源。locator 可改为 JSON Pointer；已识别非UTF8编码在source.encoding声明。证据文件相对判定JSON解析。完整填写判断和引用后，再用随包 `evidence_guard.review_binding(item,data)` 生成binding；修改判断、来源或引用须重新复核并生成，不能只刷新哈希掩盖未复核的结论。

```bash
python3 "<技能目录>/scripts/process_score.py" "<过程目录>/process-judgements.json" --require-evidence
```

校验精确引文确实位于该原件版本/位置、前后证据齐全、复核绑定未过期。它不能自动证明引文蕴含结论、真有人复核或原需求已列全。“关键词同时出现”也不能证明“不负责”等否定事实。unsupported/证据不足的归因不得改写成 supported 来换取分数。

## 八项指标不能手搬失真

scan.json 中每个文件记录冻结行范围的原始字节摘要；分段扫描另绑定读取过的首行元数据。范围外追加复盘内容不使旧范围失效，范围内变更必须重扫。dialogue-summary.json 绑定 buckets 和 scan 的版本。过程评分保存原始判定SHA和实际权重；改判后重算。

prd-eval 的 `check_process_report.py` 严格核对活跃耗时、token分项、对话总数、纠错、澄清、其他和两率。数值按展示单位/精度比较，未知不能写零、partial不能写全量。`--layout-only` 只兼容旧报告结构，不能作为新评估准入。

单独过程分析没有综合入口时仍须完成相同来源复核；仅运行渲染器不会执行评估准入。建议把闸门接到实际交付命令。报告写“检查通过”须有本次命令返回与版本记录。

## 不自动剔除项目脚手架

默认只自动移除已定义的纯排版/纯溯源单元。Claim Ledger、来源表、详见Cxxx、内部待核等仅是候选：其中可能包含唯一业务规则或真实阻塞项，不能整表删除。

先对原始单元账逐条复核。需要项目自定义排除时，创建 profile：

```json
{
  "schema":"prd-process-analyzer/adoption-exclusions/v1",
  "initial_sha256":"初稿原始字节SHA256",
  "review_scope":"all_content_units",
  "unit_decisions":[
    {"raw_unit":1,"text":"原单元全文","decision":"keep","reason":"含业务规则"},
    {"raw_unit":2,"text":"原单元全文","decision":"exclude","reason":"仅生成时定位标记",
     "business_rule_disposition":"no_business_rule"}
  ]
}
```

all_content_units 必须覆盖每个内容单元。若被排单元含规则，仅在规则已完整保留于其他未排单元时声明 business_rule_disposition=preserved_in_kept_units，并列 preserved_in_raw_units。profile绑定初稿和单元原文；排除理由及原文均保留在raw_unit_inventory。只审候选可用对应候选范围，不得声称业务分母已完整复核。

```bash
python3 "<技能目录>/scripts/adoption_rate.py" --initial draft.md --final final.md --out-dir analysis \
  --exclusion-profile profile.json --initial-role working --final-role delivery --comparison-layer cross
```

初终稿用途、profile均随账绑定；移动包使用账本相对路径，aggregate重新检查原件与profile。语义判定仍需逐条对照终版，标题合并也可能 kept，不能把整批 dropped/changed 一键翻转。新分母须重跑compare并复核判定，不按旧ID照搬。

summary 的 denominator_review 明示候选/未复核，business_denominator_reviewed 只在完整内容复核后为true。cross_layer来自明确版本用途/声明，体量收缩或来源表特征只能提示疑似；unknown保留未知。未复核分母时展示“原始内容口径/分母待复核”，不能给一个低率再用免责声明冒充业务采纳率。

两率从整数计数直接相除，只在最终展示时舍入。例如5/73展示一位小数为6.8%；先四舍五入为0.0685再转百分比会造成6.9%的错误。文本留存、语义留存与最终正确性是不同指标。
