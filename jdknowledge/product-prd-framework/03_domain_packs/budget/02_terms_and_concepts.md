# 02 术语与概念

| 术语 | 业务解释 | 来源 | 注意事项 |
|---|---|---|---|
| 业务账户 | 支撑京豆预算或豆池的业务维度账户。 | `applications/jingbean_erp/system_facts/business-rules.md`；`applications/jingbean_erp/system_facts/data-model.md` | 涉及预算/豆池需求需先查账户。 |
| 豆池 | 活动或业务可使用的京豆预算池。 | `applications/jingbean_erp/system_facts/responsibilities.md`；`docs/training/raw-prds/08-活动豆池提醒邮件发送人同步.md` | 余额不足、到期、上限预警与实际发豆是不同动作。 |
| 豆池余额缓存 | 预算侧用于快速查询和扣减校验的余额缓存。 | `applications/jingbean_erp/system_facts/responsibilities.md`；`applications/jingbean_erp/system_facts/common-risks.md` | 扣减前必须有完整业务、金额、类型。 |
| 豆池余额比对 | 通过消息触发的豆池余额差异检查。 | `applications/jingbean_erp/system_facts/business-rules.md`；`applications/jingbean_erp/system_facts/events.md` | 是异步链路，不能承诺即时对齐。 |
| 调用方 | 申请使用京豆预算或发豆能力的业务系统或接入方。 | `applications/jingbean_erp/system_facts/business-rules.md` | 新系统接入要先建调用方。 |
| 调用方业务关系 | 调用方与具体业务之间的授权关系。 | `applications/jingbean_erp/system_facts/business-rules.md`；`applications/jingbean_erp/system_facts/common-risks.md` | 只建调用方不建业务关系，授权不可用。 |
| 财务活动资料 | 预算/财务侧创建或维护的活动资料。 | `applications/jingbean_erp/system_facts/business-rules.md` | 需与运营后台活动规则分开写。 |
| 活动审核状态 | 活动在预算/财务侧的审核状态。 | `applications/jingbean_erp/system_facts/data-model.md` | 写流程时要补审核通过、驳回、停用等口径。 |
| 接口权限状态 | 调用方是否具备接口调用权限的状态。 | `applications/jingbean_erp/system_facts/data-model.md` | 新接入和变更需求必须写生效与停用。 |
| 分配明细 | 余额或预算被分配到业务/活动后的明细。 | `applications/jingbean_erp/system_facts/data-model.md` | 对账和余额解释依赖分配明细。 |
| 每日发豆上限 | 活动创建信息中的每日预计发豆最大值。 | `docs/training/raw-prds/08-活动豆池提醒邮件发送人同步.md` | 不得超过豆池总数量，超限触发预警。 |
