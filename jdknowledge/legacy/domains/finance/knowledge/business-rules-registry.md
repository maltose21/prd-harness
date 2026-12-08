# 京豆业务规则注册表（跨应用领域视图）

> **这是去重后的领域视图注册表，不是规则正文。**
> 每条业务规则的**详细正文（权威版）按主仓库归属落在 `applications/<repo>/knowledge/business-rules.md`**（由 applications agent 维护，以代码为准）。
> 本表只保留**规则 ID + 一行精华 + 应用归属指针**，供跨应用检索与领域级一致性核查，**不重复正文**。
> 来源：迁移自原 domain 层 business-rules.md（领域摘要 ~53 条，已并入本注册表）。详细代码验证正文原在 core 层各能力文件，已重投影到 applications/<repo>/knowledge/business-rules.md（以代码为准）。
>
> **应用归属（§2 能力→仓库矩阵）**：发放=jifen-soa(主)；消费=jifen-soa(扩展校验)+marketingbeans(扣减/回滚/退豆)；余额台账=marketingbeans；POP=pop-bean(主)+pop-bean-man(审批)；活动=jifen-soa。

## 24 应用代码真相索引（全量指针）

> 本注册表的规则正文不在领域层重复维护；24 应用的权威业务规则正文统一指向各应用 `business-rules.md`。新增/修正 code-truth 只能经 `/sync-core` 从代码分析写入。

| 应用 | 域 | BR 前缀/能力族 | 权威正文 |
|------|----|----------------|----------|
| jifen-soa | finance | ACT/CSM/INC | `applications/jifen-soa/knowledge/business-rules.md` |
| marketingbeans | finance | BAL/CSM/INC | `applications/marketingbeans/knowledge/business-rules.md` |
| pop-bean | finance | POP | `applications/pop-bean/knowledge/business-rules.md` |
| pop-bean-man | finance | POP（审批侧） | `applications/pop-bean-man/knowledge/business-rules.md` |
| jingbean-core | finance | TCC/PAY/RVS/RFD/DCAL/EXC/SHD | `applications/jingbean-core/knowledge/business-rules.md` |
| bean-deduction-rule | finance | DED | `applications/bean-deduction-rule/knowledge/business-rules.md` |
| jingbean-binlake | finance | BINLAKE | `applications/jingbean-binlake/knowledge/business-rules.md` |
| newadmin.jpos | finance | ADM | `applications/newadmin.jpos/knowledge/business-rules.md` |
| jingbean_erp | budget | BGT/AUTH/ALARM/CACHE/CML | `applications/jingbean_erp/knowledge/business-rules.md` |
| newsoa.jpos | jobs | JOB | `applications/newsoa.jpos/knowledge/business-rules.md` |
| jingbean.dataBack.worker | jobs | DBW | `applications/jingbean.dataBack.worker/knowledge/business-rules.md` |
| points-expire | jobs | EXP | `applications/points-expire/knowledge/business-rules.md` |
| jbeanAccount | jobs | JBA | `applications/jbeanAccount/knowledge/business-rules.md` |
| jpos.work | jobs | JPW | `applications/jpos.work/knowledge/business-rules.md` |
| jingbean-data-work | jobs | DW | `applications/jingbean-data-work/knowledge/business-rules.md` |
| jpos-board | board | BOARD | `applications/jpos-board/knowledge/business-rules.md` |
| jpos-board-frontend | board | BDF | `applications/jpos-board-frontend/knowledge/business-rules.md` |
| jd-sep | sep | SEP | `applications/jd-sep/knowledge/business-rules.md` |
| jposMiddleware | sep | JPOS | `applications/jposMiddleware/knowledge/business-rules.md` |
| dispatchsvc | sep | DSP | `applications/dispatchsvc/knowledge/business-rules.md` |
| admin.shoppingbeans.jd.local | shoppingbeans | SHOP | `applications/admin.shoppingbeans.jd.local/knowledge/business-rules.md` |
| fin-point-mall | mall | FPM | `applications/fin-point-mall/knowledge/business-rules.md` |
| point-shop-sep | mall | PSS | `applications/point-shop-sep/knowledge/business-rules.md` |
| point-shop-sep-score | mall | SEPSCORE | `applications/point-shop-sep-score/knowledge/business-rules.md` |

## 发放类（BR-INC-xxx）— 详细正文归 applications/jifen-soa

| ID | 一行精华 | 详细正文归属 |
|----|---------|------------|
| BR-INC-001 | 发放前必须通过风控校验（京东调集团风控评分超阈值拒绝；北汽放行；华冠独立服务） | jifen-soa |
| BR-INC-002 | 发放前业务前置检查：活动存在→营销豆最小量→单次上限→进行中→有效期→站点匹配 | jifen-soa |
| BR-INC-003 | 不同业务方(jd/huaguan/bq)通过扩展点隔离 | jifen-soa |
| BR-INC-004 | 发放有多个 JSF 门面入口（京东/北汽各一），非“统一收敛到固定6层” | jifen-soa |
| BR-INC-005 | 交易号 = callerId_businessId_sn，SN 由调用方传入，全局唯一防重 | jifen-soa |
| BR-INC-006 | 营销豆豆池超发校验仅对有界豆池(PoolManage=1且ForceBalance=1)且全局开关开时生效，缓存原子扣减 | jifen-soa + marketingbeans |
| BR-INC-007 | 营销豆条数达用户上限时自动切换到普通豆豆池 | jifen-soa + marketingbeans |
| BR-INC-008 | 营销豆有效期 = 发放日 + 豆池配置天数（精确到当天最后一秒） | jifen-soa + marketingbeans |
| BR-INC-009 | 风控服务异常时选择放行，不阻断发放 | jifen-soa |
| BR-INC-010 | 三类 MQ 触发点不同：财务台账(成功后近似每笔)/消息精灵(定时轮询)/豆池比对(失败路径) | jifen-soa |

## 消费类（BR-CSM-xxx）— 详细正文归 applications/jifen-soa（校验）+ marketingbeans（扣减/回滚/退豆）

| ID | 一行精华 | 详细正文归属 |
|----|---------|------------|
| BR-CSM-001 | 消费前业务前置检查：活动规则存在/进行中/有效期内/站点匹配（可降级） | jifen-soa（扩展点校验） |
| BR-CSM-002 | 普通消费 vs 强制消费两种模式；强制消费不校验余额、允许扣负、允许自动建账户 | jifen-soa（校验）+ marketingbeans（扣减） |
| BR-CSM-003 | 回滚（退单撤销消费）：未过期批次还原，已过期改记过期明细(operate_type=4)用户拿不回；以新增 ROLLBACK 流水实现 | marketingbeans |
| BR-CSM-007 | 营销豆消费批次扣减排序：到期日升序→余额升序→创建时间升序 | marketingbeans |
| BR-CSM-008 | 消费分摊优先级：默认3层=当年营销豆→明年营销豆→普通豆；年底特定日插“年底将过期普通豆”层 | marketingbeans |
| BR-CSM-009 | 同步退豆(chargeBack)一次完成；异步退豆(reverseChargeback)两阶段(计算+按dayData逐笔新发) | marketingbeans |
| BR-CSM-010 | 异步退豆新旧版由 newTaskFlag="1" 路由；新版补填 end_time，旧版逐笔反查 | marketingbeans |
| BR-CSM-011 | 退豆降级：新版异步路径发180天营销豆；同步/旧版异步按阈值发普通豆或营销豆 | marketingbeans |
| BR-CSM-012 | 退豆超发校验：请求金额>(总消费−已退)时拒绝，并发风控监控 MQ | marketingbeans |
| BR-CSM-013 | 营销豆条数达上限或金额低于阈值时，退豆改发普通豆 | marketingbeans |
| BR-CSM-014 | Refund(退并转/无感换货)与 chargeBack 并行；transferAmount 转移到新单，产生两条对冲流水 | marketingbeans |

> ⚠️ 补充：core/consume.md 另有 BR-CSM-015~019（逆向京豆查询/消费幂等重复交易防护/退豆前置门槛/黑名单pin开关等），属代码真相层，详细正文随 core→applications 重投影落 applications/jifen-soa+marketingbeans。逆向语义辨别集中见 domains/finance/knowledge/reverse-semantics.md。

## 余额/过期类（BR-BAL-xxx）— 详细正文归 applications/marketingbeans

| ID | 一行精华 | 详细正文归属 |
|----|---------|------------|
| BR-BAL-001 | 用户可见余额 = 普通豆 + 当年营销豆 + 跨年营销豆（合计数） | marketingbeans |
| BR-BAL-002 | 明细查询支持积分池维度 | marketingbeans |
| BR-BAL-003 | 过期由定时任务触发，默认取昨天，遍历所有分库并行处理 | marketingbeans |
| BR-BAL-004 | marketingbeans 是普通豆+营销豆统一台账；jifen-soa 共用同库经 JSF 直调（非 MQ） | marketingbeans |
| BR-BAL-005 | 营销京豆有“即将过期”预警能力，支持分页查询 | marketingbeans |
| BR-BAL-006 | 营销京豆支持冲销和回滚 | marketingbeans |
| BR-BAL-008 | 营销豆余额按“过期年份%5”分5桶存储，避免每次查余额扫批次表 | marketingbeans |
| BR-BAL-009 | 当年营销豆=calcYearIndex(当前年)桶，跨年=(index+1)%5 桶 | marketingbeans |
| BR-BAL-010 | 过期前置校验：分桶之和须等于可用批次余额之和；不等走当年桶兜底校验 | marketingbeans |
| BR-BAL-011 | 普通豆发放即定 end_time=次年底；年底过期走 FIFO 聚合（非豆固有12/31过期） | marketingbeans |
| BR-BAL-012 | 即将过期提醒：未来N天(默认7)过期营销豆达阈值(默认1000)发 MQ，下游处理短信 | marketingbeans |

> ⚠️ 注：源表无 BR-BAL-007（编号跳过，非遗漏）。

## POP 商家类（BR-POP-xxx）— 详细正文归 applications/pop-bean（主）+ pop-bean-man（审批）

| ID | 一行精华 | 详细正文归属 |
|----|---------|------------|
| BR-POP-001 | 商家必须先充值账户才能发放 | pop-bean |
| BR-POP-002 | 发放必须有发放计划(BeanPlan)，计划创建即生效(OPEN)，无计划级审核；OA审批的是商家接入备案 | pop-bean（计划）/ pop-bean-man（接入审批） |
| BR-POP-003 | 发放计划有 6 档风控等级(NONE1~RISK2) | pop-bean |
| BR-POP-004 | API 层读写完全分离 | pop-bean |
| BR-POP-005 | 发放前校验客户端/权限/账户有效性，不校验余额；余额/预算在计划创建和扣减预算缓存时校验 | pop-bean |
| BR-POP-006 | 异常发放支持回收 | pop-bean |
| BR-POP-007 | 商家有服务费机制 | pop-bean |
| BR-POP-008 | 京豆入账由 JPOS 池接口完成，pop-bean 经网关调用；默认异步(发MQ后入账)，beanSendWay 非空时同步 | pop-bean |
| BR-POP-009 | 发放计划状态：正常(0)/关闭(1)/取消(2)/暂停(6) | pop-bean |
| BR-POP-010 | 商家账户状态：开户(0)/关闭(1) | pop-bean |
| BR-POP-011 | 计划类型：普通(1)/含服务费(2)/直发(3)/回收(8)/中转(9) | pop-bean |
| BR-POP-012 | 发放用途：给消费者发豆(1)/收服务费(2)/回收(3)/中转(4) | pop-bean |
| BR-POP-013 | 发放来源可限制或不限制 | pop-bean |

## 活动/营销类（BR-ACT-xxx）— 详细正文归 applications/jifen-soa

| ID | 一行精华 | 详细正文归属 |
|----|---------|------------|
| BR-ACT-001 | 活动规则是发放/消费核心配置，每 businessId 一条（状态/有效期/阈值/标识/风控/站点/豆池），两级缓存 | jifen-soa |
| BR-ACT-002 | 接口调用来源监控：实际 appName 与备案不一致按维度每天预警一次 | jifen-soa |
| BR-ACT-003 | 接口白名单：白名单活动跳过调用来源监控 | jifen-soa |
| BR-ACT-004 | 积分兑换(ExchangeJpeas)：外部合作方积分兑京豆，需客户验证+签名+比例+活动校验 | jifen-soa |
| BR-ACT-005 | 京豆文案个性化：按用户属性逐条匹配命中第一条即返，降级返默认；生效条数由运营库配置 | jifen-soa |
| BR-ACT-006 | POP 充值业务(二级业务10118/10128)必须由 POP 系统应用发起 | jifen-soa |
| BR-ACT-007 | 扩展点架构 25 接口：7核心校验+2发放增强+7 JSF转发+7积分池+2通知 | jifen-soa |
| BR-ACT-008 | 积分池是发放预算管理单元，活动发放从关联豆池扣减额度 | jifen-soa |

<!-- 注册表只增 ID + 一行精华 + 归属；详细正文改 applications/<repo>/business-rules.md -->
