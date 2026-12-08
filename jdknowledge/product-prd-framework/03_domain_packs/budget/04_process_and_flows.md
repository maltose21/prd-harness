# 04 流程与链路

## 正向流程

- 活动预算创建：运营/财务发起活动资料 → 预算侧创建活动 → 关联业务账户和预算信息 → 后续由运营规则或发豆能力消费；来源：`applications/jingbean_erp/system_facts/business-rules.md`、`applications/jingbean_erp/system_facts/capabilities.md`、`docs/training/raw-prds/05-活动创建申请流程全线上化.md`。
- 新调用方接入：创建调用方 → 创建调用方与业务关系 → 配置接口权限状态 → 业务方才能使用预算/豆池相关能力；来源：`applications/jingbean_erp/system_facts/business-rules.md`、`applications/jingbean_erp/system_facts/common-risks.md`。
- 豆池余额使用：业务携带完整业务、金额、类型 → 校验豆池缓存扣减参数 → 扣减或查询余额缓存 → 必要时发起豆池余额比对消息；来源：`applications/jingbean_erp/system_facts/business-rules.md`、`applications/jingbean_erp/system_facts/events.md`、`docs/training/raw-prds/18-风控线索确认发京豆.md`。
- 预警信息衔接：预算侧提供豆池总量和余额基础，jobs 调度负责提醒发送，活动创建 PRD 负责收件人和阈值配置；来源：`applications/jingbean_erp/system_facts/capabilities.md`、`applications/jpos.work/system_facts/capabilities.md`、`docs/training/raw-prds/08-活动豆池提醒邮件发送人同步.md`。

## 逆向流程

- 调用方停用：定位调用方与业务关系 → 变更接口权限状态 → 保留原关系用于追溯 → 下游调用被限制；来源：`applications/jingbean_erp/system_facts/business-rules.md`、`applications/jingbean_erp/system_facts/data-model.md`。
- 豆池余额差异处理：发起异步比对消息 → 等待比对结果 → 按差异原因对齐缓存或人工处理 → 记录差异和处理人；来源：`applications/jingbean_erp/system_facts/business-rules.md`、`applications/jingbean_erp/system_facts/common-risks.md`。
- 活动预算调整：先区分预算/财务资料变更还是运营活动规则变更 → 预算资料变更走 budget，运营规则变更转 finance 后台；来源：`applications/jingbean_erp/system_facts/business-rules.md`、`applications/newadmin.jpos/system_facts/business-rules.md`。

## 异常与补偿

- 豆池缓存扣减参数不完整时应失败并返回具体原因，不能静默跳过；来源：`applications/jingbean_erp/system_facts/common-risks.md`。
- 调用方只建主档、不建业务关系时，授权不可用；PRD 必须把两步都写入验收；来源：`applications/jingbean_erp/system_facts/common-risks.md`。
- 豆池余额比对是异步消息，PRD 不能写“提交后余额立即一致”；来源：`applications/jingbean_erp/system_facts/business-rules.md`、`applications/jingbean_erp/system_facts/events.md`。
- 预算/财务活动资料与运营规则不一致时，应标明哪个系统为当前字段的维护入口；来源：`applications/jingbean_erp/system_facts/responsibilities.md`、`applications/newadmin.jpos/system_facts/responsibilities.md`。
