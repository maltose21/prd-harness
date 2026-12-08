# newadmin.jpos system_facts

> P2 已从 `~/jd-repos/newadmin.jpos` 源码重提；本目录文件可作为 PRD 系统事实入口。

- domain: `finance`
- source_path: `~/jd-repos/newadmin.jpos`
- source_status: `source_reextract_done`
- p2_rule: `只能从对应源码仓提取，不得复制 legacy 旧规则。`

## [TRD-批次4-newadmin.jpos]

- TRD-批次4覆盖O域前端/鉴权/DMS操作面：重复pin上传、成本4级展示、MKT子任务选择、DMS查询优化和运营平台鉴权。
- TRD-2025旧文写入时优先使用newadmin.jpos现有Action/Service锚点，缺失后端锚点的类目订阅细节转入newsoa或报告。
- TRD-2026-H1-10将用户商业化积分查询更名为用户积分查询，并新增年底消息推送查询，属于运营后台查询入口能力。
- TRD-2026-H1-21新增MKT子任务查询与费效展示，前端创建活动需持久化子任务、UMC和三级费效字段。
- TRD-批次4不把纯发布步骤写成规则，只保留会影响PRD口径的权限、上传、查询、字段和监控事实。

## 稳定ID索引

| ID | 规则名 | 文件位置 | 代码锚点 | last_verified |
|---|---|---|---|---|
| [newadmin.jpos-R001] | 补充：改申请人会同步主池及营销豆关联副池为同一申请人和部门，带 ErpDept 三级部门串；任一副池同步失败则本次活动申请人更新失败并回滚；无豆池则跳过财务同步。 | business-rules.md#业务规则要点 | ActivityServiceImpl.updateActivityApplicantAsync | 2026-12-08 |
| [newadmin.jpos-R002] | 订单活动创建是独立能力，PRD 需区分普通活动和订单活动 | business-rules.md#业务规则要点 | ActivityService.updateOrderActivity | 2026-11-03 |
| [newadmin.jpos-R003] | 过期规则可查询，过期策略需求应先复用现有规则 | business-rules.md#业务规则要点 | ExpiredRulesService.queryExpiredRules | 2026-11-03 |
| [newadmin.jpos-R004] | 过期规则可更新，变更需说明生效范围和历史活动处理 | business-rules.md#业务规则要点 | ExpiredRulesService.updateExpiredRules | 2026-11-03 |
| [newadmin.jpos-R005] | 规则项按类型查询，地区/商品分类需要分开维护 | business-rules.md#业务规则要点 | ActivityRulesItemsServiceImpl.queryItemsForType | 2026-11-03 |
| [newadmin.jpos-R006] | 过期 Push 配置保存前会校验，通知需求要写合法性约束 | business-rules.md#业务规则要点 | ActivityConfigAction.checkUpdateExpiredPushConfig | 2026-11-03 |
| [newadmin.jpos-R007] | 手动pin上传接口带repeatPin参数，DMS重复pin需求要求在指定场景下允许同一文件重复pin进入后续聚合，不再统一作为无效pin返回 | business-rules.md#TRD-批次4-newadmin.jpos | ActivityFileActionApi.pinExcel | 2026-11-03 |
| [newadmin.jpos-R008] | 重复判断维度为pin+businessBill1+businessBill2 | business-rules.md#TRD-批次4-newadmin.jpos | ActivityFileActionApi.validationPinListEnhance | 2026-11-03 |
| [newadmin.jpos-R009] | 活动提交保存规则明细时需对重复pin做聚合，保证同一活动规则下一个pin只保留一条规则项，重复发放豆数放入明细上下文 | business-rules.md#TRD-批次4-newadmin.jpos | TargetActivityActionApi.submitActivity | 2026-11-03 |
| [newadmin.jpos-R010] | 新增/mkt/getMktTasks按mktId查询子任务，返回taskId及一二三级费效，供接口/定向活动创建页选择 | business-rules.md#TRD-批次4-newadmin.jpos | MktActivityAction.queryMktTasks | 2026-09-06 |
| [newadmin.jpos-R011] | 运营平台鉴权治理需要按授权key查询豆池权限，活动权限不应只依赖页面入口控制 | business-rules.md#TRD-批次4-newadmin.jpos | JingBeanJsfServiceImpl.getAuthorityByKey | 2026-09-06 |
| [newadmin.jpos-R012] | 扣除场景pin余额逐行校验，不足按实际余额扣，产出全量/不足两份明细文件 | business-rules.md#代码同步2026-11-newadmin.jpos | ActivityTargetAccountVerificationImpl.valitedItemComparePinAccountJingbeans | 2026-11-03 |
| [newadmin.jpos-R013] | pin上传新接口扣除场景1000行上限独立配置，发放仍30万，重复pin按pin+流水号维度校验 | business-rules.md#代码同步2026-11-newadmin.jpos | ActivityFileActionApi.pinExcel | 2026-11-03 |
| [newadmin.jpos-R014] | 重复pin类型两档枚举，各档扣除明细Excel表头不同 | business-rules.md#代码同步2026-11-newadmin.jpos | RepeatPinType | 2026-11-03 |
| [newadmin.jpos-R015] | 六类审批灰度分流走joysky，失败回退老OA，DUCC可降级 | business-rules.md#代码同步2026-11-newadmin.jpos | ApprovalDispatcher.postData | 2026-11-03 |
| [newadmin.jpos-R016] | 审批记录按流程ID前缀路由joysky/老OA，失败返回哨兵提示行 | business-rules.md#代码同步2026-11-newadmin.jpos | JoyskyTaskHistoryQueryServiceImpl.queryTaskItems | 2026-11-03 |
| [newadmin.jpos-R017] | 风控审批人多个ERP用@,@拼接，审批人层级逐级上取，缺层级即失败 | business-rules.md#代码同步2026-11-newadmin.jpos | JoyskyServiceImpl.putCommonFormValues | 2026-11-03 |
| [newadmin.jpos-R018] | 发豆/豆池阈值调整走独立审批，审批中不可再修改 | business-rules.md#代码同步2026-11-newadmin.jpos | ActivityActionApi.updateIssueAudit | 2026-11-03 |
| [newadmin.jpos-R019] | 京豆明细查询接入DUCC可配防刷限流，默认1秒1次，异常放行 | business-rules.md#代码同步2026-11-newadmin.jpos | RateLimitServiceImpl.verifyPinRateLimit | 2026-11-03 |
| [newadmin.jpos-R020] | 积分流水溯源支持多积分类型，营销豆明细三列取豆池维度值 | business-rules.md#代码同步2026-11-newadmin.jpos | DetailServiceImpl.getPointsTransSourceDetail | 2026-11-03 |
| [newadmin.jpos-R021] | 定向活动提交重复pin聚合为一条规则项，明细写context固定JSON | business-rules.md#代码同步2026-11-newadmin.jpos | TargetActivityActionApi.submitActivity | 2026-11-03 |
| [newadmin.jpos-R022] | 接口活动提交tokenKey防重，重复提交返回失败 | business-rules.md#代码同步2026-11-newadmin.jpos | InterfaceActivityActionApi.submitActivity | 2026-11-03 |
| [newadmin.jpos-R023] | 活动申请人与风控审批人权限申请支持首次/续期：有其他权限申请在途即拒；已有效拥有另一角色即互斥拒绝；仅到期前一个月内可续期，未到期续期、已到期按重新申请。 | business-rules.md#代码同步2026-12-08-newadmin.jpos | ActivityRiskApplicantServiceImpl.submitActivityApplicant | 2026-12-08 |
| [newadmin.jpos-R024] | 权限注销要求已有记录、存在到期日且尚未到期、同类注销无在途；申请人可仅注销或注销并转移豆池，转移文件校验活动归属/名称/重复活动及接收人有效权限，接收人不能是原申请人；审批人仅支持注销。 | business-rules.md#代码同步2026-12-08-newadmin.jpos | ActivityRiskApplicantServiceImpl.revokeActivityApplicantCancel | 2026-12-08 |
| [newadmin.jpos-R025] | 风控审批人管理新增审批部门、用户状态和到期日；新增/编辑时按部门路径匹配活动申请人并维护 riskErpList，新增/增删关联与审批人写入使用事务，编辑按新旧部门差集同步。 | business-rules.md#代码同步2026-12-08-newadmin.jpos | ActivityRiskApprovalServiceImpl.insertRiskApproval/updateRiskApproval | 2026-12-08 |
| [newadmin.jpos-R026] | 风控审批人存量 Excel 导入按清单维护部门与申请人关系：清单内在职审批人续期一年，清单外在职置注销、离职置无效并移除申请人关联；存量申请人在职置有效且续一年，离职置无效。 | business-rules.md#代码同步2026-12-08-newadmin.jpos | RiskServiceImpl.batchImportRiskApproval | 2026-12-08 |
| [newadmin.jpos-R027] | 新增豆池延期申请：仅进行中且非审批中活动可发起；新旧时间必填，延期结束须晚于原结束、不早于当前且单次最多一年，原因必填；提交后写 applyEndDate、活动审批中与流程映射/日志。 | business-rules.md#代码同步2026-12-08-newadmin.jpos | InterfaceActivityActionApi.delayActivityParamVerification | 2026-12-08 |
| [newadmin.jpos-R028] | 定向发豆入口展示需同时满足总开关、业务类型白名单、ADD 发豆权限和活动灰度；展示后非进行中或审批中置灰。追加下线开关开启时同业务类型中转活动不展示追加且新老服务端入口均拒绝。 | business-rules.md#代码同步2026-12-08-newadmin.jpos | ActivityHelper.checkTargetIssueApplyCapability/resolveTargetIssueDisableReason | 2026-12-08 |
| [newadmin.jpos-R029] | 定向发豆申请要求活动存在、绑定有效豆池且能力开放；名单非空且不超配置上限，逐行 PIN/豆数与单笔阈值为服务端校验，总豆数与前端值不一致即拒；活动锁内拒绝已有在途批次并在余额不足或查询异常时拒绝受理。 | business-rules.md#代码同步2026-12-08-newadmin.jpos | TargetIssueApplyServiceImpl.submitApply | 2026-12-08 |
| [newadmin.jpos-R030] | 定向发豆三层提交防重：submitToken 通过 JIMDB incr+600s TTL 仅首次放行且异常 fail-closed；applyNo=JS-yyyyMMdd-5 位日序列、序列异常即拒；活动锁默认 10s、抢锁失败即拒、释放前比对 value。 | common-risks.md#代码同步2026-12-08-newadmin.jpos | TargetIssueSubmitTokenHelper.tryAcquire | 2026-12-08 |
| [newadmin.jpos-R031] | 定向发豆批次状态为 0 待审批/1 待执行/2 执行中/3 已完成/4 已终止，0/1/2 属在途；明细状态为 0 待发放/1 成功/2 失败。admin 负责申请与名单写入，执行状态和发放结果由 newsoa.jpos 回写。 | data-model.md#代码同步2026-12-08-newadmin.jpos | ETargetIssueApplyStatus | 2026-12-08 |
| [newadmin.jpos-R032] | 申请主记录在活动锁内短事务落库，名单在锁外按配置分批且每批校验写入行数；名单或 JoySky 提交失败时批次置终止并逻辑删明细，审批不回退老 OA；流程实例号已有值则不重复发起。 | events.md#代码同步2026-12-08-newadmin.jpos | TargetIssueApplyServiceImpl 落库与补偿 | 2026-12-08 |
| [newadmin.jpos-R033] | 定向发豆明细按活动/批次/PIN/发放状态查询并返回同条件 totalCount；PIN 查询必须先选批次，批次归属异常统一按不存在；同 PIN 多行不去重，applyNo/remark1/remark2 按行原样返回；导出用 500 行游标分页。 | business-rules.md#代码同步2026-12-08-newadmin.jpos | TargetIssueDetailQueryServiceImpl | 2026-12-08 |
| [newadmin.jpos-R034] | 批次/活动统计直接汇总批次表申请行数、总豆数与成功/失败冗余计数，重复 PIN 按行；执行中成功/失败暂为 0，待收口任务一次性回写，统计仅供展示，不能作为重试/补发写判据。 | business-rules.md#代码同步2026-12-08-newadmin.jpos | TargetIssueStatServiceImpl.stat | 2026-12-08 |
| [newadmin.jpos-R035] | 名单备注不再按 50 个 Java 字符静默截断，完整保留并参与后续 SN；上传时 C/D 单列 UTF-8 超过 50 字节或两列合计超过 targetIssue 配置（默认 100 字节）即整单拒绝。 | business-rules.md#代码同步2026-12-08-newadmin.jpos | ExcelPOIEventModel.SheetHandler | 2026-12-08 |
| [newadmin.jpos-R036] | 既有定向活动 PIN 上传新增预估交易号长度拦截：按 target_award_/target_deduct_ + 最新活动 ID+1 + PIN + 两个业务单号逐行拼接，按 Java 字符超过 100 即整单拒绝；这是 admin 上传预检口径，与其他仓实际校验需分别记录。 | business-rules.md#代码同步2026-12-08-newadmin.jpos | ActivityFileActionApi.validationPinListEnhance | 2026-12-08 |
| [newadmin.jpos-R037] | 新增屏蔽用豆 JoySky 申请：支持三级类目、商品标识、POP 店铺三种维度；站点、渠道、原因、审批邮件附件及维度关键字段必填，同一申请人同类型有审批中申请即拒；本增量落申请与审批日志，不据此推断屏蔽执行已落地。 | business-rules.md#代码同步2026-12-08-newadmin.jpos | ShieldActionApi.shieldBeanUseApplyParamVerification | 2026-12-08 |
| [newadmin.jpos-R038] | 新增屏蔽返豆 JoySky 申请：支持二级类目、SKU 文件、订单类型+sendPayMap；原因与审批邮件附件必填，维度关键字段必填，同一申请人同类型有审批中申请即拒；本增量只证明申请/日志链路。 | business-rules.md#代码同步2026-12-08-newadmin.jpos | ShieldActionApi.shieldBeanReturnApplyParamVerification | 2026-12-08 |
| [newadmin.jpos-R039] | 业务报备负责人校验从“负责人存在且手机号必填”调整为只校验业务/研发/产品负责人存在；手机号不再是保存前提。 | business-rules.md#代码同步2026-12-08-newadmin.jpos | BusinessInfoRecordActionApi 保存校验 | 2026-12-08 |
| [E001] | ActivityType活动类型 | data-model.md#状态枚举 | ActivityType | 2026-11-03 |
| [E002] | RiskLevelEnums风险等级 | data-model.md#状态枚举 | RiskLevelEnums | 2026-11-03 |
| [E003] | PermissionUpdateEnums权限变更状态 | data-model.md#状态枚举 | PermissionUpdateEnums | 2026-11-03 |
| [E004] | PushConfigIllegalEnums推送配置非法原因 | data-model.md#状态枚举 | PushConfigIllegalEnums | 2026-11-03 |
