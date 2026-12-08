---
name: sepknowledge-prd-2026-005-batch-inventory-task
description: "PRD-2026-005 活动商品追加库存任务批量化——单条版release已存在,4gap经对抗证实,PM砍撤销逆向;2026-07-24全流程跑完(extract→design→draft L1→prototype→deliver)待终审+harvest"
metadata: 
  node_type: memory
  type: project
  originSessionId: d7d68f6d-17d3-483a-a739-535a6c4b0abf
  modified: 2026-07-24T10:17:33.017Z
---

# PRD-2026-005：活动商品「追加库存任务」批量化升级

需求：把商家后台"活动商品定时追加库存任务"从单条手建升级为批量（日期范围×每日时刻×多商品×每日量展开成一批定时任务）+ 批量管理含撤销 + 执行结果可见。需求方运营/商家，商家后台操作。2026-07-23 进行中。

**关键代码基线（extract 阶段查实）**：单条版**在 jd-sep release 已完整存在**——表 `se_activity_supplement_record` + shop handlers(`ActivityWareInventoryJobAddHandler`建/`QueryHandler`查/`editInventoryJob`单条删) + worker `TaskTypeEnum.INVENTORY_WORKER(33)` 到点按分钟批量扫描执行、落 status+remark。**不是从零做**。

**4 个真 gap（对抗 subagent 独立查两仓证实，无现成能力被漏）**：①无批量创建（创建严格单条）②无批量撤销+无批次字段(表无batch_id)③执行结果不透出(查询硬编码只返"等待+未来"、返回体无status/remark)④"实际补充量"未记录。新架构 fin-point-mall 仅枚举stub无实现→纯jd-sep老架构。
> 防误判：`addActivityWareStockBySpuId`(按spu立即批量加,仅POP积分加价购)不是"批量定时创建",勿冒充。

**PM 收敛决策（2026-07-23）**：①撤销只撤未执行(批量删)、已执行留记录不逆向→**CN5库存逆向整条砍掉**,复杂度大降 ②每商品一个量 ③跳过非法+留痕 ④过期不补(库存会错) ⑤任务维度/每日时刻交AI定:定为"活动商品×精确时刻×量"、每日允许多时刻(执行侧零改动)。

**状态（2026-07-24 全流程跑完）**：extract(v2收敛)→design(方案+两阶段对抗,致命洞0)→draft(v1→v3 L1,Reviewer抓出"库存校验时机造假"已修)→prototype(3张真图,真实element-ui渲染)→deliver(final.md 160行+Word双版,2维验证抓5问题全修)。**待PM终审 → /harvest 采集**。产出全在 docs/prd/PRD-2026-005/。
> 设计要点：沿用现有单行任务模型+worker执行引擎(执行侧几乎不动),增量改批次字段/批量展开/查询透出/worker回写实际量/加已过期终态。工作量中。深查铁律纠错2处(库存校验只在执行时非创建时、青绿现状不拦本功能)。伊藤影响作为R7交研发(伊藤有外部库存对接特殊逻辑)。
> ⚠️ 原型深层弹窗真实渲染未打通(初始化依赖链+报错),用真实element-ui组件+真实源码结构还原,记录在 docs/prototypes/PRD-2026-005/_render-notes.md。
