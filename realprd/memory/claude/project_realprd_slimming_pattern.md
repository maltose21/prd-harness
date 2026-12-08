---
name: realprd-slimming-pattern
description: RealPRD项目臃肿的根因(新架构上了旧的不拆干净)与瘦身方法(先查引用再归档不直接删);_deprecated目录的位置与由来;根指令CLAUDE.md/AGENTS.md删第二事实来源+双轨镜像须一致
metadata: 
  node_type: memory
  type: project
  originSessionId: 853e4e63-91e8-4435-9956-f9700d1f76d2
  modified: 2026-08-14T08:59:14.462Z
---

# RealPRD 流程瘦身（2026-07-09）

## 臃肿根因:新架构上了、旧的没拆干净
RealPRD 多轮迭代,每次上新架构旧的留着没清。臃肿**不是设计冗余,是遗留**。四类遗留:
- **旧 agent**:早期"5个linter并行验证"架构 → 后来收敛成 prd-writer + prd-reviewer 两agent loop,旧的4个linter(constitution-checker/contradiction-detector/source-annotator/terminology-verifier)没删,成孤儿。
- **僵尸 rule**:3条rule(prd-output-format/no-code-in-prd/source-annotation)的pattern指向旧路径 `output.md`,新流程写 `draft/v*.md`/`deliver/final.md`,pattern匹配不上=哑闸;功能早被hooks接管。
- **命令双写**:早期命令把skill的流程又抄一遍(harvest 123行/intake路由表/ground-check检查),skill更新了命令没跟。正面范例=learn.md(明确"单一真相源是skill")。
- **历史过程产物**:prd-sources 11个checkpoint、未落地的requirement-analysis-engine spec、PRD-002的output中间版。

## 瘦身方法(踩过教训固化)
1. **先查引用再动,别直接删**:grep被谁引用。救过三次——PRD-002本想整个归档,查出它是SYNTHESIS/thinking-prd的思维框架源样本,没动;spec被evolution-log引用,归档但留那条历史账。
2. **归档不删**(无git,可逆):移到 `<层>/_deprecated/` + 写README说明"为什么归档/谁接替了/怎么取回"。已建:`agents/_deprecated/`、`rules/_deprecated/`、`docs/_deprecated/`。
3. **删rule/agent前逐条确认功能被谁接了**:3条rule删前确认hooks(validate-prd-write/l0 + PostToolUse溯源)全接管、且hooks的pattern盯的是活路径,才动手=零功能损失。
4. **命令双写改薄壳**:保留命令特有的(参数/session/确认闸),流程指向skill单一真相源。

## 现状(2026-08-10 agent→skill 全量迁移后)
commands 10 / **agents 0 活跃**(全部归档 _deprecated/：11个迁移agent + 4个旧linter) / **skills 21** / rules 1(+3归档,唯一活跃=knowledge-format)。11个原agent正文搬进 skills/{name}/SKILL.md：A类纯加载/解析4个(user-invocable:false)+B类fork审查/写作7个(context:fork+agent:general-purpose)。commands/hooks/测试引用全同步。瘦身方法论(先查引用再归档、_deprecated留档)本次继续沿用。

## CLAUDE.md/AGENTS.md 精简(2026-08-11)
根指令里删掉两段"读目录/查文件即得"的第二事实来源(Plugin 组件计数表 + 知识库目录树)——它们会随代码过期、变成误导 agent 的第二事实来源,组件计数/目录结构改用 `ls skills/*/` `ls commands/` 直接查。原则12从 ~330 汉字骨架细节瘦成指针(机制细节单一真相源=`knowledge/process/requirement-type-spines.md`)。**推论**:上面「现状」段记的 skills 21/commands 10 等计数,以代码实际为准,勿再当权威——它们已从根指令移除正是因为会漂。CLAUDE.md 133→106 行、AGENTS.md 同步删改后 128→102 行(两文件是 Claude/Codex 双轨镜像,规则主体须一致)。**注**:AGENTS.md 曾落后于 CLAUDE.md(缺 reality-grounding + judgment-cards 两处加载/引用),说明"双轨全同步"不牢靠,改 CLAUDE.md 时要顺手核对 AGENTS.md。

## skill 层减法(2026-08-14,基于"模型越来越强 harness该删什么"文章方法论)
逐份核查 21 个 skill 后,**skill 层的真冗余极少**,只删了 8 处:6 处 inline skill 复述 CLAUDE.md 已有规则(rule-learning/knowledge-harvest 的"禁止静默写入/业务语言/溯源")+ 2 处纯迁移史流水账(draft-pipeline"与原流程变化对比"整节15行、rule-graduation"de facto晋升早已发生LR-007→…"后半句)。改 5 文件、tests 仍 10 suites 0 failed。
**关键认知(判断 realprd 能不能删的地基)**:`context:fork` 的 skill(prd-writer/reviewer/brd-logic-critic/reality-gap-checker/scope-filter/completeness-checker/language-compliance)是独立子 agent,**不加载主对话 CLAUDE.md**。所以它们各自 SKILL.md 里写的"全文业务语言/不出现类名"等约束是**该 agent 唯一能看到的必需本地副本,不是可删的双写**——只有 inline skill(能看到 CLAUDE.md)复述主指令才算真冗余。别把 fork 的本地副本当双写删了,删了 agent 就瞎。
**同理别误删**:防误报负例(prd-thinking-extractor"别用推卡尺子量退卡"、prd-reviewer:89"Core项先分产品/实现事实")改变 agent 行为=该留;带优先级的模块加载表(knowledge-loader)≠纯可自查目录树=该留。核查 agent 报的清单行号会漂、会把该留判成该删,必须逐条核实(trust-but-verify),我实测剔除了多处误报(如把真实存在的 requirement-analysis-spines.md 当坏路径)。

## 留的尾巴
PRD-002内部6个output中间版(v1.1/v1.2/v2/v3/v4/output.md)哪个是终版未定,**没动**,待PM确认终版后归档其余。PRD-002整体因是思维框架源样本保留。

关联 [[card-platform-codebase]] [[writer-reviewer-loop-design]] [[requirement-type-routing]]。
