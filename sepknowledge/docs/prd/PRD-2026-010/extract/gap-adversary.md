# Gap 判定对抗复核报告 — PRD-2026-010（extract Step 4.5）

> 对抗 subagent（上下文干净 + codegraph，Explore）独立查 jd-sep release 代码复核 4 个 gap 判定档。默认判错、尽力打穿。
> 结论：1/2/3b 确认，**3a 应升档**（漏看后端硬过滤）。

## 裁定表

| 判定 | 原档(v1) | 复核结论 | 关键证据 |
|------|---------|---------|---------|
| 1 批量创建 | 要改底层 | **确认** | Mapper 只有 save/update 单条、无 saveBatch/List 入参；shop-api AddParam 单条。前端循环单条技术可行，但与②强耦合（batchId 一旦加，批量创建同一 DDL 完成），独立降档无工程价值 |
| 2 批次归组+批量撤销 | 要改底层 | **确认** | Dto/DB 无 batch_id/group_id 字段（selectCols 全字段核对）；deleteJob 单条软删。无 batchId 则已建记录无关联，批量撤销无从实现 |
| 3a 状态"补了没"+失败原因透出 | 配置/展示 | **★应升档 → 需改后端接口+展示（无需改 DB）** | ① `ShopHandlerUtilService.java:2359` list 查询**硬过滤 `query.setStatus(PROCESSING)`** → 已执行(Success/Fail)任务后端根本没查回来（不是"前端没透出"）② `ActivityWareInventoryJobResult` 只有 7 字段（id/businessType/activityId/wareBusinessId/wareId/supplementDate/stock），**无 status/remark** ③ `copyActivityWareInventoryJobsResultProperties`(:2303) 也没 set。透出=去/参数化 status 过滤(Handler 改) + Result DTO 补字段(shop-api 改) + copy 补 + 前端加列 |
| 3b 实际追加量"补了多少" | 要改底层(小) | **确认** | `ActivityWareInventoryServiceImpl.java:185-191` 削峰 `jobQuery.setStock(stock)` 仅改内存；回写 DB(:227-231) `.stock()` 未传→保留原申请值；Dto/DB 无 actual_stock 字段 |

## 对 extract 的修正动作

1. **需求点 3a 判定档**：从"配置/展示"改为"**要改底层(小)——需改后端接口，无需改 DB schema**"。gap=list Handler 硬过滤 status=Processing + Result DTO 缺 status/remark。→ 3a 也进 design 范围（合并方案）。
2. 需求点 1/2/3b：判定档不变（确认）。
3. **改动点补充**：C6 拆细——去/参数化 list 的 status 过滤（web-soa Handler）+ Result DTO 补 status/remark + copy 方法补字段（原 v1 只写"前端加列+list 出参补字段"，漏了后端硬过滤这个拦路点）。

## 防过度设计确认

对抗确认"前端循环单条 addJob 实现批量创建"技术可行（防重 key 每次换 uuid 可绕过、事务单条不互扰），但批量撤销受"无 batchId"硬约束无法用前端方案实现，且 batchId 一旦加，批量创建自然在同一 DDL 完成 → 拆开降档无意义。**判定"要改底层"成立，非过度设计。**
