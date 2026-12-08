# gap 证据（原始代码取证）— PRD-2026-039

> 本文件放原始类名/file:line 证据（extract 正文只放业务翻译+证据编号）。取证基准：~/jd-repos/<repo> 实时代码（kb-status 标 TTL 到期/基线的源，均已实时代码兜底）。

## GE-1：现有「豆池发豆验资」链路与返回

- 需求点：对标对象（豆池发豆验资接口）
- 原始证据：
  - `~/jd-repos/jifen-soa/jifen-soa-general-service/src/main/java/com/jd/jpos/general/service/jingbean/impl/JingBeanGeneralServiceImpl.java:279-350` `validateIncomeBeans(JPeasRequest, Integer fromType)`：checkParam → checkSite → 扩展点 check（IncomeJfCheck）→ verifyUserGroup → risk → `validateJingBeanAward`
  - `~/jd-repos/jifen-soa/jifen-soa-service/src/main/java/com/jd/jpos/service/jingbean/impl/JingBeanCommonServiceImpl.java:49-51`：`validateIncomeBeans` 转调 `jingBeanGeneralService.validateIncomeBeans(jPeasRequest, 1)`（fromType=1）
  - `~/jd-repos/marketingbeans/marketingbeans-service/src/main/java/com/jd/marketingbeans/service/impl/IncomeServiceImpl.java:286-340` `validateIncome`：`isCheckExceed`（豆池超发开关）→ `isExceedPool` → 返回 `BeanPoolBalanceVo`（businessId + totalBalance + balance）→ `maximumNumberExceeded`（营销豆上限换豆池）
  - `~/jd-repos/marketingbeans/.../service/jsf/TransactionResourceJsfImp.java:221-235`：把 `IncomeResponse` 转 `IncomeResponseVo`（responseCode + responseMessage + beanPoolBalance）
- 业务翻译：豆池发豆验资 = 发豆前只读校验（参数→业务规则→海外用户→风控→豆池超发/余额/营销豆上限），返回「可发 + 豆池余额」，不落账。
- 覆盖判断：对标对象，不是复用对象。

## GE-2：POP 发豆验资能力现状（pop-bean isAllowSendBean）

- 需求点：POP 发豆验资现状
- 原始证据：
  - `~/jd-repos/pop-bean/pop-market-center-api/src/main/java/com/jd/pop/bean/api/service/retrieve/BeanRetrieveService.java:57` `boolean isAllowSendBean(ClientInfo, SendBeanParam)`
  - `~/jd-repos/pop-bean/pop-market-center-gateway/src/main/java/com/jd/pop/soa/market/bean/gateway/api/retrieve/BeanRetrieveServiceImpl.java:132-160` `isAllowSendBean`：validateRequestId → validateOperateBeanPlanAuth → isSend（已发放抛 BEAN_PLAN_PIN_ALREAD_SEND）→ `beanManager.isAllowSend`
  - `~/jd-repos/pop-bean/pop-market-center-manager-incubation/src/main/java/com/jd/pop/soa/market/bean/manager/impl/BeanManagerImpl.java:173-260` `isAllowSend`：①isSend ②validateBeanAccount ③getBeanPlan + validatePlanForSendBean ④checkRisk（BEAN_PLAN_SEND_RISK_PIN）⑤sendRule 每天/活动内次数（BEAN_PLAN_SEND_LIMIT_DAILY/ACTIVITY）⑥`getBudgetNumCache(planId)` < beanNum → BEAN_PLAN_NOT_ENOUGH
- 业务翻译：POP 发豆校验链 8 项现成，但接口只返回 boolean、正常路径不带剩余预算、失败抛异常。
- 覆盖判断：校验维度完全覆盖，返回形态不覆盖（缺结构化结果+剩余预算）。

## GE-3：POP 发豆接口与验资接口的入参形态

- 原始证据：
  - `~/jd-repos/pop-bean/pop-market-center-api/src/main/java/com/jd/pop/bean/api/domain/param/SendBeanParam.java`（planId + rfId + context，extends SendBase）
  - `SendBase.java`（beanNum + sendWay{1,2,3} + sendCode，extends AccountBase）
  - `AccountBase.java`（accountType{1,2,3} + accountCode + accountId）
  - `com/jd/pop/bean/ClientInfo.java`（appName + appSecret + pin + requestId）
- 业务翻译：验资入参复用发豆入参（调用方身份+计划标识+发放对象+发放数量）。
- 覆盖判断：入参复用现成。

## GE-4：POP 计划 ↔ jpos 豆池的映射关系

- 原始证据：
  - `~/jd-repos/jifen-soa/jifen-soa-service/src/main/java/com/jd/jpos/service/activity/impl/ActivityPopPlanServiceImpl.java:164-330` `createPopPlanActivity`：POP 计划 → jpos 营销豆池活动（产出 businessId/callerId/key/topBusinessId/secondBusinessId），写 ActivityPopPlan（accountType/accountCode/planId → activityId）
  - `~/jd-repos/jifen-soa/jifen-soa-rpc/src/main/java/com/jd/jpos/rpc/jsf/JingBeanPopMarketingJsfFacade.java`：仅 createActivity + operationStatus，**无 POP 发豆验资方法**
- 业务翻译：POP 计划会映射成 jpos 豆池，但 POP 发豆预算在 pop-bean 按商家计划(BeanPlan)算，与豆池验资按 businessaccounts 豆池算是两套口径。
- 覆盖判断：说明「POP 发豆验资」验商家计划预算，不能直接复用豆池验资接口。

## GE-5：错误码全集（POP 发豆失败原因）

- 原始证据：`~/jd-repos/pop-bean/pop-market-center-api/src/main/java/com/jd/pop/bean/api/constant/BeanErrorCode.java`
  - `BEAN_PLAN_NOT_ENOUGH("301330","京豆计划余额不足")`
  - `BEAN_PLAN_SEND_LIMIT_DAILY("301333","超过用户每天发放最大次数")` / `BEAN_PLAN_SEND_LIMIT_ACTIVITY("301334","超过用户活动内发放最大次数")`
  - `BEAN_PLAN_SEND_RISK_PIN("301335","风险用户不能发放京豆")` / `BEAN_PLAN_PIN_ALREAD_SEND("301335","用户已发放")`
  - `BEAN_PLAN_STATUS_CLOSE("301326","京豆计划已关闭")` / `BEAN_PLAN_STATUS_STOP("301327","京豆计划已暂停")` / `BEAN_PLAN_TIME_NOTSTARTED("301328","京豆计划未开始")` / `BEAN_PLAN_TIME_HASENDED("301329","京豆计划已结束")` / `BEAN_PLAN_NULL("301324","京豆计划不存在")`
- 业务翻译：验资「不可发原因」复用现成错误码，不新造。
- 覆盖判断：完全覆盖。

## GE-6：剩余预算字段（对抗补证）

- 原始证据：`~/jd-repos/pop-bean/pop-market-center-api/src/main/java/com/jd/pop/bean/api/domain/vo/BeanPlanVo.java`：`budgetNum`（预算京豆数量）+ `costNum`（消耗京豆数量）字段；`BeanPlanRetrieveService.getPlan/getPlanWithCache` 返回该对象。
- 业务翻译：剩余可发额度 = 预算 − 消耗，字段现成；但它是计划查询接口，不是验资接口，需与「能否发放」分开两次调用才能拼出验资结果。
- 覆盖判断：字段现成，接口不聚合。

## ★入口穷举表（现状断言取证：POP 发豆验资/预算能力的全部入口）

> 针对断言「POP 发豆没有现成的『返回可发+剩余额度』验资接口」。

| 入口（业务能力名） | 返回内容 | 是否含「能否发」校验 | 是否含「剩余额度」 | 粒度 | 证据 |
|---|---|---|---|---|---|
| 是否允许发放（isAllowSendBean） | boolean（true/抛异常） | ✅ 8 项校验链全有 | ❌ 正常路径不返回 | 逐笔 | BeanRetrieveService.java:57 |
| 是否允许发放·旧（isAllowSend，@Deprecated） | boolean | ✅ 同校验链 | ❌ | 逐笔 | BeanRetrieveService.java |
| 是否已发（isSendBean/isSend） | boolean | ❌ 只判是否已发 | ❌ | 逐笔 | BeanRetrieveService.java |
| 计划查询（getPlan/getPlanWithCache） | BeanPlanVo（budgetNum/costNum 等） | ❌ 不校验可发性 | ✅ budgetNum-costNum 可算剩余 | 计划级 | BeanPlanRetrieveService.java |
| 计划列表（getPlansList） | List<BeanPlanVo> | ❌ | ✅ 同字段 | 列表 | BeanPlanRetrieveService.java |
| 账户信息（getAccountInfo） | 账户信息 | ❌ | ❌ | 账户级 | BeanAccountRetrieveService.java |
| jifen-soa 门面验资（validateIncomeBeans） | 可发+豆池余额 | ✅ | ✅（但验的是豆池，非商家计划） | 逐笔 | jifen-soa JingBeanGeneralServiceImpl.java:279 |
| jifen-soa POP 营销豆 facade | 仅 createActivity + operationStatus | ❌ 无验资方法 | ❌ | — | JingBeanPopMarketingJsfFacade.java |

**结论**：「能否发」与「剩余额度」分散在 isAllowSendBean 和 getPlan 两个接口，没有一个一次返回聚合结果的验资入口；jifen-soa 侧也无 POP 发豆验资方法。gap 成立。

## gap 判定结论

| 需求点 | 判定 | 依据 |
|---|---|---|
| POP 发豆验资接口（C 端） | **要改底层**（新增/增强接口，聚合返回） | 校验链现成（GE-2）+ 剩余预算字段现成（GE-6），但分散两接口、无聚合验资入口（入口穷举表），需新增/增强一个对标豆池验资形态的验资接口 |

## 判定对抗记录

- 对抗 subagent（Explore，独立查 pop-bean/jifen-soa）：**两次因 API 429 限流失败**，未取得独立对抗结论（诚实记录，非通过）。
- 主流程自补关键对抗点：GE-6 的 BeanPlanVo.budgetNum/costNum 字段为对抗视角新发现——它说明「剩余额度字段现成」，但没有改变 gap 结论（字段现成 ≠ 验资接口现成），反而让 gap 更精确：**不是缺字段，是缺聚合入口**。
- 该维度未取得独立结果，已如实标注；对抗查证的穷举清单已由主流程补全（上表）。
