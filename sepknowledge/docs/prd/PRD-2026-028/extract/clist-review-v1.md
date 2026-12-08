# PRD-2026-028 extract 清单独立审核报告 v1

> 审核对象：`docs/prd/PRD-2026-028/extract/v1.md`
> 审核人：sep-extract-reviewer（独立上下文，三阶段隔离：①只看结论骨架独立判 + 独立代码查证 → ②对照 gap-evidence 找分歧 → ③回上游原始材料闭环）
> 代码基线：`~/jd-repos/jd-sep`（工作区 HEAD=b04f3f2472，origin/release=bb38ad7f 2026-10-12，两基线关键文件已 diff 核对无实质差异）、`~/jd-repos/fin-point-mall`（工作区 HEAD=216945b6 2026-06-16，origin/release=d0e73778 2026-10-14，关键文件已 diff 核对：guid/超时/Saga 补偿/MQ 配置/状态枚举均无实质变化，仅发票、成本分摊、sourceCode 等无关改动）。
> 日期：2026-10-23。

---

## 阶段1 独立判定表（读主流程依据与 gap-evidence 前落盘）

只读了 v1.md 需求点/改动点的结论骨架（标题、what/who 摘要、gap 判定档位结论、代拍决策结论），依据栏仅扫过未采信；gap-evidence-v1.md 在本表落盘后才读。独立查证命令级留痕见文末 [读取清单]。

| 需求点 | 我判类型 | 我独立查后判的gap档 | 我判边界该怎么圈 | 我核代拍依据成不成立 | 有无越界/破边界 |
|--------|---------|-------------------|----------------|-------------------|---------------|
| R1 接下单成功消息定终态 | 状态流转类+集成overlay | **要改底层，成立**。jd-sep web-mq 全部 20 个消费 listener + fin-pm 9 个 listener 独立数尽：订单类只有完成/取消/出库/退款/对账五类**履约态**消息（zgyd_ODC_COMPLETE_v2 等），无任何"下单创建结果"消费；"用户中心消息"（sep_customer）只维护店铺-用户关系表，无单号无 guid，不可复用判断正确 | 只消费不改造通用下单侧（外部项目） | D2 全量订阅+按状态幂等忽略：成立——既有 ErpOrderCompleteConsumeHandler/ErpOrderCompleteListener 就是"全量订阅+sendPay 71 位渠道过滤+状态已终态幂等跳过"模式，有真实代码先例 | 无 |
| R2 接下单失败消息回滚 | 状态流转类+集成overlay | **要改底层，成立**。同上无现成消费；回滚链路有底座（老链路超时策略的失败分支：置失败→建回滚任务→回滚缓存库存→置待回滚，JdErpExchangeTimeoutStrategy 独立读全；fin-pm Saga cancel 全链独立读全） | 依赖外部改造排期，分两步上线是自然切分 | 与成功消息互斥、先到为准不翻转：成立，防双向资损 | 无 |
| R3 挂起态+兜底 | 状态流转类 | **要改底层，成立，但有两个主流程没写透的点**（见下） | 新增状态语义两链路同步改，行为一致 | 部分成立、部分有漏洞（F1/F2 两条严重-一般级 finding 的根源） | 无 |
| R4 存量悬挂单 | bug overlay | 流程处置无代码改动 | 不自动翻状态 | 成立（见 D4） | 无 |

**阶段1 独立查证中形成的、与主流程结论有出入的判定（先落盘）**：

1. **超时任务的真实节奏与 v1 声明不符（重要）**：EXCHANGE_TIMEOUT(type=32) 任务 `initDelayMinutes=0`，且插入后 `dispatchTask` 立即执行（AbstractTaskWorker.doWorker 扫 WAIT 状态任务无延迟窗口；ExchangeServiceImpl.insertExchangeTimeoutTask 末尾直接 dispatch）。即**现状"超时任务"不是慢兜底，是下单当刻就跑的立即反查**，之后靠 xxl-job 周期重扫+失败重试（failCount=4 上限）滚动收口。v1/R3/C4 把它当"24h 后才动的第二道兜底"来描述协同，时序模型错了：**消息通道与超时任务是同时起跑的，不是消息先跑 24h、任务后才跑**。协同问题不是"消息先到、任务后到会不会重复处理"，而是"任务先到判败回滚了、成功消息后到怎么办"——v1 的互斥告警条款（先到为准不翻转）其实覆盖了这个方向，但"先到为准"在任务侧判败回滚后收到成功消息的场景=用户钱已退、京东内单已建成，这是**双向资损最重的场景**，v1 只给了"告警人工"，没像 R2 对已成功单那样区分"未履约可冲正/已履约不可动"的分层处置。判：**一般偏严重**——不是没写，是时序模型与分层处置都不够，draft 阶段会带着错误模型走。
2. **ExchangeTimeoutTaskHandler 只处理「兑换中」的单（checkState 硬断言）**：若挂起态做成**新状态值**，现有超时任务对挂起单直接抛异常跳过——**第二道兜底静默失效**，且这不是显式配置而是 Preconditions 隐式行为。v1 [研发]问题5 只写了"需确认改造后仍成立"，方向对但没点破"做成新状态值=兜底必失效，必须同步改超时任务的状态断言或用复用兑换中+子标记方案"。这直接抬高 C4 的重要性：C4 不是"复用为主"的改造，是**挂起态选型的硬约束**（选新状态值→C4 从改造变必改）。判：**一般**（v1 已把选型列为 design 必答项，但约束没写全，design 可能选错）。
3. **guid 对回锚点错误但结论碰巧成立**：GE-1-7 老链路引 `JdSubmitOrderServiceImpl:127`——该类调用处已注释停用（两处 `//jdSubmitOrderService.createErpOrder`），活跃链路是 `JdPaasSubmitOrderServiceImpl:731` `orderItemParam.setOrderGuid(exchange.getUuid())`，同一语义（uuid 作下单唯一标识，注释明言"下完单后反查订单号防重"）。fin-pm 侧 `JdPassSubmitOrderGatewayImpl:623/636` requestId→orderGuid，requestId 在老数据同步场景=uuid（SyncDataHandler:403），新单入口 requestId=API 请求号（非 uuid，但同样落 FinExchangeOrder.requestId 可查）。结论：**guid=兑换单请求唯一标识、两链路一致可对回——成立**；但"消息里通用下单侧回传的 guid 是不是原样回传我方传的 orderGuid"仍属 PDF 未到的 [研发] 待核项，v1 已列，正确。
4. **按 guid 反查兑换单的底座两仓均现成**：老链路 DB 层 `where uuid=#{uuid}`（ExchangeMapper.xml:232）不依赖 ES 同步；fin-pm `findExchangeOrderIdByShopIdAndRequestId`。**要改底层**的重心确在消息消费新增，不在反查——R3"复用反查"的档内细分正确。
5. **伊藤自查**：ExchangeTimeoutStrategyEnum 全枚举=SKU(1)/JDHEALTH(25)/JDREAD(26)/JD_PAY_COUPON(28)/PLUS_COOPERATOR(29)，无 GIFT——伊藤不走通用下单超时策略，"已自查不影响伊藤"独立复核成立（与 027 审核结论互证）。
6. **新鲜度声明自身有 bug**：v1 头部声称"jd-sep HEAD=origin/release (b04f3f2472)"——实测 origin/release=bb38ad7f(2026-10-12)，b04f3f2472 是本地 HEAD（2026-07-23，落后 release 3 个月）。我 diff 了所有关键文件（MQ 配置/超时策略/状态枚举/Saga/worker）：release 侧仅发票、成本分摊、sourceCode 等无关改动，**全部判定不受影响**；但声明把"工作区 HEAD"误写成"origin/release"，且 jd-sep 工作区 3 个月未拉 release。判：**一般**（结论未受损，但基线声明不实+环境漂移，下轮 extract 必须先 `git fetch`+对齐 release 再取证）。

## 阶段2 对照表（读 v1 依据层 + gap-evidence-v1.md 后填）

> 覆盖点名：v1 对我阶段1 判的六点，写了①的"保留超时任务作第二道兜底"但时序模型错误（写了协同、写错了节奏）；②写了半句（"天然跳过已定态单，需确认改造后仍成立"，漏了"新状态值=兜底对挂起单失效"这一半）；③未写锚点停用问题（GE-1-7 引停用类）；④写了（R3/GE-1-4/1-6，档内细分与我的独立判定一致）；⑤写了（GE-1-3 注，我独立复核成立）；⑥未写（新鲜度声明 bug）。

| 需求点/维度 | 主流程判/我判 | 主流程依据 vs 我核的 | 分歧? | 以谁为准+处置 |
|-------------|-------------|---------------------|-------|-------------|
| R1 档位 | 要改底层 / 要改底层 | GE-2-1/2-2 topic 清单与我独立数尽的一致；GE-2-3 用户中心消息不可复用判定与我读 UserBehaviorConsumeHandler 一致（只写 customer 表） | 无分歧 | 通过 |
| R2 档位 | 要改底层 / 要改底层 | GE-1-2/1-4 回滚链底座与我读 JdErpExchangeTimeoutStrategy 失败分支一致 | 无分歧 | 通过 |
| R3 档位 | 要改底层 / 要改底层（附两个没写透的点） | GE-1-2"停在兑换中+超时任务"现状描述准确；但对超时任务节奏（initDelay=0 立即执行）与 checkState 只认兑换中的隐式失效风险，v1 均未触及 | **有分歧**（补充性：主流程没写错，是没写全） | 以我为准，F1/F2 进回修 |
| R3/GE-1-7 guid | guid=uuid/requestId 一致 / 结论一致但老链路证据锚点引停用类 | GE-1-7 引 JdSubmitOrderServiceImpl:127（停用类），活跃链路 JdPaasSubmitOrderServiceImpl:731 同语义 | 小分歧（锚点错、结论对） | 结论以双方一致为准；锚点勘误进 gap-evidence v2 |
| GE-3 状态枚举 | 两仓均无待确认态 / 同（9 态全枚举逐个核对，两仓同构） | 一致 | 无 | 通过 |
| C4 档位 | "改造（复用为主）" / **选新状态值时是必改** | 主流程低估了 checkState 硬断言的联动影响 | 有分歧 | F2，进回修：C4 必须升格为挂起态选型的联动硬约束写明 |
| 新鲜度 | 声称 HEAD=origin/release / 实际不一致但关键文件已 diff 无实质影响 | — | 有分歧 | F6，声明勘误+环境对齐 |

## 阶段3 上游材料闭环表（读 original-input.md + solution.md 后填；本 PRD 无 answers.md）

| 上游诉求（来源：原文/solution） | 清单对应需求点 | 落点? | 处置 |
|--------------------------------|--------------|-------|------|
| "通下异常时下单不知道结果，无法正常处置"（原文第一轮） | R3 挂起态+消息定终态 | ✅ | — |
| "接订单下单消息，有消息=最终成功"（原文） | R1 | ✅ | — |
| "通用下单改造发失败异常消息（标识下单来源/guid/pin），接这两个消息"（原文） | R2 | ✅ | — |
| "什么时候接"（原文要我决策） | solution 决策一 → R1/R2/R3 全量订阅+分两步上线 | ✅ | — |
| "接了之后怎么做"（原文要我决策） | solution 决策二 矩阵 → R1/R2 acceptance + C5 幂等互斥 | ✅ | — |
| "接口文档见附件 pdf"（原文） | R1 ambiguity① + [研发]1 + 迭代待办 | ✅ | 落为待 PDF 核对，不阻塞，正确 |
| "正常来说接第一个就可以了"（原文初案） | R2 contradiction 显式留痕修正 | ✅ | PM 初案与代拍分歧已留痕+否决路径（D1 代拍"若 PM 坚持请指出"），处理规范 |

**上游 7 项诉求全部有落点，漏需求点 0。**

---

## D1 准确性（gap 判定档独立复核）

**结论：4 条档位判定全部 Match，0 Mismatch，0 漏现成能力。1 条证据锚点错误（不改变结论）+1 条基线声明错误。**

- **R1/R2/R3"要改底层"独立复核全部成立**。★深查铁律执行留痕：两仓消费 listener 完整清单逐个数过（jd-sep spring-config-jmq.xml 主+saas 两份 profile 全部 20 个 listener、fin-pm 9 个），反查"有没有命名不直觉但能干下单结果确认的现成消费"——最接近的三个候选全部排除：①`zgyd_ODC_COMPLETE_v2`（订单完成消息）按 businessOrderId 反查置 PRODUCE_SUCCESS，是**履约完成**语义不是提单结果语义（且要求单上已有订单号——通信异常单恰恰没有）；②`sep_customer`（用户中心）无单号、只写 customer 统计表；③`sep_data_sync`/binLake 是本域数据同步。结论：无现成能力，"要改底层"不是错标。
- **R3 档内细分准确**：反查能力（老 DB 层 uuid 查询/fin-pm requestId 查询/两链路 getOrderId 订单反查）确实现成，"复用反查+新增消息消费"的档内拆分与我独立判定一致。
- **GE-1-7 锚点错误**（F4）：引用了已停用的 JdSubmitOrderServiceImpl（调用处两处注释停用），活跃链路 JdPaasSubmitOrderServiceImpl:731 同语义——结论碰巧成立，但证据链锚点必须勘误，否则 draft/design 阶段照锚点读停用代码。
- **新鲜度声明 bug**（F6）：声称 HEAD=origin/release，实测不符；我已代为 diff 关键文件确认无实质影响（差异仅为发票、京豆成本分摊、sourceCode 三处无关改动），**本轮所有档位判定在新旧两个基线上均成立**。但声明不实本身是 finding。

## D2 完整性（需求点全不全）

**结论：上游闭环漏需求点 0。但集成 overlay 判据（INT1-5）与 bug overlay 判据有两处未落点，1 严重 1 一般。**

- **[严重 F1] 乱序/时序场景没写全，且兜底协同的时序模型错误**。INT4（回调乱序）在 v1 的落点只有"成功/失败消息互斥、先到为准"——这只覆盖了**两条消息之间**的乱序，没覆盖**消息与超时任务之间**的乱序。独立查证的事实：超时任务 initDelay=0 立即反查、failCount=4 周期重试滚动执行，**任务与消息是同时起跑的竞争者**。真实漏场景：任务反查先成功判败→回滚积分库存→成功消息后到。此场景下 v1 矩阵"下单成功×已失败/已回滚=告警人工"有落点，但**这正是双向资损最重的格子（分已退、单已建成、货可能照发）**，v1 对它的处置力度与"下单失败×已成功未履约"（走既有取消模式+告警观察）明显不对称——前者的京东内单是**活单**（会继续履约发货），后者只退分不动单。正确的不对称方向应该反过来：成功消息×已回滚的处置优先级更高（要考虑通知通用下单侧取消内单或人工冲正，否则钱货双失）。v1 把两个格子都压缩成"告警人工"，**把资损方向最重的场景做轻了**。判 INT4 未达标：**严重**（资损方向取舍，进 D4 联动）。
- **[一般 F2] 挂起态选型的硬约束没写透**。ExchangeTimeoutTaskHandler 的 checkState 只认「兑换中」：选"新状态值"方案=现有超时任务对挂起单抛 Preconditions 异常跳过，**第二道兜底静默失效**；选"复用兑换中+子标记"方案=兜底继续工作但所有既有"只处理兑换中"的消费者（订单完成/取消/出库消息 handler 均有 WAIT_PRODUCE 前置判断）都会把挂起单当普通兑换中单处理，可能与消息通道竞争。两个方向各有连锁反应，v1 [研发]问题4/5 摸到了边但没把这个硬约束写全（"天然防重"只对了一半——天然防重的同时也天然把挂起单当正常单，订单完成消息来了会直接把挂起单置成功，绕过消息×状态矩阵）。判：**一般**，必须作为 design 的必答输入写明。
- **消息消费端自身失败**（INT2 关联）：现有 listener 模式=业务异常丢弃/系统异常抛出重试（两仓 ErpOrderComplete 实读），v1 未写消费端重试语义——但有真实代码先例可对齐（同模式复制），判**提醒**（F5），draft 引用既有模式即可。
- **查询/对账下游影响**：[研发]问题4 提到"影响状态机、查询、对账下游"一句带过；挂起态对**客服查询/运营导出**的展示口径（代拍已定"处理中"用户侧可见性，但客服侧看到的原始状态值是什么没定）。判**提醒**（F5 合并），draft 阶段补客服侧口径一句。
- **存量处置（bug overlay 第 5 条）**：R4 已落点且给了否决路径，成立。
- **消息重复投递**：C5 幂等键已落点，成立。
- **消费吞吐**：[研发]问题3 已列（大促量级全量消息幂等忽略成本），成立。

## D3 反作弊（达标最偷懒解法堵没堵）

**结论：1 一般。**

- **"只挂起、无兜底"的偷懒解没堵死但有覆盖**：R3 明确"保留超时任务作第二道兜底"+24h 告警，堵住了。
- **"只消费不处置"没堵死但有覆盖**：R1/R2 acceptance 都写了处置动作（置成功走履约/回滚置失败），堵住了。
- **[一般] "接了消息但幂等靠数据库自然幂等"的偷懒空间**：C5 写了"guid+消息类型幂等键"，但没写幂等键的实现要求（独立消费表/状态原子更新/分布式锁三选一属 design 范畴）。现状既有 handler 的幂等=状态前置判断（checkState/WAIT_PRODUCE 判断），在"消息先到、任务未跑"的窗口内可能重入。判**一般**偏提醒——v1 已把幂等列为 C5 独立改动点+design 必答，实质闭环，验收标准句可加"同一消息重复投递 N 次只处置一次"的可判定断言（F3）。
- **"全量订阅但只对挂起单生效"的偷懒解**（订阅了但不建处置矩阵，全量告警人工）：v1 的消息×状态矩阵 8 格全写（solution 决策二），堵住了。

## D4 取舍（需求点间冲突保谁）

**结论：1 严重（与 D2 F1 同源）。**

- **成功消息 vs 失败消息互斥**：v1 定了"先到为准、后到告警不翻转"——规则本身明确，通过。
- **[严重 F1·D4 侧] 消息 vs 超时任务的竞争取舍没定资损优先级**。现状超时任务无订单号=判败+回滚，这是**生产在跑的行为**；新方案挂起态若不改造超时任务，任务会在消息到达前把单判败回滚。v1 的 C4 写"先到先定态"，但**没写"任务判败回滚后成功消息才到"这个格子谁赢**——按"先到为准"字面逻辑=任务赢（分已退单已建成，活单还可能发货=钱货双失）；按资损第一原则=应重新审视（此时京东内单是活单，退分是既成事实，正确动作是冲正回补积分或通知取消内单，不是"告警人工"了事）。**涉资损取舍没定优先级=严重**（skill D4 判据明文）。处置：v2 必须在矩阵里显式加"任务已判败回滚 × 后到成功消息"格子的分层处置（对齐 R2 对已成功单的分层：未履约→可冲正操作+告警；已履约→告警人工不动），并在 C4 写明"超时任务对挂起单的定态动作必须与消息通道互斥"。
- **已成功已履约不自动回滚**：v1 定了"避免货已发又退分反向资损"，方向正确（保货不退分），通过。
- **R4 存量不自动翻**：依据（状态机回溯资损风险>收益）成立+有 [业务]1 验证量级+否决路径，通过。

## D5 越界（多做范围外 / 破 PM 授权边界）

**结论：通过，0 越界。**

- 通用下单侧改造（失败消息生产方）只列为外部依赖 [研发]2，未纳入本域改动点——正确。
- 现金退款边界未触碰；伊藤自查结论经 ExchangeTimeoutStrategyEnum 全枚举独立复核成立（无 GIFT 类型，伊藤不走通用下单链路）。
- PM 授权边界：solution.md 是 PM 明确授权的代拍（"你要做一个决策"），v1 对 PM 初案"只接第一个"的修正有显式留痕+否决路径（D1 代拍），不属破边界。
- "两条消息都接"超出 PM 初案但在授权决策范围内且留痕充分，通过。
- [提醒]：v1 正文含少量技术词（topic 值/类名场景出现在依据栏），extract 阶段依据栏引用 GE 编号属规范用法，未见 hook 硬闸可命中的正文违规（本报告实测 validate-prd-write.sh 对 clist-review 文件 exit 0 放行，对 v1.md 的 Check 正则未逐条复跑——v1 落盘已成事实且主流程 hook 已执行过，不重复执法）。

---

## Findings 汇总（按严重度排序）

| ID | 维度 | 严重度 | 需求点/位置 | Finding | 代码/KB 来源 |
|----|------|--------|-----------|---------|-------------|
| F1 | D2+D4 | **严重** | R3/C4/消息×状态矩阵 | 消息与超时任务的时序模型错误+资损最重格子处置过轻：超时任务 initDelay=0 立即反查、周期重试，与消息**同时起跑**竞争，不是"24h 后才动的第二道兜底"；"任务先判败回滚→成功消息后到"格子（分已退+京东内单活单可能照发=钱货双失）只写"告警人工"，处置力度低于"失败消息×已成功未履约"（可走既有取消模式），不对称方向反了；C4"先到先定态"未写任务判败后成功消息谁赢 | TaskTypeEnum.java:160（initDelayMinutes=0）、ExchangeTimeoutTaskHandler.java checkState、JdErpExchangeTimeoutStrategy.java:109-149（无单号判败+回滚全链）、AbstractTaskWorker.java:87-89 |
| F2 | D1→D2 | 一般 | R3/C4 + [研发]问题4/5 | 挂起态选型硬约束没写透：checkState 只认「兑换中」→选新状态值=超时兜底对挂起单静默失效（必改 C4）；选复用兑换中+子标记=既有订单消息 handler（完成/取消/出库均有 WAIT_PRODUCE 前置判断）会把挂起单当正常单处理，订单完成消息可直接置成功绕过消息矩阵——两个方向都有连锁反应，v1 只写"需确认改造后仍成立"半句 | ExchangeTimeoutTaskHandler.java:35、ErpOrderHandler.java doOrderComplete/doOrderCancelMsg/doPopOutStorage 前置判断 |
| F3 | D3 | 一般 | C5/R1 acceptance | 幂等验收缺可判定断言：写了幂等键设计，acceptance 没写"同一消息重复投递多次只处置一次"的可验证句 | solution 决策二配套、既有 handler 状态幂等模式（ErpOrderHandler.java:169-174） |
| F4 | D1 | 一般 | GE-1-7 | 老链路证据锚点引已停用类 JdSubmitOrderServiceImpl:127，活跃链路是 JdPaasSubmitOrderServiceImpl:731（同语义 setOrderGuid(exchange.getUuid())）——结论成立、锚点错，须勘误防 draft/design 照锚读停用代码 | JdSubmitOrderServiceImpl.java:127 vs JdPaasSubmitOrderServiceImpl.java:731、ExchangeCreateOrderHorzService.java:207（停用注释） |
| F5 | D2 | 提醒 | R1/C1 | 消费端自身失败重试语义未写（业务异常丢弃/系统异常抛出重试的既有模式）+客服侧对挂起态的查询展示口径未定 | ErpOrderCompleteListener.java:44-51（既有模式）、[研发]问题4 |
| F6 | D0.5 | 一般 | v1 头部新鲜度声明 | 声称"jd-sep HEAD=origin/release b04f3f2472"不实：origin/release=bb38ad7f(2026-10-12)，b04f3f2472 是本地 HEAD(2026-07-23)。已代查关键文件 diff 无实质影响（仅发票/成本分摊/sourceCode 无关改动），本轮判定两基线均成立；但声明须勘误，下轮取证前必须 fetch+对齐 release | git log origin/release、git diff HEAD origin/release 关键文件 |

**严重 1 项（F1）。** F1 不是"漏写一条规则"而是"时序模型错+资损格子处置力度反了"——带着它进 design 会在错误模型上做方案设计，必须回修。F2-F4/F6 建议随回修一并落实（同属 v2 增量）。

## Summary

- 需求点数：清单 4 / 我核出应有 4（漏需求点 0）
- D1 判定档：Match 4 / Mismatch 0 / 漏现成能力 0（锚点错误 1、基线声明错误 1，均不改变档位结论）
- D2 遗漏：漏需求点 0 / 未落判定 0 / INT4 乱序-任务竞争场景缺 1（严重 F1）
- D3 反作弊未堵：0 严重 / 1 一般（幂等可判定断言）
- D4 取舍未标：1（资损格子处置力度，=F1）
- D5 越界/破边界：0
- 阶段2 分歧：主流程漏判 2（超时任务节奏/挂起选型硬约束）/ 判定档分歧 0
- 阶段3 上游闭环：上游诉求 7 / 清单有落点 7 / 漏需求点 0
- **Verdict: 有严重需回修（1 项 F1）**
- 回修项（严重，交 extract）：F1 —— v2 必须做三件事：①C4/R3 的协同模型改为"消息与超时任务同时起跑、互斥定态"，删除"24h 才动"的时序描述；②消息×状态矩阵补"任务已判败回滚×后到成功消息"格子的分层处置（未履约→冲正回补/通知取消内单+告警；已履约→告警人工不动单），对齐资损第一；③把 F2 的选型硬约束（新状态值=超时任务必改；复用兑换中=防既有消息 handler 绕过矩阵）写成 design 必答输入。F3/F4/F5/F6 一并随 v2 落实。
- 修完出 v2 后重审，只查增量。

---

[读取清单]
- `docs/prd/PRD-2026-028/extract/v1.md` — 审核对象（阶段1 只读结论骨架，阶段2 读依据层）
- `docs/prd/PRD-2026-028/extract/original-input.md` — 上游闭环基准（阶段3）
- `docs/prd/PRD-2026-028/solution.md` — PM 授权代拍方案（D5 授权边界、阶段3 上游）
- `docs/prd/PRD-2026-028/process/gap-evidence-v1.md` — 阶段2 对照（GE-1~GE-3）
- `~/jd-repos/jd-sep`（HEAD b04f3f2472 + origin/release bb38ad7f 双基线 diff 核对）：
  - `jd-sep-web-mq/src/main/resources/spring-config-jmq.xml` + `spring-config-jmq-saas.xml` + `application-jingdui.properties` — 全部消费 listener/topic 清单（D1 深查：无下单结果消费；zgyd_ODC_COMPLETE_v2=履约完成语义）
  - `ErpOrderCompleteConsumeHandler.java` / `ErpOrderHandler.java`（doOrderComplete/doOrderCancelMsg/doPopOutStorage/orderCancelCore/orderCompleteCore）— 履约消息处置矩阵、WAIT_PRODUCE 前置判断、状态幂等跳过先例、sendPay 71 位渠道过滤（F2 证据）
  - `UserBehaviorConsumeHandler.java` — sep_customer 用户中心消息只写 customer 表（GE-2-3 独立复核）
  - `ExchangeWareStandardServiceImpl.java` 411-443/755-786 — 通信异常分支：isNotExchangeTimeOut 判定（仅 3034 走超时处理）、exchangeTimeOutProcess 不回滚、记拖欠积分表、插超时任务
  - `ExchangeServiceImpl.java` 1553-1564 insertExchangeTimeoutTask — 任务插入后立即 dispatchTask（F1 时序证据）
  - `TaskTypeEnum.java:160` EXCHANGE_TIMEOUT(32,...,4,0) — **initDelayMinutes=0 + failCount=4**（F1 核心证据）
  - `AbstractTaskWorker.java` 79-115 — initDelay=0 时无延迟窗口直接扫；TaskEventProcessor.java — 失败 failTimes+1 回 WAIT 滚动重试至 FAIL_TO_MAX
  - `ExchangeTimeoutTaskHandler.java:35` — checkState 只认 WAIT_PRODUCE（F2 核心证据）
  - `JdErpExchangeTimeoutStrategy.java` 全文 — 有单号只补记不改状态；无单号判败+回滚积分/缓存库存/限购+置待回滚全链（F1 资损格子证据）
  - `JdPaasSubmitOrderServiceImpl.java:731` — 活跃链路 setOrderGuid(exchange.getUuid())（F4 勘误锚点）；`:160-195` 超时原样上抛复核 GE-1-1
  - `JdSubmitOrderServiceImpl.java:127` — 已停用类同语义（F4）
  - `ExchangeCreateOrderHorzService.java:207` / `ExchangeCreateOrderExtStandardHorzService.java:223` — 停用注释证据
  - `ProduceStatusEnum.java` 全枚举 — 9 态无待确认态（GE-3-1 复核）
  - `ExchangeMapperWrapper.java:567-573` + `ExchangeMapper.xml:232` — 按 businessOrderId 走纯 ES / 按 uuid 走 DB 的查询通道差异（guid 对回底座）
  - `DealExchangeResultHandler.java` — 处理兑换结果任务同样只认 WAIT_PRODUCE（F2 旁证）
- `~/jd-repos/fin-point-mall`（HEAD 216945b6 + origin/release d0e73778 双基线 diff 核对，关键文件无实质差异）：
  - `spring-config-jmq.xml` + `profile/jmq.properties` — 9 listener 全清单（D1 深查）
  - `ExchangeOrderStatus.java` — 9 态同构（GE-3-2 复核）
  - `ERPOrderHandlerImpl.java` 95-202 — sendRights 超时→INVOKE_SERVICE_EXCEPTION→success=false→Saga 补偿；compensateRights 反查重试至上限（isMaxRetryTimes）、isErpFailed 配置化明确失败码
  - `JdPassSubmitOrderGatewayImpl.java` 152-178/623-636 — 超时转 BizException、requestId→orderGuid（GE-1-5/1-7 复核）
  - `CreateExchangeOrderActionImpl.java` 100-130/193/201 — 补偿置 PRODUCE_FAILED、正向创建置 WAIT_PRODUCE
  - `SubmitSagaContextHelper.java` skipCompensate — 反查有单号则跳过补偿链
  - `ExchangeOrderRepositoryImpl.java` 235-260 — updateExchangeOrderFailed 幂等（已失败跳过）
  - `SyncDataHandler.java:395-403` — 老数据同步 requestId=exchange.uuid（guid 同空间证据）
  - `ExchangeOrderCommandApiImpl.java` 150-165 — 新单入口 requestId=API 请求号
  - `ErpOrderCompleteListener.java` 37-81 — 业务异常丢弃/系统异常重试既有模式（F5 证据）
  - `DuccGatewayImpl.java:457-465` — isErpFailed 明确失败码集合配置
- 知识库/参照：
  - `domains/finance/skills/sep-extract-reviewer/SKILL.md` — 三阶段协议+五维判据+输出格式（本次执行依据）
  - `common/knowledge/backend-logic-checklists.md` 第三节集成 INT1-5 / 第五节 bug overlay — D2 判据基准
  - `common/hooks/validate-prd-write.sh` L29-39 — review 报告不匹配 PRD 正文 pattern、hook 放行实测
  - `docs/prd/PRD-2026-027/extract/clist-review-v1.md` — 报告格式与伊藤/JdSubmitOrderServiceImpl 停用结论互证
