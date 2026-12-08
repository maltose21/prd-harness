# design reasoning — batch-stock-task（推理轨迹，术语豁免文件，file:line 级技术引用只进这里）

## 方案决策块

### 选中：复用单条 + 只加「批次归组维度」+ worker 零改动 + 结果轻透出
- **why**：
  - worker 已是「按分钟扫 status=Processing 且 supplement_time=当前分钟」→ for 循环逐条 `addStock`（`ActivityWareInventoryServiceImpl.startAddStockJob`）。批内每条=一条独立 pending 记录 → **worker 天然逐条执行，零改动**。这是"复用最大化"的锚。
  - 单条创建已有 `saveAndUpdate`（`ActivityWareInventoryJobServiceImpl.java`）+ 可用量校验 `buildIsStock` + 防重 `repeatCheck(uuId)`（`ActivityWareInventoryJobAddHandler.java:102`）。批量=在其上加「展开+批量落库+打批次标记」，不重造。
  - 状态/失败原因已落库：成功 `status(SUCCESS)`（`:227`）、失败 `status(FAIL)+remark`（`:216/244`），表列 `status`+`remark` 齐（`ActivitySupplementRecordMapper.xml selectCols`）。结果可见=透出已有字段，不新建执行链。
- **取舍轴**：最小改动 / 与单条语义一致 / 不碰库存内核与 worker（正确性风险最低）。
- **排除**：
  - ❌「新建独立批量任务表/新执行器」——排除理由：worker 逐条执行已够用，新执行器纯造轮子，且要重做库存追加与幂等，正确性风险高。有代码事实支撑（worker for 循环已支持多条）。
  - ❌「把批量塞进单商品行内齿轮弹窗」——排除理由：F-入口形态错配（行内齿轮语义=单商品，进不去跨多商品），且是 PRD-2026-010/011 实证病灶。
- **置信**：高。现状层全实锤（无盲区），改造顺现状证据走。

### G1 批次维度落点（file:line 实锤）
- 表 `se_activity_supplement_record` 现有列（`jd-sep-dao/.../ActivitySupplementRecordMapper.xml` `<sql id="selectCols">`）：id, business_type, activity_id, ware_id, activity_ware_id, spu_id, stock, yn, status, supplement_time, created, created_by, modified, modified_by, remark —— **无 batch/group/plan 列**。
- DTO `ActivityWareInventoryJobDto` / Query `ActivityWareInventoryJobQuery`（`jd-sep-domain/.../po/`）同样无批次字段。
- → 新增「批次标识」维度（列 + DTO 字段），单条创建可留空/自成批，向后兼容（`<if test>` 条件查询，空值不 filter）。

### G2 实际追加量未落库（file:line 实锤）
- `ActivityWareInventoryServiceImpl.buildIsStock`：`if (addStock > stock){ jobQuery.setStock(stock); }` —— 压到剩余可用量，**仅 set 到内存 jobQuery**。
- 成功回写 `addStock()`：`saveAndUpdate(ActivityWareInventoryJobDto.builder().id(...).status(SUCCESS).build())`（`:222-228`）—— **不带 stock**，故压缩后的真实量丢失，库里 stock 仍是原始预设量。
- → G2：成功回写时带上真实追加量（可落原 stock 列的"实际"语义或新增「实际追加量」字段，工程二选一，reasoning 倾向新增字段以保留"预设 vs 实际"对照，对齐代拍 D5）。
- 返回结构 `ActivityWareInventoryJobResult`（`jd-sep-shop-api/.../result/activityWare/`）字段：id, businessType, activityId, wareBusinessId, wareId, supplementDate, stock, spuId —— **无 status/remark/实际量** → 结果透出=补这三者。

### 无现成批量能力（深查铁律复核，file:line）
- `ActivityWareInventoryJobService` 接口仅 4 法：getInventoryJobPageList / saveAndUpdate（单条）/ findPendingJob / getJobById —— 无 batch add。
- `ActivityWareInventoryServiceImpl.bySpuIdAddStock`：按 spuId 查该活动下多活动商品 → `updateActivityWareBatchAndSpu` **立即**加库存；限 `POP_SCORE_AND_PAY_ACTIVITY`（积分加价购），且是即时执行非定时、不跨日期/时刻。**不覆盖本需求的定时批量展开**，不能顶替 G1。

## 放大坑实锤（5B 依据）
- 坑1 单线程：`startAddStockJob` 内 `for (ActivityWareInventoryJobQuery jobQuery : pendingJob){ ... addStock() }` 单线程；`doBusiness` 前置 `repeatCheck(timeWithoutSeconds)` 分钟级防重（同一分钟只一个实例跑）。→ 同分钟任务多=顺序跑，可能超时。
- 坑2 精确匹配：`getInventoryBySupplementDate` SQL `WHERE yn=1 AND status="Processing" AND supplement_time = #{supplementDate}`（等值，非 ≤）。→ 漏跑的分钟不回补。

## 不收敛诊断
- 无（对抗未发现致命洞，方案一轮收敛）。
