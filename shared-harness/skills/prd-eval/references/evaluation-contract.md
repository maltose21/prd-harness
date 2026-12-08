# 综合本地契约

## 输入账本

本次process目录是技能自己的输出契约，可位于任何项目和目录；原资料路径保留真实位置，不要求迁入某个固定项目。

- process-report.md、01-collect/scan.json、02-clean/dialogue-summary.json 及绑定的分桶和冻结原会话。收尾从固定行范围重复扫描并重放分桶对账。
- 原会话有知识调用或委派时，保留 01-collect/source-manifest.json 和 01-collect/knowledge-trace.json。对正文注明采用/排除的关键例子，保留 03-analyze/knowledge-use-review.json；引用原返回和实际落点。
- process-judgements.json、process-scored.json；source/evidence、断言复核与before/after证据按当前原始证据协议。
- changepoint-score/changepoints.json与scored.json（若既有项目在process根存放，按该实际位置）；评分含input_sha256、weights_sha256、scoring_policy和原需求覆盖receipt。
- feedback.json(v1.1)：默认本地步骤，不要求知识必须可写；空候选、缺入口或未决归属如实表示。
- 03-analyze/duplicate-review.json：同因修复/过程费用的明确处置。
- 03-analyze/report-review.json：对综合正文的宿主/人工原文复核声明，字段见下节。

来源发生变化先重审相应判断；已有工作稿或review-log只作为线索，不能把它的假设当成已核事实。每项扣分/正向加分及演进都需原文引用和复核绑定；引用存在不代表其支持推论。

## 重复计价review

不自动mapped_to。每个修复组（包括其全部fixed_later/incomplete_later成员）需一项审查。过程判定中与修复费独立的另写separate_process。证据ID跨两套账可能同名，使用process:E1或changepoint:E1；无歧义的唯一ID可直接用。

```json
{
  "schema": "prd-evaluation/duplicate-review/v1",
  "process_sha256": "当前process-judgements.json原始字节摘要",
  "changepoints_sha256": "当前changepoints.json原始字节摘要",
  "groups": [
    {
      "repair_group": "G1",
      "member_ids": ["CP1", "CP1-R1"],
      "process_ids": ["E2"],
      "disposition": "mapped",
      "reason": "原文表明同一错误已在产物修复组收费；过程原判定已明确mapped_to CP1",
      "evidence_refs": ["process:EV2", "changepoint:EV3"]
    }
  ],
  "separate_process": [
    {"process_id": "E4", "reason": "独立的输出结构错误，非G1业务规则修复", "evidence_refs": ["process:EV4"]}
  ]
}
```

disposition可为mapped、distinct（有对应过程项但证据说明不同因）、no_process_counterpart（本轮没有对应过程失误，process_ids为空）。unresolved、漏组、旧摘要或缺理由/证据会阻断合分发布。不同因不等于必须映射，无对应也不需要捏造过程错误。

## 本地准入与输出

`check_eval_bundle.py <process目录> --analyzer-dir <过程技能目录> [--report <eval-report.md>]`核当前来源、八项、政策、原需求覆盖、去重review和feedback。评分器默认本eval同级`prd-changepoint-scorer`，其他布局加`--scorer-dir`。两侧原评分器带严格证据参数在临时目录复算；权重快照、分配明细、覆盖receipt、原文与输入摘要均核对，主分相同也不能掩盖变更。加`--require-feedback-section`校验最终报告的唯一受管区及当前MD/HTML/feedback摘要；`--out`可保存核验receipt，命令不联网。

`finalize_eval.py`先准入、由显式过程技能full --local-only收尾，再复验并保存04-render/eval-check.json；默认按已保存配置同步，不再要求每次传publish。记录local_ready表示本地结果；publish_status单独记录not_requested/unavailable/failed/success。失败不把旧ready收据继续当当前结果。

只运行旧eval render_html.py是独立渲染，不代表新综合准入或已发布。新综合用过程技能的同源渲染器，避免正文/HTML在不同渲染器间漂移。渲染是确定性收尾，不能替代原分析和事实审核。

### 正文复核声明

```json
{
  "schema": "prd-evaluation/report-review/v1",
  "verdict": "supported",
  "report_body_sha256": "经report_body规范化后的UTF-8正文SHA256",
  "process_sha256": "process-judgements.json原始字节SHA256",
  "changepoints_sha256": "changepoints.json原始字节SHA256",
  "analysis_sha256": {"01-collect/knowledge-trace.json": "该文件原始字节SHA256"},
  "rationale": "实际核对哪些原文、版本与归因；不能只写已通过",
  "evidence_refs": ["process:E1", "changepoint:E3"]
}
```

`check_eval_bundle.report_body(text)`去除唯一feedback受管区，合并该区两侧空白为一个空行，再strip并补末尾换行，其UTF-8字节用于摘要。先核原文，后生成声明；脚本不替执行者下支持结论。正文事实、两侧判定变化都会使旧声明失效，单独feedback区同步不会。analysis_sha256 收录输入实际存在的 source-manifest.json、knowledge-trace.json、knowledge-use-review.json、rework-trace.json，以相对本次目录的路径为键。

准入receipt保留所用生产脚本、模板与技能版本文件的SHA256。发布恢复只接收与上一次 local_ready 或 partial_ready 状态一致的已核输入及相同成品；同次恢复不加new-run。输出别名、原文硬链接、越出目录的输出或并发运行均在收尾前拒绝。异常退出的锁不自动抢占。

## 缺失与精度

数字按明确单位和展示精度核对：整数互动数精确一致；token的未缓存/缓存读写/输出分项不可混成一个模糊总数；活跃时长不同于日历跨度。partial必须披露已观测片段/缺口，unavailable写不可得，不写零。来源未提供时可以保存诚实降级报告，不能把未评过程当0扣分或把未知全集当0漏。

缺scan/dialogue时八项保留不可得且综合分为null/不可算；有部分需求覆盖时同样不可算。完整准入仍要求两侧实际账本及原文，未取得判定资料时保留工作草稿，不把草稿当local_ready完整评估。

## 评分支中断时的交付

产物评分账尚未生成时，默认入口生成并同步阶段性eval-report，status=partial_ready、evaluation_complete=false，综合分不可算且列出待办。过程指标、原文来源和现有过程评分仍须校验；已有坏评分账不能降级绕过。阶段性同步成功不代表评估已结束，宿主继续按原需求分块补齐覆盖/正确性与演进；真实阻塞才保留未完成。正常过程子模块仍local-only，交付归eval入口。完整版本补齐后重新合并并发布，保留阶段版本记录与链接。

## 缺执行能力与本地证据报告

[文字交付步骤](restricted-host.md) 适用于没有命令工具的宿主。完整准入失败要保留具体失败点、当前版本的可核结果和恢复材料。
可运行Python时，`--local-review` 对含 `## 评估状态：本地证据报告，完整评估未通过` 的Markdown做布局校验并渲染。其收据为local_review_rendered、evaluation_complete=false。它不可与发布参数组合，不能当作阶段性发布或完整准入收据。
