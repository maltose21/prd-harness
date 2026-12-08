# 技术方案草案 · 活动商品定时追加库存任务 批量化

> PRD-2026-007-batch · /design 产出 · 2026-07-27 · 供产研评审起点，不替代评审、不生成代码
> 覆盖 extract 判"要改底层"的 3 点：R1 批量创建+展开 / R2 批次归组 / R4 实际追加量持久化+状态透出。R3 批量撤销、R5 部分失败在此一并交代（复用为主）。
> 代码引用基于 `~/jd-repos/jd-sep origin/release`。file:line 级技术引用见同目录 `.reasoning.md`；对抗报告见 `.adversary.md`。

---

## 第 1 段 · 现状（已代码核实）

单条版全链路已存在，本方案是在其上做批量化。

| 层 | 现状能力 | 类/方法 |
|----|---------|---------|
| 商家入口 | 单条建/查/单条逻辑删 | `ActivityWareController` `/inventory/job/addJob`、`/list`、`/deleteJob` → `SepShopActivityWareServiceImpl` → 3 个 handler（Add/Query/Edit）|
| 服务 | 任务 CRUD | `ActivityWareInventoryJobService`：`saveAndUpdate` / `getInventoryJobPageList` / `findPendingJob` / `getJobById` |
| 数据 | 任务表 | `se_activity_supplement_record`（`ActivitySupplementRecordMapper`）；模型 `ActivityWareInventoryJobDto/Query`；序列 `SequenceKeyEnum.SE_ACTIVITY_SUPPLEMENT_RECORD` |
| 定时执行 | worker 按分钟扫描到点任务并执行 | `ActivityWareInventoryWorker.doWorker` → `ActivityWareInventoryServiceImpl.doBusiness` → `startAddStockJob`（单线程 for）→ `buildIsStock` + `addStock` → `doProcess` → `ActivityWareServiceImpl.addStock` |

**现状表字段**（mapper selectCols 核实）：`id, business_type, activity_id, ware_id, activity_ware_id, spu_id, stock, yn, status, supplement_time, created, created_by, modified, modified_by, remark`。
**状态枚举**：`InventoryTaskStatusEnum` = Processing(2) / Success(1) / Fail(3)。
**创建**：初始 `status=Processing, yn=有效`；`uuId` 仅做重复提交拦截（Redis 键，不落库）。
**删除**：`editInventoryJob` 逻辑删——置 `yn=无效`（UPDATE set 块只含 yn/status/remark/modified_by）。
**到点执行**：worker 每分钟对齐（秒>30 进位、秒置0）→ `findPendingJob(时刻)` 查 `yn=1 AND status='Processing' AND supplement_time=时刻` → for 逐条 `buildIsStock`（校验可用库存、封顶）+ `addStock`（三维度追加）。
**写入维度（回答 extract Q1）**：`ActivityWareServiceImpl.addStock` 一次原子写**三层**——活动商品（`activityWareMapper.addStock`）→ 商品（`managerRouter.addStock`）→ common 表（`syncToCommonWare`），有 spuId 再更 spu 统计，开缓存则 `appendActivityWareStockAndWarePreStock`，需分片则 `appendSliceStockWarePreStock`。**批量不改写入维度，完全复用单条到点逻辑。**

---

## 第 2 段 · gap（要改什么，为什么现状撑不住）

| Gap | 现状缺口（代码事实） | 为何必须改底层 |
|-----|---------------------|--------------|
| **G1 无批量入口/展开** | `addInventoryJob` 一次一条：Add handler `doProcess` 单个 `saveAndUpdate`，无 loop/展开。入参 `ActivityWareInventoryJobAddParam` 只有单个 `supplementDate` + 单个 `spuId` + 单个 `addStock` | 批量诉求要求"日期范围×每日时刻×多商品×每商品量→N 条"，无现成展开逻辑 |
| **G2 无批次标识** | 表/DTO/Query 全字段核实无 batchId/groupId；`uuId` 不落库 | 批量管理+撤销的地基——无批次列则本批任务在全表无法圈定、无法整批查/撤 |
| **G3 实际追加量未持久化** | worker 封顶 `jobQuery.setStock(可用库存)` 仅改内存；成功 UPDATE 的 set 块**不含 stock 列**（mapper 核实）| 诉求③"实际补了多少"——计划量 vs 封顶后实际量差异当前无处存、无处查 |
| **G4 状态未透出** | `status` 已落库，但商家查询结果 `ActivityWareInventoryJobResult` 无 status 字段（内部 Query 有，透出被丢）| 诉求③"补了没"——前端拿不到状态 |

R3 撤销、R5 部分失败无数据模型 gap（见第 3 段复用说明）。

---

## 第 3 段 · 改造方案

### 方案主线：加"批次+实际量"两列，新增批量入口做展开，worker 回写实际量，查询透出状态

#### 3.1 数据模型（G2+G3）
`se_activity_supplement_record` 加 2 列（DTO/Query 同步加字段）：
- **`batch_id`**（批次标识）：批量创建时用序列生成一个批次号，本批 N 条共享。查询/撤销按 `batch_id` 圈定。单条创建的历史任务 `batch_id` 可空（兼容存量）。
- **`actual_stock`**（实际追加数量）：worker 到点执行成功时回写真实写入量（封顶后的值）；未执行为空。

> 为何加列而非新表/复用 uuId：uuId 是缓存键语义、不落库且单条粒度；批次是持久分组维度，加列最小改动且天然支持按批次分页查询（mapper where 加 `batch_id` 条件即可）。

#### 3.2 批量创建入口 + 展开（G1）
- 新接口 `批量 addJob`（web-shop controller + SOA handler），入参：日期范围（起止日）、每日时刻、活动商品列表（多选，每项含 activityWareId/activityId/wareId/spuId）、每商品每日追加量。
- **服务端展开**：生成一个 `batch_id` → 对每个商品，取其活动可兑窗 `[startTime,endTime]` 与日期范围求交集 → 交集内每一天的该时刻生成一条候选任务 → **逐条复用单条版全部校验**（时刻晚于当前、落活动窗、追加量 `0<stock≤99999999`、同商品同时刻防重）→ 合格的 `saveAndUpdate`（带 batch_id，status=Processing），不合格入失败清单。
- **返回**：batch_id + 成功条数 + 失败清单（商品+跳过原因）。
- 展开逻辑**新写**，但每条落库/校验复用现状 `AddHandler.checkParam` + `buildInventoryJobModifyData` + `saveAndUpdate`。

#### 3.3 worker 回写实际量（G3）
worker 到点执行**两处回写 actual_stock**（UPDATE set 块加 stock 分支）：
- `buildIsStock` 封顶后（`jobQuery.setStock(可用库存)`）→ 该封顶值即将写入的真实量；
- `addStock` 成功后 `saveAndUpdate` 时把 `actual_stock=jobQuery.getStock()`（封顶后值）一并回写，与 `status=Success` 同一次 UPDATE。
- 失败分支 actual_stock 留空，status=Fail + remark（现状已有）。
> 只加"回写一个已在内存里的值"，不改扣减逻辑本身，改动面小、风险低。

#### 3.4 查询透出（G4）+ 按批次查询
- `ActivityWareInventoryJobResult` 加字段：`status`（状态）、`actualStock`（实际追加量）、`remark`（失败原因）。Query handler 把内部 Query 的这些字段映射进 Result（现状是丢弃）。
- `ActivityWareInventoryJobQueryParam` + mapper 查询条件加 `batchId`：支持"查某批全部任务"。

#### 3.5 批量撤销（R3，复用为主）
- 新增批量撤销入口：入参 batch_id（整批）或 id 列表（批内多选）。
- 服务端**前置校验仅 Processing**（已 Success/Fail 不可撤，见 CN5）→ 逐条复用现状逻辑删（置 `yn=无效`）。
- 无新数据模型，复用 `saveAndUpdate` 置 yn；依赖 3.1 的 batch_id 圈范围。

#### 3.6 部分失败+规模（R5，复用+配置）
- 部分失败=展开时逐条独立、失败入清单，非全有全无（3.2 已含）。
- 规模上限：配置项 `日期跨度 × 商品数 ≤ 阈值`（阈值走 `SepConfig` 配置，产研定值），超限入口直接拒并提示，防笛卡尔积爆炸（见第 5 段 5B）。

---

## 第 4 段 · 影响面（codegraph impact）

> impact 详见 `.reasoning.md`（含 callers/callees file:line）。要害点：

| 改动 | 影响的现有能力 | 要害/回归风险 |
|------|--------------|--------------|
| 加 2 列 | 现状单条建/查/删、worker 扫描均读同表 | 加列不改现有列语义；`selectCols` 需同步加列，否则新列查不出。存量行 batch_id/actual_stock 为空——查询/前端需容空 |
| worker 加 actual_stock 回写 | `startAddStockJob`→`buildIsStock`/`addStock` 是**单条版和批量版共用**的到点执行路径 | 回写对单条版任务同样生效（单条版任务也会有 actual_stock），属**增益非破坏**；但需确认单条版查询前端能容新字段 |
| worker 扫描量放大 | `findPendingJob` 单分钟返回条数、`startAddStockJob` for 串行耗时 | **核心回归风险**：见第 5 段 5B。批量放大同分钟到点任务数，串行执行可能超扫描周期 |
| 新批量入口 | 独立新增，不改单条入口 | 低；但展开校验须与单条 `checkParam` 完全对齐，否则两入口行为分叉 |
| `repeatCheck` 全局分钟锁 | `SPE_ACTIVITY_WARE_INVENTORY_JOB.format(801, timeStamp)` 是防 worker 同分钟重复触发的全局锁，非防单任务 | 批量下该锁语义不变（仍是"这一分钟 worker 只跑一次"），不受任务数影响；确认即可 |

---

## 第 5 段 · 验证（两视角并列强制）

### 5A 自身失效扫描（本方案引入什么新坑）
- **超卖**：追加库存复用现状 `addStock` 的三层原子写 + 缓存/分片 append，防超卖机制不变；批量不新增超卖面（追加是加库存，非扣减）。✅
- **幂等**：展开时"同商品同时刻防重"复用单条防重；批量重复提交由入口 uuId 拦截（沿用）。批次内每条 saveAndUpdate 独立。⚠️ 需确认：批量入口失败重试时 batch_id 是否重复生成（建议入口做批次级幂等）。
- **逆向（CN5）**：撤销只作用 Processing，已执行不可撤（追加是不可逆写）；不涉退款/库存归还。✅
- **限购/鉴权**：追加库存是运营后台写操作，复用现状商家后台鉴权；不涉 C 端限购。✅

### 5B 放大存量坑扫描（F-放大存量坑，本方案放大什么存量老坑）
> 本需求批量化+定时，必扫。触碰的存量链路 = worker 分钟扫描执行链。

| 存量坑（file:line 见 reasoning） | 怎么放大 | 缓解建议（方案须落，只标注不给=不合格）|
|--------|---------|--------------------------|
| `startAddStockJob` **单线程 for 顺序执行**，单条含多次 DB/缓存 IO（查商品→查活动→addStock 三层写→删缓存）| 批量后同分钟 N 条到点，串行处理耗时 ≈ N × 单条耗时；N 大时单分钟跑不完，挤压后续扫描周期，任务延迟甚至堆积 | **①源头控量**：3.6 规模上限（日期跨度×商品数≤阈值）②执行侧：同分钟任务分批/异步并发或限流（需评估 addStock 是否线程安全）③监控告警：worker 单次执行耗时 + 待执行积压条数，超阈报警 |
| 缓存删除 `syncToCache` 每条删活动商品库存缓存键 | 批量到点集中删 N 个键 → C 端并发读这些活动商品时缓存击穿、回源 DB | 削峰/错峰（同一批不建议全落同一分钟，入口可打散时刻——但需尊重用户选的时刻，故优先监控回源 QPS + DB 保护）|
| `findPendingJob` 单分钟全表扫 `supplement_time=时刻 AND status=Processing` | 放大后单分钟命中行数增多 | supplement_time + status 需有索引（确认现状索引）；规模上限间接控制 |

> 结论：本方案的放大风险集中在 **worker 串行执行**，缓解以"源头规模上限（必做）+ 监控告警（必做）+ 执行侧并发（视压力评估）"三层。已回喂 [研发]RD1。

---

## 第 6 段 · 与新架构/数据一致性

- 追加落 jd-sep 库存真相源（数据库三层）；fin-point-mall 经共享库直读 + 库表变更消息**只读同步**本地缓存（现状机制，最终一致），批量不改此链路。
- 批量把库存变更消息量放大 → fin-point-mall 侧同步压力同步放大，属存量链路延伸，纳入 5B 监控范围（库表变更消息积压）。

---

## 第 7 段 · 需确认行动表（每条带具体原因）

| # | 确认点 | 原因（什么盲区/风险逼出的）| 路由 |
|---|--------|------|------|
| A1 | 追加库存写入维度是否就是现状 `addStock` 三层（活动商品/商品/common+spu+缓存/分片），批量完全复用无需额外维度 | extract Q1；虽代码已证三层写，但"是否够、是否需再对称写某维度"是业务口径终判，破坏半径最大 | [产品]→评审 |
| A2 | worker 串行执行在放大后的容量上限、是否需改并发/分片执行 | 5B 核心放大坑；串行耗时 ≈ N×单条，需产研评估单分钟可承载 N | [研发] |
| A3 | 单次批量规模阈值取值（日期跨度×商品数） | 3.6/5B 源头控量，具体数值是调度/存储容量问题 | [研发]+[业务]BZ1 |
| A4 | ~~伊藤(GIFT)商品建追加任务是否安全~~ → **对抗已证伪，降级为知会** | 伊藤必查结论：append 主路径 `doProcess:380-427` 无伊藤/青绿/父子店任何特判（那些特判在 dead-code `bySpuIdAddStock`，伊藤逻辑在 `preserveGiftStock` 从不被 append 路径调用）。**批量复用 doProcess 不引入新伊藤风险**（单条版这条路本就无这些保护）。已自查，非待确认项 | 知会[研发] |
| A5 | 到点执行失败是否需手动重试入口 | 现状失败即 Fail 无重试；批量下失败条数增多 | [研发] |
| A6 | 存量单条版任务在加 actual_stock/batch_id 后前端查询容空 | 影响面：worker 回写对单条任务同样生效，存量行新列为空 | [研发] |
| A7 | supplement_time+status 是否已有索引，支撑放大后单分钟扫描 | 5B `findPendingJob` 全表扫 | [研发] |

> 无致命盲区需回弹 extract。方案主线（加 2 列+批量展开入口+worker 回写+查询透出）现状能撑，改动面可控。分片支持已代码证实（`needSlice` 分支），撤回 extract RD5 的"分片可能被限"猜测。
