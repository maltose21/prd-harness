# newadmin.jpos 核心数据模型与状态机

> 单应用数据模型/状态机事实层。来源：arch-analysis §5（状态机/枚举）+ §8（核心表）+ 源码核验。
> 本仓持有**运营配置类数据**的物理表；京豆余额/收支流水/营销豆台账**不在本仓**（实时取京豆核心 + 读 JIMDB 聚合）。

## 核心表结构

### activity / activity_rules（活动主表 + 规则表，双表）
| 表 | 关键字段 | 含义 |
|----|---------|------|
| activity | status / auditStatus / appendJpeas | 活动状态、审批状态、追加豆数 |
| activity_rules | activityStatus | 规则侧活动状态（与主表 status 双表存） |
| activity_rules | jingBeanId | 豆池编号（活动规则关联豆池的主键） |
| activity_rules | relationBeanPoolId / relationBeanPoolKey | 关联豆池（营销豆超条数上限时切关联普通豆池） |
| activity_rules | permission | 接口权限串（EInterfacePermission 组合） |
| activity_rules | isMarketing | 营销标记（0 普通豆池 / 1 营销豆池） |
| activity_rules | validityPeriod | 有效期（起止时间） |
| activity_rules | riskLevel | 风控等级（本地 1~6/10，映射风控阈值） |
| activity_rules | issueThresholdNumber | 发豆阈值（单次发放上限） |
| activity_rules | 授权 key | 财务授权用 key |

> 双表存状态（activity.status + activity_rules.activityStatus）：停止/开始时两表同置，刷规则缓存。[BR-ADM-006/039]

### 活动附属表
| 表 | 含义 | 来源 |
|----|------|------|
| activity_cost_belong | 费用归属（多级部门 + 分摊比例） | arch-analysis §8 |
| activity_concern_person | 关注人 | arch-analysis §8 |
| activity_applicant_manage | 申请人（含 riskErpList 风控审批人绑定） | arch-analysis §8 |
| activity_risk_approval_manage | 风控审批人表（approvalErp / approvalErpName） | ActivityRiskApprovalServiceImpl |
| activity_process_instance_id | 活动 → OA 流程实例 ID 映射 | OaServiceImpl.java:135-140 |
| activity_log | 操作日志（operateType = ELogOperateType） | arch-analysis §8 |

### 过期 / 文案配置表
| 表 | 含义 |
|----|------|
| expire_jpeas_manage_rule / _site / _log | 过期规则、站点、过期操作日志 |
| expired_rules | 过期规则（与"我京文案"联动，被文案占用时禁止下线 BR-ADM-040） |
| bean_copywriter / bean_copywriter_operate_log | 京豆文案配置及操作历史（README.md:7-26） |

### RBAC 四表（README.md:28-49）
| 表 | 含义 |
|----|------|
| jpos_auth_privilege | 权限 |
| jpos_auth_role | 角色 |
| jpos_auth_role_privilege | 角色-权限绑定 |
| jpos_auth_user_role | 用户(ERP)-角色绑定 |

### 运营查询类表
| 表 | 关键字段 | 含义 |
|----|---------|------|
| exchange_jpeas_order | pin / originType / originSn / jpeas / integral | 京豆兑换订单 |
| marketing_tool | — | 营销工具/来源 |
| bean_income_expend_warn | pin / businessId / beanNum / created | 收支预警记录 |

> 过期推送策略经 ConfigurationService 持久化（PushManageServiceImpl），非独立业务表。

---

## 状态机：活动状态 EActivityStatus

来源 `EActivityStatus.java:11-26`（已核验）

| 状态值 | 名称 | 进入条件 |
|--------|------|---------|
| 0 | 未进行 CREATED | 创建后初始态 |
| 1 | 进行中 ONGOING | 审批通过 / startActivity |
| -1 | 已结束 FINISHED | 到期 |
| -2 | 未进行-停止 STOPED | stopActivity |
| -3 | 未进行和停止 NOTACTION | 查询用冗余态（非真实流转态） |
| 2 | 异常中止 ABORTED | 异常（改版新增） |

- **流转**：创建 → 审批通过 → 进行中；进行中 ⇄ 停止（stopActivity / startActivity，不走 OA [BR-ADM-006]）；到期 → 已结束；异常 → 异常中止。
- **终态**：已结束(-1)、异常中止(2)。
- **可追加态**：进行中(1) 或 停止(-2)（[BR-ADM-001]，其余态追加抛异常回滚）。

## 状态机：审批状态 EActivityAuditStatus

来源 `EActivityAuditStatus.java:10-13`

| 状态值 | 名称 |
|--------|------|
| 0 | 审批中 PROCESSING |
| 1 | 已审批 APPROVED |
| -1 | 驳回 REJECT |
| -2 | 取消 CLANCE |

- **终态**：已审批 / 驳回 / 取消。追加/创建/改权限等提 OA 后置"审批中"。

## 关键枚举

**活动类型 EActivityType**（`EActivityType.java:10-16`）：1 订单 / 2 接口 / 3 定向 / 4 POP

**接口权限 EInterfacePermission**（`EInterfacePermission.java:18-55`，已核验）：1 发放 / 2 扣除 / 3 查余额 / 4 查明细 / 5 强制扣除 / 6 回滚 / 8 bill 查询 / 9 查明细(NoCount) / 10 查明细(businessId)
> 与京豆财务授权名映射见 [BR-ADM-043]（EJingBeanAuthorize）。

**OA 流程类型 EOaProcess**（`EOaProcess.java:23-25`，已核验）：0 正常流程 / 1 市场部总监

**OA 审批标识 EAuditFlag**（`EAuditFlag.java:5`）：1 创建 / 2 修改 / 3 追加 / 4 改接口权限 / 6 改阈值 / 7 改豆池预警阈值
> OaServiceImpl 按 status(1/2/3/4/6/7) 选 OA 表单模板。[BR-ADM-005]

**营销标记 EMarketing**（`EMarketing.java:10-11`，已核验）：0 普通豆池 / 1 营销豆池
> 区分两套豆种规则的源头标记。[BR-ADM-037]

**风控等级映射 ERiskValueTransformEnum**（`ERiskValueTransformEnum.java:9-14`，已核验）：本地等级 1/2/3 → 0d、4 → 1d、5 → 5d、6 → 10d。阈值数值随等级升高而增大；剔除判定为"用户实测分>阈值"（RiskCheckService.java:99），故等级越高阈值越大、筛查越宽松，等级 1/2/3 阈值 0d 最严。[BR-ADM-031]

**过期相关枚举**：
- 过期状态 EExpireStatus：1 启用 / 2 禁用
- 生效类型 EExpireJpeasStartType（`:10-11`）：1 立即 / 2 定时
- 过期时间档 EExpireTimeType（`:10-12`，已核验）：1 六个月 / 2 一年 / 3 二年
- 永久有效用户类型 EExpireNeverUserType（`:10-13`）：1 普通 / 2 企业 / 3 分销 / 4 总代

**推送类型 EPushTypeEnums**（`EPushTypeEnums.java:14-26`，已核验）：1 APP 消息推送 / 2 短信消息推送 / 3 AI 消息推送

**操作日志类型 ELogOperateType**：覆盖创建/追加/编辑/停止/开始/结束 + 各类审批成功/驳回/拒绝/取消（含接口权限、阈值、豆池预警阈值、返点清单等全套审批回执态）。

## 豆种判定（运营视角的来源标记）

- 京豆明细豆种判定：规则 isMarketing=1 标"短有效期豆(营销豆)"，否则"长有效期豆(普通豆)"；关联豆池有值也判长有效期豆。[BR-ADM-036，DetailServiceImpl.java:343-353]
- 本仓只在**豆池/明细的属性标记层**体现营销豆/普通豆区分（isMarketing / EMarketing），**不做发放/过期的实际记账**——两套豆种的有效期/分桶/退款口径在京豆核心/营销豆侧（参见 domains/finance/knowledge/bean-types.md）。
