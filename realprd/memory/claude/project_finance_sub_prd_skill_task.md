---
name: finance-sub-prd-skill-task
description: "PM 牵头的部门任务——为财经 ai-native-assets repo 各系统做\"写子PRD的skill\",及其架构决策(自举生成器)"
metadata: 
  node_type: memory
  type: project
  originSessionId: 853e4e63-91e8-4435-9956-f9700d1f76d2
---

# 部门任务:财经域子 PRD 撰写 skill(2026-07 起)

PM 接了部门任务:牵头做"各系统的子 PRD 生成 skill"。这是 RealPRD(卡中台)之外的**新战场**。

**目标 repo(外部,非本 realprd 项目)**:`git@coding.jd.com:finance_ai/ai-native-assets.git`(京东内网,克隆到 /tmp 可读)。这是一套成熟的部门级 monorepo,三层资产架构:`common/`(跨行业方法) + `domains/finance/`(财经规则) + `applications/<app>/`(系统事实),已覆盖 OCS/台账/退款/CCS/计费/发票/结算,有 node-contracts + pipeline-templates。**卡中台不在这个 repo 的 app 列表里。**

**PM 的定位(反复确认)**:标准制定者 + 下游消费方,**不代建**——公共能力 PM 写,各系统领域 skill 各系统产品自己写(PM 只提规范),知识库 PM 只提消费契约、不下场建。

**关键方向决策(2026-07-03 转向)**:最初设计成"公共骨架 skill + 领域声明两层",后 PM 明确转向 **A 方案:自举生成器套件**——不要运行时公共 skill,而是一份"生成器",别的产品把它给自己的 agent 说"帮我生成写子PRD的skill",agent 自动:问产品要输入(知识库确认+3-5个BRD示例+3-5个现成PRD示例)→ 从真实示例提炼该系统专属分类框架 → 揉成一个**自包含**的领域 skill。理由:claude-code 的 skill 扁平加载、无运行时"调公共skill"原语,共享会退化成空指令,所以骨架**内联进每个产出**。

**产出物落点**:本地开发在 `realprd/deliverables/`(sub-prd-writer-framework/generator + sub-prd-reviewer-framework/reviewer;旧两层架构归档 `_deprecated-old-architecture/`)。**已上传目标仓库(2026-07-28,最终落点)**:`domains/finance/skills/02-sub-prd/card/` 下——generator→`card/sub-prd-skill-generator/`、reviewer→`card/sub-prd-reviewer/`、说明文档→`card/docs/`,**最终分支 `card-subprd-skills`**(commit 1c230e9,13文件)。**不登记 pack.yaml**(留在 card 子目录不被财经流程扫到加载,零影响别人系统)。与仓库已有 `common/skills/02-sub-prd/sub-prd-generator`(主PRD直生子PRD)是两条并列路线,未动已有资产。

**落点惨痛教训(错3次)**:往共享仓库放东西前**必须先问清"我们自己的部分"到底指哪个目录,别猜**。这次连错3次:先放 domains/finance 顶层(=变财经域正式资产、所有系统加载)→ 挪 resources → 才到对的 `domains/finance/skills/02-sub-prd/card/`。boss(冯英龙)明确规矩:**skill 放"各自阶段+各自领域目录下"**。卡中台归 finance 域、02-sub-prd 阶段、card 子文件夹。**关键区分**:①卡中台=`domains/finance/.../card/`(本任务)②京豆=`domains/jingbean/`(另一条线,资产导入,别混/别碰)。

**上传该仓库的三个坑(下次必撞)**:①coding.jd.com 有 push 作者校验——全局 git config 是 maltose21,仓库只收 `cuizhaoming1 <cuizhaoming1@jd.com>`,commit 时用 `git -c user.name=cuizhaoming1 -c user.email=cuizhaoming1@jd.com commit ...` 只改本次作者、不动全局config。②coding.jd.com 不是 GitHub,**gh CLI 开不了 PR**,push 后用 remote 返回的 compare 链接在网页手动开。③**push 后光看"success"不够,必须核实远程尖端 commit 真是自己的**——踩过:分支名 `feature_jingbean-sub-prd-skills_20260728` 远程已被别人占用,push 显示成功但远程内容没更新成我的(网页显示"没有差异"),且该工作区被别的会话 reset+提交京豆资产顶掉了我的 card commit(9153c4c 变悬空对象靠 cherry-pick 救回)。教训:用带辨识度的新分支名(如 card-subprd-skills),push 后 `git fetch origin <branch>` + `git ls-tree FETCH_HEAD` 核实文件真在、`rev-list --count master..FETCH_HEAD` 确认领先数,再给 PR 链接。

**⚠️ 该工作区(/tmp/ai-native-assets)有其他会话/人在并发操作**:期间出现过我没做的 reset-to-master + jdbean 提交,把我的 commit 顶掉。下次在此工作区动手前先 `git log/status/reflog` 看当前 HEAD 是不是我以为的那个,别假设独占。

**范围进展**:①**写子PRD生成器**已做②**评审skill**已做③**已上传目标仓库**。**下一步候选:归因/沉淀skill**(为什么反复错→反哺writer的S1/S2、纠偏)——评审器的残留风险(自判达标无第三方复核)也指向它。测试skill亦待做。

**卡中台全资产导入(2026-07-28,新范围,超出 sub-prd skill)**:PM 决定把整个卡中台 realprd 的知识库+skill 等搬进 ai-native-assets。经**三版结构演进**最终定稿:①最初 `skills/card/` 平铺(命中审计检查3,作废)②一度对标 refund 套 `card-subdomain-prd-skills/` 中间层+knowledge塞skill内(refund是少数派,作废)③**最终对标 paydecision 主流**(用户两次纠正"skill都放02-sub-prd里"+"知识库结构不对"后定)。**最终双落点(分支 card-import-v2,commit 78c80e4,51文件,已push+核实远程43+8)**:
- `domains/finance/skills/02-sub-prd/card/`(43文件)=子PRD生成引擎:10个skill**直接平铺**(extract/draft/deliver-pipeline等,各一个SKILL.md,**不套中间层**)+ knowledge领域燃料(modules/domain/judgment-cards)+ process过程规则 + templates + AGENTS.md(含11agent协作留档+落点映射) + README.md
- `applications/card/`(8文件)=卡中台代码事实层,对标ccs按**六维度**(overview/contracts/model/flows/config/risk)+pack.yaml。core横切重组用workflow并行抽取(model维度补跑一轮补全前4模块)
**关键决策**:①**两个通用工具skill**(sub-prd-skill-generator/sub-prd-reviewer)+其docs**不随card走**(跨系统通用能力,用户"common相关的不传");process/domain全保留(甄别确认都是卡中台域内专属)②agents/commands/hooks/rules**不搬**(realprd插件专属,搬去不运行);code-context不搬③不登记asset-index/pack.yaml不挂pipeline=零影响别人加载。**判系统归属铁律**:card是"PRD生成工具"非业务代码系统,skill归`02-sub-prd/<系统>/`(PRD阶段),知识事实归`applications/<系统>/knowledge/`。设计文档`realprd/docs/superpowers/specs/2026-07-28-card-assets-restructure-design.md`。旧分支card-assets-import作废。

关联 [[sub-prd-skill-lessons]] [[requirement-type-routing]]。
