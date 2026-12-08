# PRD-2026-027 gap 证据链（v1）

> extract Step 4.5 gap 判定的 raw 代码证据。extract 正文只写业务语言，本文件承纳代码事实。
> 取证环境：`~/jd-repos/<repo>` + `origin/release`（jd-sep @ bb38ad7f 2026-10-12；fin-point-mall @ d0e73778 2026-10-14，均已 fetch 最新）。SDK 取证：本地 m2 仓库 com/jd 全量 jar（469 个，含 trade2 全家桶）。
> 关联需求点：R1（解决秒送卡单）

## GE-1-1 兑换下单链路现状（两链路均不传库存域参数给 trade2）

- 需求点：R1
- 原始证据：
  - 老链路京东内单提交：`jd-sep-service/src/main/java/com/jd/sep/service/third/impl/JdPaasSubmitOrderServiceImpl.java`（release 导出 975 行）`buildSubmitOrderParam()` 构造的域清单：地址/终端/清单/商品/价格/数量/运费/税费/订单/优惠券/金额/促销——**无 stock 域**；import 无任何 `com.jd.trade2.core.domain.stock`。
  - 新链路京东内单提交：`fin-point-mall fin-pointmall-infra-impl/src/main/java/com/jd/fin/pointmall/infra/right/gateway/impl/JdPassSubmitOrderGatewayImpl.java`（929 行）同样域构造：地址/终端/清单/商品/价格/数量/运费(新增模式)/发票/税费——**无 stock 域**。
  - 全仓 `git grep "StockCollectionParam"` 与 `git grep "com.jd.trade2.core.domain.stock"` 在 jd-sep origin/release、fin-point-mall origin/release 均 **0 命中**。
- 业务翻译：积分商城两链路在向京东交易中台（trade2）提交实物订单时，均不构造库存域入参；库存侧的门店定位判定完全由交易/库存系统侧基于商品属性自行做出，积分商城无法干预。
- 覆盖判断：**不覆盖**（差"库存域入参构造"这一维度——这正是本需求的 gap）。

## GE-1-2 canLocateQqdSite 字段在积分商城侧不存在

- 需求点：R1
- 原始证据：
  - `git grep "canLocateQqdSite\|QqdSite"` 在 jd-sep / fin-point-mall / point-shop-sep 的 origin/release（fetch 至 2026-10 最新）均 **0 命中**。
  - 本地 m2 全量 JD jar（469 个：trade2 全部 core/horizontal/vertical 域 jar + 非 trade2 220 个）字符串搜 `canLocateQqdSite` 均 **0 命中**——即当前依赖的 trade2 SDK 版本（2.7.x / 2.0.3-SNAPSHOT，最近 2025-12 快照）**尚无该字段**。
  - trade2 库存域入参类 `AbstractStockItemParam`（trade-stock-core-export 2.0.3）现有字段：stateDcId/stateStockId/specifiedSid/specificType/specifiedDcId/specifiedVenderSource/ignoreStockInRealTimeStock/**stockExtParam(Map<String,String>)**/noOccupyStock 等——有 Map 扩展透传位，无 canLocateQqdSite。
  - `StockCollectionParam` 有 sku→门店/仓库映射位：`specifiedSkuToStoreMap` / `specifiedSkuToDcMap` / `stockExtParam` / `needPreOccupy`。
- 业务翻译：`canLocateQqdSite`（不定位门店）是**库存系统侧**的入参属性，积分商城代码与其当前依赖的 SDK 中都没有此字段；要用它需要升级 trade2 SDK 版本（新版本是否含该字段待研发确认）或经 stockExtParam map 透传（与 PM 给的参考表格标题《预占入参**sku维度扩展map透传**统计》吻合——大概率走 map 扩展）。
- 覆盖判断：**不覆盖**（gap = 需新增库存域入参构造 + 字段透传，SDK 侧可能需升级）。

## GE-1-3 参考表格《预占入参sku维度扩展map透传统计》读取状态

- 需求点：R1
- 原始证据：joyclaw agent + joyspace-api-kit openApi 双通道尝试：
  - `get_page_basic_info` ✅（pageType=10 老式 ET 表格、标题、作者彭永志、2026-10-14 更新）
  - `get_normal_json_content` / `get_normal_markdown_content` / `summarize_and_outline` ❌（仅支持 pageType=13 普通文档）
  - `sheets.getEtWorksheets` / `getEtRangeData` ❌（仅支持 pageType=18 新表格）
  - openApi `getPageContent(oldDocAdapt:true)` / `getEtWorksheets` / `exportPageToPdf` ❌ **code 40003 无操作权限**（该文档未授权给应用账号 cuizhaoming1）
- 业务翻译：参考表格字段清单暂缺，需 PM 导出 xlsx / 截图 / 授权后补。不影响方案方向判断（PM 已口述核心机制）。
- 覆盖判断：部分覆盖（机制已明、字段清单待补）。

## GE-1-4 库存归属与伊藤自查（R1 关联边界）

- 需求点：R1
- 原始证据：
  - 活动商品库存（积分商城域内库存）真相源在 jd-sep，与「库存系统定位门店」是两个东西——本需求改动的是**向 trade2 传库存域入参**，不触碰活动商品库存扣减（`ExchangeCheckStockAbility` / `ExchangeDeductStockAbility` 等不涉及门店定位）。
  - 伊藤（GIFT 类）走外部库存系统对接链路（paas-vert yiteng 模块），但伊藤兑换不产生京东内单 ERP 提单（走外部库存履约），本次改动点（京东内单提单的库存域入参）**不在伊藤链路上**。
- 业务翻译：本需求不涉及积分商城域内活动库存扣减逻辑，不影响伊藤外部库存链路。
- 覆盖判断：已自查不影响伊藤（唯一例外自查项，通过）。
