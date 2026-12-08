---
schema_version: 1
id: FINANCE-INT-032
type: integration
title: 商户管理 / 商户账户 / 供应商管理（merchant-mana…
domain: finance
tags:
- 能力贯通线
- merchant-manage
- 商户管理 / 商户账户 / 供应商管理
- 商户入驻/信息管理
- 供应商管理
- 供应商准入控制
- 白名单表格
- 商户主账号
summary: 商户管理 / 商户账户 / 供应商管理；arch=jd-sep；贯通线节点体（man配置→shop设置→C端使用→接口→后端）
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
  legacy_id: finance-cap-merchant-manage
  legacy_type: section
  legacy_path: domains/finance/knowledge/architecture/capability-graph.yaml
  legacy_line: 870
  legacy_end_line: 892
  last_verified_basis: legacy_index_generated_at
  arch: jd-sep
  upstream: jd-sep
  downstream: 见原文
  sink_flag: 待确认
code_refs: []
gaps:
- 动作
---

# 商户管理 / 商户账户 / 供应商管理（merchant-mana…

## 定义
商户管理 / 商户账户 / 供应商管理；arch=jd-sep；贯通线节点体（man配置→shop设置→C端使用→接口→后端）

## 结构
merchant-manage:
    name: 商户管理 / 商户账户 / 供应商管理
    category: 平台·数据·通用
    shape: 决策类
    trigger: [request]
    arch: [jd-sep]
    backend:
      - "capability-map.md ## 七、平台 · 数据 · 通用 →行:商户管理 / 商户账户 / 供应商管理"
      - "code-context/jd-sep.md ## 业务模块划分（基于 service 层 60+ 包） →### 商铺与运营模块: 『商户入驻/信息管理』(business 包)/『供应商管理』(vender 包)/『供应商准入控制』(venderSupplierWhite 包)"
    frontends:
      man:    { kind: page, ref: "frontend-context/man-fe/whitelist.md ## 信息架构 →『白名单表格』(一品多商供应商准入，对应供应商管理子能力)", note: "商户信息/商户账户运营侧无独立档案(散在 business/businessAccount 后端)，⚠️[待建]" }
      shop:   { kind: page, ref: "frontend-context/shop-brand/merchant-manage.md ## 信息架构 →『商户主账号』(查看/更换主账号 + 商户基本信息 + 商城配置)", note: "另见 account-manage.md 主/子账号管理" }
      client: { kind: none, note: "C 端用户不涉及商户/供应商管理" }
    api:
      - "man: GET /venderSupplierWhite/list + POST add|del (已核实, web-man 供应商白名单)"
      - "shop: GET /business/info、POST /business/changeMainAccount、/account/accountList (已核实, shop BFF→web-soa)"
      - "backend: web-man 配置 / web-soa 读(business/vender 模块)⚠️[待补] JSF provider 方法名"
    risk:
      - "capability-map.md ## 七、平台 · 数据 · 通用 →行:商户管理 / 商户账户 / 供应商管理 全部在 jd-sep（fin-pm ❌）"
      - "frontend-context/shop-brand/merchant-manage.md ## 信息架构 →更换主账号仅当前登录用户是主账号时可点(否则置灰)；主账号受保护(不可停用/删除)"
    reuse: "合并能力=商户信息+商户账户+供应商准入三子域，均 jd-sep；配置型走决策类专属 Step2-3(运营端鉴权 AUTH+身份双主体 自营vs供应商)；★商户账户是'商户积分账户管理'配置，非 jingbean-core 京豆余额账本，勿混"

  # ── 用户管理 / 用户中心 / 权限管理 / 人群圈选（合并能力）──

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `domains/finance/knowledge/architecture/capability-graph.yaml#capabilities` |
