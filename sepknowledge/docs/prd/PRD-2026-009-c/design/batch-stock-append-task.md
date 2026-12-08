# 技术方案草案：活动商品定时追加库存任务 单条→批量

> ⚠️ 本文件是**供产研评审的草案**，非可开工终稿，不替代产研评审。技术判断来源已标注（实锤/推测/盲区），评审时重点核推测与盲区。
> 允许类名/接口/file:line（这份给产研看）。对应需求点 R1/R2/R3。

## 〇 需求与判定回溯

- 真实目的（剥离自带方案）：让运营/商家**一次**为多个活动商品、在一段日期内的多个时刻批量预设"到点自动追加库存"的任务，能成批管理与撤销，并看到每条到点真的补了没、补了多少。
- extract 判定 `[from:extract Step4.5]`：
  - R1 批量创建 → **要改底层**（gap：无批量入口/无 M×D×K 展开/无批次归组字段）
  - R2 批量管理+撤销 → **要改底层**（gap：无批次维度、无按批量撤销接口）
  - R3-a 状态可见 → **配置/展示**（status/remark 已落库，只差 API 透出+前端列）
  - R3-b 实际追加量可见 → **要改底层**（真 bug：实际追加量从不落库）

## 一 现状层（这能力现在怎么实现）

单条版全链路承载（均 jd-sep，release 核实）：

| 环节 | 承载 | 事实 |
|------|------|------|
| 建（前端） | `fed.shop-brand StockTaskSetting.vue` | 单商品行齿轮→弹窗→子弹窗建 1 条：追加时间(仅"指定时间")+设置时间(datetime,精确到分)+限购数量(1~99999999) |
| 建（接口） | `ActivityWareController` `POST /api/activity/ware/inventory/job/addJob` → `SepShopActivityWareServiceImpl.addInventoryJob` → `ActivityWareInventoryJobAddHandler` | 入参 `ActivityWareInventoryJobAddParam`（标量：addStock/supplementDate/spuId/uuId），一次一条 |
| 建（校验） | `ActivityWareInventoryJobAddHandler.checkParam` | addStock∈(0,99999999]；supplementDate 不早于当前、且 ∈[活动 startTime, endTime]；uuId 写 Redis 键 `SPE_ACTIVITY_WARE_INVENTORY_JOB_ADD` 防重复提交（**仅去重，不落库、不归组**） |
| 落库 | `ActivityWareInventoryJobServiceImpl.saveAndUpdate` → `ActivitySupplementRecordMapper.save` | 表 `se_activity_supplement_record`（15 列）；status=Processing；单对象 insert |
| 查 | `POST /inventory/job/list` → `ActivityWareInventoryJobQueryHandler` → `getInventoryJobPageList` | 按 activityId+wareId+activityWareId 分页；返回 `ActivityWareInventoryJobListResult{totalCount,isStock,inventoryJobResults[]}` |
| 单删 | `POST /inventory/job/deleteJob` → `editInventoryJob` | 软删（update set yn=0） |
| 到点执行 | xxl-job `activityWareInventoryJobHandler` → `ActivityWareInventoryWorker.doWorker` → `ActivityWareInventoryServiceImpl.doBusiness` | 每分钟触发 |

worker `doBusiness` 模型级事实（`ActivityWareInventoryServiceImpl`）：
1. 取整到分钟（秒>30 进 1 分）→ `repeatCheck(分钟串)`（Redis incr 防同分钟重复扫）
2. `startAddStockJob(分钟串)` → `findPendingJob` = `ActivitySupplementRecordMapper.getInventoryBySupplementDate` → SQL **`WHERE supplement_time = #{分钟串}`**（★精确等值匹配）
3. **串行 `for` 循环**逐条：`buildIsStock`（可用=基础 stock−preStock：≤0 标 FAIL；`addStock>可用` 则 `jobQuery.setStock(可用)` 裁剪——**仅内存**）→ `addStock`/`doProcess`（追加模式增量写活动库存+删缓存 `syncToCache`）→ 成功 `saveAndUpdate(status=SUCCESS)` / 失败 `saveAndUpdate(status=FAIL,remark=...)`

模型级关键事实：
- `InventoryTaskStatusEnum{SUCCESS(1),PROCESSING(2),FAIL(3)}` + `remark` **已落库** `[from:jd-sep ActivityWareInventoryJobDto]`
- **但** `ActivityWareInventoryJobResult`（透出给前端的对象）字段仅 `id/businessType/activityId/wareBusinessId/wareId/supplementDate/stock/spuId` — **无 status、无 remark** `[from:jd-sep ActivityWareInventoryJobResult.java]`
- **实际追加量丢失**：worker 裁剪 `setStock(可用)` 仅改内存 jobQuery；成功回写 `saveAndUpdate` 只 build `id/yn/status/modifiedBy`（**无 `.stock()`**）；`update` 的 `<set>` 子句只更新 yn/status/remark/modified_by（**不 UPDATE stock**）→ DB 里 stock 恒为**计划量**，实际补了多少无处可查 `[from:jd-sep ActivityWareInventoryServiceImpl:224 + Mapper.xml update]`

两仓核对：fin-point-mall **未迁移**此功能（其 `SyncStockJob` 是库存同步 job，与定时追加无关）`[from:codegraph fin-point-mall]`；全程 jd-sep。

伊藤盲区：到点追加走 `ActivityWareServiceImpl.addStock`，伊藤(GIFT) 有外部库存预占/归还 + 父子店库存为 0 特殊处理 `[from:jd-sep ActivityWareServiceImpl:1107-1139]`。批量放大调用频次的影响 `⚠️[需确认:研发]`。

## 二 gap 层（诉求 vs 现状差哪一点）

| 需求 | 精确 gap | 深查确认 |
|------|---------|---------|
| R1 | ①批量入口（活动级多选商品，非单商品齿轮）②M×D×K 展开逻辑 ③批次归组字段 batch_id | 已查全：`AddParam` 无 List 字段、`saveAndUpdate` 单对象、Mapper 无 foreach 批量 insert、表 15 列无 batch/group `[from:codegraph 查全]` |
| R2 | ①批次归组（batch_id 落库）②按 batch_id 批量软删接口 | 现状 uuId 仅 Redis 去重不落库，不能当批次号；deleteJob 单行软删 `[from:jd-sep]` |
| R3-a | result 对象透出 status/remark + 前端加列 | status/remark 已在表、已在 worker 写入，仅透出层缺口 `[from:jd-sep]` |
| R3-b | worker 追加成功后回写"实际追加量"落库（新增列 actual_stock 或复用 stock 语义分裂） | 实际量当前从不落库（§一已实锤）`[from:jd-sep]` |

## 三 改造层（要动什么）

**方案主线：批量入口在前端展开 or 后端展开？→ 选「前端收集参数 + 后端展开落库」。** 前端只传"日期范围+时刻集+商品集+每商品量"，后端 service 层笛卡尔展开成 M×D×K 条、一次 foreach 批量 insert、同一次调用生成同一 batch_id。理由见 reasoning「取舍轴」。

| # | 改动 | 具体 | 实锤/推测 |
|---|------|------|----------|
| C1 | 表加批次号 | `se_activity_supplement_record` 加列 `batch_id`（+ 可选 `actual_stock` 实际追加量） | 实锤需要（§二）；DDL 方案 `[推测:基于现有表结构,未验证 DBA]` |
| C2 | 批量创建接口 | 新增 `POST /inventory/job/batchAddJob`，入参含 商品列表 + 日期范围[start,end] + 时刻集[HH:mm...] + 每商品量映射；后端展开为 M×D×K 条 `ActivityWareInventoryJobDto`，同 batch_id，foreach 批量 insert | 可照抄 `ActivityIssuedChildrenTaskService.addActivityIssuedChildrenTaskByList(List)` 的 MyBatis `<foreach>` 批量 INSERT 写法 `[from:jd-sep ActivityIssuedChildrenTaskMapper.xml:108-136]` |
| C3 | 展开时逐条复用现有校验 | 每条展开出的时刻仍过 checkParam 现有规则（∈活动时间窗、不早于当前、量值域）；越界时刻/商品在展开阶段过滤并回报 | 实锤复用 `[from:AddHandler.checkParam]` |
| C4 | 批量撤销接口 | 新增 `POST /inventory/job/batchDeleteJob`，按 batch_id（+可选 status=Processing 过滤）批量 update set yn=0；**只撤未执行** | 复用软删 update，加 batch 维度 `[推测]` |
| C5 | 结果透出 | `ActivityWareInventoryJobResult` 加 status/remark/actual_stock；list handler 组装；前端列表加"批次/状态/实际追加量"列 + 批量撤销操作 | 实锤缺口 `[from:Result.java]` |
| C6 | 实际追加量回写（R3-b） | worker `addStock` 成功后，`saveAndUpdate` 的 build 增 `.actualStock(实际追加量)`；`update` 的 `<set>` 增 actual_stock 分支 | 实锤 bug 修复点 `[from:ServiceImpl:224]` |
| **C7** | **worker 放大坑改造（F1，最重要）** | `getInventoryBySupplementDate` 的 `supplement_time = #{分钟}` 改 **`supplement_time <= #{分钟} AND status = 'Processing' AND yn=1`**（补扫兜底，捞回漏网）；同一时刻任务量大时分批/异步执行削峰；单分钟待执行数超阈值 UMP 告警 | 见 §四风险 F1 `[推测:基于现状串行+精确等值,未验证并发量]` |

依赖波及（codegraph callees）：`saveAndUpdate`/`getInventoryBySupplementDate`/`addStock` 是本功能内部私有链路，改动不外溢到兑换主链 `[from:codegraph callees]`。

## 四 影响面层（改了碰倒什么）★

- codegraph impact：改动集中在 `ActivityWareInventory*` 家族（Handler/Service/Worker/Mapper/Result/Dto）+ 表 DDL + 前端 StockTaskSetting 组件。**不触碰兑换下单/扣积分/Saga 主链**（这些不读 se_activity_supplement_record）`[from:codegraph impact]`。
- 要害点（逐个过）：
  - `getInventoryBySupplementDate` file:Mapper.xml:135 — **C7 改此 SQL 是全局行为变更**：从"只执行本分钟"变"执行所有到点未执行"，需确保 status 流转正确（执行完必置 SUCCESS/FAIL，否则重复执行）。★最要害。
  - `repeatCheck(分钟串)` — 现按分钟粒度防重复扫；C7 改成 ≤当前分钟后，repeatCheck 仍按分钟串防"同一分钟多 worker 并发"，语义仍成立，但需复核。
  - `addStock`（活动库存 CAS + 删缓存）— 批量后调用频次放大（F2），并发原子性由现有 DB CAS 保证，缓存删除频次增。
- 风险逐条：
  - **缓存 key 迁移**：无 key 结构变更，仅删除频次增（fin-pm 分片缓存 STK5）。
  - **并发原子性**：多任务竞争同一活动商品可用库存，现有 CAS + 内存裁剪保证不超卖，但"先到先得、后到 FAIL"是既有语义（F3，由 R3 透出）。
  - **存量迁移**：加 batch_id/actual_stock 列，历史行该列为空 → 查询/展示需兼容 null（历史单条任务无批次号，展示为"单条"或空批次）。
  - **回滚对称性**：撤销只软删未执行任务，不涉库存回退（CN5：撤任务≠退库存），无对称性风险。

## 五 验证层（失效模式库审）

| 失效模式 | 结论 |
|---------|------|
| STK 超卖 | 已覆盖——追加走现有 CAS + 可用库存裁剪，批量不改单条扣减原子性；F2 只是频次放大 |
| E6 幂等 | 批量创建幂等：uuId 现有去重仅单条；**批量需新幂等键**（batch 级 uuId），防批量重复提交生成两批 → C2 须带 batch uuId，**需补** |
| **T6 定时触发（错过即漏执行）** | **现状精确等值匹配=命中此失效模式**：批量放大后本分钟扫不完→漏网永久不执行。C7 补扫兜底覆盖，**必做，不可只标注** |
| LIM 绕过 | 不适用（追加库存非限购计数） |
| CN5 逆向 | 已覆盖——撤销=撤未执行任务（正向取消），非退库存/退款，不越界 |
| 迁移 overlay | 不适用（纯 jd-sep 存量增强，不涉新老架构迁移） |
| 回滚对称 | 已覆盖（软删无副作用） |

## 六 对抗结论（两阶段）

- 阶段1 查产出物：
  - 致命洞 0；中等 2：①C2 批量幂等键遗漏（已在 §五补：批量需 batch 级 uuId）②C7 若只改 SQL 不保证 status 执行后必落终态 → 补扫会重复执行（已在 §四要害点标注：执行完必置终态）。
  - 小 1：actual_stock 是新增列 vs 复用 stock 字段——选新增列（不破坏"计划量"语义），落 reasoning 取舍。
- 阶段2 查思考过程：`选中「后端展开」` 的 why 有实据（前端展开会传 M×D×K 条大 payload + 前端算展开易错，后端展开可复用单条校验与 save）；取舍轴=一致性/复用，与 why 不矛盾；置信中（DDL 与并发量未实测，标盲区）。无硬伤。
- 处理：补了批量幂等键 + C7 终态约束两条，未回退主方案。
- 残留分歧：C7 削峰的并发量阈值、批次规模上限 → `🔧 待产研确认`（关联 Q-PROD1）。

## 七 需确认行动表

| 确认点 | 原因（什么盲区/风险逼出的） | 交谁 |
|--------|--------------------------|------|
| 单批规模上限（商品×天×时刻、总条数） | worker 串行+精确等值放大坑（F1）；且取决于运营真实批量规模——业务意图待定 | 产品（Q-PROD1）+研发 |
| C7 worker 补扫改造 + 削峰 + 告警 | T6 错过即永久漏执行，批量放大触发率；存量稳定性 | 研发（Q-DEV2） |
| batch_id/actual_stock 落库方案（加列 vs 批次主表） | 现状表结构盲区 + 影响 R3 结果聚合展示实现 | 研发（Q-DEV3）+DBA |
| 伊藤/父子店批量约束 | 外部库存系统调用频次放大 + 父子店"不允许新增库存"既有约束 | 研发（Q-DEV1） |
| 批量创建幂等键 | 批量重复提交防重（现状 uuId 仅单条） | 研发 |

## 八 方案结论（给产研的一句话）

- 核心改动：前端收批量参数、后端笛卡尔展开成 M×D×K 条同批次任务 foreach 批量落库；执行 worker 复用（但**必须**把"精确等值匹配"改成"≤当前时刻且未执行的补扫"，否则批量放大后漏执行）；透出状态+实际追加量、按批次撤销未执行任务。
- 影响面：集中在 `ActivityWareInventory*` 家族 + 表 DDL + 前端组件，**不碰兑换主链**；要害在 worker SQL 行为变更（C7）。
- 主要风险：①F1 worker 漏执行（C7 补扫兜底解决，必做）②批量规模上限未定（Q-PROD1）。
- 工作量档次：**中偏大**——前端新增批量入口页/弹窗 + 后端展开/批次/撤销/透出 + worker 改造 + DDL，环节多但每环都有单条版可复用，无新架构迁移。
