# PRD-2026-020 gap 证据（raw 代码锚点，仅供 extract-reviewer 阶段2 查证，不进 extract 正文）

需求：放开引凤商品兑换限制，当普通 POP 商品处理。

## E1 引凤商品的定义（= POP 商品 busiModel=1 品牌商家自营）
- fin-point-mall `WareCheckHandler.checkSpecialWare`（fin-pointmall-domain/.../exchange/checkhandler/submit/impl/WareCheckHandler.java:107-122）：
  ```
  // 引凤商品-京东pop商品情况下，再额外判断商品标busiModel=1(品牌商家自营)
  if (ware.getExchangeWareType()==SKU && ware.getType()==WareTypeEnum.POP) {
      String busiModel = wareMap.get(OutProductBaseFieldEnum.BUSI_MODEL);
      if ("1".equals(busiModel)) { log.error("引凤商品不允许兑换"); return false; }
  }
  ```
- 判定：引凤 = SKU + POP + busiModel=1 三条件同时成立。busiModel 从商品缓存 queryWareBaseInfoFromCache 取。

## E2 屏蔽点唯一且新老链路对称（两处 checkSpecialWare）
- jd-sep（老链）：ExchangeWareStandardServiceImpl.checkSpecialWare（jd-sep-paas-core/jd-sep-core-service/.../exchange/service/impl/ExchangeWareStandardServiceImpl.java:1756-1771）
  - doExchangeStandard 流程内 line 288-289 调用；命中抛 ApiErrCodeException(1068)
  - busiModel 取值：wareService.queryBusiModel(skuId)（line 1765）
- fin-point-mall（新链）：WareCheckHandler.checkSpecialWare（line 107-122）
  - 命中 context.setError(ResultCodeEnum.ERROR_CODE_SPECIAL_WARE_CHECK_ERROR) 返回 false
  - busiModel 取值：wareService.queryWareBaseInfoFromCache(wareBusinessId).get(BUSI_MODEL)（line 114-115）
- 两条链路逻辑等价：SKU+POP+busiModel=1 → 拦截。

## E3 降级开关（现成放开手段）
- jd-sep：SepConfig.java:3322-3327 `@LafValue("special.ware.check.degrade")` isSpecialWareCheckDegrade()
  - 注释：true-开启降级跳过引凤校验；false-不降级正常校验
  - ExchangeWareStandardServiceImpl.checkSpecialWare:1759 `if (ware==null || sepConfig.isSpecialWareCheckDegrade()) return;`
- fin-point-mall：duccGateway.isSpecialWareCheckDegrade()（WareCheckHandler:108）
- ⚠️ 线上默认值待深查 agent 确认（DUCC/release 分支）。若已=true 则线上其实已放开。

## E4 错误码 1068
- SepApiResponseEnum.ERROR_CODE_SPECIAL_WARE_CHECK_ERROR(1068, "活动已结束或不存在，看下其他活动吧~~")
  - jd-sep-paas-ext/.../SepApiResponseEnum.java:54 + jd-sep-api/.../SepApiResponseEnum.java:88
- fin-point-mall ResultCodeEnum.java:74 = "P-1068" 同文案
- 用户被拦时看到"活动已结束或不存在"（非精确文案），是复用的通用兜底文案。

## E5 busiModel 其他引用（确认是否只有拦截用途）
- jd-sep：OutProductBaseFieldEnum.java（枚举定义）/ JDWareServiceImpl.java / JDWareService.java（取值服务）/ ExchangeWareStandardServiceImpl.java（本拦截）
- fin-point-mall：OutProductBaseFieldEnum.java（枚举定义）/ WareCheckHandler.java（本拦截）
- 初判：除两处 checkSpecialWare 拦截外，busiModel 只在枚举定义+取值服务出现，无其他业务分支。⚠️ 待深查 agent 用 codegraph callers 二次确认全链路无其他 case busiModel。

## E6 下游放大存量坑排查（深查 agent 结论，对抗验证通过）
决定性证据：全代码库 busiModel/BUSI_MODEL 只在两处 checkSpecialWare 被消费，履约/库存/退款/结算链路**无任何 case busiModel 分支**。
- **履约**：由 OrderType/店铺类型驱动，非 busiModel。POP 出库 ErpOrderHandler.java:220,224,243 仅判 isErpOrder+店铺类型。引凤(busiModel=1)与普通POP同码同路。POP下单委托京东交易平台 JdPaasSubmitOrderServiceImpl（签约京东侧承接，非 SEP 自建）。
- **库存**：POP 走活动预占缓存 StockCacheImpl + ERP 区域库存校验 ExchangeWareStandardServiceImpl.java:1705-1711，无 busiModel 分支。伊藤(GIFT)独立预占/归还按**业务组**分支 CancelExchangeServiceImpl.java:304，与 busiModel 无关 → **放开不触及外部库存系统/伊藤**。
- **退款逆向**：ErpOrderHandler:297,365 + CancelExchangeServiceImpl/RefundAmountHandler 仅判 isErpOrder+状态，无 busiModel 特殊处理。
- **结算**：JdPaasSubmitOrderServiceImpl.java:837 对所有 POP 一致，第三方结算由京东交易平台承接，SEP 侧无按 busiModel 区分。
- **新老一致性**：两处拦截逻辑对称；唯一差异=jd-sep 实时 queryBusiModel(:1765)、fin-pm 走缓存 queryWareBaseInfoFromCache(:114)，放开后均跳过，无行为差。

## E7 降级开关线上真值（代码测不出）
- 两仓代码默认均 false（SepConfig.java:3328 / DuccConfiguration.java:763），master 与 origin/release **一致无差异** → 代码兜底=不放开。
- 线上真值由 DUCC `special.ware.check.degrade` 决定，代码库无法取证。若线上已=true 则实际已放开 → 需研发登录 DUCC 控制台确认。

## 剩余两个非代码风险（深查未能证伪，均非阻塞）
1. [业务] 引凤商品活动侧库存/上架数据是否配齐（运营数据，非代码逻辑）
2. [研发] DUCC 开关 special.ware.check.degrade 线上真实值（需控制台确认）
