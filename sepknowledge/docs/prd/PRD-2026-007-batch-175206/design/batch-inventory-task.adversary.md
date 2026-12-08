# 对抗报告 · 批量化追加库存任务 design

> PRD-2026-007-batch · 独立 Explore + codegraph subagent（干净上下文，敌对产研，尽力打穿）· 2026-07-27

## 阶段 1：查产出物（验方案五段实锤 / 影响面 / 是否放大存量坑）

对方案 4 个 load-bearing 技术断言逐条独立查代码复核（release 分支）：

| 断言 | 对抗裁决 | 证据（file:line）|
|------|---------|------|
| A 写入维度=活动商品+商品+公共三层原子写 | **CONFIRMED** | `ActivityWareServiceImpl.addStock:2274`（@Transactional:2273）：活动商品 `activityWareMapper.addStock:2275` → 商品 `managerRouter.addStock:2283` → common `syncToCommonWare:2290`；spuId 在则更 spu :2297-2306；缓存/分片 `isUseCacheStock:2309`→`needSlice?appendSliceStockWarePreStock:appendActivityWareStockAndWarePreStock:2311-2315` |
| B 分片商品支持追加 | **CONFIRMED** | addStock:2311-2313 `needSlice` 分支 `appendSliceStockWarePreStock(...,APPEND)`；`doProcess`/`addStock` 全路径无阻断分片追加的 guard。→ extract RD5"分片可能被限"猜测**证伪，已撤回** |
| C 实际追加量未持久化（G3 前提）| **CONFIRMED** | `buildIsStock:187` `jobQuery.setStock(stock)` 仅内存封顶；成功 UPDATE `ActivitySupplementRecordMapper.xml <update id="update">:113-133` set 块仅 `yn/status/remark/modified_by`——**无 stock 列**（insert save 有 stock:83/101，update 没有）。封顶值只流向 `param.setAddedStock:202` 做写入，记录行保留原计划值。G3 成立 |
| D worker 串行、无单分钟上限（5B 放大坑）| **CONFIRMED** | `startAddStockJob:146-161` 是普通 `for(:pendingJob)`——无 parallelStream/executor；`findPendingJob`→`getInventoryBySupplementDate` XML:135-146 **无 LIMIT**，返回该分钟全部 Processing 任务。放大坑真实存在 |

**放大存量坑维度检查**：方案第 5 段 5B **有**触碰存量链路（worker 执行链）+ **有**明写放大机制 + **给了 ≥1 缓解**（规模上限+监控+并发评估三层）。未触发"触碰存量链路却零讨论→回退"。✅ 无中等及以上洞。

## 阶段 2：查思考过程（读 reasoning「方案决策」块，拿代码事实反驳 why/取舍轴/置信/排除）

| reasoning 断言 | 对抗反驳尝试 | 结论 |
|--------------|------------|------|
| why "加列而非新表，现状 update set 无 stock" | 查 mapper update:113-133，确无 stock 列——why 的 file:line 有实据 | 站得住 |
| 取舍轴"最小改动+与单条一致+源头控量优先" | 与 why 一致，未见矛盾；worker 只加回写不碰扣减，确是最小改动 | 站得住 |
| 排除"复用 uuId 落库做批次" | 查 `buildInventoryJobModifyData` 确实从不 set uuId（uuId 仅 repeatCheck Redis 键）——排除理由有据 | 站得住 |
| 置信"串行放大为推断非实锤，标 A2" | 方案确未把"串行必然超时"写成实锤，标待产研容量评估——置信分级诚实 | 站得住 |

## 额外发现（对抗主动挖，方案需吸收）

1. **伊藤/青绿/父子店特判在 append 主路径根本不存在**：`doProcess:380-427` 无 green-plan/父子店/gift/伊藤 任何分支，也无 spuId 路由，只做存在性校验后 `addStock`。那些特判（`isJdGreenPlanBusinessType:251`、`checkActivityParentAndChildren:288`）都在 `bySpuIdAddStock:248`——而该方法 **grep 无调用方=dead code**；伊藤 gift 逻辑在 `preserveGiftStock:1107`，`doProcess` 从不调。→ **批量复用 doProcess 不会绕过任何单条版已有的保护**（因为单条版这条路本就没有这些保护）。**修正 extract RD4 与 design A4**：伊藤对本追加路径**不是新增风险**，诚实结论=「已自查，append 主路径无伊藤特判，批量不引入新伊藤风险」，而非"待研发确认伊藤安全"。
2. **缓存 ware-stock 对称性小疑点**（非阻塞）：非分片缓存分支 `appendActivityWareStockAndWarePreStock`（无 ...AndStock）与 isPayAndScore 分支 :1061 的缓存写法不同，值得确认缓存/DB 的 ware 库存对称；但因全在同一事务，缓存 throw 会回滚 DB，风险可控。

## 综合裁决
- 方案四大断言全 CONFIRMED，无致命洞、无中等及以上洞回退。方案主线成立。
- **需吸收的修正（已回写 design/reasoning）**：伊藤从"待确认风险"降级为"已自查不新增风险"（对抗证伪）；RD5 分片限制猜测撤回（对抗证伪）。
- 无需回弹 extract 重判档位（要改底层判定成立）。
