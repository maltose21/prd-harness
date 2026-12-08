# PRD-2026-028 extract 清单独立审核报告 v2（复审·只查增量）

> 审核对象：`docs/prd/PRD-2026-028/extract/v2.md`（全量快照）
> 审核人：sep-extract-reviewer。本轮为复审：只查 v1 报告（`clist-review-v1.md`）回修清单的逐条核销 + v2 新增内容（对抗复核吸收：GE-4-1~4-5、挂起态收缩、非超时缝隙）的独立验证 + 无新增严重问题扫描。
> 代码基线：同 v1 轮（jd-sep HEAD=b04f3f2472 / origin/release=bb38ad7f；fin-point-mall HEAD=216945b6 / origin/release=d0e73778；v1 轮已双基线 diff 关键文件无实质差异，本轮新查文件同属两基线未变范围）。
> 日期：2026-10-23。

---

## 增量核销表（clist-review-v1 回修清单 → v2 落实情况）

| ID | 回修项（v1 裁定） | v2 落实位置 | 核销判定 | 独立验证 |
|----|------------------|------------|---------|---------|
| F1-① | 协同模型改"消息与超时任务同时起跑、互斥定态"，删"24h 才动"时序描述 | v2 R3 "⚠️ 时序模型修正"段（L50-53）+ C4 + D5 代拍 | **✅ 核销** | 与我 v1 实证一致（initDelayMinutes=0+插入即 dispatch+周期重扫）。"24h"在 v2 仅存于兜底告警条款（超 24h 无确认→告警人工），语义正确（那是 SLA 兜底不是任务节奏），时序错误模型已清除。互斥三选型（原子更新/分布式锁/挂起位）列为 design 必答，正确 |
| F1-② | "任务先判败回滚×成功消息后到"格子按履约分层，力度高于"失败消息×已成功未履约" | v2 R3 协同规则第二条（L52）：未履约→冲正回补/通知取消内单（取成本低者）+告警留痕；已履约→不动单+人工。"此格子处置力度必须高于……资损方向决定不对称方向"显式写入 | **✅ 核销** | 分层方向与"未履约必须有一方落实、不能只告警"的产品约束（ambiguity 段）成立；冲正 vs 通知取消交 design 按外部能力定，产品层约束已钉死。与我 v1 裁定一致 |
| F1-③ | 写进 design 必答 | 🔧 待产研讨论四项必答输入（L107）：①挂起态选型②定态互斥实现③两链路消费架构④冲正路径设计 | **✅ 核销** | 四项覆盖 F1/F2 全部硬约束，[研发]4/5 与之对应 |
| F2 | 挂起态选型双方向硬约束成为 design 必答输入 | [研发]4（L97）：①新状态值→超时兜底对挂起单静默失效必改任务判定；②复用兑换中+子标记→既有订单消息 handler 会把挂起单当正常单（订单完成消息可直接置成功绕过矩阵）必加防绕过机制 | **✅ 核销** | 与我 v1 实证一致（ExchangeTimeoutTaskHandler.checkState 只认兑换中；ErpOrderHandler 三个 do* 均有状态前置判断）。GE-1-3c 证据落位准确 |
| F3 | C5/R1 acceptance 补"重复投递 N 次只处置一次"可判定断言 | R1 acceptance②（L27）+ C5（L80）+ R2 acceptance（L40） | **✅ 核销** | 断言可判定（同一消息重复投递 N 次只处置一次），R1/R2 双侧覆盖 |
| F4 | GE-1-7 锚点勘误为活跃链路 | gap-evidence GE-1-7：JdPaasSubmitOrderServiceImpl.java:731（活跃），停用类标注勘误说明+防 draft/design 照停用代码读；v2 R1 constraint 引用注明"锚点已勘误" | **✅ 核销** | 与我 v1 实证一致（JdSubmitOrderServiceImpl 调用处两处注释停用；活跃链路 L731 同语义）。R1 正文 [研发]1 同步改为"消息侧待核"口径，准确 |
| F5 | 消费端重试语义已列（draft 引用既有模式）；客服侧口径已列 draft 待办 | R1 ambiguity（L28）：对齐既有模式（业务异常丢弃/系统异常重试）→draft 阶段落一句；R3 constraint（L57）：客服侧展示口径 draft 阶段补一句 | **✅ 核销** | 既有模式与两仓 ErpOrderComplete listener 实现一致（业务异常 catch 丢弃/系统异常 throw 重试），draft 有明确引用锚 |
| F6 | 新鲜度声明勘误（双基线 diff 结论落头部） | v2 头部"新鲜度声明（v2 勘误版）"（L5）：如实写明 v1 误写、实际双基线、reviewer 已 diff 关键文件无实质影响、下轮先 fetch 对齐 | **✅ 核销** | gap-evidence 头部同步勘误（L4）。声明与我 v1 实测完全一致 |

**6/6 全部核销。** 处置对照表（gap-evidence §extract-reviewer 处置对照）与 v2 实际内容逐条对得上，无"表里写了正文没落实"的假核销。

## v2 新增内容独立验证（对抗复核吸收部分——v1 轮未覆盖、本轮必查）

| v2 新增 | 主张 | 我的独立验证 | 判定 |
|--------|------|-------------|------|
| GE-4-3 非超时缝隙修复进 R3/C3 | 老链路非超时类通信异常被吞→success=false→误判败置 PRODUCE_FAILED | **独立复核成立**。JdPaasSubmitOrderServiceImpl:174-180 实读：catch Throwable 只对 ClientTimeoutException 重抛，其余吞掉走 success=false；上层 createErpOrder 失败分支抛 ApiErrCodeException（非 3034 码）；ExchangeWareStandardServiceImpl.isNotExchangeTimeOut 只认 3034 → rollback+submitFailExchange 误判败。且**独立补强**：isMixedPay 判定（ExchangeCheckMixPayExtStandardHorzService:70-76）activityOrderType==ERP 恒 true → **全部老链路 ERP 单（不只混合支付子集）都走 createErpOrder 路径**，缝隙覆盖面=v2 C3 所述"老链路 JD 通道异常分支"全集，范围口径完整 | ✅ |
| GE-4-4 新链路已健壮（R3 只改老链路缝隙） | 新链路未知结果一律反查、isErpFailed 配置化明确失败 | 与我 v1 轮独立读证一致（ERPOrderHandlerImpl compensateRights 反查重试至上限、DuccGatewayImpl.isErpFailed 明确失败码集合直接补偿） | ✅ |
| GE-4-5 挂起态收缩（不新增状态值，复用兑换中） | WAIT_PRODUCE 已是"已提交结果未知"挂起语义 | 两链路枚举同构 9 值无待确认态、通信异常单停兑换中——收缩方向正确。**但发现精确化缺口 → 新 finding F7（见下）**：ERP 非零元单落库即「待支付」，通信异常时不在"兑换中"口径内 | ⚠️ 方向对、口径需收窄 |
| GE-4-1/4-2 listener 穷尽+僵尸代码 | 22 listener 清单、青绿专用不可复用、未注册 handler 不构成现成能力 | 与我 v1 轮独立数尽的 listener 清单一致（含 JdGreenOrderHandler、SepDataSync 等）；僵尸代码排除逻辑正确（未注册=不构成能力），R1 判定不受影响 | ✅ |
| D5/D6 代拍与 v1 资损裁定一致性 | D5=同时起跑互斥定态+24h 兜底保留；D6=资损最重格子分层处置 | 与我 v1 F1 回修裁定逐句对应，无方向性偏离 | ✅ |

## 新 finding（v2 引入的精确化缺口，非回修项）

**F7（一般·D2/D1）：ERP 非零元单的通信异常单停在「待支付」，不在"挂起语义=兑换中"口径内，也不在超时任务射程内——矩阵状态轴缺此格。**

独立取证链（本轮新查实）：

1. 老链路编排顺序：checkMixPay（ExchangeWareStandardServiceImpl:359）在 insertExchangeOrder（:371）**之前**；buildExchange 默认状态=兑换中（ExchangeBuildExtStandardHorzService:211）。
2. ExchangeCheckMixPayExtStandardHorzService:70-76：activityOrderType==ERP 时 isMixedPay 恒 true，非零元单在落库前被置 `WAIT_PAY(7)`——即 **ERP 非零元单落库即「待支付」**，通信异常发生时（createErpOrder 内超时）单上状态=待支付（下单成功后的 updateJdErpOrder 才会更新它，异常路径走不到）。
3. ExchangeTimeoutTaskHandler.checkState 只认 WAIT_PRODUCE → **现状超时兜底对待支付单本来就不生效**（GE-1-2"停在兑换中+超时任务兜底"的表述对 ERP 非零元单不成立——该证据只对零元单/非 ERP 通道成立）。
4. 新链路同构：ExchangeOrderRepositoryImpl.updateSendRightsSuccess:148-150，ERP 单下单成功后置 WAIT_PAY——新链路 ERP 非零元单同样落在待支付态。

影响面：
- **v2 R3"挂起语义=复用兑换中+消息与超时任务同时定态"只对 ERP 零元单成立**；非零元 ERP 单（要付现金的，恰是资损相关主体）现状**没有任务兜底**，消息是唯一确认通道——消息丢失则单永久悬挂，「待支付」也进不了 24h 兜底条款的扫描口径（兜底按"挂起"定义，若实现时只扫兑换中则漏待支付）。
- 消息×状态矩阵的"兑换单状态"轴需要显式含「待支付」格（下单成功消息×待支付=补记订单号+按支付流程继续等支付/成功；下单失败消息×待支付=回滚+置失败）——v2 矩阵继承了 solution.md 的三态轴（未定终态/已成功/已失败），"未定终态"未拆开，draft 阶段做矩阵落地时待支付格会被漏。
- 反查能力本身不受状态影响（UserActionExportServiceWarp.getOrderId 按 guid 查交易中台，与兑换单状态无关）——技术上待支付单可反查，缺的只是"谁去查"的任务/消息订阅处置规则。

判定：**一般，不阻塞**。理由：①它是"现状证据结论的适用面收窄"+"矩阵轴精细化"，不是方案方向错误——挂起语义复用、互斥定态、分层处置的全部裁定在零元单/兑换中口径内依然成立；②v2 的"未定终态"措辞在字面上可以涵盖待支付（待支付确实未定终态），只是没显式拆格，draft/设计阶段做矩阵落地时极易漏；③修复成本低：R3/C3 补一句"通信异常单的实际挂起态含兑换中（零元单）与待支付（非零元单）两种形态，消息×状态矩阵与 24h 兜底扫描口径均需覆盖两者；现状超时任务只扫兑换中，待支付单的消息通道是唯一确认通道"，GE-1-2 补适用面注记即可。

但须如实记录：**这个缺口在我 v1 轮的独立查证中也未覆盖**（v1 轮我确认了 checkState 只认兑换中，但没追 checkMixPay 的置状态时序——当时未意识到 ERP 非零元单落库即待支付）。两轮 extract（v1/v2）与对抗复核（GE-4-5"兑换中=挂起语义"）同样都没拆开这个口径。属三方共同盲区，根因是"兑换单创建即兑换中"的新链路证据（CreateExchangeOrderActionImpl:201）被外推到了老链路 ERP 非零元单，而老链路有 checkMixPay 前置置状态这个关键差异。

## 无新增严重问题扫描（R3 重写引入新漏洞？）

- R3 重写的协同规则与 C4/C5/[研发]4-5 的引用关系自洽，无自相矛盾。
- D5/D6 代拍与矩阵/acceptance 一致（acceptance③ 明确分层处置可验证）。
- R3 acceptance④ 保留 24h 告警+反查兜底——与"同时起跑"模型不冲突（SLA 兜底 vs 竞争通道，语义分层正确）。
- 上游闭环不受 v2 修订影响（需求点结构未变，7/7 落点维持）。
- C3 档位改"要改底层（对抗收缩后）"、C4 改"改造（选新状态值时升格必改）"——档位表述与对抗复核收缩结论一致，无越级。
- F7 之外无其他新缝隙：GE-4-3 修复范围（老链路 JD 通道异常分支）经 isMixedPay 恒 true 验证覆盖全部 ERP 单，无漏；伊藤结论维持（超时策略枚举无 GIFT，双重复核）。

---

## Findings 汇总（v2 复审）

| ID | 维度 | 严重度 | 位置 | Finding | 处置 |
|----|------|--------|------|---------|------|
| F7 | D2/D1 | 一般 | R3/C3 + 矩阵状态轴 + GE-1-2 | ERP 非零元单通信异常停「待支付」不在挂起口径/超时任务射程/24h 兜底扫描口径内；矩阵"未定终态"未拆待支付格 | v3 补一句口径收窄+矩阵拆格+GE-1-2 适用面注记；或与 PDF 待办合并进下一轮。**不阻塞进入 /design**（design 四项必答输入不受影响，但矩阵拆格应作为 design 的第⑤项输入补充） |

**严重 0 项。** v1 的 6 项回修全部核销落实，无假核销；R3 重写未引入新漏洞；F7 为精确化缺口（三方共同盲区，含我 v1 轮），一般级。

## Summary

- 回修核销：F1（3 子项）/F2/F3/F4/F5/F6 全部 ✅（6/6），处置对照表与正文一致无假核销
- v2 新增内容独立验证：GE-4-1~4-5 五项全部独立复核成立（其中 GE-4-3 经 isMixedPay 恒 true 补强验证覆盖面完整）
- 新 finding：F7 一般 1 项（ERP 非零元单待支付口径），严重 0
- **Verdict: 通过（可进下一节点）。** 附条件：F7 建议随 v3（PDF 字段核对轮）一并补，或至少在 /design 启动时把"矩阵状态轴拆待支付格"追加为 design 第⑤项必答输入——因为挂起态选型（必答①）的讨论若不知道待支付单的存在，选型结论会系统性漏掉一类单。此为强建议非阻塞条件：design 阶段若已按"未定终态"全量口径做矩阵，F7 自然消解。
- F7 同时修正我方 v1 报告的隐含缺口（GE-1-2 引用未质疑其适用面），已在本报告如实记录，供 knowledge 层参考（exchange 模块知识回写时注意"老链路 ERP 非零元单落库即待支付"这一事实）。

---

[读取清单]
- `docs/prd/PRD-2026-028/extract/v2.md` — 复审对象（增量核销+新增内容验证）
- `docs/prd/PRD-2026-028/process/gap-evidence-v1.md` — v2 版证据链（GE-1-3a/b/c、GE-4-1~4-5、勘误、处置对照表核销比对）
- `docs/prd/PRD-2026-028/extract/clist-review-v1.md` — 本轮核销基准（我自己的 v1 裁定）
- `docs/prd/PRD-2026-028/solution.md` — 矩阵状态轴原版比对（D2 检查矩阵是否拆待支付格）
- `~/jd-repos/jd-sep`：
  - `ExchangeCheckMixPayExtStandardHorzService.java:70-110` — isMixedPay 判定（ERP 恒 true、非零元单置 WAIT_PAY）【F7 核心证据】
  - `ExchangeWareStandardServiceImpl.java:355-371` — checkMixPay(L359) 先于 insertExchangeOrder(L371) 的编排顺序【F7】
  - `ExchangeBuildExtStandardHorzService.java:211` — buildExchange 默认状态=兑换中【F7】
  - `ExchangeCreateOrderExtStandardHorzService.java:126-146,224-247` — createOrder 只判 isMixedPay、createErpOrder 调用与异常分支（GE-4-3 缝隙路径复核）
  - `JdPaasSubmitOrderServiceImpl.java:169-180` — 非超时 Throwable 吞掉（GE-4-3 独立验证）
  - `ExchangeWareStandardServiceImpl.java:404-450,904-910` — isNotExchangeTimeOut 只认 3034（GE-4-3 路由验证）
  - `ExchangeManagerImpl.java:643-659` — updateJdErpOrder 零元单置回兑换中（待支付/兑换中流转）
  - `ExchangeTimeoutTaskHandler.java:35` — checkState 只认兑换中（F7：待支付单不在射程）
  - `UserActionExportServiceWarp.java:94-140` — 按 guid 反查与兑换单状态无关（F7 影响面评估）
  - `ExchangeCreateOrderHorzService.java:129-152` — 非 Ext 版整体注释停用（活跃实现唯一性）
  - `ExchangeIsProduceWareExtStandardHorzService.java` + `SepConfig.java:1240-1241,2530-2532` — 同步兑换类型配置化（isProduceWare 路径核对）
  - `ExchangeCreateOrderAbility.java` — ability→extension 装配（createOrder 路径确认）
- `~/jd-repos/fin-point-mall`：
  - `ExchangeOrderRepositoryImpl.java:143-160` — updateSendRightsSuccess ERP 单置 WAIT_PAY（新链路同构，F7 双链路确认）
- 知识库：`common/knowledge/backend-logic-checklists.md`（INT4 乱序判据复核）、`domains/finance/skills/sep-extract-reviewer/SKILL.md`（复审轮"只查增量"协议）
