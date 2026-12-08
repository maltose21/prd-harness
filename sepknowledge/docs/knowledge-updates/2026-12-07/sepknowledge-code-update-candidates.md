# sepknowledge 代码/前端增量候选更新包

- 生成日期：2026-12-07
- 项目根目录：`/Users/cuizhaoming1/Documents/trae_projects/sepknowledge`
- 方式：只读；未 pull、未 checkout、未修改项目文件。所有行号均按本文列出的目标远端 commit 读取。
- 范围：23 个已登记后端仓（含 `jingbean_erp`）+ 4 个已登记前端仓。实际审查 10 个有增量仓的 576 个提交、491 个变更文件；其余 17 仓记录无 HEAD 增量。
- 分类口径：业务=业务代码/契约/页面/SQL/业务文档；基建=构建、配置、监控、共享基础设施及生成 bundle；测试=`test` 目录与测试资源。混合文件按主要变更归类。
- 下文目标文件均相对项目根目录。候选不等于已确认写入；涉及业务语义、架构归属或相互矛盾的内容只进入「PM 裁决」，不自行调和。

## 1. 基线与 release 双基线覆盖

| 仓库 | 旧 HEAD | origin/master 新基线 | origin/release 新基线 | 提交/文件 | 覆盖结论 |
|---|---|---|---|---:|---|
| jd-sep | 4841d4baa1f0 | 0fc07665df02 | 同 master | 38 / 49 | 双基线同点，无额外 release diff |
| fin-point-mall | d0e737787f8c | 7a757f6ecbfc | 同 master | 64 / 55 | 双基线同点，无额外 release diff |
| jifen-soa | ef99c2f3a76e | 3d7f56006d39 | 同 master | 25 / 20 | 双基线同点，无额外 release diff |
| jingbean_erp | 824a3f772db6 | 518a08920bef | 同 master | 8 / 7 | 双基线同点，无额外 release diff |
| marketingbeans | 70a035a27fbe | 10fea262e579 | 同 master | 2 / 8 | 双基线同点，无额外 release diff |
| newadmin.jpos | 46ed84b719f2 | 6296ee46f2e0 | 同 master | 288 / 216 | 双基线同点，无额外 release diff |
| newsoa.jpos | a78d5ca5c1d8 | 03e8fcc33252 | 同 master | 133 / 115 | 双基线同点，无额外 release diff |
| fed.shop-brand | 490ce25053d8 | 85f6e2af9cdd | 无 release | 1 / 2 | master 增量已覆盖 |
| jdreact-jsbundle-JDReactSEP | f2d93892033e | 2e577efd1b89 | 无 release | 12 / 10 | master 增量已覆盖 |
| sep-man-fe | 2c817e3ca155 | master 不变 | c8f44d6fa218 | 5 / 9 | 只覆盖 release；未把 release 误当 master |

## 2. changed_files 统计

| 仓库 | 业务 | 基建 | 测试 | 合计 | 新增/修改/改名/删除 | +行/-行 |
|---|---:|---:|---:|---:|---|---:|
| jd-sep | 36 | 9 | 4 | 49 | 9/40/0/0 | 1371/53 |
| fin-point-mall | 51 | 2 | 2 | 55 | 32/23/0/0 | 3061/41 |
| jifen-soa | 18 | 2 | 0 | 20 | 12/8/0/0 | 1084/20 |
| jingbean_erp | 3 | 4 | 0 | 7 | 0/7/0/0 | 20/7 |
| marketingbeans | 6 | 1 | 1 | 8 | 1/7/0/0 | 249/7 |
| newadmin.jpos | 199 | 7 | 10 | 216 | 142/74/0/0 | 17562/279 |
| newsoa.jpos | 98 | 11 | 6 | 115 | 82/32/1/0 | 7740/192 |
| fed.shop-brand | 2 | 0 | 0 | 2 | 0/2/0/0 | 90/15 |
| jdreact-jsbundle-JDReactSEP | 9 | 1 | 0 | 10 | 0/10/0/0 | 119/17 |
| sep-man-fe | 8 | 1 | 0 | 9 | 3/6/0/0 | 506/258 |
| **合计** | **430** | **38** | **23** | **491** | **281/209/1/0** | **31802/889** |

仅基建/日志/依赖治理而未单独形成知识事实的内容仍计入上表，不为了凑候选条数造事实。测试与评审索引只计测试规模，不当作线上行为证据。

## 3. PM 裁决 / 不可自行调和项

### PM-01：Saga 恢复的业务语义与实际覆盖范围
- **代码事实**：fin-point-mall 只实现 `cancel_exchange` 的处理器；且仅当兑换单在取消中、重试节点为 `CancelRightsAction`、商品为 JD_PAY_COUPON(28) 时，把兑换单直接改为「兑换成功」、Saga 改为成功终态。man 前端却提供取消兑换/提交兑换/库存同步三种筛选。
- **裁决点**：确认该「取消中→兑换成功」恢复策略的适用前提及是否必须核验权益未取消；确认提交/库存同步仅可查询是本期范围还是待补能力。不得把三种事务都写成可恢复。
- **证据**：fin-point-mall `bd614efd2`/`070572277`，`JdPayCouponWareTypeRecoveryStrategy.java:51-84`；sep-man-fe `c34875b3`，`src/services/sagaTransaction.ts:47-50`。

### PM-02：自动恢复积压时长兜底值与注释冲突
- **代码事实**：`DuccGatewayImpl.getStuckDuration()` 缺配置返回 `3600`，SQL 按分钟解释；同方法注释却写「默认1h（3600分钟）」。实际 DUCC 值不在仓内。
- **裁决点**：确认预期是 60 分钟还是 3600 分钟，并补实际配置；候选只能记录代码兜底为 3600 分钟、注释有误。
- **证据**：fin-point-mall `713c38c77`，`DuccGatewayImpl.java:704-710`，`BusinessActivityMapper.xml:140-142`。

### PM-03：同一发豆幂等标识链路的长度口径不一致
- **代码事实**：marketingbeans 将交易号从「UTF-8 字节≤100」收紧为「Java 字符≤93」，为派生后缀预留空间；newadmin.jpos 上传侧仍按拼接后字符≤100 校验，且 newsoa 目标批次 SN 还拼接活动、批次、PIN 与备注。
- **裁决点**：确认上游 100 与下游 93 哪个是统一契约、由哪一层收口，以及存量提示/重试如何处理。不得自行统一成某一个值。
- **证据**：marketingbeans `10fea262e579`，`Constants.java:75-80`；newadmin.jpos `8ee831ad1d`，`TransactionCodeValidLengthUtil.java:19,52`、`ActivityFileActionApi.java:304-325`；newsoa.jpos `03e8fcc33252`，`JpeasTartgetAccountTaskService.java:309-331`。

### PM-04：定向发豆审批回调是否允许改活动主表审批状态
- **代码事实**：newadmin 的枚举注释明确「严禁改写接口活动主表 activity.audit_status」；newsoa 回调在批次 CAS 成功后仍调用 `activityDao.updateAuditStatus`。
- **裁决点**：确认活动审批状态同步是否为正式业务要求；在未裁决前，两端矛盾原样保留。
- **证据**：newadmin.jpos `d9bf92998`，`ETargetIssueAuditStatus.java:4-8`；newsoa.jpos `84c89949`，`TargetIssueAuditCallbackServiceImpl.java:95-109`。

### PM-05：定向发豆任务代码存在但当前调度引用被注释
- **代码事实**：任务生成每分钟、批次收口每十分钟、用户状态同步每天 0 点的 trigger 均有定义，但 `spring-config-configuration-job.xml` 中对应 ref 全部注释。
- **裁决点**：确认这是部署入口另有装配，还是本分支尚未启用；不得写「已自动运行/已上线」。
- **证据**：newsoa.jpos `bfd4bbf0` 及最终 `03e8fcc33252`，`spring-config-job.xml:394-429,453-467`；`spring-config-configuration-job.xml:32-33,97`。

### PM-06：屏蔽申请权限边界
- **代码事实**：`/shield/v1/**` 被加入 AuthorityInterceptor 排除项，注释明确「仅保留 SSO 登录校验，不做功能权限控制，面向所有用户开放」。
- **裁决点**：确认该开放范围是否符合权限要求；不能沿用普通运营后台功能权限的假设。
- **证据**：newadmin.jpos `fe1318f0` 后的最终树，`jpos-admin-web/src/main/resources/spring/spring-config-mvc.xml:176-178`。

### PM-07：屏蔽申请的实际生效归属未随本增量出现
- **代码事实**：newadmin 负责表单/附件与发起 JoySky；newsoa 负责审批状态和轨迹日志。增量未出现实际拦截用豆或退豆的执行写链路。
- **裁决点**：补实际生效系统/接口及审批通过后的触发方；不得把 newadmin/newsoa 写成拦截执行者。
- **证据**：newadmin.jpos `ShieldActionApi.java:139-158,301-320`；newsoa.jpos `13306121`，`ShieldApprovalAuditStatusUpdateImpl.java:50-107`。

### PM-08：定向发豆失败原因对外文案仍自标待产品确认
- **代码事实**：`ETargetIssueFailReason.showText` 注释明确「待产品确认」，代码已用于明细查询与导出。
- **裁决点**：逐条确认账号、余额、阈值、接口异常等对外文案，不能把当前字面量当已审文案。
- **证据**：newadmin.jpos `7fcc5c52a`，`ETargetIssueFailReason.java:14-50`；`TargetIssueDetailQueryServiceImpl.java:209-225`。

## 4. 后端候选事实（45 项）

### 4.1 jd-sep（9）

| ID | 旧 → 新 | 目标文件 / 小节 | commit；最终 file:line |
|---|---|---|---|
| B-JD-01 | web-man 仅查兑换日志 → 新增积压 Saga 游标查询与单事务手动恢复两个 `/api/exchangeOrder/recovery` 入口，转发 fin-point-mall；默认 10 条、上限 50，恢复业务成功码与布尔结果分开 | `architecture/code-context/jd-sep.md` 与 fin-point-mall 交互；`applications/exchange/knowledge/responsibilities.md` 运维恢复职责 | `2313604472`；`ExchangeOrderRecoveryController.java:44-150` |
| B-JD-02 | 定时追加库存仅创建/撤销/查询 → 新增单条失败重试 `/api/activity/ware/inventory/job/retry`；仅 Fail 可通过条件更新抢占为 Processing，再复用 worker 补库存；返回最新状态/实际量/失败原因 | `code-context/jd-sep.md` 商铺端 API；`applications/ware-stock/knowledge/{responsibilities,business-rules}.md` 定时追加库存 | `810829dac3`、`77437dc086`；`ActivityWareController.java:285-292`、`ActivityWareInventoryServiceImpl.java:114-140` |
| B-JD-03 | 执行结果只能按活动/商品/时间筛选 → 新增 Processing/Success/Fail 状态筛选，非法值显式拒绝；分页补商品时同步把 ids 数量写入 pageSize | `code-context/jd-sep.md` 批量库存；`applications/ware-stock/knowledge/business-rules.md` 执行结果查询 | `810829dac3` 所在库存重试合入线；`ActivityWareInventoryJobResultPageHandler.java:66,99-120`、`ActivitySupplementRecordMapper.xml:311-318,334-341` |
| B-JD-04 | 批量创建先消耗 60s 防重标识再校验 → 改为活动/商品/时间窗等业务校验全过后才占用防重标识，失败修改后重提不会误报重复 | `applications/ware-stock/knowledge/business-rules.md` 批量创建；`code-context/jd-sep.md` 对应小节 | `77437dc086`；`ActivityWareInventoryJobBatchAddHandler.java:72-88` |
| B-JD-05 | 商品已删除会 NPE/中断扫描 → 明确将任务置失败并写「没有对应商品」；所有失败分支回写 actualStock=0，重试异常也不滞留 Processing | `applications/ware-stock/knowledge/common-risks.md`；`code-context/jd-sep.md` worker 执行校验 | `77437dc086`；`ActivityWareInventoryServiceImpl.java:273-281,291-310` |
| B-JD-06 | 人群包限制布尔出参/直接透传 extInfo → 活动商品 API 模型改携带 extInfo；编辑时开关 null 不动、开启保留、明确关闭删除 exchangeRestriction，extInfo 为空也写 `{}` 防残留，其他 key 保留 | `code-context/jd-sep.md` 商品模型；`applications/exchange/knowledge/business-rules.md` 人群包限制 | `518a79b2dc`、`b106c037f8`、`6afdc21249`；`ShopHandlerUtilService.java:516-548`、`ActivityWare.java(api):326-329` |
| B-JD-07 | 商品列表 pageSize 无上限、逐行查类目 → pageSize>50 返回新错误 6110；同页按 businessType+categoryId 缓存类目，保留优惠券扩展查询 | `code-context/jd-sep.md` ShopResponseEnum/商品查询；`applications/ware-stock/knowledge/business-rules.md` 商品查询保护 | `49be2b9053`；`WareCommonQueryListHandler.java:50-51,68-70`、`ShopResponseEnum.java:170` |
| B-JD-08 | 通用下单未限制秒送站点定位 → 所有业务组/ERP 订单类型默认向库存域传 `canLocateQqdSite=0`；`can.locate.qqd.site.enable=false` 可停止构建该入参 | `code-context/jd-sep.md` 第三方下单；`applications/exchange/knowledge/common-risks.md` 履约卡单约束 | `87dda5e046`、`e2c8248fb7`；`JdPaasSubmitOrderServiceImpl.java:296-356`、`SepConfig.java:3165-3178` |
| B-JD-09 | ES 消费逐条写、冲突重试 5 次且覆盖写 → 批内按 activityId+wareBusinessId+yn 留最后一条；重试 10 次、NOOP 不重复写；版本冲突记 warn 后视为成功，活动商品不存在则跳过 | `code-context/jd-sep.md` web-mq/ES；`applications/ware-stock/knowledge/common-risks.md` 同步一致性 | `68e850b9a5`；`ActivityWareEsSyncHandler.java:48-67`、`ActivityWareEsServiceImpl.java:396-421` |

### 4.2 fin-point-mall（8）

| ID | 旧 → 新 | 目标文件 / 小节 | commit；最终 file:line |
|---|---|---|---|
| B-FIN-01 | 无异常 Saga 运维契约 → shop-api 新增积压查询、单事务/单库/动态分片/全库恢复；查询跨库并发归并，默认/最大 50，支持事务类型、兑换单、积压分钟及游标 | `code-context/fin-point-mall.md` 对外 API/transaction；`applications/exchange/knowledge/responsibilities.md` | `b097c0762`、`8bcb5da98`；`ExchangeOrderRecoveryApi.java:8-37`、`ExchangeOrderRecoveryDomainService.java:52-107` |
| B-FIN-02 | 卡住的取消 Saga 只能人工处理 → 新增三层策略路由；当前只支持取消中白条券的 CancelRightsAction，把订单取消中改成功、Saga uic 改 A；其他类型/节点/商品跳过 | `code-context/fin-point-mall.md` transaction；`applications/exchange/knowledge/business-rules.md` 异常恢复（须引用 PM-01） | `bd614efd2`、`070572277`；`CancelExchangeSagaExceptionHandler.java:47-96`、`JdPayCouponWareTypeRecoveryStrategy.java:51-84` |
| B-FIN-03 | 无自动恢复 → 新增 DongJob 按调度分片扫描；只扫 cancel_exchange，且重试次数须严格大于配置才恢复；积压阈值/重试阈值走 DUCC，缺省重试配置时不选任何事务 | `code-context/fin-point-mall.md` 定时任务/Ducc；`applications/exchange/knowledge/common-risks.md`（须引用 PM-02） | `60af12825`、`99eb42714`；`ExceptionExchangeOrderSagaAutoRecoveryJob.java:20-41`、`ExchangeOrderRecoveryDomainService.java:184-227`、`DuccGatewayImpl.java:694-710` |
| B-FIN-04 | 权益过期消息只排除已取消 → 同时排除兑换失败/已回滚，以及积分已回滚或无需回滚，避免终态订单重复进入取消链 | `code-context/fin-point-mall.md` 权益中心 MQ；`applications/exchange/knowledge/business-rules.md` 逆向幂等 | `e31f1a2fa`；`OrderRightExpireGatewayImpl.java:50-73` |
| B-FIN-05 | 设备对象为空靠 NPE 后异常兜底 → 营销风控和 RCS 均显式跳过并告警，设备字段不填；eid 为空也告警。延续异常放行而非新增拦截 | `code-context/fin-point-mall.md` 风控；`applications/exchange/knowledge/business-rules.md` 五类权益风控 | `ae9f30000`、`fc374f31b`；`RiskControlService.java:81-121,113-155` |
| B-FIN-06 | shop 兑换单 ES 查询允许缺失创建时间边界 → 双空默认查近三个月；只有一端时向另一端补三个月窗口，再执行 created range 查询 | `code-context/fin-point-mall.md` ES 查询；`applications/exchange/knowledge/responsibilities.md` 查询边界 | `f402bc85a`；`QueryBuilderConverter.java:84-107` |
| B-FIN-07 | 新链路通用下单未限制秒送定位 → 与 jd-sep 同样默认传 `canLocateQqdSite=0`，覆盖所有业务组/订单类型；同名 DUCC 可关闭 | `code-context/fin-point-mall.md` 与 ERP/下单集成；`applications/exchange/knowledge/common-risks.md` | `a2eed26e6`；`JdPassSubmitOrderGatewayImpl.java:289-310,492-511` |
| B-FIN-08 | 回滚请求的 businessBill1 构造被注释 → 恢复为兑换单标识加 `_BACK`，与扣减时的兑换单标识形成可追踪对应；不改变 Saga 回滚顺序 | `code-context/fin-point-mall.md` point/积分回滚；`applications/point-pay/knowledge/business-rules.md` 回滚追溯 | `657e912e9`；`ScoreParamConverter.java:40-46,68-82` |

### 4.3 jifen-soa（5）

| ID | 旧 → 新 | 目标文件 / 小节 | commit；最终 file:line |
|---|---|---|---|
| B-JF-01 | 运营 RPC 契约无新权限模型 → 增加申请人/审批人、审批日志、申请/续期/注销场景，用户状态 VALID/CANCELLED/INVALID，补权限到期日、审批部门与 APPLY/APPROVAL 流程类型 | `code-context/jifen-soa.md` jifen-soa-rpc/运营增值契约 | `4e85b35e`、`550d01bb`、`3df0c8af`；`EJoyskyPermissionType.java:5-15`、`UserStatusEnums.java:13-23` |
| B-JF-02 | 活动规则无延期契约 → 增加 activityId、延期前结束时间、起止时间；日志操作新增 POOL_EXTENSION=36 | `code-context/jifen-soa.md` 活动规则/豆池管理 | `32bbfd82`、`1938a773`；`ActivityRule.java:254-265`、`LogOperateType.java:54-57` |
| B-JF-03 | 无屏蔽审批契约 → 新增屏蔽用豆/退豆日志模型，含 shieldType、审批状态、扩展表单及 APPLY/APPROVAL 流程类型 | `code-context/jifen-soa.md` 核心能力/审批增值契约 | `98562722`、`3df0c8af`；`ShieldApprovalLog.java:36-54` |
| B-JF-04 | 创建豆池只写一二级部门且部门查询空会 NPE → 新增 ErpDept 三级部门串；超 50 字依次降为二三级、三级、null；部门查询为空不再阻断创建，ERP 解析同时补三/四级字段 | `code-context/jifen-soa.md` 豆池 ERP 下游；`code-context/index.md` 两层余额相关业务池说明可附指针 | `badbb407`、`34af6368`；`JingBeanPoolJsfRPCImpl.java:48,120-145,225-254`、`ErpServiceImpl.java:79-89` |
| B-JF-05 | 我京过期文案未匹配规则会 NPE → 返回「不触发」结果并告警，不再继续读取规则时间 | `code-context/jifen-soa.md` 文案/过期查询 | `addf1df8`；`ExpireUserAttributeServiceImpl.java:48-56` |

### 4.4 jingbean_erp（1）

| ID | 旧 → 新 | 目标文件 / 小节 | commit；最终 file:line |
|---|---|---|---|
| B-ERP-01 | businessaccounts 创建/修改无一到三级部门串 → ModifyBusinessAccountsReq 新增 erpDept，创建插入 ErpDept、修改按非空更新，service 全链路透传 | `code-context/jingbean_erp.md`（待建）豆池数据模型；`code-context/jifen-soa.md`/`newadmin.jpos.md` 下游契约 | `d59bed7`、`c9294fa`、`518a089`；`ModifyBusinessAccountsReq.java:64-68,149-154`、`JingbeanManagerServiceImpl.java:432-440`、`BusinessAccount.xml:174-178,232-234` |

### 4.5 marketingbeans（1）

| ID | 旧 → 新 | 目标文件 / 小节 | commit；最终 file:line |
|---|---|---|---|
| B-MKT-01 | income/consume/normalConsume/rollback/chargeBack 交易号按 UTF-8 字节≤100 → 全部改按 Java 字符≤93；93 给最长 `_origin`/`_target` 后缀留 7 字，回滚 `_BACK` 与过期 `_EX` 亦不超 varchar(100)；补分原因日志 | `code-context/marketingbeans.md` 交易防重；`applications/point-pay/knowledge/common-risks.md` 幂等标识边界（须引用 PM-03） | `9b8cea578`、`10fea262e579`；`Constants.java:74-80`、`IncomeServiceImpl.java:633-646`、`RollBackServiceImpl.java:433-447` |

### 4.6 newadmin.jpos（11）

| ID | 旧 → 新 | 目标文件 / 小节 | commit；最终 file:line |
|---|---|---|---|
| B-NA-01 | 权限管理只有配置 → 新增 JoySky 申请/续期：有任一未完成权限申请即拒绝；申请人与风控审批人有效身份互斥；仅到期前一个月可续期，过期后按重新申请 | `code-context/newadmin.jpos.md` 核心能力/权限管理 | `22868e258`、`ab1609436`；`ActivityRiskApplicantServiceImpl.java:381-414`、`ActivityRiskApprovalServiceImpl.java:387-423`、`JoySkyConstants.java:24,40-46` |
| B-NA-02 | 无权限注销工作流 → 申请人可仅注销或注销并转移豆池，审批人仅注销；转移文件校验活动归属/名称、接收人不能是原申请人且必须具备有效申请人权限；有在途注销或权限已过期则拒绝 | `code-context/newadmin.jpos.md` 权限管理/OA→JoySky；`code-context/jifen-soa.md` 对应契约 | `52cca59c1`、`35395cd7`；`ActivityRiskApplicantServiceImpl.java:418-500,503-583`、`ActivityRiskApprovalServiceImpl.java:439-472` |
| B-NA-03 | 风控审批人只有 ERP → 增加多审批部门、权限到期日、有效/注销/离职状态与批量导入；部门变化同步增删申请人关联审批人，失效审批人不再作为有效审批路由 | `code-context/newadmin.jpos.md` 风控审批；`code-context/newsoa.jpos.md` 状态同步 | `acf783ad1`、`783b301f`、`5cc37655`；`ActivityRiskApprovalServiceImpl.java:316-380,387-423`、`RiskServiceImpl.java:58-96` |
| B-NA-04 | 无豆池延期 → 新增延期申请：仅进行中且非审批中活动；新旧时间必填且顺序合法，新结束时间须晚于原结束且在未来，单次最长一年，原因必填；提交 JoySky 后活动转审批中 | `code-context/newadmin.jpos.md` 活动运营/豆池延期 | `5488adf32`、`b3387847`；`InterfaceActivityActionApi.java:675-776`、`ActivityServiceImpl.java:2499-2525`、`DouPoolExtensionApplicationJoySkyImpl.java:93-160` |
| B-NA-05 | 活动只有存量追加能力 → 新增定向发豆展示/可用能力位：总开关、业务类型双白名单、发放接口权限、活动灰度均满足才展示，仍须进行中且非审批中才可用；命中的京豆中转活动可配置下线追加且服务端拒绝 | `code-context/newadmin.jpos.md` 活动运营；后续可补真实前端入口档案 | `c3ccb816`、`883ca0fc`、`9ffde462`；`ActivityHelper.java:59-164`、`ActivityServiceImpl.java:1362-1408` |
| B-NA-06 | 定向活动上传后直接执行 → 新增批次申请受理：活动须绑定有效豆池且命中能力位；名单非空、默认最多 30 万行，逐行账号/豆数与单笔阈值校验，总豆数由服务端重算；受理前查豆池余额，余额不足/查询失败按 0 处理并拒绝 | `code-context/newadmin.jpos.md` 定向发豆；`code-context/newsoa.jpos.md` 执行侧指针 | `d9bf92998`、`d933bf1d`；`TargetIssueApplyServiceImpl.java:123-163,182-241,280-309`、`TargetIssueDuccConfig.java:34-78` |
| B-NA-07 | 无批次幂等/补偿 → token 原子防重 10 分钟且异常拒绝；活动锁内在途互斥+余额+主记录短事务；批次号 JS-yyyyMMdd-五位日序列；明细锁外分批，明细/审批失败将批次终止并逻辑删明细 | `code-context/newadmin.jpos.md` 定向发豆/幂等与事务 | `cdad098b`、`d9bf92998`、`dac9b8ae`；`TargetIssueApplyServiceImpl.java:140-159,254-348`、`TargetIssueSubmitTokenHelper.java:55-78`、`TargetIssueApplyNoGenerator.java:45-70` |
| B-NA-08 | 无发放批次查询 → 新增批次/活动明细、统计、失败名单和全量导出；查询必须带 activityId 并校验批次归属，默认 10/页、最大 100、offset 深度默认 1 万；导出按 500 游标读取，同 PIN 多行不合并 | `code-context/newadmin.jpos.md` 定向发豆查询/导出 | `506bf734`、`6925df02`、`2798623b`；`TargetIssueActionApi.java:54-197,261-348`、`TargetIssueDetailQueryServiceImpl.java:60-86,107-118,167-225,230-283` |
| B-NA-09 | 无屏蔽申请 → 新增屏蔽用豆（三级类目/商品标识/POP 店铺）和屏蔽返豆（二级类目/SKU 文件/订单类型+sendPayMap）JoySky 申请；原因与审批邮件附件必填，支持多附件 | `code-context/newadmin.jpos.md` 新增屏蔽审批；权限边界须引用 PM-06/07 | `fe09b8e1`、`fe1318f0`、`45297fb3`；`ShieldActionApi.java:139-244,301-395`、`ShieldBeanUseApplyJoySkyImpl.java:44-95` |
| B-NA-10 | 改活动申请人只同步主池 → 主池与营销豆关联副池均同步申请人/一二级部门及 ErpDept；ErpDept 按三级拼接、50 字降级，任一财务池更新失败触发重试拉平 | `code-context/newadmin.jpos.md` 活动负责人/下游写；`code-context/jingbean_erp.md` 对应契约 | `31f1b6f1`、`6efcde7e`；`ActivityServiceImpl.java:907-997,1024-1041` |
| B-NA-11 | 上传流水号没有统一长度工具 → 新增按拼接后 Java 字符>100 拒绝，使用下一活动 ID+PIN+备注；备注列还按单字段 50 字节、两列合计默认 100 字节校验 | `code-context/newadmin.jpos.md` 上传校验；`code-context/marketingbeans.md` 交易防重（须引用 PM-03） | `f765dd76`、`8ee831ad`、`c36358c4`、`2798623b`；`TransactionCodeValidLengthUtil.java:19-56`、`ActivityFileActionApi.java:299-325`、`ExcelPOIEventModel.java:377-405` |

### 4.7 newsoa.jpos（10）

| ID | 旧 → 新 | 目标文件 / 小节 | commit；最终 file:line |
|---|---|---|---|
| B-NS-01 | 单一 JoySky 活动状态监听 → 拆为审批状态与审批轨迹两个 MQ listener，分发权限、延期、屏蔽、定向发豆等流程；轨迹侧区分申请与审批记录 | `code-context/newsoa.jpos.md` MQ 与跑批/核心能力 | `541d3e86`、`572fdfcf`；`spring-config-mq.xml:105-112` |
| B-NS-02 | 无权限审批回写 → 申请/续期/注销回调按审批状态更新申请人或审批人有效期、状态、审批部门和关联关系；仅审批通过执行权限落库，失败/重复消息不重复推进 | `code-context/newsoa.jpos.md` 权限管理 Worker | `50a2538f`、`e2920ef1`、`fcc1de3c`；`ActivityApplicantAuditStatusUpdateImpl.java:74`、`ActivityRiskApprovalAuditStatusUpdateImpl.java:81`、`PermissionCancelApprovalInstanceUpdateImpl.java:80` |
| B-NS-03 | 无用户状态巡检 → 新增申请人+审批人状态扫描：在职且未到期 VALID、到期 CANCELLED、离职/不存在 INVALID，审批人失效还解除申请人关联；但 trigger ref 当前注释，另有 token 手动入口 | `code-context/newsoa.jpos.md` 定时任务/待补（须引用 PM-05） | `aa9cf179`、`c1ad954f`、`e1a13c07`；`UserStatusTaskServiceImpl.java:22-28`、`UserStatusConverter.java:26-40`、`TestController.java:628-635` |
| B-NS-04 | 无延期审批执行 → 审批通过先调 jingbean_erp 只改豆池结束时间，再同事务更新活动规则/活动结束时间；ERP 失败抛出让 MQ 重试，活动更新带审批中 CAS | `code-context/newsoa.jpos.md` 豆池延期/下游 ERP | `2313a246`、`5bb2cd5f`；`DouPoolExtensionApprovalInstanceUpdateImpl.java:68-165,174-200,217-240` |
| B-NS-05 | 无屏蔽审批回调 → 新增屏蔽用豆/退豆状态与轨迹日志更新，事务内校验批量行数；本增量仅形成审批留痕，不形成实际拦截执行 | `code-context/newsoa.jpos.md` 屏蔽审批/职责边界（须引用 PM-07） | `13306121`、`7a60a745`；`ShieldApprovalAuditStatusUpdateImpl.java:50-107`、`ShieldApprovalLogTraceImpl.java:54-103` |
| B-NS-06 | 无定向发豆审批回调 → 按流程实例主库查询，审批通过→待执行，驳回/取消→终止；仅审批中记录可更新，SQL 以 audit_status=0 CAS 防重；随后还更新活动主表审批状态（冲突见 PM-04） | `code-context/newsoa.jpos.md` 定向发豆审批 | `4103f027`、`84c89949`、`91f380cc`；`TargetIssueAuditCallbackServiceImpl.java:56-109,129-156` |
| B-NS-07 | 无批次任务生成 → 批次锁+主库复核+活动进行中+明细数一致后 CAS 待执行→执行中，再分页生成任务；trigger 定义每分钟但当前配置引用注释，不能声称自动运行 | `code-context/newsoa.jpos.md` 定向发豆 JOB-1（须引用 PM-05） | `b03bc485`、`287e4d69`、`bfd4bbf0`；`TargetIssueTaskGenerateServiceImpl.java:62-145,150-219`、`spring-config-job.xml:394-411` |
| B-NS-08 | 存量定向发豆无批次回写 → 新批次 SN=活动+批次+PIN+可选备注；成功/REPEAT 回写成功，明确业务失败写失败原因，系统异常保留任务；失败重试成功可改成功并刷新已完批次计数 | `code-context/newsoa.jpos.md` 定向发豆资金执行/幂等（长度冲突见 PM-03） | `0173f9cf`、`0802b8d3`、`03e8fcc3`；`JpeasTartgetAccountTaskService.java:212-249,309-405` |
| B-NS-09 | 无批次收口 → 执行中批次按主库成功+失败数与申请人数比对；不足等下轮、超出留人工，相等才 CAS 完成；重复收口返回 0 视为幂等。trigger 每十分钟但引用注释 | `code-context/newsoa.jpos.md` 定向发豆 JOB-2（须引用 PM-05） | `287e4d69`、`972862f7`；`TargetIssueReconcileServiceImpl.java:40-75,83-126`、`spring-config-job.xml:415-432` |
| B-NS-10 | 定向发放备注主要取活动名 → 新批次有发放原因时同时作为 memo 与 userVisibleInfo，userVisible=1；无原因仍回退活动名且活动名最长 40 字 | `code-context/newsoa.jpos.md` 定向发豆用户可见信息；文案待审见 PM-08 | `a2f15a5f`、`f79b0730`、`f1af7d81`；`JpeasTartgetAccountTaskService.java:263-296` |

## 5. 前端候选事实（15 项）

> 均为源代码事实，不冒充新真实渲染。写入时需把受影响页面的旧截图标为历史版本并重截；当前包不生成截图、不宣称运行时接口已验证。

### 5.1 fed.shop-brand（2）

| ID | 旧 → 新 | 目标文件 / 小节 | commit；最终 file:line |
|---|---|---|---|
| F-SHOP-01 | 库存任务失败只能查看 → Fail 行新增二次确认「重试」，成功后刷新；调用 `/activity/ware/inventory/job/retry`，入参 jobId+businessType，按 retried/status 给成功或失败反馈 | `frontend-context/shop-brand/_menu-and-pages.md` 设置库存任务/新增执行结果页小节 | `85f6e2af`；`src/api/index.js:1020-1024`、`src/views/sepStockTask/index.vue:157-174,282-312` |
| F-SHOP-02 | 执行结果查询无状态筛选、失败原因表格不可见 → 新增 Processing/Success/Fail 筛选；点击失败状态弹 remark，空则「-」 | 同上，执行结果查询区/表格/失败反馈 | `85f6e2af`；`src/views/sepStockTask/index.vue:30-44,134-145,245-280` |

### 5.2 jdreact-jsbundle-JDReactSEP（7）

| ID | 旧 → 新 | 目标文件 / 小节 | commit；最终 file:line |
|---|---|---|---|
| F-C-01 | 商品列表误读 OrderDetail 作为订单列表切量 → 改读 OrderList，订单列表跳新版由正确字段控制 | `frontend-context/jdreact-client/goods-list.md` 页面切量/跳转关系 | `bd52d26`；`pages/AllGoodsList/index.js:215-227,380-390` |
| F-C-02 | 商详提单后订单详情切量未从 SEP_PAGE_RATIO 注入 → 读取 OrderDetail 并传提单组件，与 Settlement 切量并列 | `frontend-context/jdreact-client/product-detail.md` 页面配置/当页提单 | `77b2ea6`；`pages/ProductDetail/index.js:119-130,1164-1169` |
| F-C-03 | SEP_EXCHANGE_SUBMIT 未启用神盾签名 → needReinForce=true，提单与商详一样生成 h5st；仍保留 scval=businessType | `jdreact-client/index.md` 接口契约；`product-detail.md`、`settlement.md` 后端能力关联 | `878bc54`；`service/api.js:26-30`、`service/index.js:52-65` |
| F-C-04 | sepCJSToken 主要写主域 cookie → 同步写 localStorage；读取优先 localStorage，缺失回退 cookie 3AB9D23F7A4B3CSS，再回退原 cookie；请求头之外还在表单 URL 参数补 x-api-eid-token | `jdreact-client/index.md` 用户身份；`product-detail.md`、`settlement.md` 接口机制 | `664bee5`、`f2d6644`、`4c59e8f`；`utils/index.js:489-503`、`service/index.js:82-100`、`web/index.tpl.vm:338-345` |
| F-C-05 | 纯积分结算成功后兑换更多走业务组定制链接 → SepSettlement 读取并 decode returnUrl，提单成功点「兑换更多」优先回跳该地址；本项不扩展为所有商详入口 | `jdreact-client/settlement.md` 模板 A 提交结果；`product-detail.md` 结果弹窗仅作边界指针 | `965912e`；`SepSettlement.js:84-97,1075-1080`、`components/submitExchange.js:324-331` |
| F-C-06 | 0 元单成功只跳 PLUS/京豆成功页且参数较少 → returnUrl 优先；缺参补 exchangeScore/linePrice/categoryId/provinceId/cityId/orderId/skuId/exchangeId/exchangeTime，已有同名参数不覆盖；无 returnUrl 时 PLUS 成功页也补齐这些参数 | `jdreact-client/settlement.md` 模板 B 提交结果分流 | `0639686`；`ErpSettlement.js:990-1001,1205-1271` |
| F-C-07 | SGM Web 4.2.0 → 4.3.1；生成 bundle 同步变化但不作为独立业务事实 | `frontend-context/index.md` C 端渲染/运行监控说明（基建） | `2e577ef`；`web/index.tpl.vm:27` |

### 5.3 sep-man-fe（6）

| ID | 旧 → 新 | 目标文件 / 小节 | commit；最终 file:line |
|---|---|---|---|
| F-MAN-01 | 系统管理无 Saga 页 → 新增 `/system/sagaTransaction`「积压Saga事务查询」菜单；服务接 `/exchangeOrder/recovery/transactions/page` 与 `/transaction?txId=...` | `frontend-context/man-fe/index.md` 菜单结构；新建 `man-fe/saga-transaction.md` 页面档案 | `4ed9596`、`c34875b`；`src/router.tsx:415-423`、`src/services/sagaTransaction.ts:64-75` |
| F-MAN-02 | 无异常事务操作 → 支持兑换单/事务类型/积压时长筛选，展示事务/兑换单/状态/模式/分片/时间/重试次数；仅下一页游标翻页，单条「处理」二次确认后刷新 | 新建 `man-fe/saga-transaction.md` 查询区/表格/操作；后端覆盖边界引用 PM-01 | `c34875b`、`59a1f6a`；`src/pages/System/sagaTransaction/index.tsx:78-150,157-235,250-296` |
| F-MAN-03 | 活动列表业务组/租户名称下拉联动、首项默认并自动查询 → 改手工输入业务组编码/租户编码（去中文、转 number）；首次进入不查，详情返回恢复条件再查，重置只清空不查 | `frontend-context/man-fe/activity-list.md` 二级级联筛选/查询区/分页；旧截图转历史 | `9d1279b`；`src/pages/Activity/AvtivityList/index.tsx:34-50,72-81,258-295` |
| F-MAN-04 | 商品列表三级下拉默认首项并自动查询 → 业务组/租户改编码输入；租户失焦才加载商品分组；首次不查、详情返回恢复、重置清空不查 | `frontend-context/man-fe/product-list.md` 三级级联筛选/查询区；旧截图转历史 | `9d1279b`；`src/pages/ProductManage/ProductList/index.tsx:31-51,66-74,227-249,258-278` |
| F-MAN-05 | 业务组查询区含 ID/code/名称/通道/通兑/操作积分/中台店铺/账户类型/通用 uuid（正文 9 项，标题误写 8）→ 仅保留 code、名称、积分通道、账户类型 4 项；两组兑换类型勾选保留 | `frontend-context/man-fe/business-list.md` 查询条件区；旧截图转历史 | `9d1279b`；`src/pages/BusinessManage/BusinessList/index.tsx:247-284`（保留项；删除项由该 commit diff 佐证） |
| F-MAN-06 | 共享输入框默认 placeholder「请选择」且无失焦扩展 → 默认「请输入」，新增去中文 normalize 与 onBlur；活动/商品编码输入直接使用 | `frontend-context/man-fe/index.md` 共享表单控件说明；活动/商品页交叉指针 | `9d1279b`；`src/components/FormElement/NormalInput.tsx:7-28` |

## 6. 无 HEAD 增量仓（17）

以下仓 `HEAD == origin/master`，且 `HEAD..origin/release` 均为 0（无 release 的按无分支处理）。points-expire、pop-bean、pop-bean-man 的 release 分别落后 HEAD 2/5/2 个提交，是历史分叉差异，不是本次增量，未为凑更新造事实。

| 类型 | 仓库（HEAD 短码） |
|---|---|
| 后端 | point-shop-sep 099f744d33c8；point-shop-sep-score eb8c56e2d21b；jingbean-core ab904c140982；bean-deduction-rule 671553a85f00；jbeanAccount c3a939990af8；points-expire c66e8ba974ad；jingbean-binlake d4c04c32ee1c；jpos.work 0d8a38f2bf52；jingbean-data-work cf688961a813；jingbean.dataBack.worker 19a70c970005；jpos-board 76fa31806705；jposMiddleware 2ec6f1972e6a；dispatchsvc 592ef15979d5；pop-bean d8c16ad79f7a；pop-bean-man 27fff8db9f97；admin.shoppingbeans.jd.local f956145331dd |
| 前端 | jpos-board-frontend 285d9ed32c85 |

## 7. 落库前门禁建议（不在本次执行）

1. PM 先裁决 PM-01～PM-08；纯代码事实也须按 sync-core 流程确认后写入。
2. 更新 `code-context/index.md` 基线；为 jingbean_erp 建立档前先确认其在 23 仓全景中的登记位置，不把 manifest 存在误写成已完成架构归属。
3. 前端代码入库与截图更新分开记账；所有受影响旧截图需重截，尤其 man 三列表页与新增 Saga 页。
4. 写完跑 `validate-capability-graph.py`，标题/小节变更须保持指针不断链。
5. 本包未运行项目测试、未访问线上配置、未抓运行时接口；测试文件仅作为覆盖证据，不替代真实验收。
