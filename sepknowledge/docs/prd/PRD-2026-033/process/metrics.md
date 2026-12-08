# PRD-2026-033 流程指标与执行记录

> 需求：洗衣兑换 TOP5 地址限制 ｜ 执行日：2026-11-23 ｜ 执行环境：Zero（Claude Opus 5）

## Phase 指标

| Phase | 产物 | 轮次 | 关键数 |
|---|---|---|---|
| Phase 0/1 extract | `extract/original-input.md`、`v2.md`、`v3.md`（v1 被并行会话误删，v2/v3 为全量快照） | 3 | 需求点 10 个（N1-N10）、改动点 10 个（C1-C10）、[产品] 1（已用已答）、[业务] 4、[研发] 10、🔧 3 |
| Step 4.5 gap 判定 | `process/gap-evidence-v1/v2/v3.md` | 3 | 档位最终为**要改**（含 4 项真实改造）；v1/v2 判"复用/配置"被 v3 实测推翻 3 处 |
| Step 4.7 清单审核 | `extract/clist-review-v1.md` | 1（含 1 次失败恢复） | 独立审核出 **10 项严重 + 6 项一般 + 3 项提醒**，10 项严重已全部吸收进 v3 |
| Phase 2 draft | `draft/v1.md`、`v2.md`+`v2.reasoning.md`、`v3.md`+`v3.reasoning.md` | 3 | — |
| Phase 2b Reviewer | `draft/review-report-v2.md` | 3 次尝试（第 3 次成功） | **L0-未通过，审的是 v2**：10 项严重 + 11 项一般，已逐条处置进 v3/final；**终版未经复审** |
| Phase 3 deliver | `deliver/final.md`、`final.docx` | 1 | hook 术语闸 PASS；`check_prd_focus.py` 0 候选；禁用标签残留检查 0 命中 |
| Phase 3 2 维验证 | `deliver/validation-language.md`、`validation-completeness.md`、合并报告 `validation-report.md` | 1 | 语言合规 FAIL（8 项措辞，硬术语 0 命中）；完整性 FAIL（2 阻塞 + 8 非阻塞，G 维风险闭环 PASS、BRD 8/8 有落点）。全部阻塞与严重项已处置，**处置后未经二次独立验证** |

## 知识命中与取证

| 项 | 内容 |
|---|---|
| 知识库加载 | constitution / product-scope / learned-rules / business-rules / glossary / system-overview / requirement-type-spines / factor-index / requirement-analysis-spines / cross-module-rules / error-codes / thinking-factors / writer-step-checklist / prd-writing-contract；applications/exchange/knowledge（responsibilities + business-rules）；architecture（capability-map / frontend-context 结算页与地址页 / code-context） |
| 独立检索 | 1 次穷举式知识库检索（洗衣/生活服务包/伊藤现状），产出 12 项"未找到"负向证据 |
| 代码实测 | `~/jd-repos/fin-point-mall` `origin/release` 直读源码：区域校验处理器全文、区域校验结果枚举、配置项清单、常用地址服务；`~/jd-repos/jd-sep` 对照校验入参 |
| 实测推翻的判定 | ①服务覆盖拦截不可复用（ERP 单门控）②地址校验复用有"仅快递配送"前提 ③异常放行与家政共用、改之即外溢 |

## 唯一 [产品] 问题

| 项 | 内容 |
|---|---|
| 是否使用 | **已使用**（v2 阶段曾误判"无够格问题全自决"，经独立审核纠正） |
| 问题 | 洗衣地址限制走哪条实现路线（原样复用 / 复用加洗衣独立分支 / 按 BRD 字面做可选集裁剪） |
| 提问方式 | 真实调用交互提问工具当场问、等 PM 答（非"写进文档自己拍默认"） |
| PM 答 | "留待办看接口是不是同一个" |
| 落地 | extract/v3 N2 + draft/v3 §3.2 差异表 + final §6 首项阻塞待确认 + 验收用例 17 |
| 自决项 | 6 项，均在 extract/v3 §三 留痕（为何能自决 + 拍了什么 + 不对就改） |

## 未达标项（如实记录，不以自检冒充）

| # | 项 | 状态 | 说明 |
|---|---|---|---|
| 1 | PRD Reviewer 对**终版**的复审 | 未执行 | Reviewer 第 3 次尝试成功并出报告，但审核对象是 `draft/v2.md`；v3 与 final 的修改未经独立复审（Reviewer 自己也提示应对 v3 只查增量复核 S-01/S-02/S-03/S-06）。3 次尝试上限已用尽。**不得标"Reviewer 通过"** |
| 1b | 2 维验证的二次确认 | 未执行 | 两份 FAIL 结论针对修改前的 final.md；处置后仅复跑了本地闸门脚本（PASS），脚本不覆盖语义完整性 |
| 2 | Writer 的 context:fork | 未满足 | Writer 由主流程执行，未起独立 fork（同样因子 agent 连接不稳）。Reviewer 的 fork 要求未被违反（清单审核与 2 维验证均为独立 fork） |
| 3 | extract 清单审核二轮复审 | 未执行 | v3 吸收 10 项严重 findings 后应复审；受上述连接问题限制未跑 |
| 4 | codegraph 全调用链取证 | 未执行 | 用 `git grep`/`git show` 直读 `origin/release` 源码替代；"是否存在非 C 端下单入口"因此为提示性而非确认性结论（D9） |
| 5 | 洗衣商品四项属性 | 未取得 | 商品类型/配送方式/是否需地址/可否取消，知识库与实测均无记录；配送方式直接影响方案可行性，已列必答（D5） |
| 6 | 交互图原图 | 未取得 | BRD/主 PRD 内联图为文档内资源，附件接口返回 0 条；未据图推测交互 |
| 7 | 原始输入存档完整性 | 已恢复 | `extract/original-input.md` 曾被并行会话（同编号下的同城急送子需求）覆盖删除，已按原内容重建并在文件头留痕；对方已迁至其他编号 |
| 8 | AI Native Trace 采集 | 降级 | 未执行 `skill-observer` 采集命令（非阻塞项，按 skill 规定降级继续） |

## 结论

生成链路已跑完 extract → draft → deliver，交付版已出 md + Word 双版并通过术语闸与聚焦检查。但**不能报告"流程完成且审核通过"**：PRD Reviewer 维度为 review-failed。建议在连接恢复后补跑 `sep-prd-reviewer`（审 `draft/v3.md`）与 extract 清单二轮复审。

生成完成不代表产研评审通过；§6 首项（接口同一性）闭合前，排期与路线不应定稿。
