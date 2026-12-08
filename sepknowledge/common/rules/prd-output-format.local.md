---
name: prd-output-format
enabled: true
event: file
pattern: docs/prd/.*/draft/v[0-9]+\.md
---

draft按 `process/route.json` 和 `common/templates/prd-draft-template.md` 选择结构，不再无条件补§0～§11。

- 所有分支：背景、字段／功能与规则、验收存在且非空；规则带来源或按自决闸有依据。
- `return-fields`：默认三个章节；字段含义／来源、返回条件、空值／异常／兼容齐全。本方字段改造不得过滤，外部配置／页面不扩写。
- `interaction`／`rules`：按实际主类型及overlay检查命中的状态、补偿、风险、交互与未决项；新增UI须§3A与真实原型，复用UI不强制。
- 蓝图、类型／架构、分析、来源明细、审核与迭代状态在同版本reasoning／process可定位，不要求在正文重复。
- 缺必要内容才补，不能为凑标题添加空章节。extract不套PRD模板，deliver使用交付模板。
