# jpos-board-frontend data-model

> 业务语义摘录，不写建表 DDL。

## 关键数据对象

- 页面 search-field：activityId、时间、事业部、业务分类等筛选条件。
- 表格列配置：活动 ID、统计数值、趋势/明细字段。

## 状态/枚举

- [E001]前端没有独立业务状态枚举；状态来自 jpos-board 后端返回 (last_verified:2026-11-02)。
