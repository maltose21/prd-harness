---
name: sepknowledge-design-node-refactor-2026-07
description: "2026-07 PRD流程重构——从\"文档加工线\"补上思维内核,新增/design方案设计节点(证据链+codegraph实锤+对抗),判定闸门防过度设计;07-22后续补决策CoT外化(方案why/必须确认/不收敛诊断)+对抗两阶段(查产出物&查思考过程,三阶段假独立被对抗打回两阶段)"
metadata: 
  node_type: memory
  type: project
  originSessionId: ef7c7b9a-f4b3-4687-a986-5664aad85416
  modified: 2026-07-22T09:07:01.833Z
---

# PRD流程重构:加②判定闸门+③/design方案设计节点(2026-07-21)

## 背景(为什么做)
PM 追问"生成PRD的本质是什么"，deep research 发现现有流程 extract→draft→deliver 是**文档加工线**，中间缺"这事怎么做"的思考内核——研究实锤：extract/draft 都无技术可行性验收，遇到"底层撑不撑得住"是**挂起交产研**，可行性判断与 scope 判断被解耦。PM 要的是**思维链**：澄清→判定(改不改)→方案(怎么做)→写PRD→交付，且方案供产研评审(不替代评审)。

## 关键认知(研究结论,跨会话有用)
1. **原流程本质**：越界过滤器(scope判该不该做)+ 追问生成器(因子库判问什么)+ 存在性核对(查PRD引用真不真)。**故意不判技术可行性**——这是设计选择不是bug，符合"只产品级PRD不替代产研"红线。
2. **codegraph 实测可行**：`~/jd-repos/<repo>` 下 fin-point-mall(811文件/1.9w节点) + **jd-sep 也有索引**(5637文件/13.2w节点)。`codegraph query/callees/impact` 能出 file:line。impact 一次列65受影响符号。这是方案设计敢做的地基。
3. **对抗是刚需不是锦上添花(实证)**：限购方案我单人+自我对抗都没发现"平台已有 BIND_MAIN_ACTIVITY_LIMIT 现成解法"，干净subagent带codegraph一查就打穿——我的方案是重复造轮子且造错。**没独立对抗，会把造错的轮子交产研**。
4. **判定闸门是防过度设计主力(反直觉)**：大量"看起来要大改"的需求深查后是复用现有能力。限购(以为要加活动组维度)其实配置 BIND_MAIN_ACTIVITY_LIMIT 即可；每日限时段有 DailyExchangeTimeValidator(支持多时段)。**判浅一寸=全盘错**。

## 落地(9文件)
- 新增：`domains/finance/knowledge/gap-judgment.md`(判据:底层模型当尺子+codegraph取尺子+★深查铁律查全枚举两仓)、`domains/finance/skills/solution-design/`(五段证据链:现状→gap→改造→影响面→验证+对抗)、`domains/finance/commands/design.md`、`node-contracts/scenario/design.yaml`、`common/templates/prd-design-template.md`
- 改：extract-pipeline 加 S4.5 gap判定闸门(三档 复用/配置/要改底层)、extract.yaml 加验收、draft-pipeline Layer7 读design产出翻译成产品语言、pipeline truncatedAt: deliver→design-draft、CLAUDE.md(命令12/skills12/契约11)、source-annotation 补 file:line 三态
- 机制：②③默认全开干净subagent对抗；三层loop(步内MAX3/步间回弹重判/整体回归)带刹车降级🔧待产研

## 边界(诚实)
- 只到"方案草案供产研评审"，**不做codegen/test**(沿用截断精神)、不担终责、技术细节不进PRD正文(留design文件)。
- 真盲区：4个未拿源码卫星仓(sep-account/sep-stat-service/sep7f/login4shop)+跨仓调用关系(codegraph不跨库连边)。降级前必须先查全两个核心仓+裸grep。
- 验证程度：接线通(tests 8套件全过)+判定挡得住(限购查出4枚举判复用)+查法有效。**但"每个方案质量"待真实需求实跑确认**——骨架已立，效果待验。

## 验证材料
`.training/findings/design-flow-validation-1-limit.md`(限购被对抗打穿全记录)+`-2-timeslot.md`(时段需求判定挡回)。plan 在 `~/.claude/plans/synchronous-finding-whale.md`。

## 后续演进:决策CoT外化(2026-07-22)
design 阶段补"AI 自主决策思维链外化"——此前 design.reasoning.md 只声明未定 schema，现填三缺口：①方案决策块(选中/why/取舍轴/排除/置信) ②必须确认原因上正文§七开放行动表 ③不收敛诊断落盘+🔁规则候选回流 rule-learning。
**两个非显然决策(经3轮agent-team对抗逼出)**：
1. **对抗要分别查"产出物"和"思考过程"、分两阶段**——①查产出物(独立查代码验方案五段实锤/影响面,落盘洞分级) ②查思考过程(读reasoning「方案决策」块,用阶段1的代码事实反驳:why的file:line查无实据/取舍轴与why矛盾/置信虚高)。产出落 adversary.md 供审计。**走过两次弯路(都被对抗打回)**：v2把方案决策块定性"留痕/无读者/不进闸门"(因对抗只查方案不读reasoning);PM要求"每轮分别查产出物+思考过程"后,v4想补"对抗先独立判方案选择再对照reasoning"(照搬draft D7-A/D7-B)——但对抗查实**结构上做不到独立**:draft能独立判是因"判定项(类型)藏在阶段1读不到的reasoning里",而design的方案明写在阶段1必读的正文§三/§八,对抗无法"没看过方案再假装独立选"。v5弃掉假独立步,降两阶段:不装"独立选方案"(方案选择无客观标尺、分歧是正常方差不算错),只做"读reasoning拿代码事实揪可证伪硬伤"。**教训:照搬机制前先验前提**——draft的隔离靠"判定项不在必读文件里",这个前提design不满足,照搬必翻。
2. **design 闸门是"诚实软约束"非硬拦截**——validate-prd-write.sh 作用域只含 extract/draft/deliver，design 零 hook 覆盖，且 design 正文合法含类名/file:line(给产研看)，术语硬拦截天然不适用。qualityGate 如实标"执行模型自检"，不谎称硬拦。对抗是 skill 内 subagent 行为(非hook),这条定性不受"对抗查思考过程"影响。等 design 真跑暴露高频错误再固化 hook。
落地8文件(commit 8cdfc2f)：prd-design-template(reasoning schema+§七行动表+§八重编号)、solution-design、design.yaml、rule-learning、learn.md(补Bash授权)、rule-graduation(Check1b🔁候选1次即晋升)、hooks.json。**去重踩坑**:🔁采集标记最初用 `✅🔁` 前缀被对抗查出含子串会被 grep 一并捞回(实测坐实)→改行尾 ` [已采集]`+find驱动批扫避 zsh glob 报错。
v4→v5追加(PM要求"每轮对抗分别查产出物+思考过程")：对抗改两阶段(v4三阶段假独立被对抗打回,见非显然决策1)。改4文件：solution-design对抗段两阶段、design.yaml qualityGates+additionalAgents+outputs加adversary.md、prd-design-template(性质段+§六反驳槽位)、design.md对抗描述(v2漏改的命令文件)。

## 对外可迁移方法论文档(2026-07-22)
本周四项优化(判定闸门/自决优先闸/推理外化/对抗隔离)提炼成跨项目方法论 `docs/migration/AI-COLLABORATION-PATTERNS.md`(给别的AI辅助产出项目学习)。按PM点名的4能力组织:强化主动思考/避免频繁提问/强化思维过程记录/强化对抗。**取代了旧的 AI-AUTONOMOUS-DESIGN-UPGRADE.md**(旧的按"design节点升级"视角、缺"避免频繁提问"这条;已删)。核心补上的是自决优先闸(旧文档没有)——本周被PM抓两次(流程里+主对话里),教训"规则进流水线≠进默认行为、有记忆≠用记忆",可迁移性最强。文档含L1/L2/L3落地强度分层("写进文档≠拦得住,判据是手写偷懒拦不拦得住")。
