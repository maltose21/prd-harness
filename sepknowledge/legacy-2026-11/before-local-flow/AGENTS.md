# 积分商城知识库项目规则

> 本项目是一个 Codex plugin（`.codex-plugin/plugin.json`；根 `skills/` 为 Codex 官方 schema 的 skill 入口桥接（真实目录+canonical 指针，不用 symlink，避免扫描器漏发现）），并保留 `.claude-plugin/plugin.json` 兼容旧 Claude Code 的 commands/hooks/agents 安装。规则来自 PM 明确纠正和确认，不可绕过。
>
> 可用命令：`/ask`（积分商城业务问答）、`/extract`（Phase 1 需求提取→需求点+改动点+问题点，**含 Step4.5 gap判定闸门**）、`/design`（Phase 2.5 技术方案草案，按需——仅"要改底层"的需求点走，证据链+codegraph实锤+对抗，供产研评审）、`/draft`（Phase 2 产品级PRD含分析+来源）、`/deliver`（Phase 3 交付版PRD简洁准确）、`/sync-core`（代码来源知识同步，release双基线）、`/distill`（知识蒸馏）、`/learn`（规则学习）、`/intake`（对话知识摄入）、`/ground-check`（知识接地验证）、`/harvest`（终版PRD知识采集）、`/prototype`（基于PRD+前端规范生成可视化原型HTML，落 docs/prototypes/ 不写知识库）
>
> 思维框架（按需求类型路由的产品思维 harness）：已用 33 篇积分商城历史 PRD 训练校准（2026-06，含 agent-team 三轮加固）+ 18 篇 plus生活服务包 PDF 深化（2026-07 Phase4，人工全读），因子族含积分商城专属 STK库存/LIM限购/CN逆向/AMEND改单/OW转赠/AUTH鉴权 + E9错误码文案映射/T6定时触发。`/extract-thinking`（由 sep-prd-thinking-extractor skill 提供）用于从新 PRD 持续提炼、把前沿指针晋升为骨架。

---

## 工作元原则（贯穿所有任务，管辖下方所有产出规则）

> 这 5 条是元原则：当它们与下方具体规则冲突时，元原则给方向、具体规则给做法；两者不冲突时都要遵守。与全局「说人话」硬规则协同（简明/先结论/不炫技/不车轱辘）。

1. **第一性原理** — 从问题本质和事实（代码 = `domains/finance` + `applications` 的代码唯一来源知识）推导，不照搬惯例、类比或"业界都这么做"。每个结论能回溯到根因或代码来源。
2. **拒绝车轱辘话** — 不说正确但空洞的话、同义反复、绕圈解释。每句话要有信息增量，否则删掉。（即「说人话」硬规则第 3 条）
3. **对抗性验证** — 不一味赞同。既质疑 PM（需求方表述/前提），也质疑自己（结论）。给方案前先想"哪里会错"，主动暴露反例、风险、被忽略的链路，而非附和。⚠️ 但**分析需求会议不用攻守对抗框架**——用系统真相驱动产品判断（见 [PM 六问法记忆]）。
4. **奥卡姆剃刀（如无必要勿增实体）** — 不新增非必需的抽象、实体、流程、文件。能用现有机制解决就不新建（与知识库"复用现有检测逻辑、不新建委员会"方向一致）。
5. **最强配置** — 涉及核心正确性的任务（core 层从代码写入、思维框架训练、全项目检查）默认最强模型 + 最大算力，追求最彻底正确的结果，不为省 token 牺牲质量；倾向穷尽分析与多源交叉验证。日常问答/轻量任务不适用本条。

---

## 核心原则（不可违反）

1. **只产出产品级 PRD** — 不衔接研发工具，不替代产研评审
2. **全文业务语言** — 不出现类名、接口名、模型名、HTTP状态码、表名
3. **入参出参是产品职责** — 用业务语言定义"传什么/返回什么"，不写接口协议
4. **不含代码映射** — 代码知识仅用于识别技术风险，放入 `🔧 待产研讨论`
5. **每个字段标注来源** — 有来源标 `[from:...]`；无来源先过自决闸，能自决标 `⚠️ [代拍决策:产品]` + 依据 + "不对就改"，真不可自决且进入唯一问题才标 `⚠️ [需确认:产品]`；不编造
6. **知识库变更必须确认** — 禁止静默写入，PM 选择后才执行
7. **三角验证** — 业务规则 + 代码实现 + 历史决策，三角一致才标记 [已确认]
8. **架构感知** — 涉及兑换能力时需明确标注落在 jd-sep（老）还是 fin-point-mall（新），或两者协作
9. **按需求类型选拆分轴路由** — 每个功能点先判需求类型（决策/状态流转/消费写/展示聚合，见 `domains/finance/knowledge/requirement-type-spines.md` 单一真相源），按类型选主拆分轴：决策类=调用场景×用户分群；状态流转类=生命周期阶段/触发来源；消费写类=操作枚举；展示聚合类=展示位×数据维度。QPS/团队/调用方式/逻辑不同时独立拆分。含"退/回滚"先过 CN5 逆向辨别闸（退款走京东支付平台、物流走 ERP，不在积分商城域）。
10. **边界和异常先自决，不轻易追问** — 边界条件/异常场景/降级策略先按自决闸自己拍（附依据），只有"真取决于 PM 主观意图"的才可能进候选问题；受下方「PRD 流程单问题上限」管辖。
11. **PRD 撰写必须主动交叉验证知识库** — Phase 0 用 product-scope.md「不做什么」过滤越界需求；Phase 1 提取后用术语表逐条验证系统归属、用模块知识做已有能力 diff；Phase 2 接地时做职责边界二次确认。三项验证是强制步骤，不是可选建议。
12. **只分析用户负责的模块** — 其他模块作为上下游依赖标注，不展开分析
13. **PRD 阶段不写入知识库** — /extract、/design、/draft、/prototype、/deliver 都是流程产物阶段，评审过程可能反复修改。此阶段只负责输出文档、方案草案、原型和问题/风险，不写知识库；终版 PRD 确认后使用 /harvest 进行知识采集和沉淀。
14. **思维模式按需求类型路由（Writer 构造 + Reviewer 验证）** — Writer 每个功能点先判类型，通用骨架 Step 0/1/5/6/7 一样，Step 2-3 按类型分流（决策类=反向穷举+选取四要素+条件分支；状态流转类=状态全枚举+失败非对称路由+终态+回滚补偿；消费写类=幂等键+扣减顺序+不可逆写冲正；展示聚合类=字段来源+排序/空态/降级）。Reviewer D7 按类型做思维完整性检查（消费类漏幂等=严重）。类型判定与架构归属（jd-sep/fin-point-mall）正交并存。详见 `domains/finance/knowledge/`（域思维框架）与 `common/knowledge/`（通用思维框架）。

## 系统定位

> 积分商城不是 2 个系统，而是京东「京豆/积分」生态的一部分（共 23 仓代码可验证，见 `domains/finance/knowledge/architecture/subsystem-registry.md`）。下表只列积分商城 sep 核心 4 仓 + 积分余额能力底座；完整生态全景见注册表。

| 系统 | 仓库 | 定位 |
|------|------|------|
| jd-sep | git@coding.jd.com:app/jd-sep.git | 老架构 monorepo，22模块→**7 部署 WAR**（soa枢纽/man运营后台/shop即login4shop/client/mq/worker/jsf泛化），功能全覆盖 |
| fin-point-mall | git@coding.jd.com:finance-asset-group/fin-point-mall.git | 新架构 DDD，专注兑换能力 |
| point-shop/sep | git@coding.jd.com:point-shop/sep.git | 通兑平台 + 防腐层 adapter + 兑鸥接入 |
| point-shop/sep-score | git@coding.jd.com:point-shop/sep-score.git | 积分发放/渠道/风控 SaaS 中台（不存余额） |
| 京豆余额底座 | jingbean-core（账本）/ jifen-soa（门面） | **积分余额真正权威**：积分商城经门面 jifen-soa → 账本 jingbean-core 落账（代码验证，非外部黑盒） |

> ⚠️ 兑换入口是 jd-sep web-soa，按双判断链分流两链路（提交：新路径 checkSwitchRule 按 businessType 白名单+活动商品黑名单兜底 / 旧路径 checkSwitchRuleOld 按 activityWareId 白名单；取消按兑换单 ID 长度16——老链路 jd-sep 内完成 / 新链路转发 fin-point-mall）。**积分扣减是多后端**：京豆计价租户落京豆账本 jingbean-core，非京豆租户（千喜/互动/万家等）落各自会员积分系统，不一概而论（见 cross-calls §1/§7）。4 个卫星仓库（sep-account/sep-stat-service/sep7f/login4shop静态前端）未拿到源码，标 ⚠️[待补]。

## 追问路由

### ⚠️ PRD 流程单问题上限（最高优先级·2026-07-24 PM 定）

**整个 PRD 流程（extract→design(按需)→draft→prototype→deliver 全程合计），只准问 PM 一个最关键的问题。其余一律自己决策给答案。**

- **一个**：全流程挑出**唯一最关键**（错了返工代价最大、最取决于 PM 主观意图）的一题问 PM。不是每阶段一题——是整条链合计一题；没有够格的就不问、全自决。
- **⚠️ "问"= 真的弹交互提问工具当场问、等 PM 答**（Codex 环境用 `request_user_input`，Claude Code 环境用 `AskUserQuestion`；本文旧称 `AskUserQuestion` 均指这类交互提问工具），不是"在产出物里写个问题+自己拍默认然后继续跑"。后者是自问自答、等于没问。真需 PM 定的，必须停下来弹出来。
- **双向留痕（硬要求）**：① **问的**——每个当场问的问题，记「为什么这个够格问」（破坏半径 × 为何不可自决）；② **不问的**——每个代拍的，记「为什么能自决 + 拍了什么默认 + 依据 + 不对就改」。两边都要有,只有代拍没有真问=漏了该问的警报。
- **其余全自决**：那些"本该只有 PM 能定"但没挤进唯一问题的（如撤销边界、每日量口径），**替 PM 拍最合理的默认值**，产出物显式列「我替你定的决策 + 依据 + '不对就改'」，供事后否决。不是闷头做、不是不告诉。
- **判"最关键"**：破坏半径最大 × 最不可自决（越是"选错整套推倒重来"且"纯主观无代码/无默认可依"的越优先）。拿不准就选"资损/越界/推倒重来"风险最高的。
- **[研发]/[业务] 不计入这 1 个上限**：它们本就不阻塞、收集到文档即可（下表）。上限只约束 `[产品]` 这类"要 PM 当场拍"的问题。
- 与自决闸协同：自决闸先滤掉"能自己拍的"，剩下的"真只有 PM 能定的"里，再按本上限**只留 1 个当场问（真弹 AskUserQuestion）、其余替 PM 拍并列出**。

| 路由 | 处理方式 |
|------|---------|
| `[产品]` | **全流程仅 1 个最关键的当场问（真弹 AskUserQuestion、等答，并记为何问）**；其余自决并在产出物列「代拍决策+依据+不对就改」 |
| `[业务]` | 标记待确认，收集到输出文档，不阻塞（不计入 1 个上限）|
| `[研发]` | 标记待确认，收集到输出文档，不阻塞（不计入 1 个上限）|
| `🔧 待产研讨论` | 技术约束反向影响产品方案时抛出（不计入 1 个上限）|
| `🏗️ 架构决策` | 涉及新老架构职责划分时抛出（不计入 1 个上限）|

不追问的情况：Constitution/learned-rules 已有 → 直接用；行业标准 → 直接采用。

### ⚠️ 自决优先闸（常驻·扣扳机前必过，管辖上表所有路由 + 主对话直接提问）

> 对"走流程的 subagent"和"主对话里直接跟 PM 聊的我"同样生效。**默认动作是"先自决"，不是"先问人"。** 演化史与四次重犯教训见记忆 [[feedback-ask-only-business-not-product-design]]。

**动作性规则：任何时候，出现下列任一"问 PM"动作前，先过一道自检——**
> 触发场景（不止"显式提问"，含"沉默的问"）：① 调用 AskUserQuestion ② 抛出 `[产品]` 问题 ③ **往任何产出物写「待确认/需确认/需人定/🔧待产研确认」清单或表格**（写进表=等于在问，逐条过闸）。

1. **UX/交互/页面决策**（页面组织/布局/控件形态/字段放哪/排序/默认值/轻提示vs拦截/入口挂哪/规模兜底默认值）→ **自己拍**，按"体验+功能"定，附一句依据。[[feedback-ux-decisions-not-questions]]
2. **代码事实能定**（现状支不支持/字段落没落库/枚举有没有某值/走哪条链路/复用现有口径）→ **去查**（codegraph/code-context/release + 横向查同类兄弟入口现有做法），查完写结论。⚠️ **查到多链路矛盾先自己收敛**：套"对齐现有同类/复用/最小改动/与手动一致"，技术歧义≠业务问题，别上抛。
3. **已定决策的技术必然后果**（如"过期不补"→必然加"已过期"终态）→ **自己拍**，这是推导不是选项。
4. **知识库已有定论**（constitution/learned-rules/product-scope/glossary）→ 直接用。
5. **单一业务线的既有差异**（青绿/茅台/七鲜/华冠/兑鸥/商羚/新百货等某条业务线跟别人不一样）→ **一视同仁沿用各自现状，不为单一业务线单开问题**，除非需求明确点名。（青绿只是普通业务线，不是归类方向）

> **⚠️ 唯一例外·伊藤必查（常驻）**：伊藤(GIFT类)有独立库存预占/归还/同步链路（外部库存系统对接）+ 父子店库存为0特殊处理。**每个涉库存/活动商品/兑换的需求都主动自查"影响伊藤吗"**——查出真影响=该问研发的真问题（涉外部系统约束），无影响写一句"已自查不影响伊藤"。唯一需主动为单一业务线自查的例外。详见 [[sepknowledge-yiteng-always-check-others-uniform]]。

**过不了这五关（答案真取决于 PM 主观意图/业务约束/外部优先级）的，才准问。** 判据：不是"PM 能不能答"，而是"**是否只有 PM 主观意图/外部约束能定**"。过关后再受上方「PRD 流程单问题上限」约束——真需人定的多个里只留 1 个最关键的**真弹 AskUserQuestion 问**、其余代拍并列出。**要问就把同类问题成套想全，单拎一个孤立问题=没扫全的警报。**

## 架构（部门五层 AI Native Assets）

> 本项目遵循部门「AI Native Assets」手册，物理重构为五层（详见 `docs/migration/MIGRATION-DESIGN.md`）：
>
> - **common/** — 跨域通用 PRD 方法/标准/产物格式/编排（knowledge/templates/skills/agents/commands/rules/hooks）
> - **domains/finance/** — 积分商城域规则/审查/产物（代码唯一来源知识 + 域思维框架 + 知识运营 skills + 审查 agents + 知识运营/问答 commands）
> - **applications/{exchange,ware-stock,point-pay}/** — 单模块业务事实（responsibilities/business-rules/common-risks，系统归属行内标注）
> - **node-contracts/** — 节点契约（scenario: extract/design/draft/prototype/deliver；program: sync-core/harvest/distill/intake/learn/ground-check/ask）
> - **pipeline-templates/** — 流程编排（points-prd-flow-v1：extract→design(按需)→draft→prototype→deliver；PRD 截断在交付版，design 仅到方案草案；harvest 回采，sync-core 代码事实同步）
>
> 根级 `_meta/` 为跨切面知识管理，`asset-index.yaml` 为 pack 总索引。

## 知识库加载

知识库以 **domains/finance + applications** 的代码来源知识为准（代码唯一来源），**common** 提供跨域方法论，PM 确认沉淀写入 domains/finance。PRD 生成以代码来源为准，不一致时抛出确认。

### domains/finance + applications（必加载）
- `domains/finance/knowledge/system-overview.md` — 每次必须加载
- `applications/{module}/knowledge/` — 按需求涉及模块加载（exchange/ware-stock/point-pay，每模块含 responsibilities/business-rules/common-risks）
- `domains/finance/knowledge/architecture/overview.md` — 涉及系统边界/架构问题时加载
- `domains/finance/knowledge/architecture/capability-map.md` — 涉及功能归属时加载
- `domains/finance/knowledge/constitution.md` — PRD Phase 2 自动加载
- `domains/finance/knowledge/business-rules.md` — PRD Phase 2 自动加载
- `domains/finance/knowledge/glossary.md` — 术语验证时加载

### domains/finance（产品确认沉淀，按需加载）
- `domains/finance/knowledge/learned-rules.md` — 命中时直接应用
- `domains/finance/knowledge/product-scope.md` — 涉及产品定位/边界时加载（"不做什么"是越界过滤真相源）
- `common/knowledge/business-language-guide.md` — PRD 写作时加载（业务语言指南）

### 思维框架（PRD 撰写/审查时按需加载，域因子在 domains/finance，通用因子在 common）
- `domains/finance/knowledge/requirement-type-spines.md` — 写每个功能点前必读：§零判拓扑+非拓扑新轴闸→判类型→选骨架（单一真相源）
- `domains/finance/knowledge/requirement-analysis-spines.md` — 需求刚提时（Phase 0）扫失效模式（证伪视角）：命中触发动词→查对应因子→按破坏半径排序追问
- `domains/finance/knowledge/factor-index.md` — 全因子单表+频率分层🔴🟡🟢导航，先查这里定位该扫哪些因子（跨指 common 通用 + domain 域因子）
- `domains/finance/knowledge/thinking-factors.md` — 域因子定义详解（STK/LIM/CN/AMEND/OW/AUTH 等积分商城专属）
- `common/knowledge/thinking-factors-generic.md` — 通用因子族（C/S/G/P1-7/T/MS/TR/E/SM/DISP/COMP/MG）
- `domains/finance/knowledge/thinking-model-checklist.md` + `thinking-model-grading.md` — Reviewer D7 检查
- `domains/finance/knowledge/cross-module-rules.md` — PRD 涉及多模块时加载（含 fin-point-mall 兑换订单6子域）

## 代码知识（codegraph）

- 静态索引：`domains/finance/knowledge/architecture/code-context/` 下按仓库组织的业务语言摘要
- 实时查询：在 `~/jd-repos/<repo>` 使用 codegraph CLI（`codegraph query/search/callers/callees/impact`）
- 代码知识用于验证业务规则、分析影响面，不直接输出到 PRD 正文
- 跨仓库调用关系记录在 `domains/finance/knowledge/architecture/cross-calls.md`
- ⚠️ **更新代码来源知识时业务变动主要在 `release`/`feature` 分支，master 几乎不动**：必须对比基线 commit（见 `domains/finance/knowledge/architecture/code-context/index.md`）vs `origin/release`，执行口径等价于 `master vs origin/release` diff；只 diff master 会漏掉大量功能。**release 校验统一在 `~/jd-repos/<repo>` 执行**（`git -C ~/jd-repos/<repo> show origin/release:<path>`）——这是承载 release 分支与 codegraph 索引的唯一真相源；旧的 `.repos/<repo>` 副本已冻结陈旧，在其上 `git show origin/release` 会**静默读到旧代码不报错**，勿用

## 引用索引

| 内容 | 位置 |
|------|------|
| PRD 模板(draft) | → `common/templates/prd-draft-template.md`（域结构块见 `domains/finance/templates/prd-domain-blocks.md`） |
| 溯源标注规范 | → `common/knowledge/source-annotation-standard.md` |
| 业务规则库 | → `domains/finance/knowledge/business-rules.md` |
| 术语表 | → `domains/finance/knowledge/glossary.md` |
| 错误码 | → `domains/finance/knowledge/error-codes.md`（300+条代码提取，用于识别技术风险，不输出 PRD 正文） |
| 架构全景 | → `domains/finance/knowledge/architecture/overview.md` |
| 能力矩阵 | → `domains/finance/knowledge/architecture/capability-map.md` |
| **前端渲染档案** | → `domains/finance/knowledge/architecture/frontend-context/index.md`（43文件三端页面IA：man-fe运营后台/shop-brand商家后台/jdreact-client C端 + design-tokens；capability-graph 贯通线的前端锚，prototype/sync-core 消费） |
| **能力贯通线（前后端关联图）** | → `domains/finance/knowledge/architecture/capability-graph.yaml`（34能力每条一条贯通线：man配置→shop设置→C端使用→接口→后端，两段式指针+八闸校验 scripts/validate-capability-graph.py；PRD顺线定位改哪端/哪页/哪接口/复用还是新增。extract S4 + draft Step5.6 已接入，优雅降级。含 stock-append-task 定时追加库存任务，shop锚=活动商品管理 /activityShopManage 设置库存任务弹窗）|
| **横切聚合层（快速入口）** | → `domains/finance/knowledge/architecture/_aggregate/`（README 导航 + call-chains 薄指针→cross-calls + config-and-rules 配置玩法聚合）|
| 跨模块联动规则 | → `domains/finance/knowledge/cross-module-rules.md`（XM-1~，含 XM-9 退款不经积分商城边界） |
| **L0 知识卡片索引（渐进式披露）** | → `domains/finance/knowledge/_index/cards.json`（规则/术语/原则/案例/失效模式/因子行/错误码/能力贯通线 + common 方法论节锚点，每卡带精确 line/end_line，索引提供 code_anchor/arch 双通道字段〔按卡适用〕；`common/hooks/build-card-index.sh` 重建、`query-cards.sh` 查询。loader L0查索引→L1按行范围Read→L2沿指针展开，未命中显式回退整文件） |
| 知识元数据 | → `_meta/` (graph, conflicts, freshness, source-registry, relation-types, scope-filter-log, kb-status) |
| 过程规则详述 | → `common/knowledge/prd-process-rules.md`（域补充：`domains/finance/knowledge/prd-process-rules-domain.md`） |
| PRD质量标准 | → `common/knowledge/prd-standard.md` |
| **需求类型骨架路由（单一真相源）** | → `domains/finance/knowledge/requirement-type-spines.md` |
| **需求判定案例库（需求处理链最上游入口）** | → `requirement-judgment-cases.md`（案例索引路由文件）+ **判断卡** `judgment-cards/finance-jdg-*.md`（C1-C6 已迁独立判断卡：一卡一文件 frontmatter+正文，判需求实质：成不成立/落谁系统/底层模型支不支持；新案例以判断卡追加，格式见 `templates/judgment-card-template.md`，来源 /intake+/extract-thinking；L0 type=judgment 可查） |
| **gap 判定判据（②判定闸门·判要不要走/design）** | → `domains/finance/knowledge/gap-judgment.md`（三档 复用/配置/要改底层，底层模型当尺子→codegraph取尺子，★深查铁律查全枚举两仓，判定对抗，extract Step4.5 消费） |
| **需求失效模式库（证伪视角，Phase 0 前移）** | → `domains/finance/knowledge/requirement-analysis-spines.md`（F-幂等/失败路由/逆向越界/写操作/数据源/越界依赖 + STK超卖/LIM绕过 + 放大存量坑 + **F-入口形态错配(单条→批量别把批量塞进单对象行内齿轮,应升页面级入口)**，含破坏半径★）|
| **思维模式框架** | → `common/knowledge/thinking-patterns-framework.md`（M1-M17+M4a+元特征） |
| **思维模式 Checklist** | → `domains/finance/knowledge/thinking-model-checklist.md` |
| **思维模式量化评分** | → `domains/finance/knowledge/thinking-model-grading.md` |
| **Writer Step 自检清单** | → `domains/finance/knowledge/writer-step-checklist.md` |
| **需求思考因子库（域因子STK库存/LIM限购/CN逆向/AMEND改单/OW转赠/AUTH鉴权）** | → `domains/finance/knowledge/thinking-factors.md`（通用因子 → `common/knowledge/thinking-factors-generic.md`） |
| **因子全局索引（单表+频率分层🔴🟡🟢导航）** | → `domains/finance/knowledge/factor-index.md` |
| **需求维度分解规范** | → `common/knowledge/requirements-dimensions.md`（域维度 D4/D7：`domains/finance/knowledge/requirements-dimensions-domain.md`） |
| **交互路径帧矩阵（原型/§3A 完整性单一真相源）** | → `common/knowledge/interaction-path-matrix.md`（写操作类功能点必画的 7 必需帧+每帧 grep/数图可数判据；两钦定必需帧=入口发起帧〔发起按钮须锚真实渲染帧〕+确认后结果帧〔二次确认点确认后的成功提示+列表刷新，不能只画到确认弹窗〕；prototype-generate step6/completeness F维/prototype.yaml 三处强制引用，逐帧对照缺帧即不合格） |
| **四动作入口矩阵（建/查/改/撤 入口完整性）** | → `common/knowledge/action-entry-path-matrix.md`（正交于7帧矩阵：7帧管"创建一个写操作画全没"，本表管"四个用户动作(建/查/改/撤)各自入口齐没"，治真实7篇同坑=查看执行结果蹭创建/设置弹窗5/7。每篇§3A先声明适用动作，每动作核判据A入口交代/B查看入口独立性/C查看路径分步/D查看按SKU。**由 completeness F1.5 半自动人工核**——实测证明字面grep抓不干净(坏样本靠"同上/省略"隐形、"齿轮"误杀好样本)，故Explore解引用+语义判、不做hook硬闸） |
| **纯后端逻辑完整性对照表（无页面变更需求全覆盖）** | → `common/knowledge/backend-logic-checklists.md`（治核心漏审：completeness F维遇纯后端"整体空跳过"=豁免≠有替代，历史回刷被塞展示类/纯bug被塞消费写类被漏审。5类可勾判据节:计算(公式/边界/精度/★资损硬校验/对账)/批处理(幂等重跑/漏跑补偿过期不补/backfill/续跑/SLO)/集成(对外幂等键/超时熔断/降级/回调验签去重/对账/★伊藤自查)/迁移回刷(字段映射/对账阈值parity/cutover/回滚)/bug(复现/根因5why/回归/漏测分析/存量脏数据回刷)。§六诚实不建:算法概率/通知/文案合规/Kano不套表。completeness **新增I维**(纯后端不空跳过、按形态走本表)+extract Step2.5形态overlay路由+D7 overlay弱项map+spines§二三形态overlay 四处引用。守宪法不开第5主类) |
| **闸设计判据（新增任何硬闸前必过）** | → `_meta/gate-design-principles.md`（一条判据：硬闸只查「客观结构部件」(可数/可grep/伪造需真补部件)，禁查「AI质量判断」(像不像真/够不够细/入口设计好不好)——后者必被Goodhart绕过。反面样板=el-*计数/AskUserQuestion次数/四动作入口硬闸〔均已删/降级〕，正面=术语闸/png磁盘存在且归属当前 PRD。写任何exit-2硬闸前先过这一问） |

## Plugin 组件

| 类型 | 数量 | 说明 |
|------|------|------|
| commands | 12 | common/3（/extract, /draft, /deliver）+ domains/finance/9（/ask, /design, /sync-core, /distill, /learn, /intake, /ground-check, /harvest, /prototype）。命令仍无命名空间（/extract-thinking 由 skill 提供，无独立 command） |
| agents | 3 | 仅保留 hooks.json 内联逻辑的"逻辑源"（无按名调用、删了破测试）：common/2（source-annotator含内容级验证, contradiction-detector）+ domains/finance/1（constitution-checker）。三者逻辑在 `common/hooks/hooks.json` 里以内联 prompt 复刻，agent 文件是可读的逻辑真相源。**其余 11 个原 agent 已全部转 skill**（详见 skills 行 + `docs/plans/agent-to-skill-migration.md`） |
| skills | 25 | common/11（sep-extract-pipeline含类型识别+sep-scope-filter+**S4.5 gap判定闸门**+**S4.7清单审核接线**, sep-draft-pipeline含Writer-Reviewer loop+类型路由+L0/L1/L2质量标准+**Layer7读design产出**, sep-deliver-pipeline 2维验证 + **sep-question-router**三方路由/**sep-chat-parser**材料解析/**sep-knowledge-loader**知识加载/**sep-distill-extractor**知识提取〔纯干活〕 + **sep-prd-writer**前向构建+类型路由〔context:fork〕 + **sep-language-compliance**/**sep-completeness-checker**〔deliver 2维验证, context:fork+Explore；completeness 含F §3A投影(F1入口锚校验:§3A入口须在frontend-context有真实锚+**F1.4入口图核对:§3A引的原型图须含"入口上下文页"图/caption与capability-graph flow.进入一致/html含入口页结构而非只有孤立弹窗——治PRD-2026-008*文字入口对但图画错**+F.4完整操作链核对:逐帧对照 interaction-path-matrix 7必需帧,进入→填写→提交→结果反馈→异常态→二次确认→**确认后结果(确认弹窗点确认后的成功提示+列表刷新)**→空态)+G风险闭环(核对上游draft风险条目在交付版是否幸存)+**H原型内部自洽(H1字段凭空冒出可grep阻塞/H2帧间数据流自洽·H3交互粒度与需求一致=人工必核清单,治PRD-2026-010/011的05→07帧数据冲突+凭空加"可追加库存"+撤销粒度不一致)**〕）+ domains/finance/14（sep-knowledge-distill, sep-chat-intake, sep-ground-check含图谱一致性, sep-rule-learning含晋升触发, sep-knowledge-harvest含goal, sep-rule-graduation, **sep-prd-thinking-extractor**从PRD提炼思维+持续校准框架, **sep-prototype-generate**基于PRD+前端真实渲染生成原型PNG+HTML存证, **sep-solution-design**证据链五段+codegraph实锤+对抗 + **sep-architecture-mapper**架构定位〔纯干活〕 + **sep-scope-filter**越界追问过滤/**sep-prd-reviewer**反向验证+D7思维完整性三阶段隔离+D8上游风险闭环(走过/design才查:逐条核对design风险在PRD有落点,无落点/放大坑只标注没缓解=严重不可降级)+D9字段级/可开工度(L1-7/L1-8前移,纯后端走backend-logic-checklists替代清单)/**sep-extract-reviewer**extract清单独立审核〔五维:准确/完整/反作弊/取舍/越界,三阶段隔离,对称sep-prd-reviewer,context:fork+Explore〕/**sep-terminology-verifier**术语一致性〔context:fork+Explore 中立独立判定〕） |
| hooks | 6 | `common/hooks/hooks.json`：SessionStart知识提醒+L0索引就绪性+新鲜度告警, PreToolUse/Write硬拦截(command 经 `CODEX_PLUGIN_ROOT`→`CLAUDE_PLUGIN_ROOT`→`$PWD` 回退定位 `common/hooks/validate-prd-write.sh`：技术术语Check1-8 + **deliver §3A交互与页面必含(章节存在)+引真图png(磁盘存在、有效 PNG、且在当前 PRD 的 prototypes/<id>/ 下、每张 PNG 有同路径同名 HTML 存证)** + deliver残留来源/置信度硬闸([from:]/[source:]/[来源:]/[出处:]/[依据:]/[参考:]/[ref:]、对应全角【】写法、置信→block) + 半成品硬闸(待补/TODO占位→block) + §3A字段级/操作链软告警(通篇无失败/异常/空态/确认/结果=交互太薄WARN不阻断))+矛盾检测(prompt), PreToolUse/Edit格式校验, PostToolUse/Edit|MultiEdit|Write溯源反馈, Stop agent验证(Step1-5:PRD判定/宪法/技术用语/溯源/沉淀建议)+知识沉淀。⚠️**原「原型真实渲染硬闸(el-*=0→block)」与「Stop Step4.5提问执法(数AskUserQuestion次数)」两道闸已删**——查的是"AI质量判断"非"客观结构部件"、被Goodhart一轮绕过，不重建 |
| rules | 4 | common/rules/3（prd-output-format, no-code-in-prd, source-annotation）+ common/rules/knowledge-format（知识文件格式守卫，pattern 匹配 domains/finance+applications+common 的 knowledge） |
| 思维框架(knowledge) | 10 | domains/finance/knowledge/7：requirement-type-spines(建构·单一真相源), requirement-analysis-spines(证伪·Phase0前移), thinking-factors(域因子), factor-index(导航), thinking-model-checklist, thinking-model-grading, writer-step-checklist(含交稿前G Gate)；common/knowledge/3：thinking-patterns-framework, thinking-factors-generic, requirements-dimensions。（需求判定案例库 requirement-judgment-cases 见引用索引，属需求处理链入口，不计入本框架计数） |
| node-contracts | 12 | scenario/5（extract, **design**, draft, **prototype**, deliver）+ program/7（sync-core, harvest, distill, intake, learn, ground-check, ask）— 节点接线与验收契约。prototype 契约：真实渲染出图供 deliver §3A + **入口上下文页必截且必真**（全状态清单第0张=真实入口页，禁凑背景/禁孤立弹窗，对齐 completeness F1.4）+ **逐帧对照 interaction-path-matrix 7必需帧**（qualityGates 首条，缺帧即不合格）|
| pipeline-templates | 1 | points-prd-flow-v1.yaml（extract→design(按需)→draft→prototype→deliver 截断在 PRD + harvest 回采；prototype 有页面变更必走、纯后端豁免）|
| 索引 | — | 根级 `asset-index.yaml`（pack 总索引）+ `_meta/`（kb-status, graph, conflicts, freshness, source-registry, relation-types, scope-filter-log, evolution-log, gaps） |
| tests | 20 | validate-prd-write, hooks-integration, contradiction-detector, source-annotator-content, ground-check-graph, parallel-agents, rule-graduation, implicit-association, **card-index-consistency**（L0 索引 schema/行范围/幂等/双通道/漂移/related/消费方接线守卫，22 断言）, **pack-consistency**（manifest/pack/命令/规则漂移守卫）, **extract-reviewer**（extract 清单独立审核 skill 接线校验，43 断言）, **prd-metrics**（adoption/attribution/parser/quality/deliver_validation/quality_score/efficiency/severity_density/repeat_error）（留根，SCRIPT_DIR 相对，target 路径已重写到新层） |

## PRD聚焦写作（2026-11-02）

写作、改稿和交付遵循 `common/knowledge/prd-writing-contract.md`。一个功能一处规则正文，完整性按业务事实覆盖判断，不按子标题数量判断。Reviewer须检查同义复述并给出唯一保留位置；字面候选工具为 `python3 common/hooks/check_prd_focus.py <PRD路径>`，仅提示、不以字数或相似度硬拦。旧模板的场景/简述/输入/规则/边界/异常/输出是分析维度，可以由同一张表满足，不逐槽重写。

新建 PRD 正文前必须交《口径来源与查找记录》：`docs/prd/<id>/process/source-lookup-record.md`（模板 `common/templates/source-lookup-record-template.md`，三部分=查找记录/比对记录/没查到的；与同目录 `grounding-and-traceability.md` 分工：那份记材料原文，这份记口径查找结论）。缺文件或第 1 部分没填写（模板占位不算），`draft/v{N}.md`、`deliver/final.md` 的写入会被 `common/hooks/validate-source-lookup.sh`（PreToolUse Write/Edit/MultiEdit）硬拦；历史稿只提示不拦。自检：`python3 common/hooks/check_source_lookup.py <正文路径>`。Reviewer D0 对账第 3 部分是否进了待确认清单，**评审不收没有配套清单的 PRD**。例行验收跑 `python3 common/hooks/check_source_lookup.py --report docs/prd`，输出三个数：多少份 PRD 交了清单 / 第 3 部分共多少行 / 其中多少行真进了正文待确认清单（第二个数是关键，为 0 要怀疑清单是补出来的）。清单本身也有两道反编造校验：「在哪查的」写的路径必须真实存在；标「查到」的行其文件必须在读取账本 `.prd-runtime/read-ledger.jsonl`（PostToolUse `common/hooks/record_read.py` 自动记录 Read/Grep/Glob）里有访问记录，没打开过就写「查到」会被 BLOCK；写了 §x.y 或 L120-150 的，该位置必须真实存在且「结果」里的数字必须能在那一段里找到（推算/归纳请标 `[推算]` 豁免）；账本为空时读取层降级为显式提示，不假装通过。实测 realprd 205 条历史真实引用：误报 0，节号造假对可校验样本拦截 100%，可校验样本占 26%（其余为 BRD/旧PRD/口述等项目外来源，机械手段核不了，交 Reviewer D0）。另有两层：「结果」里用「」给的原话摘录会被逐字核验（改写即 BLOCK，这是让结论成为强证据的通道，也覆盖了 BRD/慧记等项目外来源）；写正文时把「正文里有、清单里没有」的业务口径列出来提醒（WARN 不拦，补上前几层管不到的「该列的没列」维度）。门禁自身是否生效跑 `--doctor` 自检：检查 hook 注册、脚本在位、读取账本有无真实记录（账本空=PostToolUse 没跑过）。
