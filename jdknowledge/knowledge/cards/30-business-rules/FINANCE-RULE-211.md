---
schema_version: 1
id: FINANCE-RULE-211
type: business-rule
title: newadmin.jpos · business-rules ·…（5）
domain: finance
tags:
- business-rules
- 代码同步2026-12-08-newadmin.jpos
- finance
- newadmin.jpos:business-rules#代码同步2026-12-08-newadmin.jpos
summary: '[代码同步2026-12-08-newadmin.jpos] - [newadmin.jpos-R023] ActivityRiskApplicantServiceImpl.submitActivityApplicant ：活动申请人与风控审批人权限申请支持首次/续期：有其他权限申请在途即拒；已有效拥有另一角色即互斥…'
confidence: tentative
source_refs:
- applications/newadmin.jpos/system_facts/business-rules.md#代码同步2026-12-08-newadmin.jpos
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: newadmin.jpos:business-rules#代码同步2026-12-08-newadmin.jpos
  legacy_type: section
  legacy_path: applications/newadmin.jpos/system_facts/business-rules.md
  legacy_line: 41
  legacy_end_line: 56
  last_verified_basis: legacy_index_generated_at
  source: code
  repo: newadmin.jpos
  rule_type: section
  trigger: 代码同步2026-12-08-newadmin.jpos
  conclusion: '[代码同步2026-12-08-newadmin.jpos] - [newadmin.jpos-R023] ActivityRiskApplicantServiceImpl.submitActivityApplicant
    ：活动申请人与风控审批人权限申请支持首次/续期：有其他权限申请在途即拒；已有效拥有另一角色即互斥…'
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# newadmin.jpos · business-rules ·…（5）

## 定义
[代码同步2026-12-08-newadmin.jpos] - [newadmin.jpos-R023] ActivityRiskApplicantServiceImpl.submitActivityApplicant ：活动申请人与风控审批人权限申请支持首次/续期：有其他权限申请在途即拒；已有效拥有另一角色即互斥…

## 结构
#### [代码同步2026-12-08-newadmin.jpos]

- [newadmin.jpos-R023] `ActivityRiskApplicantServiceImpl.submitActivityApplicant`：活动申请人与风控审批人权限申请支持首次/续期：有其他权限申请在途即拒；已有效拥有另一角色即互斥拒绝；仅到期前一个月内可续期，未到期续期、已到期按重新申请。(来源:代码同步2026-12-08;source_type:code_verified;target_commit:6296ee46f2e0a103f7752a3289610d7fed5902e6;代码证据:newadmin.jpos:jpos-admin-service/src/main/java/com/jd/jpos/service/admin/activity/impl/ActivityRiskApplicantServiceImpl.java:381#ActivityRiskApplicantServiceImpl.submitActivityApplicant；newadmin.jpos:jpos-admin-service/src/main/java/com/jd/jpos/service/admin/activity/impl/ActivityRiskApprovalServiceImpl.java:387#ActivityRiskApprovalServiceImpl.submitActivityRiskApprover,last_verified:2026-12-08)。
- [newadmin.jpos-R024] `ActivityRiskApplicantServiceImpl.revokeActivityApplicantCancel`：权限注销要求已有记录、存在到期日且尚未到期、同类注销无在途；申请人可仅注销或注销并转移豆池，转移文件校验活动归属/名称/重复活动及接收人有效权限，接收人不能是原申请人；审批人仅支持注销。(来源:代码同步2026-12-08;source_type:code_verified;target_commit:6296ee46f2e0a103f7752a3289610d7fed5902e6;代码证据:newadmin.jpos:jpos-admin-service/src/main/java/com/jd/jpos/service/admin/activity/impl/ActivityRiskApplicantServiceImpl.java:427#ActivityRiskApplicantServiceImpl.revokeActivityApplicantCancel；newadmin.jpos:jpos-admin-service/src/main/java/com/jd/jpos/service/admin/activity/impl/ActivityRiskApprovalServiceImpl.java:438#ActivityRiskApprovalServiceImpl.revokeActivityRiskApprover,last_verified:2026-12-08)。
- [newadmin.jpos-R025] `ActivityRiskApprovalServiceImpl.insertRiskApproval/updateRiskApproval`：风控审批人管理新增审批部门、用户状态和到期日；新增/编辑时按部门路径匹配活动申请人并维护 riskErpList，新增/增删关联与审批人写入使用事务，编辑按新旧部门差集同步。(来源:代码同步2026-12-08;source_type:code_verified;target_commit:6296ee46f2e0a103f7752a3289610d7fed5902e6;代码证据:newadmin.jpos:jpos-admin-service/src/main/java/com/jd/jpos/service/admin/activity/impl/ActivityRiskApprovalServiceImpl.java:213#ActivityRiskApprovalServiceImpl.insertRiskApproval/updateRiskApproval,last_verified:2026-12-08)。
- [newadmin.jpos-R026] `RiskServiceImpl.batchImportRiskApproval`：风控审批人存量 Excel 导入按清单维护部门与申请人关系：清单内在职审批人续期一年，清单外在职置注销、离职置无效并移除申请人关联；存量申请人在职置有效且续一年，离职置无效。(来源:代码同步2026-12-08;source_type:code_verified;target_commit:6296ee46f2e0a103f7752a3289610d7fed5902e6;代码证据:newadmin.jpos:jpos-admin-service/src/main/java/com/jd/jpos/service/admin/risk/impl/RiskServiceImpl.java:58#RiskServiceImpl.batchImportRiskApproval,last_verified:2026-12-08)。
- [newadmin.jpos-R027] `InterfaceActivityActionApi.delayActivityParamVerification`：新增豆池延期申请：仅进行中且非审批中活动可发起；新旧时间必填，延期结束须晚于原结束、不早于当前且单次最多一年，原因必填；提交后写 applyEndDate、活动审批中与流程映射/日志。(来源:代码同步2026-12-08;source_type:code_verified;target_commit:6296ee46f2e0a103f7752a3289610d7fed5902e6;代码证据:newadmin.jpos:jpos-admin-web/src/main/java/com/jd/jpos/action/api/activity/InterfaceActivityActionApi.java:700#InterfaceActivityActionApi.delayActivityParamVerification；newadmin.jpos:jpos-admin-service/src/main/java/com/jd/jpos/service/admin/activity/impl/ActivityServiceImpl.java:2499#ActivityServiceImpl.delayActivity,last_verified:2026-12-08)。
- [newadmin.jpos-R028] `ActivityHelper.checkTargetIssueApplyCapability/resolveTargetIssueDisableReason`：定向发豆入口展示需同时满足总开关、业务类型白名单、ADD 发豆权限和活动灰度；展示后非进行中或审批中置灰。追加下线开关开启时同业务类型中转活动不展示追加且新老服务端入口均拒绝。(来源:代码同步2026-12-08;source_type:code_verified;target_commit:6296ee46f2e0a103f7752a3289610d7fed5902e6;代码证据:newadmin.jpos:jpos-admin-domain/src/main/java/com/jd/jpos/admin/domain/common/activity/ActivityHelper.java:100#ActivityHelper.checkTargetIssueApplyCapability/resolveTargetIssueDisableReason；newadmin.jpos:jpos-admin-web/src/main/java/com/jd/jpos/action/api/activity/ActivityActionApi.java:437#ActivityActionApi.appendBean,last_verified:2026-12-08)。
- [newadmin.jpos-R029] `TargetIssueApplyServiceImpl.submitApply`：定向发豆申请要求活动存在、绑定有效豆池且能力开放；名单非空且不超配置上限，逐行 PIN/豆数与单笔阈值为服务端校验，总豆数与前端值不一致即拒；活动锁内拒绝已有在途批次并在余额不足或查询异常时拒绝受理。(来源:代码同步2026-12-08;source_type:code_verified;target_commit:6296ee46f2e0a103f7752a3289610d7fed5902e6;代码证据:newadmin.jpos:jpos-admin-service/src/main/java/com/jd/jpos/service/admin/targetissue/impl/TargetIssueApplyServiceImpl.java:123#TargetIssueApplyServiceImpl.submitApply,last_verified:2026-12-08)。
- [newadmin.jpos-R033] `TargetIssueDetailQueryServiceImpl`：定向发豆明细按活动/批次/PIN/发放状态查询并返回同条件 totalCount；PIN 查询必须先选批次，批次归属异常统一按不存在；同 PIN 多行不去重，applyNo/remark1/remark2 按行原样返回；导出用 500 行游标分页。(来源:代码同步2026-12-08;source_type:code_verified;target_commit:6296ee46f2e0a103f7752a3289610d7fed5902e6;代码证据:newadmin.jpos:jpos-admin-service/src/main/java/com/jd/jpos/service/admin/targetissue/impl/TargetIssueDetailQueryServiceImpl.java:60#TargetIssueDetailQueryServiceImpl,last_verified:2026-12-08)。
- [newadmin.jpos-R034] `TargetIssueStatServiceImpl.stat`：批次/活动统计直接汇总批次表申请行数、总豆数与成功/失败冗余计数，重复 PIN 按行；执行中成功/失败暂为 0，待收口任务一次性回写，统计仅供展示，不能作为重试/补发写判据。(来源:代码同步2026-12-08;source_type:code_verified;target_commit:6296ee46f2e0a103f7752a3289610d7fed5902e6;代码证据:newadmin.jpos:jpos-admin-service/src/main/java/com/jd/jpos/service/admin/targetissue/impl/TargetIssueStatServiceImpl.java:41#TargetIssueStatServiceImpl.stat,last_verified:2026-12-08)。
- [newadmin.jpos-R035] `ExcelPOIEventModel.SheetHandler`：名单备注不再按 50 个 Java 字符静默截断，完整保留并参与后续 SN；上传时 C/D 单列 UTF-8 超过 50 字节或两列合计超过 targetIssue 配置（默认 100 字节）即整单拒绝。(来源:代码同步2026-12-08;source_type:code_verified;target_commit:6296ee46f2e0a103f7752a3289610d7fed5902e6;代码证据:newadmin.jpos:jpos-admin-web/src/main/java/com/jd/jpos/action/util/ExcelPOIEventModel.java:294#ExcelPOIEventModel.SheetHandler,last_verified:2026-12-08)。
- [newadmin.jpos-R036] `ActivityFileActionApi.validationPinListEnhance`：既有定向活动 PIN 上传新增预估交易号长度拦截：按 target_award_/target_deduct_ + 最新活动 ID+1 + PIN + 两个业务单号逐行拼接，按 Java 字符超过 100 即整单拒绝；这是 admin 上传预检口径，与其他仓实际校验需分别记录。(来源:代码同步2026-12-08;source_type:code_verified;target_commit:6296ee46f2e0a103f7752a3289610d7fed5902e6;代码证据:newadmin.jpos:jpos-admin-web/src/main/java/com/jd/jpos/action/api/activity/ActivityFileActionApi.java:299#ActivityFileActionApi.validationPinListEnhance；newadmin.jpos:jpos-admin-common/src/main/java/com/jd/jpos/admin/common/util/TransactionCodeValidLengthUtil.java:20#TransactionCodeValidLengthUtil.invalidLength,last_verified:2026-12-08)。
- [newadmin.jpos-R037] `ShieldActionApi.shieldBeanUseApplyParamVerification`：新增屏蔽用豆 JoySky 申请：支持三级类目、商品标识、POP 店铺三种维度；站点、渠道、原因、审批邮件附件及维度关键字段必填，同一申请人同类型有审批中申请即拒；本增量落申请与审批日志，不据此推断屏蔽执行已落地。(来源:代码同步2026-12-08;source_type:code_verified;target_commit:6296ee46f2e0a103f7752a3289610d7fed5902e6;代码证据:newadmin.jpos:jpos-admin-web/src/main/java/com/jd/jpos/action/api/shield/ShieldActionApi.java:166#ShieldActionApi.shieldBeanUseApplyParamVerification；newadmin.jpos:jpos-admin-service/src/main/java/com/jd/jpos/service/admin/shield/impl/ShieldApprovalLogServiceImpl.java:57#ShieldApprovalLogServiceImpl.shieldBeanUseApply,last_verified:2026-12-08)。
- [newadmin.jpos-R038] `ShieldActionApi.shieldBeanReturnApplyParamVerification`：新增屏蔽返豆 JoySky 申请：支持二级类目、SKU 文件、订单类型+sendPayMap；原因与审批邮件附件必填，维度关键字段必填，同一申请人同类型有审批中申请即拒；本增量只证明申请/日志链路。(来源:代码同步2026-12-08;source_type:code_verified;target_commit:6296ee46f2e0a103f7752a3289610d7fed5902e6;代码证据:newadmin.jpos:jpos-admin-web/src/main/java/com/jd/jpos/action/api/shield/ShieldActionApi.java:327#ShieldActionApi.shieldBeanReturnApplyParamVerification；newadmin.jpos:jpos-admin-service/src/main/java/com/jd/jpos/service/admin/shield/impl/ShieldApprovalLogServiceImpl.java:94#ShieldApprovalLogServiceImpl.shieldBeanReturnApply,last_verified:2026-12-08)。
- [newadmin.jpos-R039] `BusinessInfoRecordActionApi 保存校验`：业务报备负责人校验从“负责人存在且手机号必填”调整为只校验业务/研发/产品负责人存在；手机号不再是保存前提。(来源:代码同步2026-12-08;source_type:code_verified;target_commit:6296ee46f2e0a103f7752a3289610d7fed5902e6;代码证据:newadmin.jpos:jpos-admin-web/src/main/java/com/jd/jpos/action/api/business/BusinessInfoRecordActionApi.java:140#BusinessInfoRecordActionApi 保存校验,last_verified:2026-12-08)。

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `applications/newadmin.jpos/system_facts/business-rules.md#代码同步2026-12-08-newadmin.jpos` |
