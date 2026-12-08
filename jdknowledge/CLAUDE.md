# 京豆本地 PRD
“帮我写 PRD”从 `skills/jdbean-extract-pipeline/SKILL.md` 开始。项目只加载本地六个 skill。宿主支持 Skill 时选中当前仓的版本；同名全局 skill 来源与此处不同时，按下面给出的本地文件执行，运行记录区分 Skill 调用与文件读取。
- extract-pipeline：`skills/jdbean-extract-pipeline/SKILL.md`
- knowledge-loader：`skills/jdbean-knowledge-loader/SKILL.md`
- prd-writer：`skills/jdbean-prd-writer/SKILL.md`
- prd-reviewer：`skills/jdbean-prd-reviewer/SKILL.md`
- deliver-pipeline：`skills/jdbean-deliver-pipeline/SKILL.md`
- knowledge-harvest：`skills/jdbean-knowledge-harvest/SKILL.md`

评估「这次 PRD 生成质量」「复盘生成过程」不在上面六个写作文档 skill 里，走全局 `prd-eval`（综合评估：过程账 + 产物改造点账 + 发布，产物是 `process/eval-report.md`，发布位置由 `~/.claude/skills/prd-eval/reporting.json` 决定，用 `finalize_eval.py` 收尾，不要手动挑目录）。不要单独用 `prd-process-analyzer`（只有过程一半）或 `prd-changepoint-scorer`（只有产物一半）——它们是 prd-eval 的子技能。

1. 保存原始输入，抽取编号需求清单，每项先查项目知识库，依据不足且影响方案或验收时向相应负责人提问。
2. 根据项目类型写面向业务的 PRD，命中的原型、兼容与风险约束随功能交付。
3. 由当前项目 review 命令启动新上下文 reviewer。首次通过即结束，需修改时一次集中修订和一次复审。
4. 交付命令复制当前已审稿并核验，回采独立触发。

操作与恢复见 `docs/prd-flow.md`。业务事实按当前知识库、源码和 PM 已确认材料判定。从 product-prd-framework/00_global/route_index.yaml 定主辅域，再到相应域包、capability-map 与 applications/<仓>/system_facts/ 精读。源码取自 ~/jd-repos/ 下对应仓，区分普通豆、营销豆与调用方职责。asset 与 asset-shop 缺源码的条目标 BLOCKED。来源冲突按 product-prd-framework/_meta/source-registry.yaml 处理。
正文遵循 `product-prd-framework/prd-writing-contract.md`。京豆与上游的授权、身份、正反向动作和账务责任逐项核对。需要 Claim Ledger 的项目事实留在 process/ 的来源与决策记录中。
