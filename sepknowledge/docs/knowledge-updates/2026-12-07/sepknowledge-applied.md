# sepknowledge 代码/前端知识写入对账

- 确认包：`docs/knowledge-updates/2026-12-07/sepknowledge-code-update-candidates.md` / `.json`
- 写入方式：用户已明确选择「按报告写入」；实际同步/复核日期：**2026-12-08**。
- 范围：后端 **45/45** 项、前端 **15/15** 项、PM 冲突 **8/8** 项登记待裁决。
- 代码边界：所有条目保留候选 ID、commit 与 file:line；静态代码不冒充 DUCC、调度、线上权限或运行时接口已生效。
- 前端边界：只写源码事实；受影响旧截图已标历史/待重截；未生成或伪造渲染图。
- 仓库边界：point-shop-sep、point-shop-sep-score 及其他无变化仓未空刷；未提交、未 pull/checkout、未改 v2 cards。

## 1. 后端事实逐条对账（45/45）

| ID | 仓库 | 写入要点 | 目标文件 | commit | 对账 |
|---|---|---|---|---|---|
| B-JD-01 | jd-sep | 新增积压 Saga 游标查询和单事务手动恢复入口，转发 fin-point-mall；默认10条、上限50，业务成功码与恢复布尔值分开。 | `domains/finance/knowledge/architecture/code-context/jd-sep.md`<br>`applications/exchange/knowledge/responsibilities.md` | `2313604472` | 已写入；ID/commit/file:line 已核对 |
| B-JD-02 | jd-sep | 新增失败任务单条重试；仅 Fail 可条件更新为 Processing 独占执行，复用 worker 链路并返回最新状态、实际量和失败原因。 | `domains/finance/knowledge/architecture/code-context/jd-sep.md`<br>`applications/ware-stock/knowledge/responsibilities.md`<br>`applications/ware-stock/knowledge/business-rules.md` | `810829dac3`、`77437dc086` | 已写入；ID/commit/file:line 已核对 |
| B-JD-03 | jd-sep | 新增 Processing/Success/Fail 状态筛选，非法值拒绝；分页补商品信息时按 ids 数量设置 pageSize。 | `domains/finance/knowledge/architecture/code-context/jd-sep.md`<br>`applications/ware-stock/knowledge/business-rules.md` | `810829dac3` | 已写入；ID/commit/file:line 已核对 |
| B-JD-04 | jd-sep | 活动、商品和时间窗校验通过后才占用防重标识，失败修改后重提不会被误报重复。 | `domains/finance/knowledge/architecture/code-context/jd-sep.md`<br>`applications/ware-stock/knowledge/business-rules.md` | `77437dc086` | 已写入；ID/commit/file:line 已核对 |
| B-JD-05 | jd-sep | 商品不存在时任务明确失败并写原因；失败统一回写 actualStock=0，重试异常不会滞留 Processing。 | `domains/finance/knowledge/architecture/code-context/jd-sep.md`<br>`applications/ware-stock/knowledge/common-risks.md` | `77437dc086` | 已写入；ID/commit/file:line 已核对 |
| B-JD-06 | jd-sep | API 模型携带 extInfo；编辑开关 null 不动、开启保留、明确关闭删除 exchangeRestriction，空输入也写空对象防残留，其他 key 保留。 | `domains/finance/knowledge/architecture/code-context/jd-sep.md`<br>`applications/exchange/knowledge/business-rules.md` | `518a79b2dc`、`b106c037f8`、`6afdc21249` | 已写入；ID/commit/file:line 已核对 |
| B-JD-07 | jd-sep | pageSize>50 返回新错误6110；同页按 businessType+categoryId 缓存类目，优惠券扩展查询保留。 | `domains/finance/knowledge/architecture/code-context/jd-sep.md`<br>`applications/ware-stock/knowledge/business-rules.md` | `49be2b9053` | 已写入；ID/commit/file:line 已核对 |
| B-JD-08 | jd-sep | 所有业务组和 ERP 订单类型默认传 canLocateQqdSite=0；can.locate.qqd.site.enable=false 可停止构建该入参。 | `domains/finance/knowledge/architecture/code-context/jd-sep.md`<br>`applications/exchange/knowledge/common-risks.md` | `87dda5e046`、`e2c8248fb7` | 已写入；ID/commit/file:line 已核对 |
| B-JD-09 | jd-sep | 批内按 activityId+wareBusinessId+yn 留最后一条；重试10次、NOOP不重复写；版本冲突告警后视为成功，商品不存在跳过。 | `domains/finance/knowledge/architecture/code-context/jd-sep.md`<br>`applications/ware-stock/knowledge/common-risks.md` | `68e850b9a5` | 已写入；ID/commit/file:line 已核对 |
| B-FIN-01 | fin-point-mall | shop-api 新增积压查询、单事务/单库/动态分片/全库恢复；跨库并发归并，默认及最大50，支持事务类型、兑换单、积压分钟和游标。 | `domains/finance/knowledge/architecture/code-context/fin-point-mall.md`<br>`applications/exchange/knowledge/responsibilities.md` | `b097c0762`、`8bcb5da98` | 已写入；ID/commit/file:line 已核对 |
| B-FIN-02 | fin-point-mall | 三层策略路由当前只支持取消中白条券的 CancelRightsAction，把订单取消中改成功、Saga uic 改 A；其他类型、节点和商品跳过。 | `domains/finance/knowledge/architecture/code-context/fin-point-mall.md`<br>`applications/exchange/knowledge/business-rules.md` | `bd614efd2`、`070572277` | 已写入；ID/commit/file:line 已核对 |
| B-FIN-03 | fin-point-mall | DongJob 按调度分片扫描，只扫 cancel_exchange，重试次数严格大于配置才恢复；阈值走 DUCC，缺重试配置时不选事务。 | `domains/finance/knowledge/architecture/code-context/fin-point-mall.md`<br>`applications/exchange/knowledge/common-risks.md` | `60af12825`、`99eb42714` | 已写入；ID/commit/file:line 已核对 |
| B-FIN-04 | fin-point-mall | 同时排除兑换失败/已回滚及积分已回滚/无需回滚，避免终态订单重复进入取消链。 | `domains/finance/knowledge/architecture/code-context/fin-point-mall.md`<br>`applications/exchange/knowledge/business-rules.md` | `e31f1a2fa` | 已写入；ID/commit/file:line 已核对 |
| B-FIN-05 | fin-point-mall | 营销风控和 RCS 显式跳过并告警，设备字段不填；eid 为空也告警，仍是放行而非新增拦截。 | `domains/finance/knowledge/architecture/code-context/fin-point-mall.md`<br>`applications/exchange/knowledge/business-rules.md` | `ae9f30000`、`fc374f31b` | 已写入；ID/commit/file:line 已核对 |
| B-FIN-06 | fin-point-mall | 双空默认近三个月；只有一端时向另一端补三个月窗口，再执行 created range。 | `domains/finance/knowledge/architecture/code-context/fin-point-mall.md`<br>`applications/exchange/knowledge/responsibilities.md` | `f402bc85a` | 已写入；ID/commit/file:line 已核对 |
| B-FIN-07 | fin-point-mall | 与 jd-sep 同样默认传 canLocateQqdSite=0，覆盖所有业务组和订单类型；同名 DUCC 可关闭。 | `domains/finance/knowledge/architecture/code-context/fin-point-mall.md`<br>`applications/exchange/knowledge/common-risks.md` | `a2eed26e6` | 已写入；ID/commit/file:line 已核对 |
| B-FIN-08 | fin-point-mall | 恢复为兑换单标识加 _BACK，与扣减时兑换单标识形成追踪对应；Saga 回滚顺序不变。 | `domains/finance/knowledge/architecture/code-context/fin-point-mall.md`<br>`applications/point-pay/knowledge/business-rules.md` | `657e912e9` | 已写入；ID/commit/file:line 已核对 |
| B-JF-01 | jifen-soa | 增加申请人/审批人/审批日志及申请、续期、注销场景；状态为 VALID/CANCELLED/INVALID，补到期日、审批部门和 APPLY/APPROVAL。 | `domains/finance/knowledge/architecture/code-context/jifen-soa.md` | `4e85b35e`、`550d01bb`、`3df0c8af` | 已写入；ID/commit/file:line 已核对 |
| B-JF-02 | jifen-soa | 增加 activityId、延期前结束时间和起止时间；日志新增 POOL_EXTENSION=36。 | `domains/finance/knowledge/architecture/code-context/jifen-soa.md` | `32bbfd82`、`1938a773` | 已写入；ID/commit/file:line 已核对 |
| B-JF-03 | jifen-soa | 新增屏蔽用豆/退豆日志模型，含 shieldType、审批状态、扩展表单和 APPLY/APPROVAL。 | `domains/finance/knowledge/architecture/code-context/jifen-soa.md` | `98562722`、`3df0c8af` | 已写入；ID/commit/file:line 已核对 |
| B-JF-04 | jifen-soa | 新增 ErpDept 三级部门串；超50字依次降为二三级、三级、null；部门查询为空不阻断创建，ERP 解析补三/四级字段。 | `domains/finance/knowledge/architecture/code-context/jifen-soa.md`<br>`domains/finance/knowledge/architecture/code-context/index.md` | `badbb407`、`34af6368` | 已写入；ID/commit/file:line 已核对 |
| B-JF-05 | jifen-soa | 返回不触发结果并告警，不再读取空规则时间。 | `domains/finance/knowledge/architecture/code-context/jifen-soa.md` | `addf1df8` | 已写入；ID/commit/file:line 已核对 |
| B-ERP-01 | jingbean_erp | ModifyBusinessAccountsReq 新增 erpDept；创建插入 ErpDept、修改按非空更新，service 全链路透传。 | `domains/finance/knowledge/architecture/code-context/jingbean_erp.md`<br>`domains/finance/knowledge/architecture/code-context/jifen-soa.md`<br>`domains/finance/knowledge/architecture/code-context/newadmin.jpos.md` | `d59bed7`、`c9294fa`、`518a089` | 已写入；ID/commit/file:line 已核对 |
| B-MKT-01 | marketingbeans | 全部改按 Java 字符不超过93；为最长 _origin/_target 后缀留7字，_BACK/_EX 也不超 varchar(100)，并补拒绝原因日志。 | `domains/finance/knowledge/architecture/code-context/marketingbeans.md`<br>`applications/point-pay/knowledge/common-risks.md` | `9b8cea578`、`10fea262e579` | 已写入；ID/commit/file:line 已核对 |
| B-NA-01 | newadmin.jpos | 新增 JoySky 申请/续期；有未完成权限申请即拒绝，申请人与审批人有效身份互斥，仅到期前一个月可续期，过期后按重新申请。 | `domains/finance/knowledge/architecture/code-context/newadmin.jpos.md` | `22868e258`、`ab1609436` | 已写入；ID/commit/file:line 已核对 |
| B-NA-02 | newadmin.jpos | 申请人可仅注销或注销并转移豆池，审批人仅注销；校验活动归属/名称、接收人非原申请人且有有效申请人权限；在途注销或已过期拒绝。 | `domains/finance/knowledge/architecture/code-context/newadmin.jpos.md`<br>`domains/finance/knowledge/architecture/code-context/jifen-soa.md` | `52cca59c1`、`35395cd7` | 已写入；ID/commit/file:line 已核对 |
| B-NA-03 | newadmin.jpos | 增加多审批部门、到期日、有效/注销/离职状态及批量导入；部门变化同步增删申请人关联，失效审批人不作为有效路由。 | `domains/finance/knowledge/architecture/code-context/newadmin.jpos.md`<br>`domains/finance/knowledge/architecture/code-context/newsoa.jpos.md` | `acf783ad1`、`783b301f`、`5cc37655` | 已写入；ID/commit/file:line 已核对 |
| B-NA-04 | newadmin.jpos | 仅进行中且非审批中活动可申请；新旧时间必填且顺序合法，新结束须晚于原结束且在未来，单次最长一年，原因必填；提交后活动转审批中。 | `domains/finance/knowledge/architecture/code-context/newadmin.jpos.md` | `5488adf32`、`b3387847` | 已写入；ID/commit/file:line 已核对 |
| B-NA-05 | newadmin.jpos | 总开关、业务类型双白名单、发放权限、活动灰度均满足才展示定向发豆，且进行中并非审批中才可用；命中活动可配置下线追加并由服务端拒绝。 | `domains/finance/knowledge/architecture/code-context/newadmin.jpos.md` | `c3ccb816`、`883ca0fc`、`9ffde462` | 已写入；ID/commit/file:line 已核对 |
| B-NA-06 | newadmin.jpos | 新增批次申请：活动绑定有效豆池且命中能力位；名单非空、默认最多30万行，逐行校验账号/豆数/单笔阈值，总数服务端重算；受理前查豆池，余额不足或查询失败拒绝。 | `domains/finance/knowledge/architecture/code-context/newadmin.jpos.md`<br>`domains/finance/knowledge/architecture/code-context/newsoa.jpos.md` | `d9bf92998`、`d933bf1d` | 已写入；ID/commit/file:line 已核对 |
| B-NA-07 | newadmin.jpos | token 原子防重10分钟且异常拒绝；活动锁内在途互斥、余额和主记录短事务；批次号 JS-yyyyMMdd-五位日序列；明细锁外分批，明细/审批失败终止批次并逻辑删明细。 | `domains/finance/knowledge/architecture/code-context/newadmin.jpos.md` | `cdad098b`、`d9bf92998`、`dac9b8ae` | 已写入；ID/commit/file:line 已核对 |
| B-NA-08 | newadmin.jpos | 新增批次/活动明细、统计、失败名单和全量导出；必须带 activityId 并校验归属，默认10/页、最大100、offset默认1万；导出500游标读取，同 PIN 多行不合并。 | `domains/finance/knowledge/architecture/code-context/newadmin.jpos.md` | `506bf734`、`6925df02`、`2798623b` | 已写入；ID/commit/file:line 已核对 |
| B-NA-09 | newadmin.jpos | 新增屏蔽用豆（三级类目/商品标识/POP店铺）和返豆（二级类目/SKU文件/订单类型+sendPayMap）JoySky 申请；原因与审批邮件附件必填，支持多附件。 | `domains/finance/knowledge/architecture/code-context/newadmin.jpos.md` | `fe09b8e1`、`fe1318f0`、`45297fb3` | 已写入；ID/commit/file:line 已核对 |
| B-NA-10 | newadmin.jpos | 主池和营销豆关联副池均同步申请人、一二级部门及 ErpDept；ErpDept 三级拼接、50字降级，任一池失败触发重试拉平。 | `domains/finance/knowledge/architecture/code-context/newadmin.jpos.md`<br>`domains/finance/knowledge/architecture/code-context/jingbean_erp.md` | `31f1b6f1`、`6efcde7e` | 已写入；ID/commit/file:line 已核对 |
| B-NA-11 | newadmin.jpos | 按拼接后 Java 字符大于100拒绝，使用下一活动 ID+PIN+备注；备注还按单字段50字节、两列合计默认100字节校验。 | `domains/finance/knowledge/architecture/code-context/newadmin.jpos.md`<br>`domains/finance/knowledge/architecture/code-context/marketingbeans.md` | `f765dd76`、`8ee831ad`、`c36358c4`、`2798623b` | 已写入；ID/commit/file:line 已核对 |
| B-NS-01 | newsoa.jpos | 拆为审批状态与审批轨迹两个 MQ listener，分发权限、延期、屏蔽和定向发豆流程；轨迹区分申请与审批记录。 | `domains/finance/knowledge/architecture/code-context/newsoa.jpos.md` | `541d3e86`、`572fdfcf` | 已写入；ID/commit/file:line 已核对 |
| B-NS-02 | newsoa.jpos | 申请、续期、注销回调按审批状态更新人员有效期、状态、审批部门和关联关系；仅审批通过执行权限落库，失败或重复消息不重复推进。 | `domains/finance/knowledge/architecture/code-context/newsoa.jpos.md` | `50a2538f`、`e2920ef1`、`fcc1de3c` | 已写入；ID/commit/file:line 已核对 |
| B-NS-03 | newsoa.jpos | 新增申请人和审批人状态扫描：在职未到期 VALID、到期 CANCELLED、离职或不存在 INVALID，审批人失效解除申请人关联；trigger ref 当前注释，另有 token 手动入口。 | `domains/finance/knowledge/architecture/code-context/newsoa.jpos.md` | `aa9cf179`、`c1ad954f`、`e1a13c07` | 已写入；ID/commit/file:line 已核对 |
| B-NS-04 | newsoa.jpos | 审批通过先调 jingbean_erp 只改豆池结束时间，再同事务更新规则和活动结束时间；ERP 失败抛出供 MQ 重试，活动更新带审批中 CAS。 | `domains/finance/knowledge/architecture/code-context/newsoa.jpos.md` | `2313a246`、`5bb2cd5f` | 已写入；ID/commit/file:line 已核对 |
| B-NS-05 | newsoa.jpos | 新增屏蔽用豆/退豆状态和轨迹日志更新，事务内校验批量行数；本增量只形成审批留痕，不形成实际拦截执行。 | `domains/finance/knowledge/architecture/code-context/newsoa.jpos.md` | `13306121`、`7a60a745` | 已写入；ID/commit/file:line 已核对 |
| B-NS-06 | newsoa.jpos | 按流程实例主库查询，通过转待执行、驳回/取消转终止；仅审批中可更新，audit_status=0 CAS 防重；随后还更新活动主表审批状态。 | `domains/finance/knowledge/architecture/code-context/newsoa.jpos.md` | `4103f027`、`84c89949`、`91f380cc` | 已写入；ID/commit/file:line 已核对 |
| B-NS-07 | newsoa.jpos | 批次锁、主库复核、活动进行中和明细数一致后 CAS 待执行到执行中，再分页生成任务；trigger 定义每分钟但配置引用注释。 | `domains/finance/knowledge/architecture/code-context/newsoa.jpos.md` | `b03bc485`、`287e4d69`、`bfd4bbf0` | 已写入；ID/commit/file:line 已核对 |
| B-NS-08 | newsoa.jpos | 批次 SN=活动+批次+PIN+可选备注；成功/REPEAT 回写成功，明确业务失败写原因，系统异常保留任务；失败重试成功可改成功并刷新批次计数。 | `domains/finance/knowledge/architecture/code-context/newsoa.jpos.md` | `0173f9cf`、`0802b8d3`、`03e8fcc3` | 已写入；ID/commit/file:line 已核对 |
| B-NS-09 | newsoa.jpos | 执行中批次按主库成功+失败数与申请数比对；不足等下轮、超出留人工，相等才 CAS 完成，重复收口返回0视为幂等；trigger 每十分钟但引用注释。 | `domains/finance/knowledge/architecture/code-context/newsoa.jpos.md` | `287e4d69`、`972862f7` | 已写入；ID/commit/file:line 已核对 |
| B-NS-10 | newsoa.jpos | 新批次有发放原因时同时作为 memo 和 userVisibleInfo，userVisible=1；无原因回退活动名，活动名最长40字。 | `domains/finance/knowledge/architecture/code-context/newsoa.jpos.md` | `a2f15a5f`、`f79b0730`、`f1af7d81` | 已写入；ID/commit/file:line 已核对 |

## 2. 前端事实逐条对账（15/15）

| ID | 仓库 | 写入要点 | 目标文件 | commit | 源码/渲染边界 |
|---|---|---|---|---|---|
| F-SHOP-01 | fed.shop-brand | Fail 行新增二次确认重试，调用 /activity/ware/inventory/job/retry，传 jobId+businessType，按 retried/status 反馈并刷新。 | `domains/finance/knowledge/architecture/frontend-context/shop-brand/_menu-and-pages.md` | `85f6e2af` | 已写入并核对 ID/commit/file:line；source_only_re_render_required |
| F-SHOP-02 | fed.shop-brand | 新增 Processing/Success/Fail 筛选；点击失败状态弹 remark，空值显示 -。 | `domains/finance/knowledge/architecture/frontend-context/shop-brand/_menu-and-pages.md` | `85f6e2af` | 已写入并核对 ID/commit/file:line；source_only_re_render_required |
| F-C-01 | jdreact-jsbundle-JDReactSEP | 改读 OrderList，订单列表跳新版由正确字段控制。 | `domains/finance/knowledge/architecture/frontend-context/jdreact-client/goods-list.md` | `bd52d26` | 已写入并核对 ID/commit/file:line；source_only_re_render_required |
| F-C-02 | jdreact-jsbundle-JDReactSEP | 读取 OrderDetail 并传提单组件，与 Settlement 切量并列。 | `domains/finance/knowledge/architecture/frontend-context/jdreact-client/product-detail.md` | `77b2ea6` | 已写入并核对 ID/commit/file:line；source_only_re_render_required |
| F-C-03 | jdreact-jsbundle-JDReactSEP | needReinForce=true，提单生成 h5st；保留 scval=businessType。 | `domains/finance/knowledge/architecture/frontend-context/jdreact-client/index.md`<br>`domains/finance/knowledge/architecture/frontend-context/jdreact-client/product-detail.md`<br>`domains/finance/knowledge/architecture/frontend-context/jdreact-client/settlement.md` | `878bc54` | 已写入并核对 ID/commit/file:line；source_only_runtime_gateway_unverified |
| F-C-04 | jdreact-jsbundle-JDReactSEP | 同步写 localStorage；读取优先 localStorage，缺失回退 3AB9D23F7A4B3CSS 再回退原 cookie；表单 URL 参数也补 x-api-eid-token。 | `domains/finance/knowledge/architecture/frontend-context/jdreact-client/index.md`<br>`domains/finance/knowledge/architecture/frontend-context/jdreact-client/product-detail.md`<br>`domains/finance/knowledge/architecture/frontend-context/jdreact-client/settlement.md` | `664bee5`、`f2d6644`、`4c59e8f` | 已写入并核对 ID/commit/file:line；source_only_runtime_gateway_unverified |
| F-C-05 | jdreact-jsbundle-JDReactSEP | SepSettlement 读取并 decode returnUrl，提单成功点兑换更多优先回跳；不扩展为所有商详入口。 | `domains/finance/knowledge/architecture/frontend-context/jdreact-client/settlement.md`<br>`domains/finance/knowledge/architecture/frontend-context/jdreact-client/product-detail.md` | `965912e` | 已写入并核对 ID/commit/file:line；source_only_re_render_required |
| F-C-06 | jdreact-jsbundle-JDReactSEP | returnUrl 优先；补 exchangeScore/linePrice/categoryId/provinceId/cityId/orderId/skuId/exchangeId/exchangeTime，已有同名参数不覆盖；无 returnUrl 的 PLUS 成功页也补齐。 | `domains/finance/knowledge/architecture/frontend-context/jdreact-client/settlement.md` | `0639686` | 已写入并核对 ID/commit/file:line；source_only_re_render_required |
| F-C-07 | jdreact-jsbundle-JDReactSEP | SGM Web 4.3.1；生成 bundle 同步变化但不作为独立业务事实。 | `domains/finance/knowledge/architecture/frontend-context/index.md` | `2e577ef` | 已写入并核对 ID/commit/file:line；source_only |
| F-MAN-01 | sep-man-fe | 新增 /system/sagaTransaction 积压Saga事务查询；接 /exchangeOrder/recovery/transactions/page 和 /transaction?txId=...。 | `domains/finance/knowledge/architecture/frontend-context/man-fe/index.md`<br>`domains/finance/knowledge/architecture/frontend-context/man-fe/saga-transaction.md` | `4ed9596`、`c34875b` | 已写入并核对 ID/commit/file:line；source_only_re_render_required |
| F-MAN-02 | sep-man-fe | 支持兑换单/类型/积压时长筛选，展示事务/兑换单/状态/模式/分片/时间/重试；游标仅下一页，单条处理二次确认后刷新。 | `domains/finance/knowledge/architecture/frontend-context/man-fe/saga-transaction.md` | `c34875b`、`59a1f6a` | 已写入并核对 ID/commit/file:line；source_only_re_render_required |
| F-MAN-03 | sep-man-fe | 改为手工输入业务组/租户编码，去中文并转 number；首次不查，详情返回恢复后查，重置只清空不查。 | `domains/finance/knowledge/architecture/frontend-context/man-fe/activity-list.md` | `9d1279b` | 已写入并核对 ID/commit/file:line；source_only_old_screenshot_historical |
| F-MAN-04 | sep-man-fe | 业务组/租户改编码输入；租户失焦才加载商品分组；首次不查、详情返回恢复、重置清空不查。 | `domains/finance/knowledge/architecture/frontend-context/man-fe/product-list.md` | `9d1279b` | 已写入并核对 ID/commit/file:line；source_only_old_screenshot_historical |
| F-MAN-05 | sep-man-fe | 仅保留 code、名称、积分通道、账户类型4项；两组兑换类型勾选保留。 | `domains/finance/knowledge/architecture/frontend-context/man-fe/business-list.md` | `9d1279b` | 已写入并核对 ID/commit/file:line；source_only_old_screenshot_historical |
| F-MAN-06 | sep-man-fe | 默认请输入，新增去中文 normalize 和 onBlur；活动/商品编码输入直接使用。 | `domains/finance/knowledge/architecture/frontend-context/man-fe/index.md`<br>`domains/finance/knowledge/architecture/frontend-context/man-fe/activity-list.md`<br>`domains/finance/knowledge/architecture/frontend-context/man-fe/product-list.md` | `9d1279b` | 已写入并核对 ID/commit/file:line；source_only |

## 3. PM 冲突逐条对账（8/8，均未裁决）

统一登记：`_meta/conflicts.md`，发现日期 2026-12-08，状态均为「待 PM 裁决（未裁决）」。关联事实档案保留了必要的 PM 指针。

| ID | 类型 | 关联仓 | 待 PM 裁决问题 | 禁止自行推断 | 关联候选 | 对账 |
|---|---|---|---|---|---|---|
| PM-01 | business_semantics_and_scope | fin-point-mall、jd-sep、sep-man-fe | 确认取消中转成功的适用前提及是否必须核验权益未取消；提交和库存同步仅可查询是本期范围还是待补。 | 不得把三种事务都写成可恢复。 | B-FIN-02、F-MAN-02 | 已登记，未裁决 |
| PM-02 | config_unit_conflict | fin-point-mall | 确认预期60分钟还是3600分钟，并补实际配置。 | 不得写成默认1小时。 | B-FIN-03 | 已登记，未裁决 |
| PM-03 | cross_repo_contract_conflict | marketingbeans、newadmin.jpos、newsoa.jpos | 确认上游100与下游93哪个是统一契约、由哪层收口，以及存量提示和重试如何处理。 | 不得自行统一成93或100。 | B-MKT-01、B-NA-11、B-NS-08 | 已登记，未裁决 |
| PM-04 | implementation_comment_conflict | newadmin.jpos、newsoa.jpos | 确认活动主表审批状态同步是否为正式要求。 | 未裁决前两端矛盾原样保留。 | B-NS-06 | 已登记，未裁决 |
| PM-05 | deployment_activation_gap | newsoa.jpos | 确认另有部署装配还是本分支尚未启用。 | 不得写已自动运行或已上线。 | B-NS-03、B-NS-07、B-NS-09 | 已登记，未裁决 |
| PM-06 | authorization_boundary | newadmin.jpos | 确认所有登录用户可发起屏蔽申请是否符合权限要求。 | 不得沿用普通后台功能权限假设。 | B-NA-09 | 已登记，未裁决 |
| PM-07 | architecture_ownership_gap | newadmin.jpos、newsoa.jpos | 补实际生效系统、接口和审批通过后的触发方。 | 不得把 newadmin/newsoa 写成拦截执行者。 | B-NA-09、B-NS-05 | 已登记，未裁决 |
| PM-08 | pending_product_copy | newadmin.jpos、newsoa.jpos | 逐条确认账号、余额、阈值和接口异常等对外文案。 | 不得把当前字面量标成已审文案。 | B-NS-10 | 已登记，未裁决 |

## 4. 新建文件与索引

| 文件 | 性质 | 对账 |
|---|---|---|
| `domains/finance/knowledge/architecture/code-context/jingbean_erp.md` | 本次新建后端档案 | B-ERP-01、B-NA-10 下游指针已写入；未写成更新既有档案；已在 `code-context/index.md` 登记 |
| `domains/finance/knowledge/architecture/frontend-context/man-fe/saga-transaction.md` | 本次新建前端页面档案 | F-MAN-01/02 已写入；仅源码事实，无伪造截图；已在 `frontend-context/index.md` 与 `man-fe/index.md` 登记 |
| `docs/knowledge-updates/2026-12-07/sepknowledge-applied.md` | 本次写入对账产物 | 本文件 |

同步更新：`code-context/index.md` 的 7 个后端变化仓基线与两层余额 ErpDept 指针；`_meta/freshness.yaml` 仅新增实际受影响目标；`_meta/kb-status.md` 更新代码/前端/三模块及旧 L0 索引状态；`_meta/evolution-log.md` 记录本轮同步。

## 5. 机器对账与校验结果

- 候选覆盖自检：**95 个事实→目标文件引用**全部含对应候选 ID、至少一个目标 commit、全部证据文件 basename + file:line；8 个 PM ID 均在 conflicts；0 error。
- `validate-capability-graph.py`：34 个能力节点，**0 hard error / 4 warning**；4 个均为既有且已标待建的前端档案（man activity/order-query、shop limit-manage/order-log-shop），未新增断链。
- 旧 L0 卡片索引：`common/hooks/build-card-index.sh` 重建成功，**1139 卡**；`--check` 与沙箱幂等通过。构建器提示 39 个目标未入旧索引的 related 指针被过滤，非本次 hard failure。
- `tests/test-card-index-consistency.sh`：25 passed / 5 failed；索引 schema、行范围、ID 唯一、幂等、漂移检测均通过，5 项失败为既有 loader/hook/writer/reviewer 接线断言。
- `tests/test-ground-check-graph.sh`：0 passed / 16 failed，均为既有 ground-check 文档/接线缺失。
- `tests/test-contradiction-detector.sh`：15 passed / 2 failed，均为既有 hooks 提示词接线断言。
- `tests/test-source-annotator-content.sh`：24 passed / 7 failed，均为既有 hook 内容断言。
- `tests/run-all.sh`：**21 suites / 19 failed**，与用户提供的本轮前基线一致；大量失败为 `sep-prd-metrics` 脚本/模块缺失，未修无关流程。
- `_meta/freshness.yaml`：YAML 解析通过；code_context 9 个显式目标、frontend_context 13 个显式目标。

## 6. 未完成与边界

- PM-01～PM-08 仍待裁决；本文件不替代裁决记录。
- 未读取实际 DUCC、线上调度、JSF 注册中心或权限配置，未据此作线上生效声明。
- 前端旧截图仅保留历史证据；受影响页面待真实重截，新 Saga 页首版渲染图待补。
- `jingbean_erp` 是本次新建增量档案，完整仓能力面、部署与线上归属仍有待补项。
