# newadmin.jpos 业务规则（权威正文）

> 本文件为 BR 权威副本。domains/finance 只保留注册表/索引指向此处。
> 来源：~/jd-repos/newadmin.jpos 源码逐条核验（2026-06-29 重建）。锚点为 ClassName.method（不写行号，行号易随代码漂移）。
> BR ID 前缀 **BR-ADM**（admin 运营后台），与现有 BR-INC/CSM/BAL/POP/ACT 无冲突。

## 归属说明

- 本仓为京豆**运营控制面**：BR 全部归 newadmin.jpos（运营配置/审批/权限/过期/风控入口）。
- 涉及下游京豆核心/财务/营销豆的**实际记账**规则不在本仓（见 jifen-soa / marketingbeans business-rules.md）；本仓规则止于"配置下发 + 同步调用 + 成功判定"。
- 豆种区分标记（BR-ADM-036/037）在本仓只到属性标记层，发放/过期记账口径见 domains/finance/knowledge/bean-types.md。

---

## 活动生命周期（Activity Lifecycle）

| ID | 规则（已对代码验证） | 锚点（ClassName.method） | 置信度 |
|----|------|------|--------|
| BR-ADM-001 | 京豆追加仅当规则态为"进行中(ONGOING=1)"或"未进行-停止(STOPED=-2)"两态可执行，其余抛 RuntimeException 回滚；追加后置审批状态 PROCESSING 并提交 OA 正常流程(EOaProcess.NORMAL) | ActivityServiceImpl.appendJpeas | 高 |
| BR-ADM-002 | 追加豆数必须 ≥1，否则 IllegalArgumentException 拒绝 | ActivityServiceImpl.appendJpeas | 高 |
| BR-ADM-006 | 停止活动把活动表 status 与规则表 activityStatus 同置 STOPED 并刷规则缓存；开始活动同置 ONGOING；二者均**不经 OA**、各自写一条操作日志 | ActivityServiceImpl.stopActivity / startActivity | 高 |
| BR-ADM-038 | 活动名查重经京豆核心查询门面 checkExistsActivityName，按"活动ID+二级业务类型+名称"传参；名称为空先抛 IllegalArgumentException | ActivityServiceImpl.checkExistsActivityName | 高 |
| BR-ADM-039 | 任一活动变更后刷规则缓存：取规则表 jingBeanId 拼活动规则缓存键，删除 JIMDB 该键；规则或 jingBeanId 为空则跳过 | ActivityServiceImpl.resetActivityRuleCache | 高 |
| BR-ADM-044 | 创建活动事务内顺序写各表后提 OA，任一步异常回滚(setRollbackOnly，返回 false 不抛)。两路顺序不同：订单活动=主表→费用归属→规则→业务报备→关注人→规则明细(分类/SKU)→日志→收支初值(0/0)→OA；接口活动=主表→费用归属→关注人→业务报备→规则→日志→收支初值→OA（无规则明细步骤） | ActivityServiceImpl.createOrderActivity / createInterfaceActivity | 高 |

## OA 审批流（OA Approval）

| ID | 规则（已对代码验证） | 锚点（ClassName.method） | 置信度 |
|----|------|------|--------|
| BR-ADM-003 | 接口活动创建/修改时，接口权限含 发放(ADD)/扣除(DEDUCT)/强制扣除(FDEDUCT)/回滚(ROLLBACK) 任一→OA 正常流程(NORMAL=0)；否则（纯查询类）→市场部总监流程(MARKET=1)。订单活动恒走 NORMAL | ActivityServiceImpl.createInterfaceActivity / updateInterfaceActivity | 高 |
| BR-ADM-004 | 仅修改活动(status=2)前先撤旧 OA：取流程实例 ID 调流程中心 cancelProcessWithSysCode，返回不含 "true" 即抛异常回滚；其余动作不撤单 | OaServiceImpl.postData | 高 |
| BR-ADM-005 | OA 提交判定：流程中心 submitPAFFormDataWithSysCode 返回报文无 `<ProcessDefinition>` 节点即抛异常失败；成功则解析 ProcessInstanceID 入库(activity_process_instance_id) | OaServiceImpl.postData | 高 |
| BR-ADM-016 | 豆池预警阈值变更要求规则态为进行中/停止，置审批中后走 OA(POOL_THRESHOLD_NUMBER_UPDATE 模板)，否则抛异常回滚 | ActivityServiceImpl.updateThresholdNumber | 高 |
| BR-ADM-049 | 发豆阈值(单次发放上限)变更同 BR-016 形：要求规则态进行中/停止，置审批中后走 OA(THRESHOLD_NUMBER_UPDATE=6 模板)，否则抛异常回滚；与豆池预警阈值(BR-016)是两条独立阈值 | ActivityServiceImpl.updateIssue | 高 |
| BR-ADM-045 | OA 表单按 status 选模板：4=改接口权限、6=改发豆阈值、7=改豆池预警阈值各用独立 token 表单，其余(1新增/2修改/3追加)用默认表单；表单缓存懒加载 | OaServiceImpl.postData / getFormatXml | 高 |
| BR-ADM-046 | 追加 OA 表单 apply_account 字段=追加豆数/100（京豆按 100 折 1 元上报审批金额） | ActivityServiceImpl.appendJpeas | 中 |

## 接口权限变更（Interface Permission）

| ID | 规则（已对代码验证） | 锚点（ClassName.method） | 置信度 |
|----|------|------|--------|
| BR-ADM-007 | 接口权限更新自动追加两个默认权限码：8(bill 明细查询)、10(businessId 明细查询) | ActivityServiceImpl.updateActivityPermissions / updateActivityPermissionsPrivacy | 高 |
| BR-ADM-008 | 接口权限授权通道按开关 isStop 切换：isStop=true 走京豆财务 JSF(authUpdate)，否则走 HTTP(authUpdate) | ActivityServiceImpl.updateActivityPermissions | 高 |
| BR-ADM-010 | "自用"豆池权限变更前置校验：活动不存在→TWO_ACTIVITY_NOT_EXIST；权限非"新增"(缩减)→FOUR_PERMISSION_NOT_ADD；先 Set 去重再补 8/10，授权走 authUpdatePrivacy | ActivityServiceImpl.updateActivityPermissionsPrivacy / checkUpdatePermissionIsAdd | 高 |
| BR-ADM-043 | 权限码与财务授权名映射：1 addInterface/2 delInterface/3 queryInterface/4 detailInterface/5 forceDelInterface/6 rollBackInterface/8 businessQueryBeanInterface/9 transactionDetailNoCntInterface/10 collectTransactionDetailInterface；不在表内则丢弃 | EInterfacePermission / EJingBeanAuthorize.findAuthName | 高 |

## 财务同步（Finance Sync）

| ID | 规则（已对代码验证） | 锚点（ClassName.method） | 置信度 |
|----|------|------|--------|
| BR-ADM-009 | 财务授权成功判定为响应码 SUCCESS，否则抛 RuntimeException 不吞（authUpdate 含本地映射，authUpdatePrivacy 即便底层异常也抛出） | JingBeanJsfServiceImpl.authUpdate / authUpdatePrivacy / authoritySetting | 高 |
| BR-ADM-011 | 修改有效期后必须同步京豆财务起止日；仅当豆池编号 jingBeanId>0 才调 modifyBusinessAccounts；同步失败抛异常回滚 | ActivityServiceImpl.updateTimeAndStatus | 高 |
| BR-ADM-012 | 财务账户修改成功判定为响应码"0000" | JingBeanJsfServiceImpl.modifyBusinessAccounts | 高 |

## 余额与收支统计（Income/Expend/Balance · 只读取数）

| ID | 规则（已对代码验证） | 锚点（ClassName.method） | 置信度 |
|----|------|------|--------|
| BR-ADM-013 | 豆池余额实时取京豆核心 queryBeanPoolBalance，码"0000"且 balance 非空才用，否则按 0 兜底；规则缺失也按 0 | ActivityServiceImpl.queryBeanPoolBalance 调用处 | 高 |
| BR-ADM-014 | 当日收支按 JIMDB 键"年_月_日_活动ID"拼后缀分别取营销豆发放(_marketing)、普通豆发放(_common)、收入(_INCOME)，取不到按 0；异常吞掉不阻塞 | ActivityServiceImpl.setTodayBeanNum | 高 |
| BR-ADM-015 | 历史收支按日期区间逐日拼 key 批量取数求和，统一走 JIMDB（旧 redis 切换分支已注释停用，2020-02-20 切换） | ActivityServiceImpl.getAwardBeanNum / getIncomeBeanNum | 高 |

## RBAC 权限治理（Auth）

| ID | 规则（已对代码验证） | 锚点（ClassName.method） | 置信度 |
|----|------|------|--------|
| BR-ADM-017 | 请求权限校验：AJAX(x-requested-with=XMLHttpRequest)请求直接放行；否则按 URI 精确或"目录/*"匹配 authCode，命中用户权限缓存才放行，否则跳 /notice/noPermission | AuthorityInterceptor.preHandle | 高 |
| BR-ADM-018 | 管理员判定：用户角色命中可配置 admin 角色集（JIMDB key 缺省"0,1"）即管理员，绕过 authCode 直接放行 | AuthorityInterceptor.isAdmin / AuthUserPrivilegeServiceImpl.isAdmin | 高 |
| BR-ADM-019 | 申请人/关注人能力受 UIM(HRM)权限控制：申请人 URI 须申请人权限；关注人 URI 须关注人或申请人或风控审批人权限，否则跳 noPermission，命中后补 authCode 用于展示 | AuthorityInterceptor.preHandle / reAuthCode | 高 |
| BR-ADM-020 | 用户权限按 ERP→角色→权限三表联查；缓存按 ERP 维度存 JIMDB hash(CACAHE_KEY_USER_AUTH)，缺失时初始化回填 | AuthUserPrivilegeServiceImpl.queryAllUserPrivilegeByErp / AuthorityInterceptor.initUserAuth | 高 |
| BR-ADM-021 | 改用户角色/角色权限均用增量 diff：已存在保留、缺失新增、多余删除；roleIds 全空则清空该 ERP 全部角色 | AuthUserPrivilegeServiceImpl.updateUserRoles / saveOrUpdateRoleAndRolePrivilege | 高 |
| BR-ADM-042 | 删除用户角色绑定后同步清理该 ERP 权限缓存(JIMDB hDel) | AuthUserPrivilegeServiceImpl.deleteUserRoleById | 高 |

## 过期规则配置（Expire Rule）

| ID | 规则（已对代码验证） | 锚点（ClassName.method） | 置信度 |
|----|------|------|--------|
| BR-ADM-022 | 过期规则提交按 tokenKey 防重：JIMDB incr>1 直接返回 success=false（幂等保护） | ExpireJpeasAction.submitRule | 高 |
| BR-ADM-023 | 生效时间：立即生效(NOW=1)取当前时间；定时生效(CLOCK=2)取前端填写时间 | ExpireJpeasAction.submitRule / EExpireJpeasStartType | 高 |
| BR-ADM-024 | 过期规则增删改各自在事务内并写过期操作日志(CREATED/EDIT/DEL_RULE)，异常回滚 | ExpireJpeasManageRuleServiceImpl.createRule / updateRule / deleteRule | 高 |
| BR-ADM-040 | 过期规则(expired_rules)被"我京文案"占用时禁止创建新规则，须先在文案侧下线，否则抛异常 | ExpiredRulesServiceImpl.createExpiredRules | 高 |

## 过期推送策略配置（Expire Push）

| ID | 规则（已对代码验证） | 锚点（ClassName.method） | 置信度 |
|----|------|------|--------|
| BR-ADM-025 | 同一人群下，新增/改推送策略须与存量京豆范围不重叠：取本地区间逐个判 min≤localMax && localMin≤max，命中即判范围非法；min/max 缺省 0/MAX | PushManageServiceImpl.checkJingBeanRangeOverlap | 高 |
| BR-ADM-026 | 同一人群同一推送类型(APP/短信/AI 外呼)统计天数必须与存量一致，否则校验失败返回非法描述 | PushManageServiceImpl.checkStatisticDayConsistency | 高 |
| BR-ADM-027 | 人群维度维护"最大统计天数"：新增取本批与存量取最大；关闭某策略后剔除当前 key 重算剩余最大值刷新 | PushManageServiceImpl.getMaxStatisticDays / updateCrowdMessagePushRulesConfiguration | 高 |

## 风控（Risk Control）

| ID | 规则（已对代码验证） | 锚点（ClassName.method） | 置信度 |
|----|------|------|--------|
| BR-ADM-028 | 风控审批人新增按 selectByApprovalErp 去重、修改按 selectByApprovalErpById 去重，重复则拒绝 | ActivityRiskApprovalServiceImpl.insertRiskApproval / updateByPrimaryKey | 高 |
| BR-ADM-029 | 活动提 OA 时按申请人 ERP(转小写)带出其绑定风控审批人列表(riskErpList)写入 OA 表单 fengkong 字段 | ActivityServiceImpl.createOaActivityEntity | 高 |
| BR-ADM-030 | 风控分值校验：活动风控等级映射阈值后调风控 queryScore，用户实测分>阈值则不通过(false)；映射不到(null)直接放行(true) | RiskCheckService.risk | 高 |
| BR-ADM-031 | 风控等级映射：本地 1/2/3→0d，4→1d，5→5d，6→10d。剔除判定为"用户分>阈值"，故等级越高阈值越大、筛查越宽松，1/2/3 阈值 0d 最严 | ERiskValueTransformEnum / RiskCheckService.risk | 高 |
| BR-ADM-032 | 风控调用异常兜底放行(返回 true)，仅打日志，不阻断业务 | RiskCheckService.risk | 高 |
| BR-ADM-033 | 定向 PIN 风控分流：riskLevel 为空或=10(POP 供应商)或=6(新风控值)不调风控直接放行 | UserInfoServiceImpl.checkJposRiskNew | 高 |
| BR-ADM-034 | 定向 PIN 校验链：先验 PIN 真实性(0=假)；再验类别(userErpType=90 须 level=90，userErpType=0 须 level≠90)；再当 riskLevel≠10 时过风控；任一不满足返回失败原因 | UserInfoServiceImpl.HandleTask.call | 高 |
| BR-ADM-035 | 用户等级查 JIMDB 缓存 48 小时(172800 秒)，未命中回源 RPC 后写缓存 | UserInfoServiceImpl.getUserLevel | 高 |

## 豆种标记（Bean Type）

| ID | 规则（已对代码验证） | 锚点（ClassName.method） | 置信度 |
|----|------|------|--------|
| BR-ADM-036 | 京豆明细豆种判定：jingBeanId 与本笔 businessId 一致时，isMarketing=1 标"短有效期豆"否则"长有效期豆"；businessId 命中关联豆池(relationBeanPoolId 非空)判"长有效期豆" | DetailServiceImpl.getJingBeansDetailTool | 高 |
| BR-ADM-037 | 豆池营销标记：0=普通豆池、1=营销豆池（区分两套豆种规则的源头标记） | EMarketing | 高 |

## 返点/赠送清单（Rebate）

| ID | 规则（已对代码验证） | 锚点（ClassName.method） | 置信度 |
|----|------|------|--------|
| BR-ADM-041 | 返点/赠送清单新增强校验：rebateActivity 本体、活动 ID、生效起止时间、操作人均不可空，违反抛异常 | RebateActivityServiceImpl.checkAddRebateActivity | 高 |

## 费用归属（Cost Belong · 展示）

| ID | 规则（已对代码验证） | 锚点（ClassName.method） | 置信度 |
|----|------|------|--------|
| BR-ADM-047 | 费用归属支持四级部门 + 分摊比例(costRatio)；查询时逐级调 ERP 取部门名展示，四级部门可空（仅录入/展示，本仓不校验比例求和=100） | ActivityCostBelongServiceImpl.queryVoList | 中 |

## 接口监控白名单（Interface Monitor Whitelist）

| ID | 规则（已对代码验证） | 锚点（ClassName.method） | 置信度 |
|----|------|------|--------|
| BR-ADM-048 | 加入接口监控白名单前置校验该活动已备案(record≠null)否则抛异常；加白名单为互斥操作——白名单 yn=OPEN 同时把监控 yn=CLOSE；移除白名单仅软置 yn=CLOSE | ActivityInterfaceWhiteServiceImpl.addMonitorWhite / removeMonitorWhite | 高 |

---

> 共 49 条 BR（BR-ADM-001 ~ 049）。2026-06-29 重建+对抗复核：47 条逐条核源成立，BR-044 修正为两路不同写序(订单含规则明细步、接口无)且回滚为 setRollbackOnly 非抛异常；新增 BR-048(接口监控白名单备案校验+白/控互斥)、BR-049(发豆阈值变更，与豆池预警阈值独立)。锚点统一为 ClassName.method，全部 49 锚点已对代码验证 0 broken。
> 边界确认：无 MQ、无定时任务、无重试/MAX_RETRY 子系统、无成本求和校验。收支预警(BeanIncomeExpendWarnService) 与兑换/购物豆均为只读分页查询，无写规则故不入 BR。
