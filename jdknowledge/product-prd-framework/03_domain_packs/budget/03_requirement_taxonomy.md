# 03 域内需求分类

| 分类 | 判断条件 | 生成重点 | 常见漏项 | 来源 |
|---|---|---|---|---|
| 决策类 | 需要判断能否创建预算活动、能否开通调用方、能否扣减豆池缓存、是否触发余额比对。 | 写清账户是否存在、调用方是否存在、业务关系是否存在、金额/业务/类型是否完整、是否触发异步比对。 | 只写“开通接口”但漏业务关系；只写“扣豆池”但漏金额和类型。 | `docs/prd-sources/thinking-patterns-framework.md`；`applications/jingbean_erp/system_facts/business-rules.md` |
| 状态流转类 | 涉及活动审核状态、接口权限状态、豆池比对消息、预算同步进度。 | 写清申请、审核、启用、停用、失败、重试、对齐完成和异常终态。 | 把异步比对写成实时成功；漏权限停用状态。 | `docs/prd-sources/thinking-patterns-framework.md`；`applications/jingbean_erp/system_facts/data-model.md`；`applications/jingbean_erp/system_facts/events.md` |
| 消费写类 | 会创建活动、创建调用方、创建调用方业务关系、扣减豆池缓存或改余额分配。 | 写清写入对象、业务身份、金额、类型、幂等、对账、审批和回滚。 | 财务活动和运营活动混写；豆池扣减不写业务和金额。 | `docs/prd-sources/thinking-patterns-framework.md`；`applications/jingbean_erp/system_facts/business-rules.md`；`applications/jingbean_erp/system_facts/common-risks.md` |
| 展示聚合类 | 展示业务账户、活动预算、豆池余额、分配明细、比对结果或预警信息。 | 写清数据源、刷新时效、账户/活动范围、差异说明、空态和导出上限。 | 把缓存余额当实时余额；不写比对延迟；不写分配明细。 | `docs/prd-sources/thinking-patterns-framework.md`；`applications/jingbean_erp/system_facts/capabilities.md`；`docs/training/raw-prds/08-活动豆池提醒邮件发送人同步.md` |

## 域内叠加规则

- 新系统接入通常是“消费写类 + 状态流转类”：先建调用方，再建调用方业务关系，再写接口权限状态；来源：`applications/jingbean_erp/system_facts/business-rules.md`、`applications/jingbean_erp/system_facts/common-risks.md`。
- 豆池余额需求通常是“决策类 + 展示聚合类 + 状态流转类”：先判余额和参数，再写缓存展示和异步比对；来源：`applications/jingbean_erp/system_facts/business-rules.md`、`applications/jingbean_erp/system_facts/events.md`。
- 活动创建需求必须分预算/财务资料和运营规则页面两个边界；来源：`applications/jingbean_erp/system_facts/business-rules.md`、`docs/training/raw-prds/05-活动创建申请流程全线上化.md`。
