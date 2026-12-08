# pop-bean-man 业务规则（权威正文）

> 本文件为 BR 权威副本，已对 ~/jd-repos/pop-bean-man 源码逐条验证。锚点用 ClassName.method（不带行号）。
> 来源：pop-bean-man 源码（pop-bean-service / pop-bean-web 模块）。
> 校正记录（2026-06）：旧版仅 1 条 BR，且把多个子系统漏掉、把消费侧逻辑误记为本仓持有。本仓除「备案审批」外，还实在持有：手动划转/逆向、服务费收取、补发用户京豆、MQ 重试补偿、接口限流闸、商家类型判别。

## 归属说明

- **备案审批状态（BeanAccessApplication.processCode）SoT 在本仓**：OA 审批 + processInstanceID + OaResultMessageListener 回写。BR-POPM-010~015。
- **白名单 appName 绕过备案的逻辑不在本仓**：本仓全文无白名单/bypass 代码；该校验在 pop-bean 消费侧（BeanPlanWriteServiceImpl/BeanManagerImpl）。旧 BR-POP-010 的「白名单绕过」属误归本仓，已剥离。

---

## POP 接入备案审批（OA）

| ID | 规则（已对代码验证） | 锚点（ClassName.method） | 置信度 |
|----|------|------|--------|
| BR-POPM-010 | 备案申请字段（planType/riskType/sendLimit/srcCode/接口列表）经 OaServiceImpl.postData 序列化为 XML 提交流程中心 submitPAFFormDataWithSysCode("pop-bean-man")；返回含 `<ProcessDefinition>` 才算成功，否则抛异常，并回写 processInstanceID、processCode=1。 | OaServiceImpl.postData | 高 |
| BR-POPM-011 | 提交备案上限风险等级 riskType 数值 11/12/13/14/15/16 分别映射 NONE1/NONE2/NONE3/RISK/RISK1/RISK2（getDesc 取 none1/none2/none3/risk/risk1/risk2），默认 NONE1；非映射区间一律 NONE1。枚举定义在共享 api jar（pop-bean api.constant.BeanPlanRiskLevel），本仓只 case 引用。 | OaServiceImpl.buildData | 高 |
| BR-POPM-012 | 备案审批结果由 OA MQ 异步回写：status 申请单状态 1=审批中,2=拒绝,3=驳回,4=取消,5=完成；processCode 直接存 status 数值。 | OaResultMessageListener.onMessage | 高 |
| BR-POPM-013 | 审批完成(status=5)时同时把该 accessId 下所有接口 authStatus 置 1（授权生效），其余状态仅回写 processCode 不授权。 | OaResultMessageListener.onMessage | 高 |
| BR-POPM-014 | 仅 processCode 为 2(拒绝)或3(驳回)的申请单可修改，否则抛"非驳回或拒绝状态的申请单无法修改"。 | BeanAccessApplicationController.update | 高 |
| BR-POPM-015 | submitApp 落库前 processCode=0（新建），非管理员仅能查本人 starterErp 的申请；提交时调 HR 服务补全申请人 orgName 后再 save 并 postData。 | BeanAccessApplicationController.submitApp / applications | 高 |
| BR-POPM-016 | save 幂等：按 id 存在与否分支——不存在则 insert 备案+逐条 insert 接口(status=1)，存在则只 update 备案；列表查询固定过滤 status=1。 | BeanAccessApplicationServiceImpl.save / getAccessApplications | 高 |

## 接口授权与限流闸

| ID | 规则（已对代码验证） | 锚点（ClassName.method） | 置信度 |
|----|------|------|--------|
| BR-POPM-020 | 接口授权落 Redis 闸门：仅当备案 processCode==5(已授权) 且 limitOpen==2 时，把 `interface#method` 加入集合 `auth_<appName>`；limitOpen 为 0/1 时移除集合元素。备案失效即接口失权。 | BeanInterfaceApplicationServiceImpl.update | 高 |
| BR-POPM-021 | 限流随授权联动：limitOpen 由非2→2 新增限流(addCallLimit)，2→2 更新限流(updateCallLimit)，→0/1 删除限流(deleteCallLimit)，仅 secPeak 非空时下发。限流走 HTTP POST 至 JSF 治理 url，默认接口负责人/分组/限流类型取配置。 | BeanInterfaceApplicationServiceImpl.update / JsfServerCallLimitServiceImpl | 高 |
| BR-POPM-022 | 新增接口默认 authStatus=0、limitOpen=0、status=1（未授权未限流）。 | BeanInterfaceApplicationServiceImpl.save | 高 |

## 手动划转 / 逆向（实持账户写）

| ID | 规则（已对代码验证） | 锚点（ClassName.method） | 置信度 |
|----|------|------|--------|
| BR-POPM-030 | 手动划转固定生成 FEE(type=2) 计划：sendRule/sendTimes=1、有效期1分钟(endTime=beginTime+1min)、srcCode=111(广告系统 ad)、pinRiskLevel=中风险(MEDIUM_RISK=5，枚举在共享 api jar BeanPlanRisk)、transformType=1、filerType 初始置1，POP 用 venderId、VC 用 accountCode→venderId 定位。 | BeanTransformServiceImpl.transformBeanVC / transformBeanPOP / transformBean | 高 |
| BR-POPM-031 | 建划转计划前校验余额：DIRECT(3) 计划仅可用主(充值)账户，预算超主账户余额报错；非直发可用主+副，服务费预算必须≤主账户余额；扣减经 costAccBeanNum，并冻结 freezeNum=总预算，整体在 mysql 事务内回滚。 | BeanTransformServiceImpl.addTransformBeanPlan / recountBeanNum | 高 |
| BR-POPM-032 | 逆向校验三闸：filerType=3(未划转)/=5(已逆向)及 transformType≠1(非手动划转) 均拒绝；通过后 reverseTransformPopBeans 用 serviceMoneyCost 调 transferPopBeans 把服务费回退(buBusinessId/popBusinessId 较正向对调，unique 取 PLAN_ID 序列)，计划 filerType 置5，账户主账户加回 serviceMoneyCost；仅 filerType=1(收费未清算)再扣回冻结。 | BeanTransformServiceImpl.reverseBeanPlan / checkReverseBeanPlan / reverseTransformPopBeans / reverseBeanAccount | 高 |
| BR-POPM-033 | 池间转移成功判定：transferPopBeans 仅 resultCode 0000 或 0002 视为成功，逆向 unique 由 PLAN_ID 序列生成。 | BeanGatewayServiceImpl.transferPopBeans | 高 |
| BR-POPM-034 | 划转扣账与账户流水原子记账：同一 MySQL 事务内先 costAccBeanNum 扣减、addBeanPlan 建计划、再写账户操作流水(type=消费2、rftype=计划类2、status=已完成(STATUS_CONSUME=4)、beanNum=总预算、balance=扣减后余额 totalNum-totalBudgetNum、ext 存本次扣减在主/副账户的金额拆分(mainSum=budgetMainNum+serviceMainNum、subSum=budgetSubNum+serviceSubNum)，非扣减后余额快照)；扣减 count==0 即回滚不建计划。 | BeanTransformServiceImpl.addTransformBeanPlan / addPlanAccLog / BeanOperateRecordServiceImpl.addBeanOperateRecord | 高 |

## 补发用户京豆 / 重试补偿

| ID | 规则（已对代码验证） | 锚点（ClassName.method） | 置信度 |
|----|------|------|--------|
| BR-POPM-040 | 补发用户京豆：sn=sourceType+消息id；income 结果码 0000 或 0004 视为成功(0004=已发幂等)，其余 false；含主(m)/副(s)双账户，先发副(subNum>0)成功再发主(mainNum>0)。 | BeanGatewayServiceImpl.incomeUserBean / BeanSendMqServiceImpl.retry | 高 |
| BR-POPM-041 | 定时 mqRetry 单实例：IS_RUNNING 防并发，按 startId 翻页(100)扫 status=0 待补偿；已完成清算(filerType=FILER) 的计划跳过并置状态2；按发放明细 id 去重(getIdsNoSharding)实现幂等补发。 | MqTask.mqRetry / getBeanSendMqWithNoRepeat | 高 |
| BR-POPM-042 | forceSend 在事务内强制置发：保存明细+ES、状态置1，不再调发放网关（人工兜底）。 | BeanSendMqServiceImpl.forceSend | 高 |

## 商家账户 / 类型判别

| ID | 规则（已对代码验证） | 锚点（ClassName.method） | 置信度 |
|----|------|------|--------|
| BR-POPM-050 | 商家类型按 venderId 区间判别：<110000000000=店铺(seller)，[110000000000,120000000000)=供应商(supplier)，≥120000000000=品牌商(brand)；店名 seller/supplier 取真实店名、brand 固定"品牌商"。 | BeanAccountServiceImpl.isSellerId/isSupplierId/isBrandId/getShopName | 高 |
| BR-POPM-051 | 账户校验：validatePinForBeanService 校验 pin↔venderId 一致并需 vender_bean 权限，否则报权限/不匹配；validateSupplier 校验供应商简码与 pin providerCode 一致。 | BeanAccountServiceImpl.validatePinForBeanService / validateSupplier | 高 |
| BR-POPM-052 | 计划列表实时余额取 Redis BEAN_PLAN_BUDGET_NUM，缺省"0"、异常返回"Exception"；transformed 标记取 Redis set "transformed"。 | BeanPlanServiceImpl.getPlans / getRealTimeBalanceByPlanId | 高 |
| BR-POPM-053 | 渠道(srcCode→名称)以 DB 为真相，写时同步 Redis `beanlock_srctype_<code>`；老枚举 BeanLockSrcType 已全量注释作废，不再生效。 | BeanLockSrcTypeServiceImpl.save/update / BeanLockSrcType(已废) | 高 |

## 上下游依赖

| 方向 | 系统 | 交互内容 | 锚点 |
|------|------|---------|------|
| 外部 | OA 流程中心 | 备案提交(submitPAFFormDataWithSysCode)+回执 MQ | OaServiceImpl / OaResultMessageListener |
| 下游 | jingbean/popBuy 网关 | 补发用户京豆 incomeBeans、池间转移 transferPopBeans | BeanGatewayServiceImpl |
| 下游 | JSF 治理平台 | 接口限流增删改(HTTP) | JsfServerCallLimitServiceImpl |
| 下游 | 商家中心/用户中心 | venderId/pin/简码校验 | BeanAccountServiceImpl |
| 下游 | pop-bean 接口测试 | BeanInterfaceTestService 直连 pop-bean retrieve/write 服务做调试 | BeanInterfaceTestServiceImpl |

> 注：旧 BR-POP-010「白名单绕过备案」的消费校验在 pop-bean，不在本仓；本仓只产生/回写备案授权数据。计划状态机/BeanPlan 模型正文仍归 pop-bean。
