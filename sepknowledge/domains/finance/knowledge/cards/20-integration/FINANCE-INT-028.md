---
schema_version: 1
id: FINANCE-INT-028
type: integration
title: 定时追加库存任务（stock-append-task）
domain: finance
tags:
- 能力贯通线
- stock-append-task
- 定时追加库存任务
- 设置库存任务
- 指定时间 + 追加数量
- 追加库存任务成功
- 删除
- 活动库存
summary: 定时追加库存任务；arch=jd-sep；贯通线节点体（man配置→shop设置→C端使用→接口→后端）
confidence: tentative
source_refs:
- domains/finance/knowledge/architecture/capability-graph.yaml#capabilities
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 90
version: 1
related: []
fields:
  legacy_id: finance-cap-stock-append-task
  legacy_type: section
  legacy_path: domains/finance/knowledge/architecture/capability-graph.yaml
  legacy_line: 757
  legacy_end_line: 792
  last_verified_basis: legacy_index_generated_at
  arch: jd-sep
  upstream: jd-sep
  downstream: 见原文
  sink_flag: 待确认
code_refs: []
gaps:
- 动作
---

# 定时追加库存任务（stock-append-task）

## 定义
定时追加库存任务；arch=jd-sep；贯通线节点体（man配置→shop设置→C端使用→接口→后端）

## 结构
stock-append-task:
    name: 定时追加库存任务
    category: 商品·活动·库存
    shape: 消费写类               # 写"库存追加任务"记录，到点由 job 执行追加；配置态+定时驱动
    trigger: [request, config, job]  # request=shop 配置任务；config=任务是预设态；job=到点自动追加库存
    arch: [jd-sep]                # 商铺端 API 在 jd-sep web-shop（同活动商品盈余归还所在层）
    backend:
      - "capability-map.md ## 二、商品 · 活动 · 库存 →行:库存管理 (定时追加是库存管理下的商铺端配置能力，master 同库存在 jd-sep web-soa)"
      - "code-context/jd-sep.md ### release 2026-07~10 增量（2ac90a1d→4841d4baa1，2026-11-03 同步） →#### 定时追加库存任务批量化（feature_20260920_batchstock，PRD-2026-005 落地）: 批量版 4 接口+worker 回扫/校验/actual_stock 回写完整规则（批量能力 2026-10 已上线 release）"
    frontends:
      man:    { kind: none, note: "运营端无此配置入口；定时追加库存任务是商家(shop)对自己活动商品的操作" }
      shop:   { kind: page, ref: "frontend-context/shop-brand/_menu-and-pages.md ## 活动商品管理 →『设置库存任务』(活动库存列齿轮按钮→设置库存任务弹窗，含新增/删除任务)。⚠️齿轮=**单条版现状入口**(语义=对该行这一个活动商品操作)；批量能力后端已上线（batchAddJob/batchCancel/pageList/queryWareForBatch），前端批量入口形态以实际改版为准——见 entry_form_note" }
      client: { kind: none, note: "C 端不可见；到点追加后仅体现为活动库存增加，无独立 C 端入口" }
    api:
      - "shop 单条版: POST /activity/ware/inventory/job/list (任务列表) / /addJob (新增追加任务，含追加时间+数量) / /deleteJob (删除未执行任务) [from:代码 fed.shop-brand api/index.js]"
      - "shop 批量版(2026-10 release 新增): POST /inventory/job/batchAddJob (批量创建:多商品×日期范围≤30天×每日≤2时刻×追加量≤99999999，幂等键uuId) / /inventory/job/batchCancel (批量撤销:仅撤待执行任务,软删,撤0条不报错) / /inventory/job/pageList (执行结果查询页:全状态+yn=1过滤,⚠️按skuid搜索当前不生效) / /inventory/job/queryWareForBatch (批量选品:≤100个活动商品id,返回可追加数量+skipped清单,无分页) [from:代码 jd-sep-web-shop ActivityWareController.java:277-329]"
      - "backend: JSF SepShopActivityWareService.batchAddInventoryJob / queryWareForBatchInventoryJob / batchCancelInventoryJob / pageInventoryJobList（L284-300）；到点执行落库走库存 master(同 stock-manage)，worker 支持回扫窗口配置 inventoryJobScanBacktrackMinutes(0-60分钟)"
    trigger_detail:
      - "config: 商家在活动商品管理页为某活动商品预设『指定时间 + 追加数量』的追加任务(可多条)"
      - "job: 到设定时刻由定时任务自动把预设数量追加进活动库存(STK 域，追加非清零)"
    frontend_interaction:         # ★ 真实完整交互链(治§3A只画填表+看列表)
      - "进入: 活动管理→查看活动商品→活动商品管理页→活动库存列齿轮按钮"
      - "列表: 设置库存任务弹窗(补充时间/补充数量/删除操作 + 分页 + 空态)"
      - "填写: 新增任务→新增追加库存任务子弹窗(追加时间/设置时间/限购数量1~99999999件)"
      - "结果反馈: 确定成功轻提示『追加库存任务成功』+刷新列表；校验失败(必填)拦在弹窗内"
      - "二次操作: 任务行『删除』撤销未执行任务+刷新"
    risk:
      - "capability-map.md ## 二、商品 · 活动 · 库存 →行:库存管理 ★到点追加走库存 master(jd-sep DB CAS)，须判 fin-pm 分片缓存同步；追加是活动库存增量非基础库存"
      - "../requirement-analysis-spines.md →F-库存超卖(STK域，定时追加若与实时扣减并发须防超卖)"
      - "../thinking-factors.md →STK4活动库存(追加是增量分配非清零)/STK5缓存与主库一致性；T6定时触发(到点执行的失败重试/幂等)"
      - "frontend-context/shop-brand/_menu-and-pages.md ## 活动商品管理 →★PRD §3A 须覆盖完整操作链(进入→填写→提交结果反馈→异常态→二次操作→空态)，历史 PRD-2026-007* 只画填表+看列表=交互太薄的机制病样本"
    reuse: "定时追加库存任务=消费写类(写任务记录)+config预设+job到点执行；入口在 shop 活动商品管理页(/activityShopManage)活动库存列齿轮，非 man；批量能力后端已上线(2026-10)：批量入口为页面级新接口(batchAddJob 等 4 接口)而非单商品齿轮弹窗内扩展，对齐 entry_form_note 预判；到点追加走库存 master(同 stock-manage 双真相源)；交互链完整含新增/删除/空态/结果反馈，勿只画填表+列表；父子店共享父库存(stockType=2)商品禁止创建定时追加任务"
    entry_form_note: "★入口形态判断(治 PRD-2026-010/011 实证病灶：把批量硬塞进单商品齿轮弹窗)：现状齿轮按钮是**单条版入口**——它在活动商品列表某一行的『活动库存』列内，语义=对**这一行这一个活动商品**设任务。当需求升级为**批量**(一次跨多个活动商品 × 多天 × 多时刻)时，操作范围已越过'单个商品'，继续挂在单商品行内齿轮里逻辑不通(用户从'某一个商品'的入口进不去'跨多商品'的事)。批量入口应升为**页面级独立入口**：活动商品管理页上的独立按钮/页签(如『新建追加计划』『计划管理』『查看追加记录』)，与齿轮并存(齿轮留作单条现状)。这是产品自决(UX 形态自己拍)，但『单条→批量要不要换入口形态』这一判断必须显式过一遍、结论写进 §3A，不默认沿用齿轮。对齐 requirement-analysis-spines.md F-入口形态错配。**2026-10 后端已落地批量 4 接口（batchAddJob/batchCancel/pageList/queryWareForBatch），验证了页面级入口预判；前端改版情况以下次前端档案刷新为准。**"

  # ═══ 七、平台 · 数据 · 通用（agent 铺增强版，前端锚到区块级+后端三套完整链路）═══
  # ── 数据统计 / 看板（真相在外部 sep-dc-api）──

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `domains/finance/knowledge/architecture/capability-graph.yaml#capabilities` |
