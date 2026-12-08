# 03 域内需求分类

| 分类 | 判断条件 | 生成重点 | 常见漏项 | 来源 |
|---|---|---|---|---|
| 决策类 | 需要判断某个指标、告警记录、页面入口或下载能力对谁可见、按什么筛选条件展示、是否命中数据权限。 | 写清用户角色/可见范围、筛选条件、命中/不命中结果、不可见时页面提示和默认值。 | 只写“新增指标”，漏写数据权限、筛选项、空态和不可见提示。 | `product-prd-framework/02_requirement_taxonomy/requirement_types.md`；`applications/jpos-board/system_facts/common-risks.md`；`applications/jpos-board-frontend/system_facts/data-model.md` |
| 状态流转类 | 涉及报表状态、活动状态卡片、告警记录生命周期或“查询中/无数据/下载失败”等页面状态。 | 写清触发、处理中、成功、失败、无数据、超时和重试入口；活动状态要定义状态口径。 | 把看板查询写成永远成功，漏写无数据、接口失败和导出失败。 | `applications/jpos-board/system_facts/data-model.md`；`applications/jpos-board/system_facts/events.md`；`applications/jpos-board-frontend/system_facts/events.md` |
| 消费写类 | board 本域通常不直接产生写入；只有保存筛选、下载任务或告警配置落本域时才进入该类。 | 先证明写入确属 board；写清保存对象、操作人、权限、失败回滚和对原统计口径是否有影响。 | 把发豆扣豆、活动规则、告警邮件发送人维护写进看板域。 | `applications/jpos-board/system_facts/responsibilities.md`；`applications/jpos-board-frontend/system_facts/responsibilities.md`；`docs/training/raw-prds/08-活动豆池提醒邮件发送人同步.md` |
| 展示聚合类 | 新增或调整活动收支、用户收支、业务统计、实时指标、历史数据、告警记录、列表、图表或下载。 | 写清指标定义、数据源、更新时间、时间粒度、汇总/明细差异、筛选项、排序、分页、下载字段和异常兜底。 | 把实时、近 7 天趋势、分页明细和合计混用；漏写下载范围；漏写前端筛选同步。 | `applications/jpos-board/system_facts/business-rules.md`；`applications/jpos-board-frontend/system_facts/business-rules.md`；`docs/training/raw-prds/04-京豆能力向上收口.md` |

## 域内叠加规则

- 新增统计指标通常是“展示聚合类 + 决策类”叠加：先定义指标和来源，再定义权限、筛选和空态；来源：`applications/jpos-board/system_facts/common-risks.md`、`applications/jpos-board-frontend/system_facts/common-risks.md`。
- 告警相关需求先区分“告警记录展示”与“告警规则/邮件发送”：记录展示归 board，规则或通知归上游域；来源：`applications/jpos-board/system_facts/business-rules.md`、`docs/training/raw-prds/08-活动豆池提醒邮件发送人同步.md`。
- 下载/导出需求必须同时写页面筛选、下载字段、下载范围和失败提示，不能只写“支持下载”；来源：`applications/jpos-board-frontend/system_facts/responsibilities.md`、`applications/jpos-board-frontend/system_facts/common-risks.md`。
