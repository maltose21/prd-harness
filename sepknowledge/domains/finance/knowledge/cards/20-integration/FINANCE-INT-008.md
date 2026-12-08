---
schema_version: 1
id: FINANCE-INT-008
type: integration
title: C 端入口（client-entry）
domain: finance
tags:
- 能力贯通线
- client-entry
- C 端入口
- 前端客户端
- 商品详情
- 结算页
- 端入口
- finance
summary: C 端入口；arch=jd-sep；贯通线节点体（man配置→shop设置→C端使用→接口→后端）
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
  legacy_id: finance-cap-client-entry
  legacy_type: section
  legacy_path: domains/finance/knowledge/architecture/capability-graph.yaml
  legacy_line: 247
  legacy_end_line: 267
  last_verified_basis: legacy_index_generated_at
  arch: jd-sep
  upstream: jd-sep
  downstream: 见原文
  sink_flag: 待确认
code_refs: []
gaps:
- 动作
---

# C 端入口（client-entry）

## 定义
C 端入口；arch=jd-sep；贯通线节点体（man配置→shop设置→C端使用→接口→后端）

## 结构
client-entry:
    name: C 端入口
    category: 后台 · 入口
    shape: 展示聚合类
    trigger: [request]
    arch: [jd-sep]
    backend:
      - "capability-map.md ## 六、后台 · 入口（落具体部署单元） →行:C 端入口"
      - "cross-calls.md ## 9. 外部入口 → jd-sep 7 部署单元 →『web-client（C 端 BFF）』『JD Color / JOS 开放网关』(68 路由/25 controller)"
      - "code-context/jd-sep.md ## 工程结构（20+ 子模块） →### Web 接入层: 『前端客户端』(jd-sep-web-client 模块)"
    frontends:
      man:    { kind: none, note: "C 端入口仅 client 端" }
      shop:   { kind: none, note: "C 端入口仅 client 端" }
      client: { kind: page, ref: "frontend-context/jdreact-client/index.md ## 页面档案导航 →『商品详情』『结算页』", note: "整端入口(汇总档案，非单页)：JDReact 9 页集合，京东 APP 内积分兑换界面" }
    api:
      - "client: 经 web-client BFF → web-soa（68 路由/25 controller，47 consumer）；走统一网关靠 functionId 区分，非 REST 路径；子页 functionId 见各页档案"
    risk:
      - "frontend-context/jdreact-client/index.md ## 接口契约（C 端特有） →★成功契约 errorCode===1000(不是 0！errorCode:0 触发兜底页)；敏感字段(手机号/卡密/地址)3DES 加密下发"
    reuse: "C 端是三层下放使用环(man 配置→shop 设置→C 端使用)；本节点是整端入口聚合，具体能力(兑换下单/查询/取消/限购/积分明细)各有独立节点；C 端 functionId→web-soa JSF provider 方法名⚠️[待补:codegraph可核实]"

  # ── 对外兑换接入（兑鸥）──

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `domains/finance/knowledge/architecture/capability-graph.yaml#capabilities` |
