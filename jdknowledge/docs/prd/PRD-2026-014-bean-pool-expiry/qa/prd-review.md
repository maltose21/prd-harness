# 独立 PRD 审查

**结论：可进入评审。通用与 finance 两组审查均为 0 阻塞、0 重要问题；未完成生产联调，不能据此宣布线上已满足全部验收。**

## 独立审查执行声明

- 执行日期：2026-10-27。
- 本轮由独立 Reviewer 实际执行，不作为 Writer，不以 Writer 自报的通过状态或机器校验代替业务审查。沿用父会话模型，未指定或切换模型。
- 实际读取需求输入、提纯 v2、接地核验、草稿 v2、交付版，以及通用 Reviewer、finance 检查清单、finance Reviewer；结合此前本代理已独立核验的权威源码判断。已取得正文并完成本轮审查；此前中断的调用不计作审查完成。
- 仅写本文件，未修改 draft、final、产品代码、知识事实、memory 或项目配置；未运行 LLM 脚本。
- 辅助核查确认草稿有 8 条 Claim、14 处来源路径与行号均存在且可定位；交付版无 Claim Ledger、C001 等内部引用或来源标注。机器结果仅用于引用与格式检查，不证明业务或生产验收通过。
- 收到终版裁剪通知后，实际重新读取磁盘最新final：现为背景与范围两章，删除了与规则表重复的独立验收章。营销豆天数、起算、普通豆缺省、异常与兼容约束均仍保留；完整五条验收及8条Claim保留在draft/v2.md。按最新版本审查，结论不变。

审查对象目录：`/Users/cuizhaoming1/Documents/trae_projects/jdknowledge/docs/prd/PRD-2026-014-bean-pool-expiry`。

审查标准：
- `/Users/cuizhaoming1/Documents/trae_projects/jdknowledge/product-prd-framework/07_reviewers/common_prd_reviewer.md`
- `/Users/cuizhaoming1/Documents/trae_projects/jdknowledge/product-prd-framework/03_domain_packs/finance/07_review_checklist.md`
- `/Users/cuizhaoming1/Documents/trae_projects/jdknowledge/product-prd-framework/07_reviewers/domain_reviewers/finance_prd_reviewer.md`

## 一、通用审查

### 实际审查项

| 检查项 | 结果 | 核验判断 |
|---|---|---|
| 需求目标与受影响对象 | 通过 | 面向指定豆池信息查询接口的调用方，查营销豆有效期规则；不是活动发豆时间窗，也不是历史已发豆实际到期时间。 |
| 做与不做范围 | 通过 | 普通豆允许缺省；明确排除普通豆年度规则补齐、历史逐笔/批次查询、新有效期模式、配置/发放/过期改造及调用方页面设计。 |
| 主辅路由与职责 | 通过（结合审查包） | 提纯及上下文包记录 finance、ROUTE-FIN-003、p2-jifen-soa-001，无辅助域、无阻塞仓；能力地图主责为 jifen-soa。指定入口读取活动规则并返回天数；配置、发放与过期仅作为口径依据，不是本期改造链。未把能力地图的全部辅仓强行纳入实施范围。 |
| 已有能力与增量 | 通过 | 原查询已读取营销豆有效期天数，方案定性为复用；未虚构缺字段、另建接口或新增计算模式。生产取值是否与真实配置一致仍须联调。 |
| Claim Ledger 与来源 | 通过 | C001—C008均有来源、类型、置信度和人工确认字段；14处路径行号可定位。无 derived_claim，不适用强制推理链/反例字段检查。C005、C006、C008为 recommendation，未冒充用户确认或现状事实。 |
| 营销豆缺失与普通豆空态 | 通过 | C006将“不伪造营销豆天数、沿用既有异常契约”登记为产品建议；不是宣称当前代码对所有缺失场景已有专门异常处理。普通豆缺省不视为失败，也不解释为零天或永久有效。未要求新增错误码或新状态。 |
| 起算与日期含义 | 通过 | 草稿表述为发放记录日期增加配置天数、取对应日末；C004明确记录创建日期与23:59:59，不是查询时刻起算或连续N×24小时。活动起止时间另行排除。交付版保留同一业务含义。 |
| 异常、存量及验收 | 通过 | 营销豆取不到规则不臆测，普通豆缺省可正常返回其他信息，原输入/返回及调用兼容有验收约束；没有用“源码支持”替代生产验收。未生产联调已在草稿和接地核验中明确。 |
| PM 表达与上下稿分离 | 通过 | 正文为业务表达，源码符号在草稿来源区；最新终版剥离Claim Ledger、依据列、内部引用及重复验收章，以两章保留目标、范围与全部关键规则；完整验收在草稿。符合交付模板的极简基准，不因终版无Ledger或独立验收章判为缺来源、缺验收。 |
| 逆向、任务与资损动作 | 不适用 | 本期不写账、不退款、不强扣、不回滚、不新增任务或配置保存。不得为满足通用清单而加入这些流程、补偿或对账改造。 |

### 阻塞问题

- 无，0项。

### 重要问题

- 无，0项。

### 一般建议

- [S1] 若后续调整措辞，可把“发放记录日期”写成“发放记录创建日期”，与C004更直接对应；保持原起算规则，不引入新的业务日期字段。
- [S2] 接入验收材料记录营销豆实际配置与查询值、普通豆缺省和存量调用回归结果。若结果不符，再确定必要修正；不提前宣布必须开发，也不新增缓存刷新或同步机制。

### 可能被打回的问题

- 原接口已有天数，本次具体交付什么？答：复用现有查询、明确有效期及空值语义并完成验收；是否需要代码修正由联调结果决定。
- 营销豆取不到配置是否已经有统一异常处理？答：源码不足以证明全部缺失场景已有专门处理；这是C006产品约束，沿用原异常契约，不新增状态设计。

### 是否可进入评审

- **可进入。** 范围闭合、来源可查、建议与现状分离，且未扩大到普通豆规则、历史明细或无证据模式。建议不构成进入评审前的强制修改。

## 二、finance 专项审查

### 检查清单逐项结果

| finance检查项 | 结果 | 核验判断 |
|---|---|---|
| 范围归属（Blocker） | 通过 | 属京豆通用查询与营销豆有效期口径，finance为主域；虽名称包含“豆池”，不涉及预算审批、业务账户预算或财务同步，不应改归budget。 |
| 动作枚举（Blocker） | 通过 | 本期只复用查询及其业务说明。发放、扣减、强扣、回滚、配置保存与页面设计均不实施；提及发放仅为解释已有时间语义。 |
| 资损字段（Blocker） | 不适用 | 无写账动作，不要求新增用户、原交易、豆量、原因、幂等键或对账字段。 |
| 抵扣拆分（Blocker） | 不适用 | 无用豆、SKU、费用项、抵扣上限或分摊需求。 |
| 逆向过期（Blocker） | 不适用 | 无退款、退货、冲正或退豆，不要求补原交易与退回后有效期处理。历史发豆实际到期查询也不在范围。 |
| 异步补偿（Major） | 不适用 | 不新增消息、任务、重跑、回刷或同步链路；原查询及配置读取仍按既有机制，不承诺新实时同步能力。 |
| 后台权限（Major） | 不适用 | 不新增后台配置、授权、审核或补偿操作；原查询契约不变，不扩展后台角色及操作留痕需求。 |
| 训练样例对照（Major） | 不适用业务迁入 | 非抵扣、逆向或POP改价返豆需求；不要求把#09/#10/#15/#20的写账或任务规则加入本PRD。Golden Case只能借鉴表达和边界审查方法。 |

### finance Reviewer 补充检查

- **普通豆/营销豆分离：通过。** 营销豆返回配置天数；普通豆缺省是明确允许的查询结果，不被解释为零天、永久有效或失败。
- **有效期与活动时间分离：通过。** 沿用记录创建日期加天数后取日末，不将活动结束时间当到期时间，也不在查询时重新起算。
- **字段存在与生效状态分离：通过。** 草稿C008保留限定源码范围的证据边界，ERP扩展配置可保存不等于已参与发放；交付版没有新增固定日期、周期结束、周/月/季度/年或入参自定义规则。
- **查询数据源及上下游职责：通过。** 当前查询取活动规则中的营销豆天数；marketingbeans发放公式仅用于核对语义。未把查询展示口径当账本写入，也未把所有辅仓当本期改造对象。
- **资产源码缺口：不适用。** asset、asset-shop不参与本需求，不要求补其事实，也不虚构其能力。

### 阻塞问题

- 无，0项。

### 重要问题

- 无，0项。

### 一般建议

- [F-S1] 联调时区分“营销豆配置取不到”与“普通豆允许缺省”，分别记录结果，避免验收时把两者统一判为成功空值；不据此新增有效期模式或发放改造。

### 可能被打回的问题

- 本地代码已有营销豆天数，是否代表线上已经满足需求？答：不代表；还需确认实际服务版本、真实配置取值、普通豆缺省及存量兼容。

### 是否可进入评审

- **可进入。** finance归属、只读动作与普通/营销豆边界正确，没有资损写入或异步改造；相关写账、退款、任务条款明确不适用。

## 关键来源定位

- 用户确认：`/Users/cuizhaoming1/Documents/trae_projects/jdknowledge/docs/prd/PRD-2026-014-bean-pool-expiry/input/request.md:12-14`。
- 内部路由：`/Users/cuizhaoming1/Documents/trae_projects/jdknowledge/docs/prd/PRD-2026-014-bean-pool-expiry/extract/context-pack.yaml:4-12,62-63`；`/Users/cuizhaoming1/Documents/trae_projects/jdknowledge/capability-map/capability-index.yaml:404-448`。
- 当前查询赋值与活动日期：`/Users/cuizhaoming1/jd-repos/jifen-soa/jifen-soa-service/src/main/java/com/jd/jpos/service/jingbean/impl/JingBeanExtensionServiceImpl.java:381-401`。
- 发放日期及日末公式：`/Users/cuizhaoming1/jd-repos/marketingbeans/marketingbeans-service/src/main/java/com/jd/marketingbeans/service/impl/IncomeServiceImpl.java:557-568`；`/Users/cuizhaoming1/jd-repos/marketingbeans/marketingbeans-common/src/main/java/com/jd/marketingbeans/common/util/DateUtil.java:51-60`；`/Users/cuizhaoming1/jd-repos/marketingbeans/marketingbeans-service/src/main/java/com/jd/marketingbeans/service/impl/AbstractService.java:501-503`。
- 草稿建议与事实分类：`/Users/cuizhaoming1/Documents/trae_projects/jdknowledge/docs/prd/PRD-2026-014-bean-pool-expiry/draft/v2.md:38-46`。
- 最新交付规则：`/Users/cuizhaoming1/Documents/trae_projects/jdknowledge/docs/prd/PRD-2026-014-bean-pool-expiry/deliver/final.md:13-24`；完整验收：`/Users/cuizhaoming1/Documents/trae_projects/jdknowledge/docs/prd/PRD-2026-014-bean-pool-expiry/draft/v2.md:27-33`。
- 未生产验证边界：`/Users/cuizhaoming1/Documents/trae_projects/jdknowledge/docs/prd/PRD-2026-014-bean-pool-expiry/qa/ground-check.md:25-28`；`/Users/cuizhaoming1/Documents/trae_projects/jdknowledge/docs/prd/PRD-2026-014-bean-pool-expiry/draft/v2.md:47-50`。

## 放行边界

本报告放行的是**进入产品/研发评审**，不是生产上线或验收完成。已验证事实支撑复用营销豆按天规则查询；实际线上返回、配置一致性、普通豆空值与存量兼容仍待联调。本轮无强制修正项，不修改PRD。

会话规则要求的neat-freak此前已尝试，工具返回`Unknown skill: neat-freak`；未以此为由修改任何文档、memory或配置。
