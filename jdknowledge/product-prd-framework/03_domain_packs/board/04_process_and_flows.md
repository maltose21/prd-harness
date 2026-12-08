# 04 流程与链路

## 正向流程

- 看板查询：运营/分析用户进入京豆看板页面 → 选择时间、活动、事业部或业务分类 → 前端调用后端分页/趋势/合计能力 → 后端返回活动、用户、业务或实时统计 → 页面展示图表、卡片或明细；来源：`applications/jpos-board-frontend/system_facts/events.md`、`applications/jpos-board/system_facts/capabilities.md`。
- 活动收支展示：用户选择活动或时间范围 → 页面分别拉取近 7 天趋势、分页明细和合计数据 → 图表和列表按各自口径展示；来源：`applications/jpos-board/system_facts/business-rules.md`、`applications/jpos-board/system_facts/common-risks.md`。
- 告警记录查询：看板按活动或条件查询余额不足豆池报警记录 → 页面展示告警明细；来源：`applications/jpos-board/system_facts/business-rules.md`、`docs/training/raw-prds/08-活动豆池提醒邮件发送人同步.md`。
- 筛选与下载：页面加载部门/业务分类筛选项 → 用户查询列表 → 按当前条件下载表格；来源：`applications/jpos-board-frontend/system_facts/business-rules.md`、`applications/jpos-board-frontend/system_facts/common-risks.md`。

## 逆向流程

- board 本域没有发豆、扣豆、退款、回滚逆向链路；若 PRD 写到京豆追回、退豆或库存回滚，应转到 finance、sep 或相关上游域，不能在看板域补规则；来源：`applications/jpos-board/system_facts/responsibilities.md`、`applications/jpos-board-frontend/system_facts/responsibilities.md`。
- 看板口径纠错只处理展示和查询：先定位是前端筛选/下载、后端统计接口，还是上游统计数据源问题，再决定修改哪个系统事实；来源：`applications/jpos-board-frontend/system_facts/common-risks.md`、`applications/jpos-board/system_facts/capabilities.md`。
- 告警类“撤销/修改”只在本域描述记录展示变化；告警规则、邮件收件人或活动创建字段修改需回到活动/预算/任务侧；来源：`docs/training/raw-prds/08-活动豆池提醒邮件发送人同步.md`、`applications/jpos-board/system_facts/business-rules.md`。

## 异常与补偿

- 筛选项加载失败会影响所有依赖条件选择的页面，PRD 要写默认空态、重试入口和不能查询时的提示；来源：`applications/jpos-board-frontend/system_facts/common-risks.md`。
- 实时指标依赖实时数据源，PRD 要写清实时口径、刷新方式和与离线报表不一致时的解释口径；来源：`applications/jpos-board/system_facts/common-risks.md`。
- 前端收入/消费两套表格容易错用下载地址，PRD 要分别列下载字段和取数入口；来源：`applications/jpos-board-frontend/system_facts/common-risks.md`。
- 后端看板没有业务 MQ，异常处理应按查询失败、无数据、下载失败、权限不足处理，不写异步消息补偿；来源：`applications/jpos-board/system_facts/events.md`。
