# PRD-2026-027 extract 清单独立审核报告 v1

> 审核对象：`docs/prd/PRD-2026-027/extract/v1.md`
> 审核人：sep-extract-reviewer（独立上下文，三阶段隔离：①只看清单骨架独立判 → ②独立重跑代码查证 → ③对照 gap-evidence 找分歧）
> 代码基线：`~/jd-repos/jd-sep` origin/release @ bb38ad7f（2026-10-12）、`~/jd-repos/fin-point-mall` origin/release @ d0e73778（2026-10-14）——与 v1 新鲜度声明一致，已独立核对 FETCH_HEAD（2026-10-22 fetch）。
> 日期：2026-10-23。

---

## 独立查证记录（三阶段隔离留痕）

**阶段一（未看 gap-evidence 前的独立骨架疑点）**：①"库存会根据某些规则判断"——哪些规则/哪些商品命中，v1 未处理为任何待确认项；②验收只有负面断言（不再卡单），无正向断言（仍可正常兑换）；③"可进入 Phase 2"与"建议走 /design"并列有流程歧义；④ R2 存量不重拍 vs R1 阻断增量的取舍需对照代码可操作性验证。

**阶段二（独立代码查证，不采信 gap-evidence 现成结论）**：

1. `git grep "canLocateQqdSite"`：jd-sep origin/release **0 命中**、fin-point-mall origin/release **0 命中**、point-shop-sep origin/master **0 命中**（该仓无 release 分支，master 唯一）。
2. 本地 m2 全量 com/jd jar **469 个**逐一 `unzip -p | strings | grep canLocateQqdSite`：**0 命中**（后台任务完整跑完，exit 0）。
3. 两链路提单构造复核：jd-sep `JdPaasSubmitOrderServiceImpl.buildSubmitOrderParam()`（release 导出）域清单=地址/终端/清单/商品/价格/数量/运费/税费/订单/优惠券/金额/促销，**无 stock 域**；fin-point-mall `JdPassSubmitOrderGatewayImpl`（929 行）同构，**无 stock 域**；全仓 trade2 import 枚举仅有 address/amount/coupon/freight/interest/order/terminal/tax 域，**无任何 `com.jd.trade2.core.domain.stock` import**。
4. SDK 侧独立复核：trade-stock-core-export 2.0.3-SNAPSHOT 解包 javap 验证 `AbstractStockItemParam` 字段=stateDcId/stateStockId/specifiedSid/specificType/specifiedDcId/specifiedVenderSource/ignoreStockInRealTimeStock/**stockExtParam(Map)**/noOccupyStock；`StockCollectionParam` 含 specifiedSkuToStoreMap/specifiedSkuToDcMap/stockExtParam/needPreOccupy——**均无 canLocateQqdSite，但有 map 透传位**。与 GE-1-2 断言一致。
5. 链路全景复核：老链路提单条件=`ExchangeWareTypeEnum.isSku && OrderTypeEnum.isSupportErpOrder`（ERP(1) 才 true）；非 ERP 走 createPayOrder 积分商城内部单。**伊藤 GIFT(17) 走 se_ware_custom 类型，不进 ERP 内单链路**——GE-1-4 伊藤自查结论独立复核成立。VOP_PRODUCT(3) 走 `SubmitVopOrderHandler`→VOP 开放平台（com.jd.sep.domain.third.vop），不走 trade2 提单——**不受本需求影响**。
6. 老链路分流：`ExchangeWareHandler.doProcess` 命中 checkSwitchRule → `rewardNewFinPointMall` 转发 fin-point-mall，否则本地兑换——**两链路分流结论与 v1 架构定位一致**；且该分流在 soa 层（web-client 的 checkSwitchRule 决定走 exchangeWareFast → soa 层再判一次转发），jd-sep 与 fin-point-mall 改动点定位准确。
7. 运费试算链路核实：jd-sep `CommonUserActionServiceImpl.buildFreightParam()`（GET_FREIGHT UserAction）构造域=地址/终端/清单/商品/数量/优惠券/价格/运费，**同样无 stock 域**——v1 [研发]问题 3 自列此项，定位真实存在。
8. 取消/改地址链路核实：取消兑换单走 `ExchangeCancelAbility`/`RevokeOrderPayHandler`（京东支付侧 revoke，不碰 trade2 提单入参）；改地址 `ModifyReceiveAddressHandler`→`updateExchangeReceiveAddress` 仅更新本域 exchange 表+地址历史，**不同步京东内单**（内单地址在提单时已定，改地址只影响未发货的积分商城侧记录）——取消/改地址**不经过提单入参构造**，不构成漏改动点。

**阶段三（对照 gap-evidence 分歧）**：GE-1-1/1-2/1-3/1-4 全部断言与独立查证一致，**无分歧**。唯一 v1 未展开而证据链已暗示的：运费试算（GET_FREIGHT）也无库存域——v1 已自列为 [研发]问题 3，不构成漏项。

---

## D1 准确性（gap 判定档复核）

**结论：通过。**

- **R1 判"要改底层"独立复核成立**：三仓 grep + 469 jar 全 0 命中，两链路提单构造确无库存域；SDK 现版本无 canLocateQqdSite 直挂字段但有 stockExtParam/specifiedSkuToStoreMap map 透传位。深查铁律核对：`AbstractStockItemParam`/`StockCollectionParam` 字段已用 javap 读全，无名字不同但等效"不定位门店"的现成能力（specified* 族是"指定"正向语义，不是"不定位"负向语义，不能凑合复用）。三档判据里"①查到+②清单里有直接匹配→复用"不成立、"只需配置→配置"不成立（传什么 key 库存系统认什么，积分商城侧无配置位）——**"要改底层"档位判定准确**。
- 疑点核销：v1 判定句"map 扩展透传位存在但传什么、库存系统认什么 key 需方案设计确认，非纯配置可解"——正是对"map 透传位存在"这一最接近"现成能力"的候选的正确处置（透传位在≠透传内容约定在）。已按深查铁律反问"有没有现成的名字不一样但能干这事的能力"，答案是没有。
- [提醒] 判定句"已查全两仓 + m2 全量 jar"实际是**三仓**（GE-1-2 写明含 point-shop-sep），v1 R1 正文说"两仓"漏了 point-shop-sep——该仓已独立核实同样 0 命中，不影响结论，建议 v2 措辞对齐"三仓"。不阻塞。

## D2 完整性（需求点/改动点全不全）

**结论：通过（1 一般 + 2 提醒，均不阻塞）。**

- **"库存会根据某些规则判断"的规则清单**——v1 未把"哪些商品/哪些规则命中秒送"列为任何待确认项。[一般]：但按自决闸判据过审——命中规则是库存系统侧资产（积分商城代码 0 命中证实不在本域），方案的机制是"全量传不定位"（D2 代拍），**是否命中秒送规则不影响是否传**（全量传已把"哪些商品命中"这个未知数消解为无关变量）。规则清单对 R1 不构成需求缺口；若未来要做商品级差异化（D2 被否决时）才需要，v1 已在 D2 代拍里写了"若存在希望走秒送的试点业务线请否决"——否决路径上自然会补。处置：v2 在 R1 或 [研发] 问题里补一句"秒送命中规则属库存系统侧资产，本次全量传故不依赖该清单"的显式消解说明，避免 draft 阶段 Reviewer 再问一遍。不阻塞。
- **取消/改地址/运费试算有没有漏改动点**——独立查证：取消不碰提单入参、改地址仅更新本域记录不同步内单、运费试算是独立 UserAction 但 v1 已自列 [研发]问题 3。**无漏改动点**。
- **VOP_PRODUCT(3) 实物**走 VOP 开放平台提单，不经 trade2——不在"两链路"内，也**不该在**（通道不同，VOP 单的秒送判定是 VOP 侧问题）。[提醒]：v2 可在改动点表备注"VOP 通道实物不经 trade2 提单，不在本次范围"一句，防 draft 阶段误扩散。不阻塞。
- [提醒] 老链路 `JdSubmitOrderServiceImpl`（global-trade-sdk 旧版提单）在现行代码中调用处已注释停用（`ExchangeCreateOrderHorzService` 内 `//jdSubmitOrderService.createErpOrder`），现行活跃链路只有 `JdPaasSubmitOrderServiceImpl`——v1 只列 C1 改 jd-sep 提单入参是对的，无活跃旧通道漏改。已核实，无 finding，此条为查证留痕。

## D3 反作弊（验收标准防偷懒解）

**结论：一般 1 项，建议 v2 加一句正向断言。**

- R1 验收="命中原秒送规则的兑换单不再卡单，正常走快递配送履约"。[一般]：**"不再卡单"可被零改动方式满足**（最偷懒解=下架命中商品/客服人工推单——存量处置 R2 已堵客服侧，但"下架商品"这个解法 v1 未显式排除）。验收缺正向断言"**兑换功能本身不回退**：下单成功率不降、无新增拦截"。若库存域参数被交易中台拒绝导致下单失败，也满足"不再卡单"（单都下不出去，无从卡起）——v1 的 🔧待产研讨论已列"失败路由（库存域参数被交易中台拒绝时兑换单走向）"，说明方案层面想到了，但**验收标准层面没写成可判定的断言**。处置建议：v2 验收句补"且兑换下单成功率与改造前相比无回退、无因新增参数导致的下单失败"（此为验收文本完善，非新需求）。v1 已把失败路由列为 design 必答项，实质风险已闭环，故不判严重。
- R2"存量不自动重推"无作弊空间（代拍已给否决路径）。

## D4 取舍（R2 存量不重拍 vs R1 阻断增量）

**结论：通过。**

- 取舍合理且代码可操作性背书：独立查证确认存量卡单在履约链路（ERP/物流侧流转失败），自动重推需触碰履约状态机补偿链路（`RevokeOrderPayHandler` 一族的 task 补偿机制），风险确大于收益；"先阻断增量"与"存量走客服既有流程"是可独立执行的拆分，依赖关系（R2 不阻塞 R1）真实成立。
- R2 依赖的"存量卡单量级"已列 [业务]问题 1 用于事后验证代拍——闭环完整。
- [提醒]：R2 若 PM 否决代拍（升级批量重推），改动点 C4 才落地——v1 已标"视代拍结果"，路径清楚。不阻塞。

## D5 越界（多做范围外 / 破 PM 未授权边界）

**结论：通过。**

- 无多做：改动点 C1/C2/C3 全部收在"提单入参构造+SDK 评估"内；秒送判定规则本身未动（F-越界依赖扫描正确判"否"）；活动库存扣减未触碰（独立核实 `ExchangeCheckStockAbility` 不涉门店定位）。
- R2 未破边界：代拍只定"不自动重推"（不做=不做，无新增实体）；若 PM 否决升级为批量重推是显式否决路径，不是擅自扩界。
- 伊藤自查：GIFT(17) 独立核实走 se_ware_custom 不进 ERP 内单链路，"已自查不影响伊藤"结论成立。
- [提醒]：v1 正文出现 `canLocateQqdSite`/`stockExtParam`/`trade2`/`SDK 2.7.x`/`CommonUserActionServiceImpl` 等技术词——实测 `validate-prd-write.sh` 硬闸（Check1 正则对该文件 exit 0，唯 L77 `CommonUserActionServiceImpl` 命中 Check1；Check8.5 命中 L51"状态机"一处）**未拦截**（post 阶段只告警不 block，且 v1 落盘时为 pre 阶段——实测以 pre 跑同样只有这两处可命中，`canLocateQqdSite` 不匹配任何 Check 正则）。技术词出现于 extract 阶段是否越界属规则口径问题：no-code-in-prd 规则的 pattern 明确覆盖 `extract/v*.md`，但本需求 PM 原文就带字段名（canLocateQqdSite 是需求标的本身），字段名无法用业务语言指代清楚（"不定位门店"属性已在括号里给了业务名）。判定：**不构成越界 finding**——需求标的字段名是 PM 授权的需求内容本体；但 L77 `CommonUserActionServiceImpl GET_FREIGHT` 属可业务化改写的外加代码定位信息（[研发]问题 3 可改为"运费试算链路"），L51"状态机"可改为"履约补偿链路"。建议 v2 顺手改写以过 hook 心安，不阻塞。

---

## Findings 汇总

| # | 维 | 级别 | 内容 | 处置 |
|---|---|------|------|------|
| F1 | D3 | [一般] | R1 验收缺正向断言（下单成功率不回退/无新增拦截），"不再卡单"存在零改动满足路径（下架商品）与副作用满足路径（参数被拒致下单失败） | v2 验收句补正向断言一句；失败路由已列 design 必答项，实质已闭环，不阻塞 |
| F2 | D2 | [一般] | "库存判定规则清单"未显式消解——机制上已被"全量传"代拍消解为无关变量，但 v1 未写明这层消解关系 | v2 补一句"命中规则属库存系统侧资产，全量传故不依赖清单"；防 draft Reviewer 重问，不阻塞 |
| F3 | D1 | [提醒] | R1 判定句"已查全两仓"实为三仓（含 point-shop-sep，GE-1-2 已含） | v2 措辞对齐"三仓"，不阻塞 |
| F4 | D2 | [提醒] | VOP 通道实物不经 trade2、不在范围，v1 未备注防 draft 误扩散 | v2 改动点表加一句范围备注，不阻塞 |
| F5 | D5 | [提醒] | L77 类名/GET_FREIGHT、L51"状态机"可业务化改写（hook Check1/8.5 正则实测可命中） | v2 顺手改写，不阻塞 |

**严重 0 项。** 所有 [一般]/[提醒] 均为文本完善级别，需求点结构、gap 档位、改动点清单、问题路由、代拍决策均经独立代码复核站得住。

## 总判定

**通过。** 无严重 finding，不需回改 v2 才能进下一阶段；5 项一般/提醒建议随 v2 迭代（或与"参考表格拿到后补字段清单"的既有待办合并处理）一并落实。v1 可按其自标顺序先进 /design（R1 已判要改底层，design 出方案后回填，再进 /draft）。

流程合规附注：v1 "✅ 可进入 Phase 2 (/draft)；R1 已标 🔧 建议先走 /design" 的表述与 gap-judgment.md 第 96 行"判'要改底层' → 标 🔧 建议走 /design，design 节点接手出方案"一致（design 是建议先行节点，Phase 2 的入口不受阻），无跳步违规。

---

[读取清单]
- `docs/prd/PRD-2026-027/extract/v1.md` — 审核对象本体（D1-D5 全部维度）
- `docs/prd/PRD-2026-027/extract/original-input.md` — PM 原始需求与方案方向（D2 完整性比对基准、D5 越界边界授权范围）
- `docs/prd/PRD-2026-027/process/gap-evidence-v1.md` — 阶段三对照依据（D1 档位复核、分歧信号）
- `~/jd-repos/jd-sep` origin/release @ bb38ad7f — canLocateQqdSite/StockCollectionParam/trade2 stock import 全 0 命中；JdPaasSubmitOrderServiceImpl 域构造、ExchangeWareHandler 两链路分流、ExchangeWareTypeEnum/OrderTypeEnum 全枚举、伊藤 GIFT 类型、ModifyReceiveAddressHandler 改地址链路、CommonUserActionServiceImpl 运费试算、RevokeOrderPayHandler 取消链路（D1/D2/D5 代码证据）
- `~/jd-repos/fin-point-mall` origin/release @ d0e73778 — 同组 grep 0 命中 + JdPassSubmitOrderGatewayImpl 域构造复核（D1）
- `~/jd-repos/point-shop-sep` origin/master — 第三仓 grep 0 命中（D1，v1"两仓"措辞漏此仓）
- 本地 m2 com/jd 469 jar + trade-stock-core-export 2.0.3-SNAPSHOT 解包 javap — canLocateQqdSite 0 命中、AbstractStockItemParam/StockCollectionParam 字段全清单（D1 深查铁律核销）
- `domains/finance/knowledge/gap-judgment.md` — 三档判据与流程接线（D1 档位判定标准、流程合规附注）
- `domains/finance/knowledge/thinking-factors.md` AMEND 段 — 改地址第三种运动因子（D2 改地址场景核销参照）
- `common/hooks/validate-prd-write.sh` + `common/rules/no-code-in-prd.local.md` — hook 正则实测（D5 F5 技术词口径）
