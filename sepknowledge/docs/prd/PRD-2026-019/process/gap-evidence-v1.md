# PRD-2026-019 gap 证据包 v1（raw 代码取证，供 extract 消费）

> ⚠️ 本文件是**代码原始证据**，允许类名/表名/file:line。extract/v{N}.md 正文只写业务语言。
> 取证时间：2026-08-21（jd-sep + fin-point-mall 两仓 detached 在 `origin/release`、工作树干净，读工作树=读 release）。
> 取证方式：独立代码取证 agent（38 tool-uses，深查铁律核实"单条版存在+4gap"是否仍成立）。
> ⚠️ **新会话续做前先复核新鲜度**：本证据 2026-08-21 取，若距今 >30 天或 release 有相关 commit，extract Step1 前对关键 file:line 快速重核（见文末读取清单的验证命令）。

---

## 一页纸结论

**单条版在 jd-sep release 完整存在**（建/查/删/worker 四段闭环），新架构 fin-point-mall 仅枚举 stub 无实现。**4 个 gap 全部仍成立、无一被后续 commit 解决**：
- gap① 无批量创建（创建严格单条）
- gap② 无批量撤销 + 表无批次字段（batch_id）
- gap③ 执行结果不透出（查询硬编码只返"未来未执行"，返回体无 status/remark）
- gap④ 实际补充量未记录（表无字段，且执行时截断后的实际量丢失）

**伊藤**：worker 追加路径**不触碰**伊藤 CIY 外部库存预占链路（已证实）；但 worker 无 GIFT 特殊分支=伊藤商品定时追加只加内部库存、不同步外部伊藤系统，批量放大此隐患 → 交研发。
**放大存量坑**：worker 单线程串行 for 循环、全表扫（无 business_type 分片、无 LIMIT、按分钟精确匹配 `supplement_time =`），单条→批量后同一分钟堆积几十上百条，逐条 3~5 次 DB/缓存写 → 单轮耗时线性放大，可能跨分钟积压。

---

## 证据明细（raw 事实）

### 表结构 — `se_activity_supplement_record`
`jd-sep-dao/.../mappers/ActivitySupplementRecordMapper.xml:6-8`（selectCols=全字段）：
`id, business_type, activity_id, ware_id, activity_ware_id, spu_id, stock, yn, status, supplement_time, created, created_by, modified, modified_by, remark`
- **无 batch_id/批次字段**（grep `batch_id|batchId|批次` 命中空）
- **无"实际补充量"字段**：只有 `stock`（=计划量，DTO 注释 `ActivityWareInventoryJobDto.java:36`「补充的库存数量」）
- status 枚举 `InventoryTaskStatusEnum`：`SUCCESS(1) / PROCESSING(2) / FAIL(3)`——**无"已过期"终态**

### gap① 无批量创建 —— 仍成立
- 入口 `ActivityWareController.java:275-281` `@PostMapping("/inventory/job/addJob")` → `ActivityWareInventoryJobAddHandler.java:40-52`
- 入参 `ActivityWareInventoryJobAddParam`：`addStock/supplementDate/spuId/uuId` + 单个 activityId/wareId——**全单值无 List**
- grep `InventoryJobBatch|batchAddJob|InventoryJobImport` = 空；服务接口仅 list/add/edit 三方法，无 batch

### gap② 无批量撤销 + 表无批次字段 —— 仍成立
- 撤销 `ActivityWareController.java:284-290` `/inventory/job/deleteJob`（`editInventoryJob`）→ 传 id 置 `yn=UN_VALID(0)` 软删单条
- 无 batch_id 字段 → 按批次撤销物理不可能

### gap③ 执行结果不透出 —— 仍成立
- 查询构造 `ShopHandlerUtilService.java:2351-2371` `buildActivityWareInventoryQuery`：**硬编码** `status=PROCESSING`(:2359) + `supplementTimeStr=当前分钟`(:2368)，XML `selectByConditions` 用 `supplement_time > #{supplementTimeStr}`（Mapper.xml:34-36）→ **只返未来未执行**
- 返回体 `copyActivityWareInventoryJobsResultProperties`(:2303-2313) 只 set id/stock/supplementDate 等——**不 set status/remark**；`ActivityWareInventoryJobResult` 类本身无 status/remark 字段

### gap④ 实际补充量未记录 —— 仍成立（含隐蔽截断）
- 表无实际量字段
- **关键截断**：`ActivityWareInventoryServiceImpl.buildIsStock:185-191` 当 `addStock>可用库存` 时 `jobQuery.setStock(可用量)` 仅改内存；`addStock():202` 用 capped 值真正追加；但回写 DB `:222-229` builder **只 set id/yn/status=SUCCESS/modifiedBy、不 set stock** → DB 里 stock 仍是原计划量，**实际截断后加了多少永久丢失**

### 过期任务处理（PRD 需要）
worker 只扫 `supplement_time = 当前分钟`（精确等于，Mapper.xml:142）。错过那一分钟（宕机/重复锁 `repeatCheck:347-352`）→ 下一分钟不再扫到（等值非 `<=`），status 永停 PROCESSING → **过期即跳过、不补、无"已过期"终态**。手动补救 `SyncCacheController.java:70-82` `/executeStockJob/{id}` 单条重试

### worker 执行链（放大坑取证）
- `TaskTypeEnum.INVENTORY_WORKER(33,"activityWareInventoryJobHandler","inventoryJobTask")` → xxl-job 每分钟触发 → `doBusiness` 对齐分钟 → `findPendingJob` 扫 `status=Processing AND supplement_time=当前分钟`
- 扫描 SQL `getInventoryBySupplementDate`（Mapper.xml:135-145）：`WHERE yn=1 AND status=Processing AND supplement_time=#{}`——**无 business_type 过滤、无 LIMIT、无分片**
- 执行 `startAddStockJob:146-161`：**for 串行**每条 → `buildIsStock`(1次查询) + `addStock`（`ActivityWareServiceImpl.java:2274`：activityWareMapper.addStock + managerRouter.addStock + syncToCommonWare + 可能 updateActivityWareSpu + 缓存 append/slice，共 3~5 次 DB/缓存操作）
- ⚠️ `se_activity_supplement_record` 的 **DDL/索引未查到**（仓内无 .sql 含该表）→ "supplement_time 是否有索引"无法证实，放大坑的 DB 压力量级取决于此，**需研发确认建表索引**
- ⚠️ xxl-job cron"每分钟"来自代码对齐分钟逻辑推断（ServiceImpl:112-125）+ TaskTypeEnum 配置，**未查到 xxl 调度中心 cron 配置**（不在代码仓）

### 深查——现成能力边界（防误判）
- `ActivityWareAddStockBySpuIdHandler.java`（jd-sep-web-soa/.../pop/spu/）：是"**立即**按 spuId 批量加库存"——同步执行、无 supplement_time、限 `POP_SCORE_AND_PAY_ACTIVITY`、青绿禁用、父子店禁用。**与"定时批量建任务"是两回事，不可复用**
- fin-point-mall：grep `InventoryJobAddHandler|ActivityWareInventoryWorker|ActivitySupplementRecord` = 空；仅 `TaskTypeEnum.java:162`/`ResultCodeEnum.java:253-260`/`CacheEnum.java:494` 三处 stub，**无实现、不引用该表** → 新架构确认无此能力

### 伊藤取证
- 伊藤 = `ExchangeWareTypeEnum.GIFT(17,"伊藤商品",...,"se_ware_custom")`；外部库存对接=CIY（`preserveGiftStock/returnGiftStock`）
- CIY 预占触发仅在 `ActivityWareServiceImpl.java:598`(商品insert)、`:1018`(change)，条件 `GIFT.getCode()==exchangeWareType && !父店`
- worker 追加路径 `addStock:2274-2321` **逐行无 CIY/preserveGift/伊藤分支**（sed 2274,2321 grep=NONE）→ 定时追加对伊藤商品只更新内部库存、不同步外部伊藤系统。批量放大此隐患 → 交研发

---

## PM 历史决策（来自 PRD-2026-005，参考不照搬，须新会话重新与 PM 确认）
- 撤销只撤未执行（批量删）、已执行留记录**不做库存逆向** → CN5 逆向链路整条砍（复杂度大降）
- 每商品一个量（该商品所有日/时刻相同）
- 跳过非法项+留痕
- 过期不补（补会让库存错）
- 任务维度=活动商品×精确时刻×量，每日允许多时刻（执行侧零改动）
- 青绿不屏蔽（定时任务现状手动单条建=不拦青绿，拦的是"立即加库存"另一链路）
- 库存不足提示不阻断（执行时兜底为准）

---

## [读取清单]（新会话复核用）
- 分支确认：`git -C ~/jd-repos/jd-sep status`（应 detached origin/release）
- 表：`git -C ~/jd-repos/jd-sep show origin/release:jd-sep-dao/.../mappers/ActivitySupplementRecordMapper.xml`（核 selectCols 有无 batch_id/actual_stock）
- 建/查/删 handler + worker：`ActivityWareInventoryJobAddHandler` / `ActivityWareInventoryJobQueryHandler` / `ShopHandlerUtilService.java:2303-2371` / `ActivityWareInventoryServiceImpl.java:146-229`
- 现成能力边界：`ActivityWareAddStockBySpuIdHandler.java`（立即加≠定时批量）；fin-pm grep 三 stub
- 伊藤：`ActivityWareServiceImpl.java:575-609/2274-2321`（CIY 触发条件 vs addStock 无伊藤分支）
- 关键判断依据：4gap 全带 file:line 证实；伊藤 worker 无 CIY 已证；放大坑=串行全表扫已证；DDL索引/xxl-cron 未查到（标待研发）
