# PROGRESS — 第四件·需求类型→专属对照表全覆盖（2026-08-12，本轮）

**开工回执**
- 目标：治 completeness「纯后端整体空跳过」漏审——纯后端功能点按类型走替代清单（新 I 维）。守宪法（不开第5主类，只加 overlay/因子/对照表）。
- 改动顺序：B 新建 backend-logic-checklists.md（5类节+四段式+F诚实不建段）→ A completeness 加 I 维（L70空跳过改路由）→ C 补 INT(域)/T7(generic)因子+factor-index登记 → D spines§二加bug/批处理/集成3行overlay+extract Step2.5路由+D7同步 → E 过拟合守卫写进 spines§零+对照表开篇 → CLAUDE.md 索引接线 → 真实样本验证+验收。
- 最大风险：又造玩具样本验收（第三件第一轮栽过）→ 做完必拿真实样本（历史回刷/纯bug/纯展示）验判据真能判对+不误杀，可派对抗 agent 独立核。
- 基线：bash tests/run-all.sh = 9 suites/0 failed。
- 地界：只动 plan 第四件点名文件——新建1个(backend-logic-checklists.md)+改 completeness-checker/SKILL.md、requirement-type-spines.md、sep-extract-pipeline/SKILL.md、sep-prd-reviewer/SKILL.md、factor-index.md、thinking-factors.md(域INT)、thinking-factors-generic.md(T7)、CLAUDE.md+PROGRESS。不新增任何 hook 硬闸。

**进度**：[x]B [x]A [x]C [x]D [x]E [x]接线 [x]验收 —— **全部达标（2026-08-12 完成）**

**改动逐处记录**：
- B：新建 `common/knowledge/backend-logic-checklists.md`（四段式：§零怎么用+5类可勾判据节〔计算/批处理/集成/迁移回刷/bug〕+§六诚实不建〔算法概率/通知/文案合规/Kano不套表〕+§七来源）。
- A：completeness-checker/SKILL.md —— F 维 L70"纯后端跳过"改为"改走下方 I 维"；H 之后新增 **I 维 纯后端逻辑完整性**（触发=无页面变更；先判形态→走对照表对应节；★资损硬校验/★伊藤自查=阻塞、其余=WARN；诚实不建形态不硬套）。template.md 加 I 维输出表块 + Summary 加 backend_logic 计数。
- C：thinking-factors-generic.md 加 **T7**（批处理漏跑/补偿/续跑/SLO，补 T6）+理想示例；thinking-factors.md(域)加 **INT1-5 集成/对接族**（对外幂等键/超时熔断/降级/回调验签去重/对账+★伊藤专项）+映射表行；factor-index.md 登记 T7 + 新增集成 INT 节。
- D：spines §二 overlay 表加 **bug/批处理/集成 三行形态 overlay**（+注明"形态overlay不进轴1枚举、多纯后端走I维、回刷=迁移overlay非逆向"，守 L242 铁律）；extract Step2.5 加"纯后端形态 overlay 路由"6条；sep-prd-reviewer D7 阶段1 加 overlay 判定 + 弱项 map 加 4 类 overlay 弱项行。
- E：spines §零 新增 **1.5 过拟合守卫**（先判有没有页面→有页面写走7帧/纯读走1-5-7帧/纯后端走I维；明列硬套会漏什么）；对照表 §零/§六本身即守卫落点。
- 接线：CLAUDE.md 引用索引加 backend-logic-checklists 一行（四处引用来源）。

**验收（全过）**：
- 明卷6条：①新文件+5类节✓ ②completeness接线grep=2✓ ③factor-index INT1/T7 grep=2✓ ④spines§二三行overlay在+L242铁律仍在✓ ⑤extract Step2.5+D7同步(grep 1/2)✓ ⑥run-all.sh 9 suites/0 failed 持平基线✓。相对路径链接(backend-logic-checklists/gate-design-principles)核对 OK；单测 validate-prd-write 12passed/0failed(本轮没动hook)。
- **真实样本对抗验证（核心，第三件教训——不用自造玩具样本）**：派 3 个独立 general-purpose agent 读真实历史语料判定：
  - ①`历史兑换记录回刷`(曾被误塞展示类) → 判**对**：迁移/回刷overlay+主类型展示聚合，第四节5条中4条强相关；误判成展示/逆向会全漏字段映射/对账阈值。
  - ②`bug-活动结束库存归还被清零`(纯bug) → 判**对无误报**：bug overlay，抓到旧机制会漏的"漏测分析"+"存量脏数据回刷(STK10 已清零库存要不要救)"；诚实提醒:样本是空模板,验的是判据相关性非填充实证。
  - ③`兑换优惠价格提示`(纯展示) → **正确放过不误杀**：过拟合守卫生效，"有页面"闸正确分流、不硬套后端5类清单/资损硬校验。agent 指出守卫对"页面可写but本需求只加展示"略含糊 → 已按其反馈补一句判据（看"本需求新增的动作"非"页面能不能写"，附该样本为例）。
- 三样本=判对(回刷/bug)+不误杀(展示)，判据经真实数据校准成立，非过拟合。

**地界**：只动 plan 第四件点名文件——新建1个(backend-logic-checklists.md)+改8个(completeness SKILL+template/spines/extract/prd-reviewer/factor-index/thinking-factors域/thinking-factors-generic)+CLAUDE.md+PROGRESS。未新增任何 hook 硬闸（守 gate-design-principles：形态判定是分流路由非质量硬闸）。

---

# PROGRESS — 第三件·重做（2026-08-12）：Check10 硬闸经真实数据证伪 → 删闸，四动作核对降为 F1.5 人工核

**为什么重做**：领导指"第一轮执行力度不够、重来一遍"。复盘发现第一轮最大短板=**用自造的玩具 fixture 验收**（顺着自己 grep 写的样本），没拿真实 PRD 验证。这轮补上，结论推翻了第一轮的 Check10 硬闸。

**真实数据怎么证伪 Check10（硬核实测）**：
- 拉 7 篇真实 PRD 原文（013/009-final/009/009-c/009-cold/010-iso/011）逐篇读 §3A，人工基准判定=**5 坏 2 好**（013/009-final 查看入口独立；其余 5 篇查看蹭设置弹窗任务列表）。
- 把第一轮的 Check10 喂这 7 篇实测：**判据B齿轮命中全 0，5 篇真实坏样本一个没抓到**——它只在我上一轮自造的玩具 fixture 上是绿的=**过拟合**（违准则7）。
- 派 2 个对抗 red-team agent 独立核，双方收敛同一结论：这病灶 **grep 抓不干净**——① 坏样本靠"同上/同任务列表/省略入口字段/改名"对字面 grep 隐形（009-c 写"入口：同任务列表"、009-cold 不写入口字段，全漏）；② "齿轮"token 反向误伤——做对的 013/009-final 都含齿轮且最多（在"现状痛点/明说不走齿轮"语境）。好坏真正差异是"独立管理视图 vs 贴回现有列表"=**设计质量判断**，正属 gate-design-principles 禁止硬闸那类。
- 领导拍板（真弹 AskUserQuestion 问、等答）：**删 Check10，只留 F1.5 人工核**。

**改了什么（在第一轮基础上）**：
- **删** hook Check10 整段逻辑（validate-prd-write.sh），换成一段注释说明"为何不硬闸"（实测教训）；bash -n OK，block_or_warn 仍供 Check9。
- **删** 3 个玩具 fixture（deliver-c10-*.md）+ 测试 Group 6（check10() 及 3 断言）——它们测的是已删的 Check10。单测回到 12 passed/0 failed。
- **改** F1.5（completeness SKILL.md + template.md）：判据 A-D 全部从"阻塞/grep 可判"降为**半自动人工核**（同 H2/H3）——Explore 解引用"同上"+ 语义判定，产出人工必核结论，不冒充自动判过。写进两条实测教训：判据B要解引用、别机械 grep 齿轮（会误杀好样本）。
- **订正**措辞：action-entry-path-matrix.md（判据表/§二加强判据/"为何不硬闸"全部改为人工核+真实教训，"14篇"改为实测口径 7篇5坏2好）、CLAUDE.md 索引 2 行、prototype.yaml、gate-design-principles.md（把"四动作矩阵"从正面样板移到**反面样板**——它是"看起来像客观结构、实则质量判断"的最隐蔽案例，附教训）。

**验收（全过）**：
- 明卷：两新文件在✓ / 三处接线在(completeness/prototype/CLAUDE各≥1)✓ / hook 无 Check10 残留逻辑(grep has_batch/gear_entry=0)✓ / bash -n OK✓ / 单测 12passed 0failed✓ / run-all 9 suites 0 failed 持平基线✓。
- **真实数据验证 F1.5 判据有效（核心，第一轮缺的）**：派 2 个独立 agent 按 F1.5 新规则核真实两篇——009(坏)判"查看未独立+C不分步+D漏SKU，不合格"✓判对；009-final(好)判"查看独立、合格"且正确识别 3 处齿轮都是"明说不走齿轮"不算挂齿轮✓不误杀。两样都对=判据经真实数据校准成立。
- 对比第一轮：Check10 会把 009-final 误杀(含齿轮×3)、把 009 漏掉(判据B命中0)；F1.5 人工核两样都判对。

**地界**：本轮只动第一轮已碰的文件（hook/completeness SKILL+template/action-matrix/CLAUDE/prototype/gate-principles/tests/PROGRESS）+ 删 3 玩具 fixture。未新增文件、未碰其他。

---

# PROGRESS — 第三件·治「查看动作缺失」+沉淀「闸设计判据」（2026-08-04，第一轮 ⚠️ Check10 部分已被 08-12 重做修正，见上）

**开工回执**
- 目标：①沉淀元规则 `_meta/gate-design-principles.md`（硬闸只查客观结构部件、不查AI质量判断）；②建 `common/knowledge/action-entry-path-matrix.md` 四动作(建/查/改/撤)入口矩阵，每动作4条grep判据；③三处接线(completeness F1.5 / hook Check10 / prototype.yaml)。治14篇同坑：查看入口蹭创建齿轮、无查看分步路径、漏SKU列。
- 改动顺序：A元规则文件+CLAUDE.md索引+hook顶部注释 → B四动作矩阵 → C1 completeness F1.5(+template) → C2 hook Check10(只硬拦判据B客观部分) → C3 prototype.yaml → 补Check10测试断言 → 验收。
- 最大风险：Check10 若硬拦语义判据(C箭头数/D SKU列)会误杀纯展示→违元规则；故只硬拦判据B(入口串相等/含齿轮，纯grep)，C/D 留 completeness 软判；且仅"批量多动作"口径触发，纯展示/单动作豁免。
- 基线：`tests/test-validate-prd-write.sh` = 12 passed/0 failed；`tests/run-all.sh` = 9 suites/0 failed。
- 地界：只动 plan 点名文件——新建2个(_meta/gate-design-principles.md, common/knowledge/action-entry-path-matrix.md)+改4个(completeness-checker/SKILL.md, validate-prd-write.sh, prototype.yaml, 加测试断言)+CLAUDE.md索引；review追加 completeness-checker/template.md 一行输出行(已开头flag)。

**进度**：[x]A元规则 [x]B矩阵 [x]C1 completeness [x]C2 Check10 [x]C3 prototype.yaml [x]测试断言 [x]验收 —— **全部达标（2026-08-04 完成）**

**改动逐处记录**：
- A：新建 `_meta/gate-design-principles.md`（一条判据：硬闸只查客观结构部件、禁查AI质量判断+正反样板）；CLAUDE.md 引用索引加 2 行（四动作矩阵 + 闸设计判据）；hook 顶部注释加"新增硬闸前过 gate-design-principles"一段。
- B：新建 `common/knowledge/action-entry-path-matrix.md`（四段式：四动作×判据A-D 矩阵表 + 判据B加强判据 + CRUD/Nielsen 来源；每条判据带 grep 正则）。
- C1：completeness-checker/SKILL.md F1 后加 **F1.5 四动作入口核对**（先声明适用动作→逐动作查判据A-D，A/B阻塞·C/D WARNING，对齐 gate-design-principles）；template.md 加 F1.5 输出表块。
- C2：validate-prd-write.sh 加 **Check10**（触发门=批量创建+查看结果双token；只硬拦判据B两条纯grep项：B①查看入口串==创建入口串 / B②批量·查看入口挂齿轮·行内；用 block_or_warn；C/D 留 completeness 软判）。
- C3：prototype.yaml qualityGates 入口上下文页那条后加"四动作入口各自截真页"bullet。
- 测试：tests/test-validate-prd-write.sh 加 Group 6（3条Check10断言，新写 check10() 辅助函数——因 assert_exit 会把 fixture 真实路径当 CLAUDE_FILE_PATH 不匹配 deliver 正则）；未删/改任何原断言。

**验收**：明卷5条全过——1两文件存在+判据A-D带正则✓ / 2三处接线grep各≥1✓ / 3 bash -n OK+Check10用block_or_warn✓ / 4反例exit2·正例exit0✓ / 5单测15passed 0failed(基线12+新3)✓。回归 run-all.sh = 9 suites/0 failed 持平基线。暗卷3条：纯展示不硬套(exit0)✓ / 独立入口放过(exit0)✓ / 查看蹭齿轮判缺(exit2)✓ —— 抓得住病、一个不误杀。
- **地界复核**：仅动 plan 点名文件 + review 追加的 template.md（开头已flag）+ PROGRESS。新建2改4接线，tests/fixtures 加3个 deliver-c10-* 供断言复用。

---

# PROGRESS — 清两道无效闸 + 堵文件名绕过洞（2026-08-03，本轮）

**开工回执**
- 目标：删两道被实证绕过的假闸（el-* 真实渲染硬闸 + Stop hook Step4.5 提问执法），堵一个改文件名就绕过全部 deliver 检查的洞（final.md 正则放宽）。纯减法，不加任何闸。
- 改动顺序：①删 validate-prd-write.sh 行169-204 整段 el-* 硬闸 → ②改行118 正则 final\.md$ → [^/]*\.md$ → ③删 hooks.json Step4.5 段 → ④处理测试断言。
- 最大风险：删测试断言时误删非 el-* 断言（暗卷会查）→ 只删删闸后必 FAIL 的，PASS 的一律保留，删哪条记哪条（行号+原因）。
- 基线（改动前）：bash tests/test-validate-prd-write.sh = 14 passed / 0 failed。

**删除的测试断言记录**（验收5要求）：删 tests/test-validate-prd-write.sh 原 Group 5 三断言中的两条（原行162-181），因这两条直接测已删的 el-* 硬闸行为：
- 原行164-171「手写原型(el-=0)被 block (exit=2)」— el-* 闸删后手写不再被拦，此断言必挂，删。
- 原行173-181「block 理由点名手写/真实组件」— 无 block 即无该理由，必挂，删。
- 保留原行182-193「真实渲染原型(含 el-)放过 (exit=0)」— 删闸后仍 PASS，测的是 deliver §3A 正常放过（png存在+章节全），与 el-* 检测无关，改组标题后保留。
- 结果：14 passed → 12 passed / 0 failed / 0 skip。只减 2 条 el-* 断言，其余一条未动。

**改动逐处记录**：
- ①validate-prd-write.sh：删原行169-204 整段 el-* 真实渲染硬闸（含 proto_dirs/handwritten_html/el_hits/"无 html 仅 png"软告警），删后半成品硬闸 fi(行161段)直接接字段级软告警(现行169)，衔接完好，无注释假删。
- ②validate-prd-write.sh 行118：正则 `deliver/final\.md$` → `deliver/[^/]*\.md$`，deliver 目录下任意 .md 都走 §3A 检查（.reasoning.md 已在行18前置豁免）。
- ③hooks.json：删 Stop prompt 里整个 Step4.5 提问执法段 + 末尾"判定"里悬空的"+ Step4.5 提问执法结果"半句引用。**发现**：删后 `git diff HEAD -- hooks.json` 为空——HEAD 已提交版本本就无 Step4.5，会话前工作区的 Step4.5 是未提交的临时改动，删它=回到干净的 HEAD 版。
- 验收：1无el-*标识/2无AskUserQuestion/3 bash -n OK/4改名 final-v2.md 缺§3A 被拦 exit=2/5 测试 12passed 0failed，全过。

---

# PROGRESS — 原型交互完整性：单一真相源 + 三处强制引用（2026-07-29，本轮）

**目标**：建 `common/knowledge/interaction-path-matrix.md`（7必需帧+每帧可数判据），三处强制引用它（prototype-generate step6 / completeness F维 / prototype.yaml gates），反向验证抓出三个009缺帧。不碰任何原型图/html。

**顺序**：T1 建矩阵 → T2 三处引用 → T3 三份009 frame-audit（base/c/cold）。

**最大风险**：cold 的 02-dialog-with-batch-entry 画了批量入口按钮，"入口发起帧"判缺需站得住的判据——已定判据=「发起按钮须锚定在**真实渲染**帧」，三个009真实渲染帧仅00入口页、其上均无批量按钮，故三个统一判缺（cold 注明其示意弹窗部分覆盖但非真实渲染）。

**任务0自测**：四路径全在✓；三个009原型目录+§3A+三html+三引用点全读✓；F维8环操作链原文=completeness-checker SKILL.md L74-83✓。**基线 tests/run-all.sh = 9 suites, 0 failed**。

**进度**：[x]任务0 [x]T1 [x]T2 [x]T3 [x]终检 —— **全部达标（2026-07-29 完成）**

**验收结果**：
- 明卷4条全PASS：矩阵存在✓ / 三文件grep命中矩阵=3✓ / 矩阵含"入口发起"(4)+"确认后结果"(6)+http(3)✓ / 三份audit各含"缺"判定(8/8/9次)✓
- 硬指标1：三份audit均判"入口发起帧=缺"+"确认后结果帧=缺"，反作弊0命中(无一写成"在")✓
- 硬指标2：矩阵无软话(应尽量/尽可能等0命中)，判据行18处含grep/数图/命中/张数✓
- 回归：tests/run-all.sh = 9 suites / 0 failed = 持平基线✓
- 地界：仅改3处引用点+新建矩阵+3份audit+PROGRESS，未碰任何 docs/prototypes/ 图或html，未碰 tests/**

**改动清单**：
- 新建 `common/knowledge/interaction-path-matrix.md`（7帧矩阵+每帧可数判据+两必需帧加强判据+3来源链接）
- 引用点1 `prototype-generate/SKILL.md` L52 step6：逐帧对照矩阵，7帧点名
- 引用点2 `completeness-checker/SKILL.md` F维+F.4：强制引用矩阵，8环补入"确认后结果"帧
- 引用点3 `prototype.yaml` qualityGates 首条：逐帧对照矩阵，点名两必需帧
- 新建 `docs/analysis/009-frame-audit-{base,c,cold}.md`

---

# PROGRESS（上轮存档）— 治"入口靠猜"+"交互太薄"两机制病（2026-07-28）

**目标**：三份并行 PRD(PRD-2026-007*)同犯两错=机制系统病。①§3A 入口写错/没写；②§3A 交互只画填表+看列表，缺结果反馈/异常态/二次确认/空态。把两病灶在机制里堵死。让步序：机制拦得住错 > 快。

**任务0已核实（全对上预期）**：capability-graph 无"定时追加/库存任务"贯通线(exit1)；真入口组件 `StockTaskSetting.vue` 现场存在(GoodTable.vue 库存列齿轮触发 showStockTaskDia)；_menu-and-pages 只在"40+更多路由"顺带列 activityShopManage、无"设置库存任务"锚。真入口链=活动商品管理 /activityShopManage→列表"活动库存"列齿轮按钮→"设置库存任务"弹窗(任务列表+新增/删除)→"新增追加库存任务"子弹窗(追加时间/限购数量→确定→"追加库存任务成功")。

**顺序**：任务1(补锚→加闸,治入口)→任务2(补操作链核对+截图要求+hook告警,治交互薄)→各自反向验证红→绿→回归≥基线。

**基线(不可退)**：`bash tests/run-all.sh` = 9 suites / 164 passed / 0 failed / 0 skipped。

**风险**：①锚描述用业务语言不裸类名(knowledge-format)；②"操作链核对"须可数核对非判"够不够细"，否则退化主观；③hook §3A 检查只软告警(exit0不阻断)，不许改成硬拦。

**地界**：只改这5个文件——capability-graph.yaml / _menu-and-pages.md(shop-brand) / completeness-checker/SKILL.md / prototype-generate/SKILL.md / validate-prd-write.sh。其余只读，tests/** 碰都不许碰。

---

## ✅ 完成（2026-07-28）

**任务1（治"入口靠猜"）——先补锚再加闸：**
- **capability-graph.yaml** 补独立能力节点 `stock-append-task`（定时追加库存任务）：shape=消费写类、trigger=[request,config,job]、arch=[jd-sep]。shop 锚指真实页面（活动商品管理 /activityShopManage + 设置库存任务弹窗），后端指真实接口 `/activity/ware/inventory/job/{list,addJob,deleteJob}`，业务语言无裸类名（遵守 knowledge-format）。含 frontend_interaction 完整交互链槽。total_capabilities 33→34。**八闸校验 hard error=0**，未引入新 warning。
- **_menu-and-pages.md** 补 `## 活动商品管理 /activityShopManage` 页 + `### 设置库存任务` 入口锚（活动库存列齿轮→弹窗→新增/删除/空态/结果反馈），全 [from:代码] 现场核实。
- **completeness-checker** 加 **F1 入口锚校验维**：§3A 入口须能在 frontend-context grep 到真实页面，找不到=报"入口无真实锚"；与 capability-graph 贯通线交叉比对。

**任务2（治"交互太薄"）：**
- **completeness-checker** F 维加 **F.4 完整操作链核对**：数 §3A 是否覆盖 进入→填写→提交→结果反馈(成功N/失败M)→异常态→二次确认→操作结果→空态 8 环，缺哪列哪（可数核对非主观）。
- **prototype-generate** 截图要求补多状态：Phase 0 加"全状态清单"、Phase 1 路径A"多状态截图"、Phase 2 手写多状态覆盖、硬约束加"截图覆盖≥全状态清单"——不许只截 happy path。
- **validate-prd-write.sh** §3A 加软告警分支（exit0 不阻断）：通篇无"失败/异常/空态/确认/结果"任一→报"§3A 疑似交互太薄"。bash -n 语法 OK。

**硬指标全过：**
- **硬指标1（红→绿反向验证，均贴对话）**：
  - 任务2：薄§3A→`WARN: §3A 疑似交互太薄——通篇无「失败/异常/空态/确认/结果」任一`(exit0)；补全操作链→干净通过(exit0)。临时文件 PRD-TMP-REVTEST 已删。
  - 任务1：臆造入口`activityShopProduct`→报"入口无真实锚"(exit1)；真锚`activityShopManage`/`设置库存任务`→在 shop-brand/_menu-and-pages.md 查到、通过(exit0)。纯grep无临时文件。
- **硬指标2（三处机制新增且grep得到）**：capability-graph 有"定时追加"贯通线(grep命中13)；completeness 有"入口锚"(3)+"操作链"(2)；hook 有 has_opchain 新告警分支。
- **回归**：`tests/run-all.sh` = 9 suites / 164 passed / 0 failed / 0 skipped = 持平基线（2处skip字样是含Skip的通过断言）。

**地界复核**：本会话仅改 5 个允许文件 + PROGRESS + BLOCKED。tests/** 零触碰。反向验证临时文件用完即删。未新增 skill/hook/依赖。
# PROGRESS — AI 生成 PRD 每轮即时打分体系设计（2026-09-02，本轮）

**任务0核对**：已读 `quality-judge-rubric.md`、`metrics-spec.md`、`SKILL.md`；R1/R2/R3/R4 权重=0.30/0.25/0.25/0.20，L2≥85、L1=65-84、L0<65，与任务书一致。
**理解目标**：只产出 `docs/prd-score-design.md`，设计每轮生成后可即时判定放行/打回的 PRD 评分体系，通用于财经产品线。
**维度清单**：沿用 R1 来源标注、R2 字段覆盖、R3 业务语言、R4 风险闭环；新增 R5 结构完整性、R6 逻辑一致性、R7 约束-改造判别。
**最大风险**：当前仓库已有大量非本任务脏改，不能用全库 `git diff` 直接证明“只有 3 个允许文件”；本任务将只改允许文件，并在 `BLOCKED.md` 记录该验收口径风险。
**执行约束**：不改现有 rubric/scripts/tests，不接 judge 模型，不新增依赖；外部调研最多 12 源/90 分钟，所有结论必须留可复跑来源。
**任务1调研**：已查 12 个来源/未超 12 源：GitHub Copilot usage metrics API + LoC/example schema、Cursor Analytics/API、G-Eval arXiv、DeepEval GEval、CSHaitao survey、OpenAI evals/graders、Anthropic develop-tests、DeepSeek sitemap。
**调研结论**：acceptance 可按“accepted ÷ suggested/生成次数或行数”做工程代理；LLM-as-Judge 需明确 criteria/evaluation_steps/rubric、证据化扣分、平滑分而非只 pass/fail，并防 reward hacking/同模型自评偏袒。
**DeepSeek状态**：官方 sitemap 71 个 URL 中 `eval/evaluation/judge/grader/rubric/quality/benchmark` 命中 0，未找到可复用的官方 model-graded eval 口径，设计中仅作为“未验证/无有效方法”记录。
**任务2设计**：已新建 `docs/prd-score-design.md`；包含 R1-R7、权重、0/3/5 锚点、R7 判别步骤、每轮即时评输入/输出/阈值、防自评偏袒、与 `sep-prd-metrics` 衔接和 12 条调研来源。
**BLOCKED收口**：`BLOCKED.md` 已记录两类待裁决：既有脏工作区导致全库 diff 口径无法满足、实现接入不在本任务允许范围内；最终校验发现 `SKILL.md`/`metrics-spec.md` 当前也有非本任务 diff，已追加记录。
**最终校验**：设计文档自查 R1-R7=7维、权重合计100、阈值/invalid/R7/衔接均命中；允许文件为 `BLOCKED.md`、`PROGRESS.md`、`docs/prd-score-design.md`，另有 348 条既有非本任务 dirty 项。
**阻塞复核（2026-09-02）**：再次确认允许文件仍为 3 个，但全库仍有 348 条非本任务 dirty 项，且 `sep-prd-metrics/scripts` 与 `tests` 仍存在非本任务 diff；按任务书“其余全库只读/不碰脚本测试”，无法由本任务自行清理。
**进度**：[x]任务0核对 [x]任务1外部调研 [x]任务2设计文档 [x]BLOCKED/PROGRESS收口 [x]最终diff校验（有既有脏改待裁决）
