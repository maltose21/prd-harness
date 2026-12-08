# PRD-2026-037 独立Writer读取与写入清单 V1

## 1. 身份与执行边界

- 独立Writer首轮，保持继承的当前模型，没有切换模型。
- 实际全文Read `/Users/cuizhaoming1/.claude/skills/card-prd-writer/SKILL.md` 后按合同撰写；没有调用Skill、Agent或嵌套fork，没有执行独立Reviewer。
- 第一工具为Bash `sleep 90`；各后续工具批次均安排Bash `sleep 80`，Read/Write批次与睡眠并行，睡眠完成才发起下一次模型请求。
- 唯一写入白名单是本目录 `v1.md` 和本文件。没有执行Git、发布、联网获取、生产查询、技能/配置/知识库/原文/其他PRD修改。
- 上游材料与骨架实际读过；主流程已读、上游报告引用过但本轮未读的文件，不并入本清单。

## 2. 撰写目标与唯一正文归属

写前成功标准：严格承接已审核三功能和有余额5条/无余额4条；§0、§0.5、§1–§10齐全；逐条可定位来源；代拍与外部依赖显式可见；不编人审、生产数据、收益、能力入口或其他团队功能；完整正文和清单真实落盘，再回报。

| 功能 | 主类型与变更 | 唯一正文位置 | 适用检查 |
|---|---|---|---|
| 有余额权益推荐 | 选取型决策类、策略扩展 | §3.1；共用条件仅在§3开头 | 不执行条件、级联优先级、窗口/金额、互斥、资损基准、失败与多值 |
| 无余额权益推荐 | 选取型决策类、策略扩展 | §3.2；T/S只引用共用定义 | 完整零余额、四级择一、真假资格、并列/全空、资损基准 |
| 权益结果下发 | 展示聚合类、业务信息扩展 | §3.3 | 来源/加工、完整文案金额动作入口、一条结果、正常空/异常、点位与时效风险 |

范围与类型沿用design，不再自行拆功能。九个矩阵单元分别检查选取、互斥、不做条件及必要失败，功能三消费一或二的唯一结果。

## 3. 实际Read成功清单

下列路径均为本轮实际Read工具成功回传。全文指工具回传至文件末尾；节级范围按Read请求起始行和数量列出，不代表读了整文件。

### 合同、模板、类型及自检

1. `/Users/cuizhaoming1/.claude/skills/card-prd-writer/SKILL.md` — 全文。
2. `/Users/cuizhaoming1/Documents/trae_projects/realprd/knowledge/process/prd-writing-contract.md` — 全文。
3. `/Users/cuizhaoming1/Documents/trae_projects/realprd/knowledge/templates/draft-template.md` — 全文。
4. `/Users/cuizhaoming1/Documents/trae_projects/realprd/knowledge/process/requirement-type-spines.md` — 全文。
5. `/Users/cuizhaoming1/Documents/trae_projects/realprd/knowledge/process/writer-step-checklist.md` — 全文。
6. `/Users/cuizhaoming1/Documents/trae_projects/realprd/knowledge/domain/thinking-factors.md` — 全文。
7. `/Users/cuizhaoming1/Documents/trae_projects/realprd/knowledge/process/thinking-model-checklist.md` — 全文；作为Writer最终自检，不声称独立Reviewer执行。

### 本需求输入

8. `/Users/cuizhaoming1/Documents/trae_projects/realprd/docs/prd/PRD-2026-037/design/feature-list-v1.md` — 全文。
9. `/Users/cuizhaoming1/Documents/trae_projects/realprd/docs/prd/PRD-2026-037/extract/v2.md` — 全文。
10. `/Users/cuizhaoming1/Documents/trae_projects/realprd/docs/prd/PRD-2026-037/process/draft-preparation-v1.md` — 全文。
11. `/Users/cuizhaoming1/Documents/trae_projects/realprd/docs/prd/PRD-2026-037/process/可行性与数据依赖分析.md` — 全文。
12. `/Users/cuizhaoming1/Documents/trae_projects/realprd/docs/prd/PRD-2026-037/materials/2026-10-30/main/source.md` — 全文原始快照；没有访问其中远端图片或链接。

### 已确认边界和术语

13. `/Users/cuizhaoming1/Documents/trae_projects/realprd/knowledge/domain/card-platform-constitution.md` — 全文。
14. `/Users/cuizhaoming1/Documents/trae_projects/realprd/knowledge/domain/learned-rules.md` — 全文。
15. `/Users/cuizhaoming1/Documents/trae_projects/realprd/knowledge/domain/cross-module-rules.md` — 全文。
16. `/Users/cuizhaoming1/Documents/trae_projects/realprd/knowledge/domain/business-rules.md` — 起始59行，31行；通用及店铺展示规则。
17. `/Users/cuizhaoming1/Documents/trae_projects/realprd/knowledge/domain/glossary.md` — 起始5行，11行；卡种、本金、赠金、余额等术语。

### Core事实文件

18. `/Users/cuizhaoming1/Documents/trae_projects/realprd/knowledge/core/global.md` — 起始6行37行；起始179行61行。系统定位/卡类型、外部依赖/降级线索。
19. `/Users/cuizhaoming1/Documents/trae_projects/realprd/knowledge/core/shop-display.md` — 起始95行13行；起始156行103行；起始353行81行。查询项、资产/流水/组装/部分成功、外部依赖和商家触点风险线索。
20. `/Users/cuizhaoming1/Documents/trae_projects/realprd/knowledge/core/recommendation.md` — 起始175行72行；起始277行30行（回传至末尾）。依赖、计算版本/策略职责、风控赠金风险线索。
21. `/Users/cuizhaoming1/Documents/trae_projects/realprd/knowledge/core/my-cards.md` — 起始148行38行；起始380行13行。资产/流水/结果基础、流水信息及快照对账。

### 检查程序

22. `/Users/cuizhaoming1/Documents/trae_projects/realprd/hooks/check_prd_focus.py` — 全文，确认直接检查读取正文、仅输出候选，不写报告文件；不是业务源码或生产证据。

### 首稿回报后的定点修订输入

23. `/Users/cuizhaoming1/Documents/trae_projects/realprd/docs/prd/PRD-2026-037/draft/review-report-v1.md` — 本轮续作实际Read全文，回传至末尾；用于处理F1/F2，不把Reviewer所列知识文件记成本轮Writer已读。报告本身保留Reviewer原隔离副本未写共享目标的历史记录；当前共享路径实际Read成功，主流程复制依据来自协调消息，不声称Writer执行了复制。

## 4. 定位搜索、失败读取与未读范围

- Bash `rg` 实际搜索了§3所列的global/recommendation/shop-display/my-cards、business-rules、cross-module-rules、glossary：先广搜关键词和标题，再用标题行号精确定位Read范围。第一批搜索输出被工具截存，未另外Read该截存文件，不声称其完整输出已被逐字阅读。
- Bash `ls` 列出core/domain及Product recommendation/shop-display域包文件名；**没有Read任何Product域包内容**，正文没有标注“core+product一致”。
- 起初 `ls` 确认本编号draft目录尚不存在；随后两个Write创建本期产物，不是覆盖历史稿。
- 尝试Read `/Users/cuizhaoming1/.claude/projects/-Users-cuizhaoming1/memory/test-memory.md`，工具返回文件不存在；不计成功读取，不创建或修改memory。
- 未Read大索引 `knowledge/_index/cards.json`，按本轮明确禁读要求改用关键词/标题定位；没有把“未读索引”记作缺乏知识能力。
- 未Read旧同题工作稿、其他PRD、完整业务源码树、gap报告正文、逻辑报告正文、独立设计review正文、独立职责过滤结果文件、其他三份历史原始业务材料、整体BRD、历史顶部通栏正文。
- 本轮对上游审核/现状闸的认识来自实际读取的F/E/P/A，不冒充自己执行或读取其全部原始证据。历史通栏无权限为上游记载；本轮memory缺失是文件不存在，不是权限拒绝，也未将stream idle timeout改记为权限拒绝。

## 5. 影响撰写取舍的依据

- 只写三个功能，九条为组内分支，T/S共同正文只讲一次 ← `design/feature-list-v1.md`与聚焦写作约定。
- 不因数据未核删去策略，不把“材料/源码线索”当“生产供给齐全” ← 可行性附件§1–4。
- 错误不当0或未命中，必要信息不完整不以低优先级权益掩盖 ← learned-rules LR-001及准备文件隐式冲突；Core部分成功只用于暴露风险，不照抄为本期业务原则。
- 时间窗口、合计、整笔未使用、普通按钮、最低展示档方向及金额格式都标未确认代拍 ← extract/v2.md§四、可行性附件§7。
- 无普通活动仍须考虑专属权益，但不擅改全局选卡或声称已可达 ← extract R1/R3及Q6、可行性附件§4–5。
- 不用当前持仓/验资代历史峰值、不用标签或保留赠金代3%资格 ← 可行性附件§3、准备文件隐式冲突及已读Core风险节。
- 不指定任意首条/随机并列规则或把店铺首档算法挪用到订单 ← extract代拍6及Core商家触点规则；唯一推荐供给仍Q2–Q5 OPEN。
- 到分展示未授权分以下取整；正文就地暴露粒度×方向缺口而不是伪造精度规则 ← extract代拍7、数值自检G3及LR-007。
- 三种动作及入口跟随权益，不用余额推断；统一链接仅保留出处不当承接验证 ← 原始主需求、extract代拍8、可行性附件§5。
- 本期只下发展示信息，未新增页面或读取远端示意图，不伪造真实原型 ← feature list功能三/排除声明及用户两文件白名单。

## 6. Writer自洽性与交稿前检查

已在写作中逐条检查，以下不是独立反向审核等级或生产测试结论。

- Step0/1：类型沿用设计，两组互斥，矩阵九单元与三功能有对应；明确不改全局、不扩交易和其他触点。
- Step2/3：C1/C4先覆盖不做及未知；P0至末级级联、并列由唯一供给、全空正常无权益；OR/AND、48/72小时及1/1000元边界保留；资产/资格资损基准和具体出错场景齐全。
- Step4：§2说明历史约定来源及本期替代关系，不宣称当前版本已核或自造灰度/实验；共享T/S不扩成新功能。
- Step5–7：输出逐项标来源与加工，Q1–Q8强弱/状态/确认团队可见；供给失败按资产、任务/标签/财富/资格、结果信息分环节；正常未命中和异常分开。
- 数据连贯：功能一/二提供唯一权益及对应信息，功能三消费同一结果；没有按余额重新改变动作。
- 对称性：有/无余额共有T/S，临期/新到账/余额仅有余额组，拉新/普通充赠仅无余额组；不从其他触点追加规则。
- G1来源位置：直接命中规则只标已读对应位置；上游间接证据保持上游身份，没有凭未读材料标core+product或本轮源码实锤。
- G2边界：≥1、≥1000、>0/=0以及48/72窗口来自原文或明确代拍，不用其他场景Core阈值替换。
- G3精度：金额按实际数相加不逐笔取整；展示例1.00/1.20/1.23完整；分以下方向未定已就地标记，不自行计算3%赠金。
- G4顺序：没有“原列表取首条”的无序承诺；唯一推荐及并列待供给核，最低档不是未证实的列表顺序。
- 因子类别：计算/选取/分群/时间/多策略/透传/异常/跨调用/展示及有关供给前置已按本期实例检查；状态机、消费写、转移、交易补偿无本期写动作，不凑相应大表；未设计配置页面或迁移实验。
- 聚焦语义：总览只导航，验收提供测试输入，功能共同规则仅定义一处；来源/因子/读取清单不复述到业务正文。
- 收尾一致性核对仅限本期两个产物与已读上游：代拍未确认、Q1–Q8 OPEN、Writer非Reviewer等身份不变；受“只写两文件、不嵌套Skill”约束，没有调用neat-freak或写文档/memory/配置，不虚称该技能已运行。

## 7. 写入与实际程序验证

本轮两个Write调用目标：

- `/Users/cuizhaoming1/Documents/trae_projects/realprd/docs/prd/PRD-2026-037/draft/v1.md` — 完整正文，§0、§0.5、§1–§10。
- `/Users/cuizhaoming1/Documents/trae_projects/realprd/docs/prd/PRD-2026-037/draft/writer-manifest-v1.md` — 本清单。

两个Write工具均实际返回创建成功。正文随后仅做局部Edit：逐条补齐方案影响来源及下发层资损基准；按主流程反馈补§0.5的独立“### 组合矩阵”标题，并在§8补七组“规则位置/来源/置信度与身份”记录；未全局重写或改九策略。

### 实际只读校验结果

1. 写入后的首次执行：
   - 命令 `python3 -I -B /Users/cuizhaoming1/Documents/trae_projects/realprd/hooks/check_prd_focus.py /Users/cuizhaoming1/Documents/trae_projects/realprd/docs/prd/PRD-2026-037/draft/v1.md --json` 实际返回 `findings: []`、`semantic_review_required: true`。
   - 本轮额外只读程序核验：§0/§0.5/§1–§10、三个功能、九策略、三个五字段reasoning块、§3–§5业务表规则来源、两个非空文件均通过。首次正文为38395字节、252行。
2. 主流程随后回传的校验问题和人工复核：
   - L0指出缺独立“### 组合矩阵”标题，已定点补齐；不把自己的初始章节检测冒充主流程L0通过。
   - 来源脚本的7项缺标（修订前L88/102/124/133/143/158/177）均为业务表头。已人工复核：表头不是独立业务主张，不硬塞来源消警；本轮程序排除表头后业务规则缺标为0。
   - P2-4两项软提示对应的具体金额/权益错误已有正文与资损基准表达，不为关键词另抄规则；这不是独立Reviewer质量评级。
   - §8原仅代号路径索引，已最小补七组来源记录；高/中/低说明依据明确程度，分别保留原文需求、已有KB确认原则、待核供给与未确认代拍身份，不造本PRD的PM确认。
3. 上述修订后的实际复验：
   - 再次运行同一聚焦检查，仍为 `findings: []`、`semantic_review_required: true`；候选0不代表独立语义审核通过。
   - 实际只读程序输出：完整章节=true、单独组合矩阵标题=true、三功能=true、九策略=true、分组置信度记录7行、原文/代拍身份区分=true、五字段reasoning完整=true、§3–§5业务规则缺来源0、业务文字技术词候选0、本目录仅两文件=true、manifest存在非空=true。
   - 修订后正文为40398字节、268行；SHA-256为 `c8066358acdd60fd473dd0c94934184f8c8606512347437285eb01075bd98a3a`。
   - 复验Bash实际退出0；检查程序只读两个产物，不创建脚本/报告或第三个文件，完成后等待80秒再更新本清单。

本轮未自行运行主流程完整L0/来源/P2-4脚本，关于其首次结果仅记录主流程回传；已修问题由本轮实际只读复验核到。不用未运行的测试名称宣称通过。

## 8. 回传状态

独立Writer完整正文及真实manifest已落盘，首稿局部修订和上述实际复验完成。后续实际读取主流程提供的独立审查报告，开始按F1/F2仅修订同一正文与本清单；Writer没有执行独立Reviewer，不把外部报告的L1判定归为自己的审核。真人确认、生产供给、联调、上线和原型均没有在本轮执行；D1–D6未确认、Q1–Q8 OPEN。

## 9. 独立Reviewer F1/F2定点修订

- 报告身份：独立Reviewer D1–D7完成，首版L1、两项提醒、没有新增L0/L1阻塞，是实际所读报告的结论；修订后不自授L2。
- F1：仅在§3.2 Z3补明真实有效活动也可能充50赠0；零赠金是否构成可推荐权益归已有Q5内卡中台产品/活动供给方口径待核，不新增外部问题、门槛、功能或代拍编号。明确无资格、明确无赠金与资格未知但保留正数分别处理；新增V15测试条件/预期索引，不把未定口径写成已确定上线规则。
- F2：删除§5“不扩大交易职责”重复行；§1交易排除及§3.3推荐时/行动时不同、实际承接校验和不锁定承诺保留。其余两条非功能要求未改。
- 过程标记：§8补实际读取的R审来源路径，§10登记外部首版L1及本轮修订，仍保留用户业务审阅和独立复核未完成状态。
- 本次只Edit本编号v1.md及writer-manifest-v1.md；外部review-report-v1.md由主流程提供，Writer只读，不修改。此前“本目录仅两文件=true”是Reviewer报告复制前的真实校验历史，不应当作当前目录文件数。
- 上述Edit工具均实际返回写入成功。修订后再次实际运行 `python3 -I -B /Users/cuizhaoming1/Documents/trae_projects/realprd/hooks/check_prd_focus.py /Users/cuizhaoming1/Documents/trae_projects/realprd/docs/prd/PRD-2026-037/draft/v1.md --json`，返回 `findings: []`、`semantic_review_required: true`；候选0仍不代替独立语义复核。
- 本轮只读定点程序实际通过：完整章节、独立组合矩阵标题、三功能九分支未变；Z3含充50赠0、已有Q5确认对象、不擅设门槛与未定不宣称上线规则；V15区分无资格/无赠金/未知保留正数；§5重复行已删除，其他两条非功能要求保留；§1交易排除与§3.3推荐时/行动时区别、当时校验及不锁定承诺保留；R审来源、D1–D6与Q1–Q8 OPEN、真实报告读取记录均存在。Bash实际退出0，之后等待80秒才更新本清单。
- 本次修订后v1.md为41680字节、269行，SHA-256为 `f0f482eb70ea523ed3ead8795418168185306cdfdbc29d9021646c0c44e4b7b1`。§7数字及哈希保留各前轮真实校验历史，不冒充当前版本。
- F1/F2已按建议定点改文；修订后的独立Reviewer复核仍待主流程，不声称L2通过，不关闭Q5或其他既有待核项。未新增模型、Skill/Agent嵌套、外部问题、功能或写入路径。
