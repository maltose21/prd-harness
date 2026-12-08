# 04 流程与链路

## 正向流程

- 订单用豆试算：订单/结算侧给出站点、渠道、用户、商品和费用信息 → 抵扣规则试算可用豆与到手价 → 核心账本计算并拆到 SKU/费用项 → 前台按可用/不可用原因展示；来源：`applications/bean-deduction-rule/system_facts/capabilities.md`、`applications/jingbean-core/system_facts/business-rules.md`、`docs/training/raw-prds/09-SKU维度抵扣.md`。
- 京豆发放/扣减：业务方提交用户、活动、交易和豆量信息 → 通用京豆能力执行发放、扣减或强扣 → 形成交易流水和用户可见明细 → 消息/缓存链路同步展示；来源：`applications/jifen-soa/system_facts/capabilities.md`、`applications/jifen-soa/system_facts/data-model.md`、`applications/jingbean-binlake/system_facts/capabilities.md`。
- POP 商家京豆：商家或运营完成授权和计划配置 → 商家京豆网关承接发豆/消费/回收 → 消息和任务补偿写明细 → 日统计或指定日期重刷生成报表口径；来源：`applications/pop-bean-man/system_facts/capabilities.md`、`applications/pop-bean/system_facts/business-rules.md`。
- 活动/规则后台：运营维护活动、订单活动、规则项、过期规则或触达配置 → 后台校验并保存 → 必要时同步财务或触发后续任务；来源：`applications/newadmin.jpos/system_facts/business-rules.md`、`applications/newadmin.jpos/system_facts/events.md`。

## 逆向流程

- 订单退款/售后：先按订单查询可退京豆量 → 区分普通京豆与营销豆 → 携带原交易、用户和回滚原因执行回滚 → 回滚消息做重复判断和失败识别 → 展示可退、已退或失败原因；来源：`applications/jifen-soa/system_facts/business-rules.md`、`applications/marketingbeans/system_facts/business-rules.md`、`applications/jingbean-binlake/system_facts/business-rules.md`、`docs/training/raw-prds/10-逆向退款内容改造.md`。
- 营销豆退货退款：构造营销活动退款/退货上下文 → 进入异步回滚任务 → 最后一批处理过期、余额更新和缓存删除 → 失败任务按补偿策略重跑；来源：`applications/marketingbeans/system_facts/business-rules.md`、`applications/marketingbeans/system_facts/common-risks.md`。
- POP 商家京豆回收：按计划和日期执行回收或重刷 → 清算过期/关闭计划 → 更新回收日数据和统计口径；来源：`applications/pop-bean/system_facts/business-rules.md`、`applications/pop-bean/system_facts/common-risks.md`。

## 异常与补偿

- 异步任务不能承诺提交即完成；PRD 要写处理中、重试、失败和最终一致性提示；来源：`applications/marketingbeans/system_facts/common-risks.md`、`applications/jifen-soa/system_facts/common-risks.md`。
- 回滚和消息同步必须识别重复请求，失败消息不能展示成成功；来源：`applications/jingbean-binlake/system_facts/business-rules.md`、`applications/jingbean-binlake/system_facts/common-risks.md`。
- 抵扣不可用要展示具体原因，不能泛化成“系统失败”；来源：`applications/bean-deduction-rule/system_facts/common-risks.md`。
- 余额展示依赖缓存同步，过期、交易和营销豆变更要写同步延迟和兜底查询；来源：`applications/jingbean-binlake/system_facts/business-rules.md`、`applications/jingbean-core/system_facts/common-risks.md`。
- 后台高风险操作要写权限、审核、操作留痕和可回退动作；来源：`applications/newadmin.jpos/system_facts/common-risks.md`、`applications/pop-bean-man/system_facts/common-risks.md`。
