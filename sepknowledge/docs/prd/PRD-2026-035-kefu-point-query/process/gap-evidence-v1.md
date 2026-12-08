# PRD-2026-035-kefu-point-query — Step 4.5 gap 证据（raw 代码锚点）

> 本文件存原始代码证据（类名 / file:line / 全量枚举清单），供 extract-reviewer 阶段2 查证。
> `extract/v1.md` 正文只写业务语言 + 本文证据编号（GE-xx）。
> 取证时间：2026-11-23｜取证方式：本地仓库实时取证（知识库 code-context 在 `_meta/kb-status.md` 中标注冲突，不采信其结论）

> ⚠️ 编号说明：本需求最初误用 `PRD-2026-034`，发现该编号已被「同城急送权益接口接入」占用（且该目录内有历史撞号记录），已迁移至本独占目录。034 目录内本需求的残留文件已被对方会话覆盖，未造成污染；本方误建的空目录已清理。

## 取证环境

| 仓库 | 本地路径 | 说明 |
|---|---|---|
| jd-sep（老架构） | `~/jd-repos/jd-sep` | master `4841d4baa1`（2026-10-28） |
| fin-point-mall（新架构） | `~/jd-repos/fin-point-mall` | 对抗 subagent 查证 |
| jifen-soa（京豆对外门面） | `~/jd-repos/jifen-soa` | **主流程初查遗漏，对抗 subagent 补查，关键否证来源** |
| marketingbeans（营销豆） | `~/jd-repos/marketingbeans` | 同上 |
| jingbean-core（京豆账本） | `~/jd-repos/jingbean-core` | 同上 |
| jposMiddleware | `~/jd-repos/jposMiddleware` | 同上，存在第二个部署版本 |
| point-shop-sep-score | `~/jd-repos/point-shop-sep-score` | 发放规则层，无相关接口（仅 `ScoreChangeStaVO.java:87` 一处字段） |

---

## GE-01：用户剩余积分有效期查询（现状存在，但语义 ≠ 诉求）

**本方入口（存在）**
- `jd-sep-web-client/.../controller/color/UserController.java:125-150` — `queryUserExpireScoreDetail`，C 端 color 网关
- `jd-sep-web-client/.../service/impl/JingBeanServiceImpl.java:160-215` — 调 `JingBeanExpireQueryJsfFacade.queryExpirePointsList`
- 出参 `UserExpireScoreDetailResult{ Long totalScore, List<UserExpireScoreDetailDto>{ Long expirePoints, Date expireDate } }`
- `totalScore` = 明细求和：`JingBeanServiceImpl.java:202-204`（`reduce(0L, Long::sum)`）；账户余额是另一条链路 `balanceBeans`（同文件 `:115`）

**★决定性否证：返回的不是"全部剩余分笔"，而是"近 N 天内将过期、按天聚合"**
- 本方调用时不传时间窗：`JingBeanServiceImpl.java:166-168`（仅 `setPin` + `setPointsType`）
- 服务端方法注释自述「查询用户**近7天**过期豆列表（普通豆+营销豆）」：`jifen-soa/.../jsf/impl/JingBeanExpireQueryJsfFacadeImpl.java:152`
- 入参为空即强制改写时间窗：同文件 `:205-220`（`fillStartAndEndDate`：start=今天，end=今天+expireDayNum-1）
- `expireDayNum` 默认 **7**，DUCC 可配：`jifen-soa/jifen-soa-common/.../config/DuccConfig.java:41-42`
- 另一部署版本**无条件**覆盖调用方时间窗：`jposMiddleware/.../jsf/impl/JingBeanExpireQueryJsfFacadeImpl.java:248-251`
- 入参时间窗被校验「不能早于当前时间」：`jifen-soa/.../JingBeanExpireQueryJsfFacadeImpl.java:398-405`（`futureNowData`）→ 历史/远期分笔查不出
- 粒度：`jingbean-core/.../vo/ExpirePointsVO.java:17,22` 只有 `date` + `expirePoints`，**无 beanId、无分笔母单**；数据源 `MarketingExpiresDetailResponseDTO` 亦按日聚合（`:177-186`）
- 降级开关会**静默返回空列表**：`jifen-soa/.../JingBeanExpireQueryJsfFacadeImpl.java:170-173`（`marketingExpiresDetailIsStop`）

**后台侧无同类能力**
- `jd-sep-api/.../result/ScoreExpireResult.java:5` = `{toExpireScoreNum, expireDate}`，**单值聚合、无列表**；man/shop/soa 部署单元内 grep `Expire` 无第二个列表型能力

**业务翻译**：现状能回答"你最近 7 天内有多少积分要过期"，回答不了"你这 18 分分别哪天过期"。业务诉求（BRD 截图 + 评审原话"把剩下当前剩余可用积分的所有清单一个个列出来"）是后者。按天聚合的粒度本身符合诉求，**gap 只在时间窗**。

## GE-02：扣减命中分笔的消费溯源（底层已有，本方零引用）

- `jifen-soa/.../jsf/impl/BeanDetailExtJsfFacadeImpl.java:38` — `queryMarketingBeanDetails(BeanDetailRequest)`，类注释「营销流水相关接口」
- `jifen-soa/.../jingbean/impl/JingBeanDetailServiceImpl.java:55` — 日志自述「UAD-营销豆溯源详情」；流程：pin + transactionCode → 总账流水 → **本次交易命中的营销豆分笔列表**
- `JingBeanDetailServiceImpl.java:96-101` — `needSourceFlag=true` 时回填 `MarketingBeanSourceVO`，含该分笔母单的 **beginTime/endTime（有效期）**
- 分笔粒度字段：`marketingbeans/.../vo/QueryMarketingBeanSourceVo.java:14-36` = `beanId`（哪一笔）/ `amount`（这笔扣了多少）/ `operateType` / `expendBusinessId` / `businessBill1/2` / `endTime`（有效期）
- 底层 JSF 三件套：`marketingbeans/.../extJsf/BeanDetailSearchExtJsf.java:15,20,24`

**约束（本期必须带进方案的真实风险）**
- 入参校验要求 pin + (transactionCode | businessBill1&businessBill2)，且 **pageSize ≤ 20**：`BeanDetailExtJsfFacadeImpl.java:64-77`
- `queryUsedMarketingBeanDetails` 直接抛 `UnsupportedOperationException`：`BeanDetailExtJsfFacadeImpl.java:54-56`
- **仅覆盖营销豆分笔**；普通豆无分笔母单概念 → 若生活服务包积分含普通豆成分，该部分溯源不出
- **本方三仓零引用**：`grep "BeanDetailExtJsfFacade\|queryMarketingBeanDetails"` 于 jd-sep / fin-point-mall / point-shop-sep-score → 0 命中

**业务翻译**：底层已有"这次扣的是哪几笔、每笔多少、各自有效期"的能力，本方从没接过。工作量是新增适配+透传，不是改账本。

## GE-03：流水字段实际承载内容（物料信息已在，类型缺失）

- **字段语义有自注释**：`jd-sep/.../provider/ScoreAdapterNewSupplier.java:366` 原文「businessbill1 放兑换单编号（exchangeid）、bill2 返 业务商品id（skuid、券批次号）、extmap 放 businesstype」
- `businessBill1 = "exchangeId_" + exchange.getId()`：`ScoreAdapterNewSupplier.java:369`（回滚链路 `:402`；常量 `:50`）；无兑换单时退化为 `"scorePlanId_" + ...`：`:372 / :405`（常量 `:52`）
- `businessBill2 = exchange.getWareBusinessId()`：`ScoreAdapterNewSupplier.java:374 / :407` → **即 skuid / 券批次号本身**
- 新架构同构：`fin-point-mall/.../score/converter/ScoreParamConverter.java:46`（bill1）、`:55`（bill2 = skuId）
- 老青绿链路同构：`jd-sep/.../third/impl/JdGreenScoreServiceImpl.java:113-114 / 164-165`
- `businessId/topBusinessId/secondBusinessId` **不承载物料**，是 DUCC 四要素常量：`JingBeanServiceImpl.java:236-239`
- 流水 DTO 字段全集：`jd-sep-api/.../result/po/ScoreDetail.java`（无 wareType、无过期时间）

**业务翻译**：券批次号 / SKU id **已经在「业务单号2」里**，兑换单编号在「业务单号1」里。缺的是：①解释 bill2 到底是 skuid 还是券批次号所需的权益类型；②SKU 的下游 ERP 订单号（确实不在流水内）。

## GE-04：权益类型枚举与分组（27 值齐全，无四分类但有现成归并载体）

- 全量 **27 个取值**（code 1-3、6-8、10-30；4/5/9 已注释下线）：`jd-sep/.../enums/ExchangeWareTypeEnum.java:19-62`；`fin-point-mall/fin-pointmall-common/.../enums/ExchangeWareTypeEnum.java:15-60`（同 27 值，多 `codeStr`）；`fin-pointmall-infra-impl/.../infra/sep/enums/ExchangeWareTypeEnum.java`（**三处副本，有不一致风险**）
- 清单：SKU(1)、COUPON(2)、VOP_PRODUCT(3)、CUSTOM(6)、RIGHTS_PRODUCT(7)、RIGHTS_VIRTUAL_CARD(8)、SELLING_SKU(10)、VIRTUAL_MEDAL(11)、NFT_DIGITAL_COLLECTION(12)、ORDER_PUBLIC_WELFARE_ENERGY(13)、PAY_COUPON(14)、VIRTUAL_PRODUCT(15)、PREPAID_CARD(16)、GIFT(17 伊藤)、JING_BEAN(18)、JILI_SKU(19)、PLATFORM(20)、PLATFORM_SKU(21)、PLATFORM_LOC(22)、HONGBAO(23)、EXPRESS(24 京东寄件)、ASK_DOCTOR(25 问诊)、READ_BOOK(26 读书)、HEALTH_CHECK(27 体检)、JD_PAY_COUPON(28 科技券)、PLUS_COOPERATOR(29 PLUS异业)、PLUS_COUPON_PACKAGE(30 PLUS券包)
- 无四分类分组枚举；单点判定方法 `isSku/isCoupon/isVirtualCard/isVopProduct/isRightsProduct/isJingbean/isHongBao/isCustomWareTypes`（jd-sep 版 `:215-360`），fin 版多 `isPlusCouponPackage`（`:294`）
- ⚠️ `isCustomWareTypes`（`:342-360`）把 SKU 以外几乎全部归 custom，**不能当业务分类用**
- **现成归并载体**：`fin-point-mall/fin-pointmall-domain/.../rights/handler/impl/` 下 9 个 RightsHandler 各自 `getExchangeWareType()` 已做权益→类型绑定：`ERPOrderHandlerImpl.java:259`→SKU、`CouponHandlerImpl.java:149`→COUPON、`CouponPackageHandlerImpl.java:151`→PLUS_COUPON_PACKAGE、`PayCouponHandlerImpl.java:198`→JD_PAY_COUPON、`PlusCooperatorHandlerImpl.java:220`→PLUS_COOPERATOR、`JdExpressHandlerImpl.java:110`→EXPRESS、`JdHealthHandlerImpl.java:146`→ASK_DOCTOR、`JdReadRightsHandlerImpl.java:166`→READ_BOOK、`HealthCheckRightsHandlerImpl.java:147`→HEALTH_CHECK
- 这 9 个正是 PLUS 生活权益包在用的集合 → 四分类归并只需配置映射，**不必新建枚举**

## GE-05：按流水批量反查兑换单（缺）

- 单单查且出参带类型：`jd-sep-web-soa/.../handler/api/QueryExchangeDetailHandler.java:299`（`setExchangeWareType`）
- 列表查支持按类型过滤 + 出参带类型：`QueryExchangeListHandler.java:108,115,141`
- `grep queryExchangeByIds|ByExchangeIds|batchQueryExchange` → 仅命中 `batchQueryExchangeLimit`（限购额度，非兑换单）：`jd-sep-api/.../SepService.java:136`
- 结论：**"按业务单号1 批量反查兑换单"需新增**

## GE-06：积分有效期模型（按笔管理）

- `jd-sep-domain/.../Constants.java:357` — `DEFAULT_POINTS_EXPIRED_DAYS = 180`
- 手动发分支持指定有效天数（1-365 校验）：`jd-sep-web-shop/.../ScoreChangeStaController.java:332,350-356`
- 配置类 `BusinessScoreExpiredConfig`；过期任务 `ComputeScoreExpiredUserWorker`、`SendScoreExpiredNoticeSmsWorker`；枚举 `ScoreExpiredTypeEnum`
- **推论**：积分最长有效期 365 天 → 若把 GE-01 的时间窗配置放大到 ≥366 天，即可等价覆盖"全部剩余分笔"

## GE-07：伊藤自查（CLAUDE.md 常驻例外项）

- **结论**：不影响。本需求为纯只读查询，不触碰库存预占/归还；伊藤商品（GIFT，type=17）仅作为权益类型枚举中的一个取值参与展示映射，无独立链路差异。

## GE-08：取证未覆盖项（诚实标注）

- `MarketingBeanDetailInfoVO` / `BeanDetailRequest` 类定义本地未找到源文件（应在外部依赖 jar，本机 `~/.m2` 下无 `com/jd/jpos` 产物），字段全集由 `JingBeanDetailServiceImpl.java:83-110` setter 调用与 `BeanDetailExtJsfFacadeImpl.java:64-77` 校验逻辑反推 → **联调前须向京豆侧索要该 VO 准确字段表**
- 生活服务包积分在京豆账本中属"营销豆"还是含"普通豆"成分，未取证 → 直接影响 GE-02 溯源的覆盖率

---

## 判定汇总（对抗后）

| 需求点 | 初判 | 对抗结论 | 终判档位 | 依据 |
|---|---|---|---|---|
| R1 扣减命中分笔溯源 | 要改底层 | **打回**：底层已有 `queryMarketingBeanDetails` + `needSourceFlag`，本方零引用 | **要改底层（本方新增适配）** —— gap 从"账本没能力"收窄为"本方没接入"，不走 design 做方案探索，但需研发评估适配工作量 | GE-02 |
| R2 剩余积分各笔有效期 | 复用（可联调） | **打回**：现接口只给近 7 天按天聚合，非全量分笔；后台侧无同类能力 | **配置 + 要改底层（混合）** —— 时间窗可经 DUCC 放大（配置档），但需确认第二部署版本强制覆盖问题 + 后台调用入口需新开（底层档） | GE-01、GE-06 |
| R3 权益类型 + 物料信息 | 要改底层 | **部分打回**：物料已在业务单号2，枚举齐全，RightsHandler 可直接复用归并 | **配置/展示** —— 映射可配置，仅需补 wareType 出参 | GE-03、GE-04 |
| R4 兑换单详情跳查 | 偏联调 | 维持：单查有、批量反查缺 | **要改底层（新增批量反查）** | GE-05 |

## 对抗过程留痕（Step 4.5 强制）

- 对抗执行方式：独立上下文 subagent（Explore，带 codegraph/只读），命题为"现有能力真完全覆盖诉求？有没有现成解法被漏掉？"
- 对抗轮次：1 轮（MAX 3）
- 对抗净效果：**3 条判定全部被修正**，其中 R2 的修正属结论级翻转（从"可联调"→"现状语义不满足诉求"），R1/R3 的修正改变了工作量归属
- 主流程初查的盲区：只查了本方三仓，**未查上游 jifen-soa / marketingbeans / jingbean-core / jposMiddleware** —— 这是本轮最大的方法论教训，已记入 v1.md 迭代状态
