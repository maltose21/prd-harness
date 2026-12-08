# 卡中台本地 PRD
“帮我写 PRD”从 `skills/card-extract-pipeline/SKILL.md` 开始。项目只加载本地六个 skill。宿主支持 Skill 时选中当前仓的版本；同名全局 skill 来源与此处不同时，按下面给出的本地文件执行，运行记录区分 Skill 调用与文件读取。
- extract-pipeline：`skills/card-extract-pipeline/SKILL.md`
- knowledge-loader：`skills/card-knowledge-loader/SKILL.md`
- prd-writer：`skills/card-prd-writer/SKILL.md`
- prd-reviewer：`skills/card-prd-reviewer/SKILL.md`
- deliver-pipeline：`skills/card-deliver-pipeline/SKILL.md`
- knowledge-harvest：`skills/card-knowledge-harvest/SKILL.md`

评估「这次 PRD 生成质量」「复盘生成过程」不在上面六个写作文档 skill 里，走全局 `prd-eval`（综合评估：过程账 + 产物改造点账 + 发布，产物是 `process/eval-report.md`，发布位置由 `~/.claude/skills/prd-eval/reporting.json` 决定，用 `finalize_eval.py` 收尾，不要手动挑目录）。不要单独用 `prd-process-analyzer`（只有过程一半）或 `prd-changepoint-scorer`（只有产物一半）——它们是 prd-eval 的子技能。

1. 保存原始输入，抽取编号需求清单，每项先查项目知识库，依据不足且影响方案或验收时向相应负责人提问。
2. 根据项目类型写面向业务的 PRD，命中的原型、兼容与风险约束随功能交付。
3. 由当前项目 review 命令启动新上下文 reviewer。首次通过即结束，需修改时一次集中修订和一次复审。
4. 交付命令复制当前已审稿并核验，回采独立触发。

操作与恢复见 `docs/prd-flow.md`。业务事实按当前知识库、源码和 PM 已确认材料判定。从 knowledge/index.md 定位模块，按需核 knowledge/core/ 的代码事实、knowledge/modules/ 和 knowledge/product-facts/ 的产品口径。核对 knowledge/_meta/source-registry.yaml 的来源级别与 freshness.yaml 的更新时间；资金与权限服从 knowledge/domain/card-platform-constitution.md。产品口述不能覆盖相反的已核代码现状。
正文遵循 `knowledge/process/prd-writing-contract.md`。到账时机、取消粒度、赠金和本金次序、重复事件只核对本需求触发的分支。
