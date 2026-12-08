---
schema_version: 1
id: FINANCE-GLS-035
type: glossary
title: 部署单元 vs 仓库
domain: finance
tags:
- 部署单元 vs 仓库
- 仓库 ≠ 应用
- 一仓多应用
- monorepo
- finance
- finance-GLS-035
summary: 「仓库」是一份代码工程（一个 monorepo 可含多模块）；「部署单元」是实际独立上线的应用；一个仓库可产出多个部署单元——如老架构一份代码产出 7 个独立部署应用（核心枢纽 / 运营后台 / 商家后台 / C 端 / 消息消费
  / 定
confidence: tentative
source_refs:
- domains/finance/knowledge/glossary.md#京豆 / 积分余额生态术语（生态 wave 新增）
owner: 待确认
effective_from: 待确认
last_verified: '2026-06-26'
review_cycle_days: 180
version: 1
related: []
fields:
  legacy_id: finance-GLS-035
  legacy_type: term
  legacy_path: domains/finance/knowledge/glossary.md
  legacy_line: 51
  legacy_end_line: 51
  last_verified_basis: legacy_last_verified
  arch: jd-sep
  term: 部署单元 vs 仓库
  scope: finance
  primary_field: finance-GLS-035
  formula_field: 不适用
code_refs: []
gaps:
- 边界
---

# 部署单元 vs 仓库

## 定义
| 部署单元 vs 仓库 | [arch:jd-sep] 「仓库」是一份代码工程（一个 monorepo 可含多模块）；「部署单元」是实际独立上线的应用；一个仓库可产出多个部署单元——如老架构一份代码产出 7 个独立部署应用（核心枢纽 / 运营后台 / 商家后台 / C 端 / 消息消费 / 定时任务 / 泛化网关）；描述系统时须区分「在哪个仓库」与「哪个部署应用」 | 仓库 ≠ 应用、一仓多应用、monorepo | [from:代码] |

禁用说法：不使用脱离上述来源语境的同义简称替代本术语。

## 结构
| 键 | 值 |
|---|---|
| term | 部署单元 vs 仓库 |
| scope | finance |
| primary_field | `finance-GLS-035` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `domains/finance/knowledge/glossary.md#京豆 / 积分余额生态术语（生态 wave 新增）` |
