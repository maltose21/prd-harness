# PRD-035／037 报告缺口收口实施记录

日期：2026-11-19（本轮为当日第三次改动，前两轮分别基于 037 根因记录和 035 过程报告）。

用户选择原句：“按这 4 条定点改并跑回归（推荐）”。授权范围限于下列 4 条规则缺口与配套回归断言，不含知识库业务事实写入、不含评估工具包修改、不含历史材料整治。

依据：

- `docs/prd/PRD-2026-035/process/eval-20261116/`（eval-report.md、process-report.md、process-score.md、feedback.json、knowledge-confirmation.md）
- `docs/prd/PRD-2026-037/process/`（eval-report.md、process-report.md、process-score.md、latest-status.md、metrics.md）
- 当前工作树只读核查（两份报告的建议逐条与现行规则比对）

## 1. 对账结论：报告建议中已落地的部分

下列建议在本轮之前已由当日两轮优化落到现行规则，本轮不重复实现（核查位置为当时物理行，后续修改需重新定位）：

| 报告建议 | 现行落点 |
|---|---|
| 交付先出规则阅读稿、裁掉 draft 专属章节、单图 | `skills/card-deliver-pipeline/SKILL.md:106-119`、`knowledge/process/prd-writing-contract.md:12-20` |
| 连续择一表达（资料→顺序→命中→未中→兜底） | `knowledge/process/prd-writing-contract.md:52-54` |
| 图随规则、图例只作示意、实际打开核验 | `prd-writing-contract.md:55`、`card-deliver-pipeline/SKILL.md:157` |
| 后补只确认已答部分，暂定不转最终 | `prd-writing-contract.md:56`、extract/draft 管线回答应用步骤 |
| 零/单/多候选、并列、全档不可用、正常空与未知分离 | `knowledge/process/writer-step-checklist.md:33`、`skills/card-prd-reviewer/SKILL.md:136` |
| extract 反向现状扫描、独立闸失败主流程补核 | `skills/card-extract-pipeline/SKILL.md:69` |
| L0 接 PostToolUse、来源脚本按标题解析并支持来源列与折行、显式交付检查 | `hooks/hooks.json:200`、`hooks/validate-prd-source-coverage.sh`、`hooks/validate-prd-delivery.sh`、`docs/prd-delivery-checks.md` |
| 审核绑定当前稿、云端与本地版本分别判断 | `docs/prd-delivery-checks.md:26-59`、`card-deliver-pipeline/SKILL.md:165` |
| 知识读取留痕（读了哪些文件、每条结论基于哪个文件） | `skills/card-prd-writer/SKILL.md:227`、`skills/card-draft-pipeline/SKILL.md:214` |

## 2. 本轮实际修改（4 条规则 + 1 处测试）

只改单一真相源文件；5 个 card 技能已分别指向这些文件（`card-prd-writer/SKILL.md:20`、`card-prd-reviewer/SKILL.md:20`、`card-solution-design/SKILL.md:24,153`、`CLAUDE.md:57,86`），因此未改任何 SKILL.md，未变更技能版本，未重新安装技能。

| # | 缺口（报告证据） | 修改文件 | 规则要点 |
|---|---|---|---|
| 1 | 035：功能点按“数据维度×余额状态”合并，被否 3 次、全稿重写（P01/P02/P12）。原规则只要求“改变用户明确指定的组织轴”才确认，而 BPRD 的触点结构不属“用户明确指定”，于是按写作偏好合并 | `knowledge/templates/feature-list-template.md` 拆分判断流程 | 拆分轴默认跟随需求文档自身的组织方式；判据是“开发只读这一节能不能实施”；偏离来源结构轴（含为减少重复把多个触点合并成共用规则节）须在 design 产物写明理由与影响并取得确认。保留原有“场景/状态/操作不同不自动拆点”与原需求→功能节映射要求 |
| 2 | 037：第 20 轮纠正后第 22 轮原话重复（P22 二次扣分）；035：P01 反馈只执行一半，仍保留共用规则章 | `knowledge/process/prd-writing-contract.md` 写作与审核动作第 6 条 | 收到纠正先登记原话／要求改什么／涉及哪些位置；改完逐条核对是否生效并写出实际落点，未核对不交下一版；一次纠正涉及多处同类位置时全部改到；同一纠正再次被提出按返工处理，先查上一轮哪一步没落地 |
| 3 | 035：触点名自拼“搜后-商卡-店招”（P07）；逐字照抄 BPRD 残缺表述被指错别字（P15）；BPRD 419 行全序与 440-455 行两两规则矛盾时采信了先出现的一处（P08） | `knowledge/process/prd-writing-contract.md` 写什么 | 名称沿用需求文档原名，需统一叫法时同处写明对应关系；引用先转写可读含义再标原话，残缺漏字笔误不照抄进正文；原文自相矛盾优先采用带解释的业务补充说明，不默认采信先出现的一处 |
| 4 | 037：第 37 轮 PM 明说“有哪些不确定……你可以问，我会去问业务”，但全程澄清 0 次，12 条待核全部挂在正文清单 | `knowledge/process/reality-grounding.md` 追问出闸前自主确认自检 | PM 明确表示可代问业务方时，当轮把仍阻塞本期规则落点的待确认项一次成套提出（问题／候选与依据／影响哪条规则／不答的后果）；已能自决的不借机抛回，非阻塞项仍留清单 |

配套回归：`tests/test-prd-focused-writing.sh` 新增 5 条断言（4 条对应上述规则，1 条防回退——确认新增拆分轴规则没有冲掉既有“不自动拆点”和原需求→功能节映射要求）。该套件由 18 条扩到 23 条，全部通过。

## 3. 验证结果

隔离副本执行（完整复制当前工作树，含既有未提交改动，不是 Git HEAD），不在用户工作树跑全套以免重建知识索引。

| 轮次 | 对象 | 结果 |
|---|---|---|
| 基线 | 改动前当前工作树副本 | 40 套，38 通过、2 失败，12 条失败断言 |
| 改动后第 1 次 | 本轮改动副本 | 40 套，37 通过、3 失败，13 条失败断言（多出 `PRD type structure / consume dedupe identity without repeat outcome warns`） |
| 改动后第 2 次 | 同一副本复跑 | 40 套，38 通过、2 失败，12 条失败断言，与基线逐条一致 |

对多出的那一条：在改动前副本、改动后副本、当前工作树三处单独运行 `tests/test-validate-prd-type-structure.sh` 均为 34 通过 0 失败；复跑全量未复现。该断言针对 `TMP_DIR` 下的 v18 fixture 调用校验器，与本轮修改的 `knowledge/process`、`knowledge/templates` 文件无读取关系。判定为该套件在全量上下文中的偶发失败，不计为本轮引入，也不隐去——若后续再现应单独排查，不要直接放宽断言。

定点测试（当前工作树）：`test-prd-focused-writing.sh` 23 通过 0 失败；`test-template-consistency.sh` 39 通过 0 失败；`test-question-routing-rules.sh` 12 通过 0 失败；`test-thinking-factor-rules.sh` 27 通过 0 失败。

剩余 12 条失败断言与基线相同，全部是既有问题，分两类：工作区卫生（macOS 元数据、本地缓存/日志/临时产物、会话别名共 3 条）、历史 workflow 可移植性与说明契约（9 条）。两轮已批准计划均把历史材料整治列为不改范围，本轮同样未处理。

## 4. 本轮未做的事及原因

- **035 feedback 的 A2、A3**（按 sku 查的入口返回卡必须该 sku 可用；风控不通过一律不露出）：写入 `knowledge/core/shop-display.md` 属业务事实变更，本期裁决尚未评审上线，两个已批准计划都列为不改范围。仍为 candidate，需走该评估技能的条目批准流程。A1 已被判重复、复用现有 Core 记录，不写入。
- **035 的宪法 #4 冲突**（多卡选优兜底取活动 ID 最大 vs 本次裁决比卡标识取较小）：只登记，待评审上线后回写。
- **037 评估工具侧建议**（usage 按会话＋message.id 去重、留存率逐条复核两率分列）：落点在外部评估技能包，两个计划都写明本轮不改评估包、分值或权重。
- **行为验证**：本轮只做静态规则与机械回归，没有用新旧规则各跑一遍真实 PRD 生成做对比。上一轮的三组样例因工作区无法建 Git 工作树、备用执行器解析不到当前模型而未启动（见 `../realprd-generation-quality-20261119/execution-status.json`），本轮未重试。因此**不能据本记录声称 PRD 生成质量已提升**，只能说规则冲突与缺口已消除且未引入回归。
- 未修改历史 PRD、历史评估报告、`feedback.json` 状态、两份计划文件，未提交或推送，未上云。

## 5. 复核入口

```bash
bash tests/test-prd-focused-writing.sh
bash tests/test-template-consistency.sh
bash tests/test-question-routing-rules.sh
bash tests/test-thinking-factor-rules.sh
```

全量 `bash tests/run-all.sh` 会重建知识索引，须在完整隔离副本运行。本轮三次全量运行的结构化结果见同目录 `regression.json`（含每轮套件数、失败断言逐条清单与偶发判定）；原始日志留在本机临时目录 `/tmp/realprd-opt-20261119-r2/` 的 `baseline-r2.log`、`after-r2.log`、`after-r2-run2.log`，该目录被清理后以 `regression.json` 为准。
