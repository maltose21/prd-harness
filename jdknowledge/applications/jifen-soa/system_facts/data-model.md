# jifen-soa data-model

> 业务语义摘录，不写建表 DDL。

## 关键数据对象

- JPeasEntity：京豆发放/扣减请求的核心业务对象。
- TransactionDetailEntity/JingbeanDetailEntity：京豆交易流水与用户可见明细。
- UserAccountEntity：用户京豆账户余额。
- ActivityRule/ActivityCostBelongEntity：活动规则与费用归属。

## 状态/枚举

- OrderStatus: [E001]1=订单完成, [E002]2=订单取消；OrderSource: [E003]0=无, [E004]1=PC, [E005]2=移动, [E006]5=手Q订单, [E007]8=微信订单；OrderRelation: [E008]0=子单, [E009]1=父单 (last_verified:2026-11-02)。
- ExchangeJpeasStatus: [E010]0=PENDING, [E011]1=JPEAS_SUCCESS, [E012]-1=FAILURE (last_verified:2026-11-02)。
- ForceBalance: [E013]1=禁止, [E014]2=允许 (last_verified:2026-11-02)。

## [TRD-批次3-jifen-soa]

- `OperateBeanParam.orgId/platformSource/pointsType`：B商场闭店扣豆报文必须携带组织、平台来源和积分类型，缺失时不可写成可自动推断(来源:TRD-2025-Q1-18-B商场闭店扣豆,业务描述未代码确认)。
- `OperateBeanParam.signature`：签名字段由`businessId/callerId/domain/key/pin`组成，PRD需明确签名参与字段和调用方身份(来源:TRD-2025-Q1-18-B商场闭店扣豆,业务描述未代码确认)。
- `OperateBeanParam.userAccounts`：扣豆账户数组包含`accountGroup/accountNo/pointsNum`，多账户场景需逐账户说明扣减点数(来源:TRD-2025-Q1-18-B商场闭店扣豆,业务描述未代码确认)。
- `OperateBeanParam.userVisibleInfo.zh_CN`：用户可见文案在报文中传入，闭店扣豆示例文案为“闭店扣豆”(来源:TRD-2025-Q1-18-B商场闭店扣豆,业务描述未代码确认)。
- `uniformBizInfo.buId/tenantId`：B商场报文同时带业务BU和租户ID，跨租户扣豆需求必须给出归属(来源:TRD-2025-Q1-18-B商场闭店扣豆,业务描述未代码确认)。
- `JPeasRequest.sn`：强扣与回滚接口都依赖流水号作为请求身份，退款扣豆PRD不能省略唯一流水(来源:TRD-2025-Q2-14-B商场退款扣豆,代码已验证JingBeanGeneralServiceImpl.enforceConsumeBeans)。

## [TRD-批次5-jifen-soa]

- TRD-2025-Q1-10兑换明细查询维度包含originType、pin、startDate、endDate、page和pageSize，用于追溯积分转京豆记录。
- TRD-2025-Q2-7过期查询需按pin、startDate、endDate组织请求，返回过期明细或未来到期汇总。
- TRD-2026-H2-4预警agent样例出参包含activity、pool、followers、dayStats四组对象，字段包括activityId、businessId、thresholdNum、balance和expendSum。

## [代码同步2026-12-08-jifen-soa]

- [jifen-soa-R020] `EJoyskyPermissionType`：RPC 权限契约新增申请人/风控审批人申请与续期、申请人仅注销/注销并转移、审批人仅注销七类表单；用户状态 VALID/CANCELLED/INVALID，流程类型 APPLY/APPROVAL。(来源:代码同步2026-12-08;source_type:code_verified;target_commit:3d7f56006d3974bc1fcf726529f342aecba02ae1;代码证据:jifen-soa:jifen-soa-rpc/src/main/java/com/jd/jpos/rpc/dto/ext/EJoyskyPermissionType.java:5#EJoyskyPermissionType；jifen-soa:jifen-soa-rpc/src/main/java/com/jd/jpos/rpc/dto/UserStatusEnums.java:13#UserStatusEnums；jifen-soa:jifen-soa-rpc/src/main/java/com/jd/jpos/rpc/dto/ext/ProcessTypeEnum.java:10#ProcessTypeEnum,last_verified:2026-12-08)。
- [jifen-soa-R021] `ActivityRule 延期字段`：豆池延期 RPC 契约扩展：ActivityRule 增加 activityId、applyEndDate、startDate/endDate，Activity 增加申请人 erpId，操作日志新增 POOL_EXTENSION=36。(来源:代码同步2026-12-08;source_type:code_verified;target_commit:3d7f56006d3974bc1fcf726529f342aecba02ae1;代码证据:jifen-soa:jifen-soa-rpc/src/main/java/com/jd/jpos/rpc/dto/ActivityRule.java:259#ActivityRule 延期字段；jifen-soa:jifen-soa-rpc/src/main/java/com/jd/jpos/rpc/dto/LogOperateType.java:56#LogOperateType.POOL_EXTENSION,last_verified:2026-12-08)。
- [jifen-soa-R022] `ShieldApprovalLog`：新增用豆/返豆屏蔽审批日志 RPC DTO：携带流程实例、操作人、审批状态、表单 extJson、shieldType 与 APPLY/APPROVAL processType；shieldType 区分 SHIELD_BEAN_USE 与 SHIELD_RETURN_BEAN。(来源:代码同步2026-12-08;source_type:code_verified;target_commit:3d7f56006d3974bc1fcf726529f342aecba02ae1;代码证据:jifen-soa:jifen-soa-rpc/src/main/java/com/jd/jpos/rpc/dto/ShieldApprovalLog.java:40#ShieldApprovalLog,last_verified:2026-12-08)。
