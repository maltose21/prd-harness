# jbeanAccount responsibilities

> P2 源码重提；来源只使用 `~/jd-repos/jbeanAccount`。本文件用于 PM 判断需求是否落在本仓职责内。

## 做什么

- 提供历史年度京豆过期计算、余额保存、取模规则用户验证和回滚扣除工具。
- 按步骤处理去年余额、月余额、过期数据扣减和回滚。
- 用于过期处理的工具化、修复和人工操作。

## 不做什么

- 不作为线上实时账户主服务。
- 不负责营销豆通用回滚。
- 不承接新需求的前端交互。

## 职责边界判断

- 若需求需要“年度过期京豆计算工具与账户修复”，优先纳入 `jbeanAccount` 影响范围。
- 若需求只涉及上游页面文案或下游账本最终落账，应继续顺调用方向定位，不把所有变更都压到 `jbeanAccount`。
- 跨仓事实以本目录 capabilities.md 的 upstream/downstream 为入口，无法从本仓源码确认的具体调用方已标 `[需确认]`。

## [TRD-批次5-jbeanAccount]

- TRD-2025-Q1-02 jbeanAccount负责过期账务批次、历史余额和扣减结果核对，不负责推送策略配置。
- TRD-2025-Q2-13 jbeanAccount负责把domain字段纳入收支统计口径，保证账务统计与大数据消费口径一致。
- TRD-其他-KSA jbeanAccount负责对跨站点交易流水保留site、tenantId、pointsType、accountNo等账务归属字段。
