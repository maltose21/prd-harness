# 09 常见错误

| 错误 | 破坏后果 | 如何发现 | 如何修正 | 来源 |
|---|---|---|---|---|
| 只建调用方，不建调用方业务关系。 | 接口权限看似开通但实际业务不可用。 | PRD 只有“新增调用方/开通接口”，没有业务关系。 | 补充调用方与业务关系创建、生效和停用。 | `applications/jingbean_erp/system_facts/business-rules.md`；`applications/jingbean_erp/system_facts/common-risks.md` |
| 豆池扣减参数不完整。 | 扣减失败或错扣，后续无法对账。 | 没写业务、金额、类型或分配明细。 | 增加参数校验、失败原因、分配明细和对账。 | `applications/jingbean_erp/system_facts/common-risks.md` |
| 把异步比对写成实时一致。 | 财务侧和缓存侧短暂不一致时，PM 口径失真。 | PRD 写“立即同步/立即一致”，没有比对中状态。 | 改成异步比对，补处理中、成功、差异、失败。 | `applications/jingbean_erp/system_facts/business-rules.md`；`applications/jingbean_erp/system_facts/events.md` |
| 活动预算和活动规则混成一个对象。 | 字段归属错，研发拆分返工。 | 同一表格同时写预算资料、规则项、触达文案但无系统归属。 | 分预算资料、运营规则、任务预警三块。 | `applications/jingbean_erp/system_facts/responsibilities.md`；`applications/newadmin.jpos/system_facts/responsibilities.md`；`applications/jpos.work/system_facts/responsibilities.md` |
| 豆池预警只写“通知相关人”。 | 收件人不全，活动负责人无法收到风险提醒。 | 没写申请人、关注人、产品负责人、研发负责人。 | 按训练 PRD #08 写收件人口径和模板。 | `docs/training/raw-prds/08-活动豆池提醒邮件发送人同步.md` |
| 新接入需求跳过余额查询。 | 业务未确认豆池是否足够就进入发放，可能失败或客诉。 | PRD 只有发豆接口，没有豆池余额查询。 | 增加业务账户和豆池余额查询步骤。 | `docs/training/raw-prds/18-风控线索确认发京豆.md`；`applications/jingbean_erp/system_facts/business-rules.md` |
