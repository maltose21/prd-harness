# newadmin.jpos 职责边界（京豆运营后台 / 运营控制面）

> 单应用真实系统事实层。来源：docs/training/arch-analysis/03-newadmin_jpos.md（§1/§2/§7/§10）+ 源码核验。
> 本应用为"代码真相"，保留代码级标识符（类名/服务名/枚举）仅作 file:line 证据，PRD 产出不出现。

## 一句话定位

京豆运营后台系统：为运营人员提供京豆活动/豆池的全生命周期管理（创建、修改、追加、停止、开始、改有效期、改接口权限、改阈值），所有涉及发放/扣除/资金的关键变更强制走 OA 审批，并同步到京豆财务系统与京豆核心；同时提供过期规则配置、过期推送人群策略配置、RBAC 权限治理、风控审批人配置、收支统计与预警、京豆兑换/购物送豆查询等运营能力入口。[arch-analysis §1]

> 它是京豆体系的"运营控制面/后台"：与京豆核心（发放扣减执行）、京豆财务（资金台账）同域不同层——本仓负责运营配置与审批入口，把决策结果下发给核心与财务，**不承载实际记账**。[arch-analysis §10]

## Source of Truth

| 维度 | SoT 归属 | 说明 | 来源 |
|------|---------|------|------|
| 京豆运营活动/豆池配置（录入端） | newadmin.jpos | 活动状态/有效期/接口权限串/发豆阈值/风控等级/费用归属/关注人/申请人，存 activity + activity_rules 双表。注：activity_rules 为**共写表**——运行时 jingBean 信息/关联豆池字段及规则状态由 jifen-soa 更新并写规则缓存（见 applications/jifen-soa），本仓为运营配置**录入侧 SoT** | ActivityServiceImpl 全篇；arch-analysis §8 |
| 过期规则配置 | newadmin.jpos | 按站点配过期时间档（6月/1年/2年）、生效时间（立即/定时）、永久有效用户类型 | ExpireJpeasManageRuleServiceImpl.java:47-129 |
| 过期推送人群策略配置 | newadmin.jpos | 低活/高活人群的 APP/短信/AI 外呼策略 | PushManageServiceImpl.java:91-109 |
| RBAC 权限模型 | newadmin.jpos | 角色/权限/用户角色绑定四表 | AuthUserPrivilegeServiceImpl.java；README.md:28-49 |
| 风控审批人绑定 | newadmin.jpos | 申请人 ERP ↔ 风控审批人 ERP 列表 | ActivityRiskApprovalServiceImpl.java:131-153 |

> 注：本仓**不持有**京豆余额、收支流水、营销豆/普通豆台账的 SoT——余额实时取京豆核心 queryBeanPoolBalance（ActivityServiceImpl.java:1186），收支统计读 JIMDB 聚合缓存（ActivityServiceImpl.java:1230-1241），资金台账的物理 SoT 在京豆核心/财务（jifen-soa / marketingbeans 侧）。本仓只是这些数据的**配置下发方与只读展示方**。

## 做什么（职责清单）

- **活动/豆池创建（四类）** — 订单活动、接口活动、定向活动、POP 活动，每类独立入口，事务内写活动表+规则表+费用归属+关注人+业务报备+收支统计初值并提交 OA。[ActivityServiceImpl.java:149/369/541；EActivityType.java:10-16]
- **活动修改（先撤旧再提新）** — 修改前先撤销未审批 OA 流程，再提交新流程。[ActivityServiceImpl.java:228/448/630；OaServiceImpl.java:108-122]
- **京豆追加（appendJpeas）** — 仅"进行中/未进行-停止"两态可追加，置审批中走 OA 正常流程。[ActivityServiceImpl.java:731-768]
- **活动停止/开始（状态翻转）** — 活动表+规则表状态同置 STOPED / ONGOING，刷规则缓存，**不走 OA**。[ActivityServiceImpl.java:779-835]
- **改活动有效期并同步财务** — 改起止时间后调财务 modifyBusinessAccounts 同步豆池起止日，失败回滚。[ActivityServiceImpl.java:2282-2296]
- **接口权限变更（双通道授权）** — 自动补两个默认查询权限码，更新本地权限串后调财务授权（按开关走 JSF / HTTP）。[ActivityServiceImpl.java:959-995]
- **发豆阈值 / 豆池预警阈值变更** — 发豆阈值改后刷缓存；预警阈值变更需活动"进行中/停止"并走 OA。[ActivityServiceImpl.java:931-953/2237-2247]
- **OA 审批流集成** — 按变更类型选 OA 表单模板提交流程中心，流程实例 ID 入库。[OaServiceImpl.java:73-153]
- **豆池余额查询与当日/历史收支统计** — 余额实时取京豆核心；收支按 JIMDB"年_月_日_活动ID"键取，区分营销豆/普通豆/收入。[ActivityServiceImpl.java:1186/1223-1245/1589-1674]
- **RBAC 权限治理 + 请求级权限网关** — 用户→角色→权限三级增量 diff 维护；每个非 AJAX 请求按 URI→authCode 校验权限缓存。[AuthUserPrivilegeServiceImpl.java:125-233；AuthorityInterceptor.java:71-144]
- **过期京豆规则配置** — 按站点配过期规则，增删改记日志、事务回滚、token 防重。[ExpireJpeasManageRuleServiceImpl.java:47-129；ExpireJpeasAction.java:142-180]
- **过期推送人群策略配置** — 配 APP/短信/AI 外呼策略，校验京豆范围不重叠、同类型天数一致。[PushManageServiceImpl.java:91-342]
- **风控审批人/申请人绑定 + 风控分值校验** — 配风控审批人，定向活动建池按风控等级映射阈值查分剔除。[ActivityRiskApprovalServiceImpl.java:131-195；RiskCheckService.java:68-111]
- **运营查询入口** — 京豆兑换订单查询、购物送豆/客服订单查询（代理购物豆系统）、收支预警查询、营销工具管理、京豆文案配置。[ExchangeJpeasOrderServiceImpl / ShoppingBeanServiceImpl / BeanIncomeExpendWarnServiceImpl / MarketingToolServiceImpl / ExpiredRulesServiceImpl]

## 不做什么（边界）

- **不做实际记账** — 发放/扣减/过期的真实台账落库在京豆核心/财务（jifen-soa / marketingbeans），本仓只下发配置与审批结果。[arch-analysis §10]
- **不持有余额/流水 SoT** — 余额、收支均向下游系统实时取数或读聚合缓存，本仓不是权威账本。
- **不承载外部依赖系统的归属** — OA、风控、ERP/HRM、用户中心、购物豆系统均为外部依赖，本仓只做代理/集成。[arch-analysis §10]
- **不做京豆定价/营销活动规则定义/前端展示/支付结算/用户等级计算**（域级边界，见 domains/finance）。
- **不实现 HBase 通用封装的业务**（jpos-admin-hbase 非京豆业务核心，分析跳过）。[arch-analysis §9]

## 在组织中的位置

- **上游（谁调本后台）**：运营/客服人员 — 经 ERP 单点登录 + 内部 UIM/HRM 权限，访问 Web Action（HTTP/MVC），是本系统**唯一外部使用方**。[arch-analysis §7]
- **下游（本后台调谁）**：
  - OA 流程中心（活动各类变更提审批 / 修改先撤旧流程）
  - 京豆财务系统（接口权限授权、改账户起止日、查权限；JSF + HTTP 双通道）
  - 京豆核心（审核状态更新、豆池余额、活动名查重）
  - 风控服务（定向活动建池 PIN 风控分值校验）
  - ERP 系统（费用归属部门信息）、HRM/UIM（申请人/关注人权限）、用户中心（PIN 校验/等级）
  - 购物豆系统（手动领取/SKU/日报/订单送豆查询，纯代理）
  - JIMDB/Redis（规则缓存、收支统计、权限缓存、过期规则缓存、防重 token）、JFS/JSS（定向 PIN 名单文件）、DUCC（动态配置）

## 关联知识

- 接口契约 → api.md
- 事件契约 → events.md
- 数据模型与状态机 → data-model.md
- 历史风险 → common-risks.md
- 业务规则（权威）→ business-rules.md
- 产品认知 → product-cognition.md
- 跨应用关系 → ../_overview.md
