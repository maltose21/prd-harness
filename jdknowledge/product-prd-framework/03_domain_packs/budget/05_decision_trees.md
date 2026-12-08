# 05 决策树

| 决策点 | 判断问题 | 分支 | 输出影响 | 来源 |
|---|---|---|---|---|
| 接入树-1：是否新接入调用方 | 需求是否让新的业务系统使用京豆预算/豆池能力？ | 是 → 先建调用方；否 → 检查是否已有调用方和业务关系。 | 决定是否新增调用方主档。 | `applications/jingbean_erp/system_facts/business-rules.md`；`docs/training/raw-prds/18-风控线索确认发京豆.md` |
| 接入树-2：是否建立调用方业务关系 | 调用方是否已绑定具体业务？ | 已绑定 → 可配置接口权限；未绑定 → 必须先建业务关系。 | 避免“只建调用方却不能用”的授权问题。 | `applications/jingbean_erp/system_facts/business-rules.md`；`applications/jingbean_erp/system_facts/common-risks.md` |
| 接入树-3：是否需要查询豆池余额 | 业务接入前是否要校验豆池余额？ | 需要 → 写业务账户和豆池余额查询；不需要 → 写不查余额的业务理由。 | 决定是否召回预算账户和豆池缓存能力。 | `applications/jingbean_erp/system_facts/business-rules.md`；`docs/training/raw-prds/18-风控线索确认发京豆.md` |
| 接入树-4：是否触发真实发豆扣豆 | 本需求只是预算接入，还是已经进入用户发豆/扣豆？ | 预算接入 → 停在 budget；用户发扣豆 → 转 finance 发扣退查。 | 防止 budget PRD 越界写账本规则。 | `applications/jingbean_erp/system_facts/responsibilities.md`；`applications/jifen-soa/system_facts/capabilities.md` |
| 豆池树-1：金额、业务、类型是否完整 | 预算扣减或余额缓存变更是否带完整业务、金额、类型？ | 完整 → 可进入缓存扣减；不完整 → 拒绝并提示缺失项。 | 防止扣减失败或错扣豆池。 | `applications/jingbean_erp/system_facts/business-rules.md`；`applications/jingbean_erp/system_facts/common-risks.md` |
| 豆池树-2：是否需要余额比对 | 是否存在缓存与财务账户可能不一致、或业务要求对账？ | 需要 → 触发异步比对消息并写处理时效；不需要 → 写不比对的原因。 | 防止把比对写成实时同步。 | `applications/jingbean_erp/system_facts/business-rules.md`；`applications/jingbean_erp/system_facts/events.md` |
| 豆池树-3：是否需要预警 | 豆池余额不足、到期或每日发豆超过上限是否要提醒？ | 需要 → 转 jobs 预警链路写时间窗口和收件人；不需要 → 只保留预算/余额展示。 | 保持预算管理与提醒调度分工清楚。 | `applications/jingbean_erp/system_facts/capabilities.md`；`applications/jpos.work/system_facts/business-rules.md`；`docs/training/raw-prds/08-活动豆池提醒邮件发送人同步.md` |
| 活动树-1：预算活动还是运营活动 | 活动创建资料属于财务/预算资料，还是运营规则和活动玩法？ | 预算资料 → budget；运营规则 → finance 后台；两者都有 → 分章节写。 | 避免一个“创建活动”混掉两个系统职责。 | `applications/jingbean_erp/system_facts/business-rules.md`；`applications/newadmin.jpos/system_facts/business-rules.md`；`docs/training/raw-prds/05-活动创建申请流程全线上化.md` |
| 活动树-2：每日发豆上限是否超过豆池总量 | 活动每日预计发豆上限是否大于豆池总数量？ | 不超过 → 可保存；超过 → 不允许或提示调整。 | 防止预算不足仍创建可执行活动。 | `docs/training/raw-prds/08-活动豆池提醒邮件发送人同步.md`；`applications/jingbean_erp/system_facts/common-risks.md` |
