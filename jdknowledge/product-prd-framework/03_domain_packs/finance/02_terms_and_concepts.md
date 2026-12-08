# 02 术语与概念

| 术语 | 业务解释 | 来源 | 注意事项 |
|---|---|---|---|
| 普通京豆 | 用户账户中的基础京豆，可用于查询余额、抵扣、回滚和过期处理。 | `applications/jifen-soa/system_facts/capabilities.md`；`applications/jingbean-core/system_facts/capabilities.md` | 与营销豆分开写，过期与缓存口径不同。 |
| 营销豆 | 营销活动相关的京豆权益，消费、退款、过期和缓存清理有独立异步链路。 | `applications/marketingbeans/system_facts/responsibilities.md`；`applications/marketingbeans/system_facts/business-rules.md` | 不能直接套普通京豆账本规则。 |
| 发扣退查 | 发放、扣减、强扣、回滚、余额查询、流水查询、过期查询等通用京豆能力集合。 | `applications/jifen-soa/system_facts/capabilities.md` | PRD 必须拆动作，不能用一个“处理京豆”概括。 |
| 强扣 | 普通扣减规则不完全覆盖但业务仍要求消费京豆时使用的独立扣除能力。 | `applications/jifen-soa/system_facts/business-rules.md` | 要单列权限、场景和失败口径。 |
| 回滚 | 基于原交易、用户和原因撤回或补偿京豆变化的逆向动作。 | `applications/jifen-soa/system_facts/business-rules.md`；`applications/jingbean-binlake/system_facts/business-rules.md` | 必须保留原交易维度和幂等判断。 |
| 逆向可退京豆量 | 退款/售后前按订单查询可退还的京豆数量。 | `applications/jifen-soa/system_facts/business-rules.md` | 退款类需求先查可退数量，再定义退还动作。 |
| 抵扣规则 | 按站点、渠道、用户、SKU、费用项计算可用京豆、上限、到手价和拆分结果的规则。 | `applications/bean-deduction-rule/system_facts/responsibilities.md`；`applications/jingbean-core/system_facts/business-rules.md` | 不能只写整单总额，需写 SKU 和费用项。 |
| 费用项分摊 | 将京豆抵扣金额拆到不同费用类型的结果。 | `applications/bean-deduction-rule/system_facts/business-rules.md`；`applications/bean-deduction-rule/system_facts/common-risks.md` | 影响退款、对账和用户可见明细。 |
| SKU 维度抵扣 | 订单中部分商品可用京豆时，按商品维度判断与拆分可抵扣范围。 | `applications/jingbean-core/system_facts/business-rules.md`；`docs/training/raw-prds/09-SKU维度抵扣.md` | 历史整单判断不能直接沿用。 |
| 用户规则 | 用户维度能否用豆、可用豆量或黑白名单等规则。 | `applications/jifen-soa/system_facts/business-rules.md`；`applications/jingbean-core/system_facts/data-model.md` | 与站点/渠道规则叠加，不可只写一层。 |
| 公司专属豆 | 企业或专属豆余额参与可用豆校验的场景。 | `applications/bean-deduction-rule/system_facts/business-rules.md` | 余额不足时整体不可用，需与普通京豆区分。 |
| POP 商家京豆 | POP 商家侧账户、计划、消费、回收和统计使用的京豆能力。 | `applications/pop-bean/system_facts/responsibilities.md` | 后台授权在商家京豆管理后台，不在消费网关。 |
| 接口授权 | POP 商家京豆接入方的申请、授权、更新、停用和调用限制。 | `applications/pop-bean-man/system_facts/responsibilities.md`；`applications/pop-bean-man/system_facts/business-rules.md` | 停用不等于物理清除，需保留申请记录。 |
| 余额缓存 | 余额、过期和交易变更消息触发的普通豆/营销豆缓存同步结果。 | `applications/jingbean-binlake/system_facts/capabilities.md`；`applications/jingbean-binlake/system_facts/business-rules.md` | 展示类需求要写异步延迟和失败重试。 |
| 活动规则项 | 运营后台维护的活动、订单活动、规则项、地区/商品分类等配置。 | `applications/newadmin.jpos/system_facts/responsibilities.md`；`applications/newadmin.jpos/system_facts/business-rules.md` | 普通活动和订单活动需分开描述。 |
| BUID | 业务单元/站点标识（代码 BuId=siteId）。301=主站；抵扣计算按 BUID 分发到主站/京喜/云站点/B商场不同逻辑，PRD 涉及站点路由时须写明 BUID 值。 | `applications/bean-deduction-rule/system_facts/business-rules.md`（R007 按站点分发）；代码 `BeanDeductionRuleShopService`（buId=siteId） | 主站 301 与其他 BU 的屏蔽/计算规则不同，不可只写"国内"。 |
