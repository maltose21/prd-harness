# 现状基线（代码实锤）— 定时追加库存任务单条版

> 来源：jd-sep `origin/release` 分支 + fed.shop-brand 前端源码，2026-07-30 一手查证。
> 用途：extract Step4.5 gap 判定的尺子 + F-放大存量坑 5B 的下游链路事实。

## 一、前端现状（fed.shop-brand，商家后台 PC）

- **入口**：活动商品管理页 `/activityShopManage` → 活动商品列表「活动库存」列内的**设置齿轮按钮** → 打开「设置库存任务」弹窗。[from:代码 fed.shop-brand src/views/sepActivityManage/components/StockTaskSetting.vue:153-166]
- **任务列表弹窗**：标题「设置库存任务」，顶部「当前可追加库存：N」；表格列=**补充时间 / 补充数量 / 操作（删除）**；底部分页；「新增任务」+「关闭」。空态=列表为空。[StockTaskSetting.vue:169-217]
  - ⚠️ 列表**只有补充时间/补充数量/删除三列，无「执行状态」「实际追加量」列** → 诉求③"补了没、补了多少"前端未透出。
- **新增任务子弹窗**「新增追加库存任务」：追加时间（单选，仅"指定时间"）/ 设置时间（datetime，精确到分 `HH:mm:00`）/ 限购数量（1~99999999 件）→ 取消/确定。[StockTaskSetting.vue:219-275]
- **提交**：确定成功轻提示「追加库存任务成功」+刷新列表；必填校验拦在弹窗内。**一次只提交一条**（addTaskEve→单条 addJob）。[StockTaskSetting.vue:114-137]
- **接口**（3 个）：[from:代码 fed.shop-brand src/api/index.js:977-990]
  - `POST /activity/ware/inventory/job/list`（列表，入参 businessType/activityId/wareId/wareBusinessId + 分页；出参 isStock + inventoryJobResults + totalCount）
  - `POST /activity/ware/inventory/job/addJob`（新增单条，入参 activityId/wareBusinessId/wareId/businessType/addStock/supplementDate/stock/**uuId(查重)**/spuId）
  - `POST /activity/ware/inventory/job/deleteJob`（删单条，入参 id + 上下文）

## 二、后端数据模型（jd-sep-domain）

表：`se_activity_supplement_record`（Mapper=ActivitySupplementRecordMapper）；实体 `ActivityWareInventoryJobDto`。[from:jd-sep release jd-sep-domain/.../po/ActivityWareInventoryJobDto.java + dao/mappers/ActivitySupplementRecordMapper.xml]

Controller：`jd-sep-web-shop .../controller/gw/ActivityWareController.java`，类级 `@RequestMapping("/api/activity/ware")`，三接口 findInventoryJobList / addInventoryJob / editInventoryJob(deleteJob 实为软删置 yn=0)；无 update/detail 独立接口。addJob 校验：addStock∈[1,99999999]、supplementDate≥当前时间且在活动 start~end 之间、防重 key=uuid；**无商品类型/分片/下架/活动状态限制**（与归还盈余库存不是同一套校验）。[from:jd-sep release ActivityWareController.java + ActivityWareInventoryJobAddHandler.checkParam]

| 字段 | 含义 | 与三诉求的关系 |
|------|------|--------------|
| id | 主键（SequenceUtil 逐条取） | 单条建 |
| activityId / wareId / activityWareId / spuId | 活动/活动商品定位 | — |
| stock | 补充的库存数量（预设量） | ⚠️ **无独立"实际追加量"字段**，实际追加≠预设时（削峰）现状只覆盖 stock/记日志 |
| **status** | 定时任务状态码 **Success/Processing/Fail** | ★ **诉求③底层已存在**：任务态现状就有，但 **list 出参 `ActivityWareInventoryJobResult` + `copyActivityWareInventoryJobsResultProperties` 未 set status/remark**，前端根本收不到 → 透出=出参补字段（展示改造，不改模型）[from:jd-sep release ShopHandlerUtilService.copyActivityWareInventoryJobsResultProperties] |
| yn | 有效/无效(1/0) | 删除=置 yn（软删） |
| supplementTime | 补充时间（精确到分） | worker 按此精确等值匹配捞任务 |
| remark | 备注（失败原因落这里） | ★ **诉求③失败原因底层已存在**：如"可用库存为0不可添加"/"插入库存失败"/异常 errMsg；同样未随 list 出参返回前端 |
| created/createdBy/modified/modifiedBy | 审计 | — |

- **无 batchId / groupId / 批次字段** → 诉求②"批次归组+批量撤销"要改底层。[from:jd-sep release ActivityWareInventoryJobDto.java 全字段 + agent 复核 se_activity_supplement_record 表无批次字段]
- **无独立 actual_stock（实际追加量）字段**：削峰时 worker 内存 `setStock(可用库存)` 追加，但**回写 DB 的 stock 仍是原申请值** → 诉求③"补了多少"需新增字段。[from:jd-sep release ActivityWareInventoryServiceImpl.buildIsStock/addStock]
- 状态枚举 `InventoryTaskStatusEnum` = SUCCESS(1,"Success") / PROCESSING(2,"Processing") / FAIL(3,"Fail")。[from:jd-sep release .../enums/InventoryTaskStatusEnum.java]

## 三、worker 执行链（jd-sep-web-worker，到点扫描）

- 任务注册：`TaskTypeEnum.INVENTORY_WORKER(33,"定时插入库存","activityWareInventoryJobHandler","inventoryJobTask",...)`，XXL-Job 调度。[from:jd-sep release TaskTypeEnum.java:165]
- 链路：`ActivityWareInventoryJobHandler.execute` → `ActivityWareInventoryWorker.doWorker` → `ActivityWareInventoryServiceImpl.doBusiness(null)`。
- **doBusiness 逻辑**（核心，F-放大存量坑锚点）：[from:jd-sep release ActivityWareInventoryServiceImpl.java:105-165]
  1. 取当前时间**按分钟对齐**（秒>30 进位，秒/毫秒置 0）→ `timeWithoutSeconds`（`yyyy-MM-dd HH:mm:00`）
  2. `repeatCheck(timeWithoutSeconds)` — **按分钟防重扫**（同一分钟不重复执行，幂等）
  3. `startAddStockJob(timeWithoutSeconds)`：`findPendingJob(分钟串)` **精确等值匹配**捞该分钟待执行任务 → **for 循环串行逐条** `buildIsStock` + `addStock`
- **buildIsStock 可用库存兜底**：可用库存 = ware.stock − preStock；≤0 则该任务标 FAIL "可用库存为0不可添加"；**追加量 > 可用库存时只追加可用库存量**（削峰截断）。[ActivityWareInventoryServiceImpl.java:167-196]
- **addStock 落库 + 状态回写**：`doProcess(param,businessType)` 执行插入库存；成功→status=SUCCESS；失败→status=FAIL + remark("插入库存失败"/异常 errMsg) + `Profiler.businessAlarm` 告警（UMP）。[ActivityWareInventoryServiceImpl.java:198-245]
- **单条手动执行**：另有 `executeStockJobById(id)` 入口（可单条触发）。
- 特殊路径 `bySpuIdAddStock`：仅 POP 积分加价购活动按 spuId 批量增库存；**青绿店铺拒绝新增库存** `isJdGreenPlanBusinessType`；**父子店拒绝新增库存** `checkActivityParentAndChildren`。[ActivityWareInventoryServiceImpl.java:248-320]

## 四、直接结论（喂给 gap 判定）

| 诉求 | 现状 | 判定初值 |
|------|------|---------|
| ① 批量创建（日期范围×每日时刻×多商品×每商品每日量→展开成批） | addJob 单条、save 逐条取 id、无批量入口 | **要改底层**（批量入口 + 批量展开 + 批量落库） |
| ② 批次归组 + 批量撤销 | 无 batchId 字段，deleteJob 单条软删 | **要改底层**（批次字段 + 批量撤销） |
| ③ 执行结果可见（补了没/补了多少） | status(Success/Processing/Fail)+remark 后端**已存在**；前端列表**未透出**；"实际补了多少"**无独立字段**（削峰时实际≠预设） | **配置/展示 + 部分要改底层**（透出=展示；实际追加量=可能补字段） |

## 五、F-放大存量坑（批量化+定时化，强制扫，命中）

现状 worker 是"单条稀疏"设计，批量会放大以下下游存量假设：

1. **worker 串行 for 循环 + 分钟精确匹配**：批量展开成 N商品×M天 条任务集中同一"每日时刻"，`findPendingJob(分钟串)` 单次捞出大量任务后**串行逐条** addStock，同一分钟任务量激增→单次 doBusiness 耗时拉长，可能跨过下一分钟窗口。缓解建议：分批/限流、监控单次执行条数与耗时告警。
2. **分钟精确等值匹配 = 错过即永久漏执行**（T6 定时触发）：`supplement_time = 分钟串` 精确匹配，某分钟 worker 未跑（宕机/漏扫/上一分钟超时挤占）则该分钟任务**永久 Processing 不补**。批量放大了"同一分钟集中"从而放大漏扫影响面。缓解建议：worker 捞"≤当前分钟且仍 Processing"的兜底补扫 + 超时告警。
3. **库存 master 写 → fin-pm 缓存/ES 最终一致同步延迟窗**：到点批量追加落 jd-sep 库存三层（活动商品层 stock+added_stock / 商品 SKU 层 / se_ware_common），执行后 `syncToCache` 只做 **Redis del**（删本活动商品库存缓存 key），**不主动推 MQ/binlog** 给 fin-pm；fin-pm 侧经共享 DB+binlog（`sep_data_sync`/`sep_es_sync`）单向只读同步分片缓存/ES（STK5 最终一致）。批量集中到点追加放大同步延迟窗口，C 端可兑量短暂滞后。缓解建议：产品接受最终一致 + 标注延迟预期；对时效敏感需与研发确认 binlog 同步延迟量级。[from:jd-sep release ActivityWareInventoryServiceImpl.doProcess/syncToCache + cross-calls §3]
