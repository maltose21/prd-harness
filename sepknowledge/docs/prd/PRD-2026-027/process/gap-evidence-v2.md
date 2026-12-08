# PRD-2026-027 当前 release 取证 v2

日期：2026-10-27；主流程取证，**未经过本轮独立对抗**。不是沿用 v1 审核结论。

## 基线与方法

- jd-sep origin/release：`8f5e15b7e2dab9bc4415dcdb99acedb6f9728940`。
- fin-point-mall origin/release：`d0e737787f8c1833053946e21ae08db188eb62f2`。
- git show 快照目录：`/tmp/zero-sep-release.5Ozu5C`；所有下述源码均从 origin/release 提取，不从 HEAD 读取。
- 知识新鲜度告警见 `knowledge-context-20261027.md`。

## GE-27-1 本方库存参数缺口

两仓全 Java 源码实际检索 `canLocateQqdSite|StockCollectionParam|AbstractStockItemParam|stockExtParam|qqd|秒送`，均返回 git grep exit=1。早前宽词 addStockParam 命中的活动库存参数与本次通下库存域无关，不计入覆盖证据。

逐行复核完整提单构造：

- jd-sep `jd-sep-service/src/main/java/com/jd/sep/service/third/impl/JdPaasSubmitOrderServiceImpl.java:244–309`：地址、终端、购物条目、商品、价格、数量、运费、税费、订单、优惠券、金额、促销；没有库存域构造。
- fin-point-mall `fin-pointmall-infra-impl/src/main/java/com/jd/fin/pointmall/infra/right/gateway/impl/JdPassSubmitOrderGatewayImpl.java:228–298`：同类提单域，并含发票；没有库存域构造。
- 两者均取得购物条目对象后供域参数关联；库存标记应关联条目，不是仅订单级透传。现状主要为单购物条目，不借本需求新增多商品提单能力。

事实：当前本方提单没有该库存域/标记。暂判“要改底层”，**独立 gap 对抗前不视为过闸**。

## GE-27-2 完整类型与伊藤自查

完整读取两仓商品枚举常量区，保留原始快照：`jd-sep-ware-types.java`、`fin-point-mall-ware-types.java`。两仓均明确区分京东商品、VOP、自定义、商羚、虚拟勋章、数字藏品、公益能量、支付券、虚拟商品、预付卡、伊藤、京豆、积理、平台商品及衍生类型、红包、寄件、问诊、读书、体检、科技券、PLUS 异业/券包；不能把全部实物归为通下 SKU。

- 两仓 `ExchangeWareTypeEnum.isSku`：jd-sep 枚举文件226–228、fin-point-mall 241–243，均只认 SKU 常量；不是 isNeedSku（后者含 VOP）。
- 新链路 `ERPOrderHandlerImpl.java:84–100`：通下分支要求 ERP 活动、SKU 商品和 ERP 兑换单同时成立；伊藤 GIFT 不满足 SKU。
- 老链路通下调用定位：`ExchangeCreateOrderExtStandardHorzService.java:224`；老链路标准入口的类型保护尚需补完整核验，不用新链路结论外推所有租户扩展。
- 老链路 `ExchangeTimeoutStrategyEnum.java:13–17` 完整策略区不含 GIFT；伊藤库存同步另有 `SyncYtNecStockWorker`。不修改伊藤外部库存。

边界：VOP/ECLP/伊藤等独立链路不自动纳入。本轮已主动自查伊藤，但老链路扩展入口覆盖仍保留待核验，不能写“全链路无影响已证明”。

## GE-27-3 SDK 与外部契约

实际扫描本机 `/Users/cuizhaoming1/.m2/repository/com/jd/trade2` 下全部249个 jar 的所有 class 内容：目标字节串 canLocateQqdSite 0命中、0读取错误。原始清单/结果保存在同目录 `sdk-field-scan-20261027.json`。

这只证明当前本机缓存的该包域未见目标字段，**不证明库存服务不支持、不证明已安装依赖就是线上实际版本**。false 的类型、直挂字段或扩展 map、在哪个库存阶段读取、不开预占是否生效，仍是外部契约盲区。未取得 JoySpace 单元格或库存消费端文档。不将旧设计中的 setter/map 示例当可运行方案。

## GE-27-4 实际 codegraph 影响面

实际 query 已定位两构造类；status 显示两仓索引存在。随后 impact depth=3：

- jd-sep：47节点、46边，以提单类为根；包含通下服务接口、标准创建订单入口、各域构造方法。
- fin-point-mall：41节点、40边，以提单构造方法为根；包含网关接口、ERP权益发放入口及各域构造方法。

完整 affected 清单保存在本目录两份 `trade-impact-*-20261027.json`，不只保存上述抽样。**数量是指定根/深度下的图结果，不是全系统影响总数。** 图索引的 fin-point-mall 构造起始行为224，release为228；不能直接使用图行号支持当前代码事实，也未据 stale 图宣称扣分/回滚路径影响已查全。

按 release 已复核要害：两仓通下构造、商品类型、现有异常返回。尚须设计阶段核验发布开关、真实库存消费链、外部错误码路由、运费回归及完整逆向影响；本文件不宣布 design 完成。

## GE-27-5 失败与回归约束

两个提单网关遇到非超时 Throwable 均有记录后继续返回 success=false 的路径（老174–198，新173–196）。新增库存域如被外部拒绝，必须联调验证确定失败与未知结果区分，不能绕过028的未知结果保护。

验收目标是不定位秒送门店且正常配送，不只证明传参。多SKU/数量变化、零元与非零元、运费与税费、两条路由均应做回归；不修改活动库存、不打开新预占、不自动重推历史卡单。

## 读取清单

主流程实际 git show/Read/grep：上述两提单构造类、两商品类型枚举、ERPOrderHandlerImpl、ExchangeCreateOrderExtStandardHorzService调用段、ExchangeTimeoutStrategyEnum、两仓全部Java目标检索、两仓pom trade依赖命中；实际读取249个本机trade2 jar的class字节；实际执行codegraph status/query/impact。

知识来源和加载内容见同目录知识记录；未完成的下钻明确保留。独立代理因429未产出证据，本文件不冒充其工作或审核报告。
