---
schema_version: 1
id: FINANCE-RULE-199
type: business-rule
title: newadmin.jpos · business-rules ·…（4）
domain: finance
tags:
- business-rules
- 代码同步2026-11-newadmin.jpos
- finance
- newadmin.jpos:business-rules#代码同步2026-11-newadmin.jpos
summary: '[代码同步2026-11-newadmin.jpos] - [newadmin.jpos-R012] ActivityTargetAccountVerificationImpl.valitedItemComparePinAccountJingbeans
  ：定向活动扣除场景上传pin文件时会逐行校验账户京豆余额——余额…'
confidence: tentative
source_refs:
- applications/newadmin.jpos/system_facts/business-rules.md#代码同步2026-11-newadmin.jpos
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: newadmin.jpos:business-rules#代码同步2026-11-newadmin.jpos
  legacy_type: section
  legacy_path: applications/newadmin.jpos/system_facts/business-rules.md
  legacy_line: 27
  legacy_end_line: 40
  last_verified_basis: legacy_index_generated_at
  source: code
  repo: newadmin.jpos
  rule_type: section
  trigger: 代码同步2026-11-newadmin.jpos
  conclusion: '[代码同步2026-11-newadmin.jpos] - [newadmin.jpos-R012] ActivityTargetAccountVerificationImpl.valitedItemComparePinAccountJingbeans
    ：定向活动扣除场景上传pin文件时会逐行校验账户京豆余额——余额…'
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# newadmin.jpos · business-rules ·…（4）

## 定义
[代码同步2026-11-newadmin.jpos] - [newadmin.jpos-R012] ActivityTargetAccountVerificationImpl.valitedItemComparePinAccountJingbeans ：定向活动扣除场景上传pin文件时会逐行校验账户京豆余额——余额…

## 结构
#### [代码同步2026-11-newadmin.jpos]

- [newadmin.jpos-R012] `ActivityTargetAccountVerificationImpl.valitedItemComparePinAccountJingbeans`：定向活动扣除场景上传pin文件时会逐行校验账户京豆余额——余额充足按上传数扣、余额不足按账户实际余额扣并将该pin记入"不够扣除"名单；同一pin重复出现时按pin+businessBill1+businessBill2维度在内存中累计扣减模拟余额，避免重复查询账户；校验产出全量扣除明细与不足扣除明细两份Excel上传JSS供下载，PRD中扣除类需求必须描述余额不足时的实际扣豆口径与两份明细文件(last_verified:2026-11-03)。
- [newadmin.jpos-R013] `ActivityFileActionApi.pinExcel`：pin包上传前后端分离新接口，扣除场景（activityType=1）下pin数量上限为独立配置jpos.deduct.maxPinNum（默认1000），发放场景仍为jpos.maxPinNum（默认30万）；允许重复pin时校验维度为pin+businessBill1+businessBill2，不允许重复时同批次重复pin进入非法清单；PRD中上传类需求需按场景分别写上限与重复口径(last_verified:2026-11-03)。
- [newadmin.jpos-R014] `RepeatPinType`：重复pin类型枚举为两档——不允许pin重复(0)与允许pin重复(1)，两档的扣除明细Excel导出表头不同（不允许重复：pin/操作扣豆数量/账户余额/实际扣豆；允许重复：额外含业务流水号1/2两列）；上传、预览、校验明细导出全链路按该枚举分流，PRD中涉及pin明细导出的需求需指明重复档位(last_verified:2026-11-03)。
- [newadmin.jpos-R015] `ApprovalDispatcher.postData`：京豆活动审批提交按灰度分流——创建/修改/追加京豆/接口权限变更/单笔发豆阈值/活动预警阈值六类审批，灰度命中走joysky独立流程（各自独立processKey），joysky提交失败自动回退老OA不中断审批发起；灰度按申请人ERP哈希取模百分比判定，DUCC支持joyskyDegrade降级开关一键全回老OA；PRD中审批链路需求必须写明灰度期间新老OA并存与回退语义(last_verified:2026-11-03)。
- [newadmin.jpos-R016] `JoyskyTaskHistoryQueryServiceImpl.queryTaskItems`：审批记录查询按流程实例ID前缀路由——`oa-`/`dom1-`开头走老OA，其余走joysky；joysky查无记录时兜底再查老OA（覆盖灰度前存量流程），joysky调用失败且老OA也无记录时返回"审批记录查询异常，请稍后重试"哨兵行与"暂无记录"空态区分；PRD中审批记录展示需求需写明失败提示与空态两种口径(last_verified:2026-11-03)。
- [newadmin.jpos-R017] `JoyskyServiceImpl.putCommonFormValues`：joysky审批表单人员字段口径——风控审批人多个ERP用`@,@`分隔拼接；审批人层级为申请人直属上级→二级→三级→四级逐级上取（经ERP主数据），任一层级取不到即提交失败；PRD中审批人展示或配置需求需按该层级链与分隔符口径书写(last_verified:2026-11-03)。
- [newadmin.jpos-R018] `ActivityActionApi.updateIssueAudit`：发豆阈值与豆池预警阈值调整均走独立审批——活动须存在且当前不在审批中才允许发起，变更后活动审计状态置为审批中并走joysky阈值类独立流程，审批通过前新旧阈值并存（提交值与旧值同时上送）；PRD中阈值调整需求需写明审批中不可再次修改与状态流转(last_verified:2026-11-03)。
- [newadmin.jpos-R019] `RateLimitServiceImpl.verifyPinRateLimit`：京豆明细查询类接口（个人京豆明细/当前库/历史库三场景）接入防刷限流——按登录用户pin+场景在Jimdb滑动窗口计数，限流阈值与时间窗走DUCC配置，未配置时默认1秒1次；限流组件异常时放行不阻断查询，导出场景不限流；PRD中查询类需求需写明限流口径与触发提示(last_verified:2026-11-03)。
- [newadmin.jpos-R020] `DetailServiceImpl.getPointsTransSourceDetail`：积分流水溯源查询支持京豆外多积分类型——积分类型/豆池/站点/租户参数由DUCC按积分类型下发，一次调用返回总流水+分页营销豆明细+来源；营销豆明细三列取豆池维度值（总数量=豆池面额、流水说明=豆池来源说明、获取时间=豆池发放时间），涉及本单数量取当前流水操作金额；PRD中积分溯源需求需区分豆池维度与本单维度两套口径(last_verified:2026-11-03)。
- [newadmin.jpos-R021] `TargetActivityActionApi.submitActivity`：定向活动提交（前后端分离新接口）在允许重复pin时对规则明细按pin聚合——同一pin多条合并为一条规则项，各流水明细与豆数写入context字段（固定JSON格式repeatPinDetailList，下游解析须保持一致），避免数据库唯一键冲突与下游逐条发放漏发；单笔/总计超阈值时提交被拒；PRD中重复pin需求需引用该context契约口径(last_verified:2026-11-03)。
- [newadmin.jpos-R022] `InterfaceActivityActionApi.submitActivity`：接口活动提交通过tokenKey在Jimdb自增防重——同一tokenKey的重复提交直接返回"重复请求"失败，tokenKey由页面进入时生成（tokenKeyValue）随表单提交；PRD中活动提交类需求需写明防重口径与重复提交提示(last_verified:2026-11-03)。

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `applications/newadmin.jpos/system_facts/business-rules.md#代码同步2026-11-newadmin.jpos` |
