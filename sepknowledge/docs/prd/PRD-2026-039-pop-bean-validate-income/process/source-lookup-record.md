# 口径来源与查找记录 — POP 发豆验资接口（C 端）

- prd_id：PRD-2026-039-pop-bean-validate-income
- 填写人/轮次：主流程 / 第 1 轮
- knowledge-loader 新鲜度告警已读：是；状态为 TTL到期/过期/stale 的源：无（本需求取证全部走 `~/jd-repos/<repo>` 实时代码，未依赖 code-context 旧索引做「现状」结论）

## 第 0 部分 · 需求成立性四问（强制，先于一切）

| 要确定的口径 | 在哪查的 | 查到了吗 | 结果 |
|---|---|---|---|
| 成立性1 该能力是否已有现成接口（必须含其他端在用的） | ~/jd-repos/pop-bean/pop-market-center-api/src/main/java/com/jd/pop/bean/api/service/retrieve/BeanRetrieveService.java:57（isAllowSendBean）；~/jd-repos/pop-bean/pop-market-center-manager-incubation/src/main/java/com/jd/pop/soa/market/bean/manager/impl/BeanManagerImpl.java:173-260（isAllowSend 校验链） | 查到 | POP 发豆验资能力在 pop-bean **部分现成**：已有「是否允许发放」isAllowSendBean，校验链覆盖 请求防重→计划操作鉴权→是否已发放→商家账户校验→计划状态校验→风控→每人每天/活动内发放次数→计划预算校验，但**只返回 boolean、失败抛异常**，不返回结构化结果与剩余预算。对标的豆池发豆验资（jifen-soa validateIncomeBeans → marketingbeans validateIncome，见 ~/jd-repos/marketingbeans/marketingbeans-service/src/main/java/com/jd/marketingbeans/service/impl/IncomeServiceImpl.java:286-340）返回「可发 + 豆池余额（totalBalance/balance）」。差异在返回形态，不在校验维度。 |
| 成立性2 调用方能否直接调而不经本方 | ~/jd-repos/pop-bean/pop-market-center-gateway/src/main/java/com/jd/pop/soa/market/bean/gateway/api/retrieve/BeanRetrieveServiceImpl.java:132（isAllowSendBean 实现）；~/jd-repos/pop-bean-man/pop-bean-service/src/main/java/com/jd/pop/bean/service/impl/BeanInterfaceTestServiceImpl.java:497（现有调用点） | 查到 | pop-bean 的 JSF 对外暴露（BeanRetrieveService，alias=pop-bean*），现有调用方是 pop-bean-man 运营后台（接口测试工具）。C 端业务从技术上可直连，但现有 isAllowSendBean 只返回 boolean，不能满足「发豆前验资并拿到剩余可发额度」的诉求——**不是能不能调的问题，是调了拿不到要的东西**。 |
| 成立性3 「本方代码零引用」是否等于「必须新接」 | ~/jd-repos/pop-bean/pop-market-center-api/src/main/java/com/jd/pop/bean/api/service/retrieve/BeanRetrieveService.java:57（isAllowSendBean 定义）；~/jd-repos/pop-bean-man/pop-bean-service/src/main/java/com/jd/pop/bean/service/impl/BeanInterfaceTestServiceImpl.java:497（现有调用点） | 查到 | 本方（pop-bean）非零引用——「是否允许发放」校验已被 pop-bean-man 使用。需求不是「零引用新接」，而是「现有验资能力返回形态不满足 C 端验资诉求，需新增/增强一个验资接口」。 |
| 成立性4 页面侧归谁 | 需求原文 + 代码取证（纯 JSF/RPC 接口，无前端） | 查到 | 纯后端接口，无页面。无页面文案/导出/展示排序等归属问题。 |

> 四问结论：**shape=feature**（本方 pop-bean 需改造：新增/增强验资接口的返回形态），不是 integration（现有 isAllowSendBean 返回形态不满足诉求，不能零改造直连）。

## 第 1 部分 · 查找记录（查了什么，查到没有）

| 要确定的口径 | 在哪查的 | 查到了吗 | 结果 |
|---|---|---|---|
| 现有「豆池发豆验资接口」是哪几个、验什么、返回什么 | ~/jd-repos/jifen-soa/jifen-soa-general-service/src/main/java/com/jd/jpos/general/service/jingbean/impl/JingBeanGeneralServiceImpl.java:279-350（validateIncomeBeans）；~/jd-repos/marketingbeans/marketingbeans-service/src/main/java/com/jd/marketingbeans/service/impl/IncomeServiceImpl.java:286-340（validateIncome） | 查到 | 豆池发豆验资链路：jifen-soa 门面 validateIncomeBeans（参数校验→业务规则扩展点→海外用户群体→风控）→ marketingbeans validateIncome（豆池超发校验 + 返回豆池余额 totalBalance/balance + 营销豆条数上限换豆池）。返回 responseCode + responseMessage + 豆池余额信息。 |
| POP 发豆的验资能力现状（校验哪些项、返回什么） | ~/jd-repos/pop-bean/pop-market-center-manager-incubation/src/main/java/com/jd/pop/soa/market/bean/manager/impl/BeanManagerImpl.java:173-260（isAllowSend）；~/jd-repos/pop-bean/pop-market-center-gateway/src/main/java/com/jd/pop/soa/market/bean/gateway/api/retrieve/BeanRetrieveServiceImpl.java:132-160（isAllowSendBean） | 查到 | POP 发豆校验链（isAllowSendBean→isAllowSend）：①requestId 防重 ②计划操作鉴权 ③是否已发放（重复发放拦截，BEAN_PLAN_PIN_ALREAD_SEND）④商家账户校验 ⑤计划状态校验（validatePlanForSendBean）⑥风控（风险用户，BEAN_PLAN_SEND_RISK_PIN）⑦每人每天/活动内发放次数 ⑧计划预算校验（remainNum < beanNum → BEAN_PLAN_NOT_ENOUGH，异常消息带「剩余 X 需要发放 Y」）。返回 boolean（true 允许 / 异常拒绝），正常路径**不返回剩余预算**。 |
| POP 发豆验资接口的入参形态 | ~/jd-repos/pop-bean/pop-market-center-api/src/main/java/com/jd/pop/bean/api/domain/param/SendBeanParam.java；同目录 base/SendBase.java、base/AccountBase.java；~/jd-repos/pop-bean/.../com/jd/pop/bean/ClientInfo.java | 查到 | 入参 = ClientInfo（调用方身份：appName/appSecret/pin/requestId）+ SendBeanParam（planId 计划ID + beanNum 发豆数量 + sendWay 发豆方式 + sendCode 发放参数 + accountType/accountCode 账户维度）。与发豆接口 sendBean 同入参。 |
| POP 发豆验资的失败原因码全集 | ~/jd-repos/pop-bean/pop-market-center-api/src/main/java/com/jd/pop/bean/api/constant/BeanErrorCode.java | 查到 | 与验资相关的错误码：301330 计划余额不足、301333/301334 每天/活动内发放次数超限、301335 风险用户不能发放、301335 用户已发放（BEAN_PLAN_PIN_ALREAD_SEND）、301326 计划已关闭、301327 计划已暂停、301328 计划未开始、301329 计划已结束、301310 计划不存在等。 |
| POP 发豆与「豆池」的关系（POP 计划是否映射成 jpos 豆池） | ~/jd-repos/jifen-soa/jifen-soa-service/src/main/java/com/jd/jpos/service/activity/impl/ActivityPopPlanServiceImpl.java:164-330（createPopPlanActivity）；~/jd-repos/jifen-soa/jifen-soa-rpc/src/main/java/com/jd/jpos/rpc/jsf/JingBeanPopMarketingJsfFacade.java | 查到 | POP 商家建营销豆计划时，会经 jpos 的 JingBeanPopMarketingJsfFacade.createActivity 把「POP 计划(planId+accountType/accountCode)」映射成 jpos 营销豆池活动（产出 businessId/callerId/key/topBusinessId/secondBusinessId）。即 POP 发豆最终也落到豆池，但**预算校验在 pop-bean 侧按商家计划(BeanPlan)算**，与豆池发豆验资按 businessaccounts 豆池算是两套口径。 |
| 验资接口是否纯校验不落账（对标豆池验资） | ~/jd-repos/marketingbeans/.../IncomeServiceImpl.java:286-340（validateIncome 只查余额/超发，不写库，对比同文件 income 方法 L200-280 实际写库）；pop-bean isAllowSend 同样只读不写 | 查到 | 豆池验资 validateIncome 只读豆池余额/超发/上限，不扣减不写流水；pop-bean isAllowSend 同样只读（预算缓存/发放次数/计划状态），不实际发豆。两者都是「纯校验不发豆」语义。 |
| 需求类型与架构归属 | ~/Documents/trae_projects/sepknowledge/domains/finance/knowledge/requirement-type-spines.md（决策类/展示聚合类）；同 architecture/code-context/pop-bean.md、marketingbeans.md、system-overview.md | 查到 | 验资接口 = 判定「这单能不能发 + 还剩多少」，纯后端无页面；架构归属 pop-bean（京豆生态 POP 商家侧），对标豆池发豆验资落在 jifen-soa/marketingbeans。 |

## 第 2 部分 · 比对记录（有先例的，和先例差在哪）

| 本次方案 | 对标的先例 | 一致还是不同 | 不同的理由 |
|---|---|---|---|
| POP 发豆验资接口（pop-bean，返回可发+剩余预算+不可发原因） | 豆池发豆验资接口 validateIncomeBeans（jifen-soa → marketingbeans validateIncome，返回可发+豆池余额） | 不同（校验对象不同：商家计划 BeanPlan vs 业务方豆池 businessaccounts；返回形态需从 boolean 补成结构化结果） | 用户明确「逻辑类似」豆池验资；但出豆方从业务方豆池换成 POP 商家计划，预算口径随之从豆池余额换成计划剩余预算 |
| 验资校验链（防重/鉴权/是否已发/账户/计划状态/风控/次数/预算） | pop-bean 现有 isAllowSendBean 的校验链（BeanManagerImpl.isAllowSend） | 一致 | 校验维度直接复用现有发豆前置校验，不在验资接口另造一套 |
| 纯校验不发豆语义 | 豆池 validateIncome（只读不写） + pop-bean isAllowSend（只读不写） | 一致 | 沿用「验资只读不落账」 |

## 第 3 部分 · 没查到的怎么处理

| 没查到的口径 | 本期怎么定 | 谁来确认 | 阻塞排期吗 |
|---|---|---|---|
| 新验资接口的返回结构（是否返回剩余计划预算、失败原因枚举） | ⚠️ [代拍决策:产品] 返回「能否发放 + 不可发原因码 + 剩余可发额度（计划剩余预算）」，对标豆池验资返回豆池余额的形态；剩余预算口径 = 计划预算缓存 - 本次申请数量，具体字段由研发对齐现有 isAllowSendBean 里的预算取值 | 研发联调自行对齐 | 否 |
| 新接口是「新增独立方法」还是「增强现有 isAllowSendBean 返回」 | ⚠️ [代拍决策:产品] 新增一个独立的验资入口，校验逻辑复用现有 isAllowSendBean 的校验链，仅返回结构补上结构化结果+剩余预算；是否物理新增方法由研发定 | 研发 | 否 |
| 验资接口是否要「预占」预算 | ⚠️ [代拍决策:产品] 不预占——纯校验只读，与豆池验资一致；真正扣预算发生在发豆动作 | 研发 | 否 |
| C 端调用方的接入鉴权（谁有权限调 pop-bean 验资） | ⚠️ [代拍决策:产品] 沿用 pop-bean 现有 JSF 接入鉴权（appName/appSecret），不单独设计新的鉴权 | 研发 | 否 |
