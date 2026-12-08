# Extract 清单审核报告 — Round 1

> 审核对象：`docs/prd/PRD-2026-010/extract/v1.md`
> 审核时间：2026-07-30
> 代码来源：jd-sep `origin/release` 分支，本人独立查证（非复读 baseline.md）

## Verdict: 有严重需回修

---

### 阶段1 独立判定表（看主流程依据前落盘，不得回改）

> 代码独立查证过程：读了 ActivityWareInventoryJobDto / ActivityWareInventoryJobQuery / ActivitySupplementRecordMapper.xml（全字段 selectCols）/ ActivityWareInventoryJobResult / copyActivityWareInventoryJobsResultProperties / ActivityWareInventoryJobService 接口 / ActivityWareInventoryJobServiceImpl / ActivityWareInventoryJobAddHandler.checkParam / ActivityWareInventoryJobEditHandler / ActivityWareController 全接口列表 / InventoryTaskStatusEnum（全枚举）/ ActivityWareInventoryServiceImpl（buildIsStock + addStock 逻辑）。两核心仓查完（fin-point-mall 无此能力，只在 jd-sep）。

| 需求点 | 我判类型 | 我独立查后判的 gap 档 | 我判边界该怎么圈 | 我核代拍依据成不成立 | 有无越界/破边界 |
|--------|---------|------------------|--------------|-------------------|--------------|
| FP1 批量创建 | 消费写类（写批量任务记录）+ 配置型预设 | **要改底层** — `ActivityWareInventoryJobService` 接口只有 `saveAndUpdate`（单条）/ `getInventoryJobPageList` / `findPendingJob` / `getJobById`，无任何 saveBatch 方法；Mapper 无 batchSave；AddParam 入参为单条字段（`Integer addStock`, `Date supplementDate`）无 List 结构；笛卡尔积展开逻辑不存在。batchId 维度同 FP2 一并缺失。 | 建任务不扣库存，创建时只需校验"预设时刻在活动范围内"；执行时复用 worker；批量创建语义 = 多条单条等价记录一起入库。边界：不验证"N条任务合计追加量是否超过当前可用库存"（那是执行时才算，与当前时间无关）。 | 代拍 D1（统一量）依据充分：大促主场景 + 最简表单；D6（1000 条上限）依据合理（防 G1 worker 过载）。其余 D2-D8 均为 UX 或技术后果推导，自决合理。 | 无越界 — 确认 jd-sep 内部，fin-pm 只读同步，不涉逆向/退款/物流 |
| FP2 批次归组+批量撤销 | 状态流转类（Processing→已撤销）+ 消费写（撤销写操作） | **要改底层** — `ActivityWareInventoryJobDto` 全字段核对：id/activityId/wareId/activityWareId/stock/yn/status/supplementTime/created/createdBy/modified/modifiedBy/remark/spuId，**无 batchId/groupId**；Mapper XML selectCols 同样无 batch_id；EditHandler（deleteJob 实现）仅单条软删（置 yn=0），无批量入口。 | 撤销边界：仅 Processing 状态；Success/Fail 不动（已执行=库存已落库，逆向=CN5 越界）。撤销实现方式未定：直接 yn=0（任务消失）还是加 CANCELLED 状态（保留历史可见）——这是未明确的设计决策（见 F-04）。 | 代拍 D4（二次确认）依据充分；D5（只撤 Processing）与现状 deleteJob 语义一致且 CN5 过闸。 | 无越界 — "撤销已执行任务回退库存"已在清单 §六"已排除追问"中明确排除，CN5 过闸正确 |
| FP3a 状态"补了没"+失败原因透出 | 展示聚合类 | **要改底层(小) — 非纯配置/展示** — 独立查代码确认：① `ActivityWareInventoryJobResult`（shop-api 返回对象）只有 7 个字段（id/businessType/activityId/wareBusinessId/wareId/supplementDate/stock），**无 status、无 remark**；② `copyActivityWareInventoryJobsResultProperties` 显式只 set 这 7 个字段，不含 status/remark；③ `ActivityWareInventoryJobQuery`（mapper 结果承接层）字段为 id/activityId/wareId/activityWareId/supplementTime/supplementTimeStr/stock/spuId/status，**无 remark 字段**。 这意味着：即使 Mapper selectCols 已查出 remark，Query DTO 接不住，remark 在映射时静默丢失，从未到达 copy 方法。修复链 = ①Query DTO 加 remark ②Result DTO 加 status/remark ③copy 补 set ④查 Handler 是否有 status=Processing 硬过滤（待阶段2 对照对抗报告）。涉及 jd-sep-domain、shop-api、web-soa 三层，属接口层改动，不是纯展示配置。 | 前端加列 + 后端接口链修复（3-4 处代码改动，无 DB schema 变更）。修复明确有界、工作量小，适合合并进 /design 统一出方案（与 FP1/FP2/FP3b 同批）。 | 无代拍决策冲突（D7/D8 依据成立）。 | 无越界 |
| FP3b 实际追加量"补了多少" | 展示聚合类 + 消费写(写实际量) | **要改底层** — DB 表 `se_activity_supplement_record` selectCols 全列核对：无 actual_stock 列；Dto 无 actualStock 字段；`addStock` 成功路径回写 DB：`ActivityWareInventoryJobDto.builder().id(...).yn(...).status(SUCCESS).modifiedBy(MODIFY_BY).build()`，**不写 actual_stock**；`buildIsStock` 削峰时 `jobQuery.setStock(stock)` 只修改内存中 jobQuery 对象，回写 DB 的 `saveAndUpdate` 用的是 Dto builder 不含 stock 字段 → 原申请值保持不变。 | 新增 actual_stock 字段（DB + Dto + worker 落库处补写 + Result 透出）。削峰场景：实际写入量 = 传给 doProcess 的 param.addedStock（即削峰后值），该值在 `buildIsStock` 中由 `jobQuery.setStock(stock)` 设置，执行前可拿到 → worker 可在成功回写时顺带写入实际量。 | 代拍 D7（同时展示预设量与实际量）依据充分（削峰真实存在）。 | 无越界 |

---

### 阶段2 对照表（读主流程依据后填）

> 先覆盖点名：对 FP3a 主流程判定档 vs 我判定档存在分歧（已落盘，不得回改）。再逐点对照。

| 需求点 | 主流程判/我判 | 主流程写的依据 vs 我核的 | 主流程漏判此点? | 分歧? | 以谁为准+处置 |
|--------|------------|----------------------|--------------|------|-------------|
| FP1 批量创建 | 主：要改底层 / 我：要改底层 | 主：addJob 单条、saveAndUpdate 逐条取 id，无批量入口。我核：完全一致，Service 接口 / Mapper / AddParam 均无批量能力。 | 否 | 无 | 一致，主流程正确 |
| FP2 批次归组+批量撤销 | 主：要改底层 / 我：要改底层 | 主：Dto 无 batchId 字段、deleteJob 单条软删。我核：ActivityWareInventoryJobDto 全字段核对确认无 batchId，Mapper selectCols 确认无 batch_id，EditHandler 确认单条。 | 否 | 无 | 一致，主流程正确 |
| FP3a 状态透出 | 主：**配置/展示** / 我：**要改底层(小)** | 主依据："status/remark 字段已存在，仅 list 出参未 set/前端未透出，不改底层模型"。我核：主流程依据**不完整**——① ActivityWareInventoryJobResult 无 status/remark 字段（主流程只说 copyMethod 没 set，漏说 Result DTO 本身也没这两字段）；② ActivityWareInventoryJobQuery 无 remark 字段（主流程完全未提，这是 gap 链条上游的漏洞——mapper 查出 remark 但 Query DTO 接不住，remark 在结果映射时静默丢失）；③ 对抗报告 gap-adversary.md 已发现 Handler 可能有 status=Processing 硬过滤（主流程在 §四 写"见 gap-adversary.md"但未将对抗结论回写进清单）。**v1.md §三 gap判定表和 §一 需求点3 均仍显示"配置/展示"，与自己委托的对抗报告结论相矛盾。** | 否（主流程对 3a 有判定，但判定档错误，且漏了 Query DTO 层的 gap） | **有 — 严重分歧** | **以我判为准（代码事实支撑）**：3a 应升档为要改底层(小)，合并进 /design。主流程需更新清单。 |
| FP3b 实际追加量 | 主：要改底层(小) / 我：要改底层 | 主：无独立 actual_stock 字段，削峰时内存 setStock 但回写 DB 仍是原申请值。我核：完全一致，addStock 成功路径 Dto builder 不含 stock/actual 字段确认。"小"评级合理（DB 加列 + worker 加写，有界）。 | 否 | 无（幅度评级轻微差异，不影响档位） | 一致，主流程正确 |

**阶段2 补充发现：**
- 对抗报告 gap-adversary.md 已明确指出 3a 应升档，并列出修正动作（Handler 去/参数化 status 过滤 + Result DTO 补字段 + copy 补 set）。但 v1.md 未更新。这不是"主流程与对抗意见分歧"，而是"主流程有对抗报告结论但没回写进清单"——是流程控制缺失，非判断分歧。

---

### Findings（按严重度排序）

| ID | 维度 | 严重度 | 需求点/位置 | Finding | KB/代码来源 |
|----|------|------|------------|---------|------------|
| F-01 | D1 准确性 | **严重** | FP3a / §一需求点3 + §三 gap判定表 | v1.md 对 FP3a 的判定档为"配置/展示 → 不走 design"，与代码事实和本项目自己的对抗报告（gap-adversary.md 结论：应升档为"要改底层小"）均相矛盾。根本原因：主流程漏掉了 `ActivityWareInventoryJobQuery`（mapper 结果承接层）**没有 remark 字段**这一上游 gap——即使 selectCols 查出 remark，Query DTO 接不住，remark 永远不会到达 copy 方法。因此"后端 list 出参补字段"描述的改动链比实际需要的改动链短：实际要改 Query DTO + Result DTO + copy 方法 + 可能的 Handler status 过滤，属接口层改动（jd-sep-domain / shop-api / web-soa 三层），应判"要改底层(小)"并纳入 /design 范围。v1.md §三综合结论"需求点 3a 配置/展示 → 不走 design"需要更正。 | jd-sep release `ActivityWareInventoryJobQuery.java`（无 remark 字段）/ `ActivityWareInventoryJobResult.java`（无 status/remark）/ `ShopHandlerUtilService.copyActivityWareInventoryJobsResultProperties`（未 set）/ `extract/gap-adversary.md` 升档结论 |
| F-02 | D2 完整性 | **一般** | FP2 / §一需求点2 + §七代拍D5 | 需求点 2"批量撤销"中，撤销后任务的状态/可见性未明确：现状 deleteJob = 置 yn=0（任务从 yn=1 列表消失），若批量撤销也只置 yn=0，商家撤销后看不到"已撤销"历史（任务彻底消失如未建过）。但代拍 D5 写"置为已撤销/软删"，"已撤销"语义暗示一个新的展示态，"软删"语义则指消失。两者不同：前者需新增第四个状态枚举值（CANCELLED），后者只改 yn=0。这个设计决策直接影响 /design 的数据模型（要不要加枚举值）和 /draft 的列表展示规格（撤销后列表是否保留该条），必须在清单阶段明确。现状 extract 未给出确定结论。 | jd-sep release `InventoryTaskStatusEnum.java`（3个值：SUCCESS/PROCESSING/FAIL，无 CANCELLED）/ `ActivityWareInventoryJobEditHandler`（editInventoryJob=单条软删 yn=0）|
| F-03 | D3 反作弊 | **一般** | FP1 / §六 R3 + §七代拍D6 | 批量创建入口的**批次级幂等防重**未结论化。现状 addJob 有 Redis uuid 防重（`SPE_ACTIVITY_WARE_INVENTORY_JOB_ADD` key），每条任务各自防重。批量提交接口：如果用户双击"批量新增"或网络重试，同一批次参数被提交两次，则会创建两组重复任务（例如 100 商品×20 天各展开一批，共 200 条重复任务）。届时 worker 到点会试图对同一商品/同一分钟执行两次 addStock。虽然 worker 已有分钟级 repeatCheck（同一分钟不重复扫），但 repeatCheck 是"同分钟只扫一次"而非"同商品同分钟只执行一次"——如果两条任务都在同一分钟被捞出（Processing），for 循环会逐条执行两次 addStock，可能造成多追加。清单应有批次提交防重的明确结论（方案：batchUUID 级 Redis 防重，对齐现状单条 uuid 机制）。 | jd-sep release `ActivityWareInventoryJobAddHandler.repeatCheck`（uuid 级，不覆盖 batch 级）/ `ActivityWareInventoryServiceImpl.doBusiness`（分钟防重只防"同分钟重扫"，不防"同分钟两条同商品任务"）|
| F-04 | D2 完整性 | 提醒 | FP3a / §三 gap判定表 | v1.md §三指出 3a 的 gap 为"list 出参对象 ActivityWareInventoryJobResult + copyActivityWareInventoryJobsResultProperties 没 set 这两字段"，但遗漏了 gap 链条的更上游：`ActivityWareInventoryJobQuery`（mapper resultType）无 remark 字段，导致 remark 在 MyBatis 映射时静默被忽略，不到达 copy 方法。改动点 C6 描述"list 出参补字段"应补上"Query DTO 补 remark 字段"这一步。（此为 F-01 的配套发现，属 F-01 回修时一并修复范围，单独列为提醒是为了明确 C6 改动点描述需更新。） | jd-sep release `ActivityWareInventoryJobQuery.java`（全字段无 remark）/ Mapper XML selectCols 含 remark 但 resultType 接不住 |
| F-05 | D5 越界 | 提醒 | FP2 / §六"已排除追问" | CN5 逆向辨别过闸正确："撤销已执行任务回退库存"已明确排除在范围外，边界划定合理。伊藤自查（R1）已识别为[研发]问题，处理正确。暂无越界严重问题。（此处为正向确认，仅做记录。） | extract §六 + CN5 辨别闸 + `ActivityWareInventoryServiceImpl.checkActivityParentAndChildren` 代码路径 |

---

### Summary

- 需求点数：清单 3 个主需求点（FP1/FP2/FP3，FP3 拆 3a/3b）/ 我核出应有 3 个（三点诉求均有对应）— 无漏需求点
- D1 判定档：FP1 Match / FP2 Match / FP3b Match / **FP3a Mismatch（严重，配置展示→要改底层小）**
- D2 遗漏：漏需求点 0 / 未落判定 0 / 🔴因子缺 0（E6 批次级幂等未结论化，一般）/ 撤销状态设计决策未明确（一般）
- D3 反作弊未堵：批次级提交防重未结论化（一般）
- D4 取舍未标：0（资损类 0）— 批量创建不含即时扣减，执行时 buildIsStock 已保护
- D5 越界/破边界：0
- 阶段2 分歧：主流程漏判 0 / 判定档分歧 1（FP3a 严重分歧，主流程判错且未回写自己对抗报告结论）
- **Verdict: 有严重需回修**

---

### 回修项（严重，交 extract）

**共 1 项严重（必须回修后才能进 /design）：**

**回修-1（严重）：FP3a 判定档升档**
- 位置：v1.md §一 需求点3「3a」段 + §三 gap判定汇总表 + §三综合结论
- 修改：将 3a 判定档从"配置/展示 → 不走 design"更新为"要改底层(小) → 建议走 /design"，纳入与 FP1/FP2/FP3b 的合并 /design 范围
- gap 描述需更新为：Query DTO 缺 remark 字段 + Result DTO 缺 status/remark + copy 方法未 set + 对抗报告发现 Handler 可能有 status=Processing 硬过滤（需在 /design 阶段一并核清）
- 改动点 C6 描述相应补全：增加"ActivityWareInventoryJobQuery 补 remark 字段"

**一般问题（可进 /design，但建议在 v1.md 补充）：**

1. **一般-1（D2）**：FP2 撤销后任务可见性未明确 — 在代拍决策 D5 中明确"撤销 = 新增 CANCELLED 枚举态（列表保留历史）"还是"撤销 = yn=0 软删（消失）"，选哪种影响 /design 的枚举方案和前端展示。
2. **一般-2（D3）**：批量创建批次级幂等防重未结论化 — 建议在 R3 中补充"批量入口采用 batchUUID 级 Redis 防重，对齐现状 uuid 机制"作为[研发]研究结论，防双击/重试产生重复批次。
