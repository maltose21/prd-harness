# PRD-2026-011 影响面分析（代码实锤，供 design 第4段）

> 来源：codegraph 深查 jd-sep（已 git diff origin/release origin/master 校验，release==master 无差异，结论对 release 成立）。
> 本文件是 solution-design 第4段影响面的证据底稿，file:line 级技术引用集中于此，不进 PRD 正文。

## 1. 表 se_activity_supplement_record 只有 1 个业务调用方 → 加字段安全
- callers 仅命中 `ActivityWareInventoryJobServiceImpl.java:24`（定时追加任务增删查唯一入口）。
- grep 表名全仓仅命中 `ActivitySupplementRecordMapper.xml`（6 处 SQL）+ `SequenceKeyEnum.java:190`（发号器）。
- 结论：加 batch_id/actual_stock/exec_time **不误伤存量功能**。⚠️ `save`(INSERT) 是全列显式插入（xml:75-110），新字段必须同步补进 INSERT 列表。

## 2. list 查询 vs worker 捞取是两套 SQL → 放开过滤只改 list 侧
- worker 捞取：`findPendingJob`(ServiceImpl:65)→`getInventoryBySupplementDate`，仅 `startAddStockJob`(ActivityWareInventoryServiceImpl:147) 调用；SQL 硬编码 `status="Processing"`(xml:140)。
- list 查询：`getInventoryJobPageList`(ServiceImpl:30)→`selectByConditions`(xml:10)，status 是条件 `<if>`；调用方 `ActivityWareInventoryJobQueryHandler:34`。
- list 侧 Processing 硬过滤在 Java 层：`ShopHandlerUtilService.buildActivityWareInventoryQuery:2359` `query.setStatus(PROCESSING)`。
- 结论：放开 = 改 :2359 一行，**不碰 worker 捞取**。

## 3. addStock 真实仅 1 处调用 → 回写实际量不误伤兄弟链路
- codegraph 报"20 callers"是同名污染（各 Mapper 同名 addStock）。按 receiver 精确 grep，`activityWareService.addStock(...)` 全仓仅 1 处：`ActivityWareInventoryServiceImpl.java:417`（worker 链路 doProcess 内）。签名 `ActivityWareServiceImpl:2272 boolean addStock(ActivityWare, WareBase)` @Transactional。
- 手动加库存/POP `bySpuIdAddStock` 走 `updateActivityWareBatchAndSpu`(ActivityWareInventoryServiceImpl:294)，**非**这个 addStock。
- 结论：回写实际追加量**只影响 worker 这一条链路**；且实际量已在入参 `activityWare.getAddedStock()`(:410 设值)，**回写可不改签名**。

## 4. saveAndUpdate 单条有事务但粒度单条 → 批量需自建事务边界
- `saveAndUpdate` @Transactional(rollbackFor=Exception.class)（ServiceImpl:50），但据 id 空否走 save/update，**粒度单条**。
- 业务调用方全是单条（AddHandler:44 / EditHandler:27 / worker 侧多处）。
- 结论：批量建单若服务端 for 循环调 saveAndUpdate，**每条独立事务，第5条失败前4条已commit不回滚**。须新增 @Transactional 批量方法（循环包同一事务）或按批次补偿。现状无任何批量入口。

## 5. batch_id 写入需动 4 个文件
- 入参 `ActivityWareInventoryJobAddParam`（现字段 addStock/supplementDate/spuId/uuId）。
- 落库 Model `ActivityWareInventoryJobDto`。
- 转换点 `ShopHandlerUtilService.buildInventoryJobModifyData(AddParam):2315-2333`。
- 落库 SQL `ActivitySupplementRecordMapper.xml` selectCols(:7)+save INSERT(:75-110)。
- 结论：batch_id 链路 = Param→Dto→build(:2315)→save(xml:75)。actual_stock/exec_time 同理；回写 actual_stock 还需在 update(xml:113) 补 `<if>` set 分支。

## 6. fin-point-mall 架构归属核实（核心原则#8）
- grep fin-pm 全仓 `supplement|appendStock|addStock|补库存|追加库存|库存任务|inventoryJob`：**零匹配**。
- grep fin-pm 定时 worker（Worker/Job/@XxlJob/@Scheduled 含 stock/inventory）：**零匹配**。
- 结论：fin-pm **无库存追加/补库存/定时任务能力**。本需求全链路落 **jd-sep**；fin-pm 仅经 binlog MQ(sep_data_sync) 只读消费 jd-sep 库存变更（现状既有链路，非本需求新建）。

## 7. 伊藤（GIFT）
- addStock 追加链路无伊藤/GIFT/业务组特殊分支（伊藤外部库存对接只在兑换/取消/归还链路）。
- 结论：✅ 已自查不影响伊藤。追加走活动商品库存通道普通 pre_stock+= SQL。
