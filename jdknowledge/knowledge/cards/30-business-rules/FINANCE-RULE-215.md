---
schema_version: 1
id: FINANCE-RULE-215
type: business-rule
title: 风控审批人存量 Excel 导入按清单维护部门与申请人关系：清单内…
domain: finance
tags:
- 风控审批人存量 Excel 导入按清单维护部门与申请人关系：清单内在职审批人续期一年
- 清单外在职置注销、离职置无效并移除申请人关联；存量申请人在职置有效且续一年
- 离职置无效。
- 预算
- 豆池
- 成本
- ERP
- 额度
summary: 风控审批人存量 Excel 导入按清单维护部门与申请人关系：清单内在职审批人续期一年，清单外在职置注销、离职置无效并移除申请人关联；存量申请人在职置有效且续一年，离职置无效。
confidence: tentative
source_refs:
- applications/newadmin.jpos/system_facts/business-rules.md#代码同步2026-12-08-newadmin.jpos
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: newadmin.jpos-R026
  legacy_type: rule
  legacy_path: applications/newadmin.jpos/system_facts/business-rules.md
  legacy_line: 46
  legacy_end_line: 46
  last_verified_basis: legacy_last_verified
  code_anchor: RiskServiceImpl.batchImportRiskApproval
  source: code
  repo: newadmin.jpos
  rule_type: rule
  trigger: 代码同步2026-12-08-newadmin.jpos
  conclusion: 风控审批人存量 Excel 导入按清单维护部门与申请人关系：清单内在职审批人续期一年，清单外在职置注销、离职置无效并移除申请人关联；存量申请人在职置有效且续一年，离职置无效。
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# 风控审批人存量 Excel 导入按清单维护部门与申请人关系：清单内…

## 定义
风控审批人存量 Excel 导入按清单维护部门与申请人关系：清单内在职审批人续期一年，清单外在职置注销、离职置无效并移除申请人关联；存量申请人在职置有效且续一年，离职置无效。

## 结构
- [newadmin.jpos-R026] `RiskServiceImpl.batchImportRiskApproval`：风控审批人存量 Excel 导入按清单维护部门与申请人关系：清单内在职审批人续期一年，清单外在职置注销、离职置无效并移除申请人关联；存量申请人在职置有效且续一年，离职置无效。(来源:代码同步2026-12-08;source_type:code_verified;target_commit:6296ee46f2e0a103f7752a3289610d7fed5902e6;代码证据:newadmin.jpos:jpos-admin-service/src/main/java/com/jd/jpos/service/admin/risk/impl/RiskServiceImpl.java:58#RiskServiceImpl.batchImportRiskApproval,last_verified:2026-12-08)。

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `applications/newadmin.jpos/system_facts/business-rules.md#代码同步2026-12-08-newadmin.jpos` |
