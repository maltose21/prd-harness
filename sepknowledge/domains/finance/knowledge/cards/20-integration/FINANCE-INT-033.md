---
schema_version: 1
id: FINANCE-INT-033
type: integration
title: 用户管理 / 用户中心 / 权限管理 / 人群圈选（user-pe…
domain: finance
tags:
- 能力贯通线
- user-permission
- 用户管理 / 用户中心 / 权限管理 / 人群圈选
- 用户管理
- 会员中心
- 后台权限控制
- 人群圈选/白名单
- 权限表格
summary: 用户管理 / 用户中心 / 权限管理 / 人群圈选；arch=jd-sep；贯通线节点体（man配置→shop设置→C端使用→接口→后端）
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
  legacy_id: finance-cap-user-permission
  legacy_type: section
  legacy_path: domains/finance/knowledge/architecture/capability-graph.yaml
  legacy_line: 893
  legacy_end_line: 915
  last_verified_basis: legacy_index_generated_at
  arch: jd-sep
  upstream: jd-sep
  downstream: 见原文
  sink_flag: 待确认
code_refs: []
gaps:
- 动作
---

# 用户管理 / 用户中心 / 权限管理 / 人群圈选（user-pe…

## 定义
用户管理 / 用户中心 / 权限管理 / 人群圈选；arch=jd-sep；贯通线节点体（man配置→shop设置→C端使用→接口→后端）

## 结构
user-permission:
    name: 用户管理 / 用户中心 / 权限管理 / 人群圈选
    category: 平台·数据·通用
    shape: 决策类
    trigger: [request]
    arch: [jd-sep]
    backend:
      - "capability-map.md ## 七、平台 · 数据 · 通用 →行:用户管理 / 用户中心 / 权限管理 / 人群圈选"
      - "code-context/jd-sep.md ## 业务模块划分（基于 service 层 60+ 包） →### 用户与权限模块: 『用户管理』(user 包)/『会员中心』(userCenter 包)/『后台权限控制』(permission 包)/『人群圈选/白名单』(exchangUserScope 包)"
    frontends:
      man:    { kind: page, ref: "frontend-context/man-fe/permission-list.md ## 区块化信息架构 →『权限表格』(跨租户给用户 Pin 授予角色权限)", note: "另见 account-list.md 跨租户账号查询" }
      shop:   { kind: page, ref: "frontend-context/shop-brand/user-record.md ## 页面定位 →『人工干预积分』(按用户查积分持有+流水+手动/批量发放扣除，商家侧用户级审计)" }
      client: { kind: none, note: "C 端用户中心(会员中心 userCenter)面向用户但无档案 ⚠️[待建]；人群圈选(exchangUserScope)是运营配置无 C 端页" }
    api:
      - "man: POST /permission/list|add|delete、/operation/account/outsideBusList (已核实, web-man 权限/账号管理)"
      - "shop: 用户记录查询+人工发放/扣除积分 (user-record 页, shop BFF→web-soa)"
      - "backend: user/userCenter/permission/exchangUserScope 模块，跨 web-man/web-soa/web-client"
    risk:
      - "capability-map.md ## 七、平台 · 数据 · 通用 →行:用户管理 / 用户中心 / 权限管理 / 人群圈选 全部 jd-sep（fin-pm ❌），跨 web-man/web-soa/web-client 三部署单元"
      - "../thinking-factors.md →AUTH 鉴权因子；★区分 后台权限(permission,运营授权) vs 兑换人群圈选(exchangUserScope,兑换准入) 两个不同子域，勿混"
    reuse: "合并能力=后台权限(permission)+用户/用户中心(user/userCenter)+人群圈选(exchangUserScope)四子域，均 jd-sep；权限=man 跨租户角色授予(决策类分群 G)；人群圈选服务兑换资格判定(F1 屏蔽)；C 端用户中心/人群圈选页 ⚠️[待建]"

  # ── 配置管理 / 文件上传 / 内容管理（合并能力）──

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `domains/finance/knowledge/architecture/capability-graph.yaml#capabilities` |
