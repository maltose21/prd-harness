# 推理轨迹 · 批量化追加库存任务 design

> PRD-2026-007-batch · design 的 file:line 级技术引用 + 方案决策块。技术细节只进本文件，不进产品 PRD。

## 代码引用（file:line，release 分支）

### 现状执行链
- `jd-sep-web-worker/.../worker/task/ActivityWareInventoryWorker.java:19` `doWorker()` → 23 `activityWareInventoryService.doBusiness(null)`
- `ActivityWareInventoryServiceImpl.doBusiness`：分钟对齐（秒>30 进位、秒置0）→ `startAddStockJob(timeWithoutSeconds)`
- `startAddStockJob`：`findPendingJob(时刻)` → **单线程 for**：`buildIsStock(jobQuery)<=0 ? continue : addStock(jobQuery,count)`
- `buildIsStock`：查 `wareCommonService.getWareById`，`stock - preStock`；`if(addStock>stock){ jobQuery.setStock(stock) }` ← **封顶仅改内存**
- `addStock`（private）：成功分支 `saveAndUpdate(builder id/yn/status=Success/modifiedBy)` ← **不含 stock**
- `doProcess`：`activityWareService.addStock(newActivityWare, ware)` + `syncToCache(activityWare)`（删 `getActivityWareStockKey` 缓存键）

### 写入维度（回答 Q1）—— `ActivityWareServiceImpl.addStock:2274`
1. `activityWareMapper.addStock(activityWare)` — 活动商品维度
2. `managerRouter.addStock(wareBase)` — 商品维度（wareBase.setAddStock 本次增量）
3. `wareCommonManager.syncToCommonWare(wareBase)` — common 表
4. `if(spuId!=null)` → `activityWareSpuService.updateActivityWareSpu` — spu 统计
5. `if(sepConfig.isUseCacheStock(businessType, id))`：`needSlice ? appendSliceStockWarePreStock(APPEND) : stockCache.appendActivityWareStockAndWarePreStock`
→ **三层 + spu + 缓存/分片全覆盖，且分片支持 append**（`ActivityWareSliceServiceImpl.needSlice:59`）

### 数据模型
- 表 `se_activity_supplement_record`，mapper `jd-sep-dao/.../mappers/ActivitySupplementRecordMapper.xml`
  - `selectCols`（行6-7）：id, business_type, activity_id, ware_id, activity_ware_id, spu_id, stock, yn, status, supplement_time, created, created_by, modified, modified_by, remark
  - `update`（行113-133）set 块只有：yn / status / remark / modified_by ← **无 stock** (G3 证据)
  - `getInventoryBySupplementDate`（worker 扫描）：`yn=1 AND status='Processing' AND supplement_time=#{}`
- `ActivityWareInventoryJobDto` / `ActivityWareInventoryJobQuery`：无 batch/group 字段 (G2)
- 序列 `SequenceKeyEnum.SE_ACTIVITY_SUPPLEMENT_RECORD:190`（批次号可复用序列机制）

### 入口
- `ActivityWareController:266-289`：`/inventory/job/list`（find）、`/inventory/job/addJob`（add）、`/inventory/job/deleteJob`（edit=逻辑删）
- `ActivityWareInventoryJobAddHandler`：`repeatCheck`（uuId Redis 键，103行）+ `checkParam`（stock 0<x≤99999999、supplementDate 不早于当前/落活动窗）+ 单个 `saveAndUpdate`
- `ShopHandlerUtilService.buildInventoryJobModifyData`：新建 yn=有效/status=Processing/createdBy；已有 id 置 yn=无效（逻辑删）← 从不 set uuId (G2 证据)
- Result 模型 `ActivityWareInventoryJobResult`：id/businessType/activityId/wareBusinessId/wareId/supplementDate/stock/spuId ← **无 status/actualStock** (G4 证据)

## 方案决策块

**选中**：加 2 列（batch_id + actual_stock）+ 新批量入口做服务端展开 + worker 回写 actual_stock + 查询透出 status/actualStock/remark；撤销/部分失败复用。

**why**：
- 加列而非新表——batch_id/actual_stock 都是任务行的自然属性，加列后现状查询/worker 天然带上，mapper 只需 selectCols + update set + where 各加一处；新表要引 join，违奥卡姆。file 证据：mapper update set 块无 stock（G3）、无 batch 字段（G2）。
- 展开放服务端而非前端——校验（活动窗交集/时刻/防重）依赖后端活动数据，前端展开会重复拉活动信息且易与单条校验分叉。复用 `checkParam` 保两入口一致。
- worker 只加"回写内存已有的封顶值"——`buildIsStock` 已把封顶值 setStock 到内存 jobQuery，成功时随 status 一起 UPDATE 即可，不碰扣减逻辑，改动面最小、回归风险最低。

**取舍轴**：最小改动 + 与单条版行为一致 + 源头控量优先于执行侧改造。串行执行是否改并发——**不在方案里拍死**，标 A2 交产研按容量评估，因为"够不够"是容量数据问题无客观代码标尺。

**排除候选**：
- 复用 uuId 落库做批次——uuId 是缓存去重键、单条粒度、语义不符，且 buildInventoryJobModifyData 根本不 set 它，改它反而动防重逻辑。
- 前端展开——见 why。
- worker 改并发执行作为方案主线——过度设计，先上规模上限+监控，压力实测超限再改（A2）。

**置信**：G1-G4 gap 均 file:line 实锤 + 对抗 subagent 独立 CONFIRMED（三项全缺失），置信高。写入维度三层为代码实证（addStock:2274 五步）。串行放大风险为**推断**（未实测单分钟容量），标 A2 待产研，不写成实锤。

## 不收敛诊断
不适用——方案 1 轮收敛，无致命对抗洞回退。
