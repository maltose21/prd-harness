# 现状代码取证存档（extract/gap 判定证据）

> 需求：汪贝抵钱人群定投——C端商品列表下发人群包信息 + 前台按人群命中过滤展示 + 身份专享角标
> 取证时间：2026-10-12；分支口径：jd-sep / fin-point-mall / fed.shop-brand 均取 origin/release（业务变动主在 release）
> 作用：给 PRD 的 gap 判定与业务规则提供代码事实锚点。PRD 正文不出现类名，raw 证据只留本文件。

## GE-1 人群包兑换限制能力——后端已全量存在（复用档）

- **需求点**：商家可对活动商品配置人群包限制（人群包ID、限制策略、不可兑标题/描述），兑换提交时按人群命中拦截
- **原始证据**：
  - jd-sep `jd-sep-domain/.../enums/ExchangeRestrictionTypeEnum.java:7`：`CROWD_PACKAGE("CROWD_PACKAGE","人群包限制")` + `BLACK_WHITE_LIST`（预留未生效），注释「本期仅人群包限制生效」
  - jd-sep `jd-sep-domain/.../dto/activityWare/ExchangeRestrictionDTO.java`：5 字段——限制类型 / 人群包ID(逗号分隔) / 人群策略(ENABLE=仅人群包可兑换、DISABLE=人群包不可兑换) / 不可兑标题(≤20) / 不可兑描述(≤40)。存储于活动商品扩展信息 `ActivityWareExtInfoEnum.EXCHANGE_RESTRICTION("exchangeRestriction",...)`
  - jd-sep `jd-sep-web-soa/.../shop/ActivityWareAddHandler.java:466`、`ActivityWareUpdateHandler.java:539`：商家后台新增/修改活动商品时，开关=1 则校验人群包配置完整性（`ActivityWareExtInfoCheckUtil`：5 字段全必填、类型合法、**ID 数量 ≤10**、标题 ≤20 字、描述 ≤40 字）
  - jd-sep `jd-sep-web-soa/.../ShopHandlerUtilService.java:676`：编辑回显时从活动商品控制位读取「兑换限制」开关（`ActivityWareFlagBitEnum.EXCHANGE_RESTRICTION(8,"是否启用人群限制")`）
  - jd-sep `jd-sep-paas-core/.../ExchangeWareStandardServiceImpl.java:520-556`（老链路兑换校验）：开关关/全局开关关→跳过；类型=人群包→拆 ID 列表→调经海路人群包校验（`PinGroupCheckServiceImpl` → `GroupCheckJsfService.checkPinInGroups`，注释含 joyspace 文档链接）→ 校验接口异常或返回空 → **直接拦截**（错误码=兑换限制校验失败，文案=运营配置的「不可兑标题+不可兑描述」拼接）；ENABLE 且未命中 → 拦截；DISABLE 且命中 → 拦截
  - jd-sep `jd-sep-domain/.../config/SepConfig.java:3073`：全局人群包校验开关 `checkPinGroupSwitch`（默认 true）
  - fin-point-mall `fin-pointmall-domain/.../UserCheckHandler.java:127-146`（新链路兑换提交校验，16 步前置校验链中用户校验环节）：与老链路同构——同枚举同策略、同「异常即拦截」、同经海路网关 `PinGroupCheckGateWayImpl`
  - fin-point-mall `fin-pointmall-infra-impl/.../DuccConfiguration.java:478`：新链路独立全局开关（默认 true）
- **业务翻译**：人群包兑换限制的「配置 + 兑换拦截」后端能力在两代架构均已上线可用。运营配置人群包ID 与不可兑文案后，未命中用户兑换时会被拦截并看到配置文案。
- **覆盖判断**：完全覆盖（配置面 + 拦截面）→ **复用**，无需新开发。

## GE-2 租户级开通开关——man 端已存在（配置档）

- **需求点**：会议结论「后台按店铺配的功能可以开」——按租户（店铺）开通人群包限制能力
- **原始证据**：
  - jd-sep `jd-sep-web-man/.../BusinessOrderConfigController.java`：运营后台「商户订单配置」增/查接口，按租户(businessType) 维护
  - jd-sep `jd-sep-domain/.../po/BusinessOrderConfig.java:90` + `BusinessOrderConfigVo.java:91`：字段注释「兑换限制类型（租户级配置）：CROWD_PACKAGE, BLACK_WHITE_LIST」
  - fed.shop-brand `src/views/sepActivityManage/activityShopManage/index.vue:1001-1009`：商家侧活动商品编辑弹窗**按 `businessOrderConfigDtoList[0].exchangeRestrictionType` 是否含 CROWD_PACKAGE 决定是否渲染人群包限制区块**；`:1714` 租户未开通时提交参数直接删除该字段
- **业务翻译**：租户开通=运营后台商户配置里设「兑换限制类型」含人群包限制；商家后台配置界面随之出现/隐藏。汪贝店铺当前未见此配置（会议确认「没看到人群包限制开关，需加白名单，下周二评」）——**配置动作即可，无需开发**。
- **覆盖判断**：只需配置（man 端给汪贝租户开通）→ **配置**。

## GE-3 shop 前端配置界面——已存在（复用档）

- **需求点**：商家在活动商品管理页配置人群包限制
- **原始证据**：fed.shop-brand `activityShopManage/index.vue:609-650`：人群包限制开关(el-switch)→人群包id输入(placeholder 提示逗号分隔，**行内注释「为保证性能，建议输入人群包id不超过5个」**)→兑换限制单选(仅人群包可兑换/人群包用户不可兑换)→不可兑标题(≤20)→不可兑描述(≤40)。营销活动类型(isNormalAcivity===6)不展示。提交时 extInfo 挂 exchangeRestriction 键。
- **业务翻译**：商家侧配置 UI 完整存在（含开关、ID、策略、两条文案），前端提示文案写着「建议不超过 5 个」（性能建议语，非硬校验；后端硬校验为 ≤10）。
- **覆盖判断**：完全覆盖 → **复用**。**矛盾点**：大商超 PRD 原稿写「人群包id数量上限：5个」——与后端硬校验 ≤10 不一致；真实口径=后端≤10、前端建议语 5。PRD 按「上限 10、建议 5」写，原稿的 5 为建议值被误写为上限。

## GE-4 C端商品列表接口无人群包字段——gap 实锤（要改底层档）

- **需求点**：C端商品列表接口下发人群包ID/限制类型/不可兑标题/不可兑描述，前台据此过滤展示+打角标
- **原始证据**：
  - jd-sep `jd-sep-api/.../result/po/ActivityWare.java`（C端列表/详情返回对象，40+ 字段全清单核对）：有库存/积分价/限购次数/会员等级/生日兑换/免费邮等，**无 extInfo、无 crowdPackageIds、无 crowdPolicyType、无 nonExchangeTitle、无 nonExchangeDesc、无兑换限制开关位**
  - jd-sep `jd-sep-web-soa/.../api/QueryActivityWareByActivityIdHandler.java` + `QueryActivityWareByIdsHandler.java` + 基类 `AbstractCommonSepApiService.copyProperties`（:170-255）：C端列表组装逻辑逐行核对，未从活动商品扩展信息透出任何人群包字段
  - jd-sep `jd-sep-web-soa/.../api/NewBatchQueryExchangeLimitHandler.java`（兑换限制批量查询接口）：返回仅限购次数类字段（当前/最大兑换次数、活动级计数），**不含人群包命中判定**
  - 会议佐证（慧记 00:09-00:19）：周强确认「人群包限制这套目前接口上没有」「这个接口列表没有兑换限制，要从另外一个接口」；崔兆明「目前没有了，这个估计得改造，现在这套都没有」
- **业务翻译**：现状 C 端只能拿到「商品+价格+库存+限购」，拿不到「这个商品限哪些人群、不可兑文案」。前台想过滤+打角标，接口必须新增下发。**会议 6 个待办里「新增人群包字段接口」即此 gap，为唯一实质开发点。**
- **覆盖判断**：不覆盖（缺：列表/详情出参的人群包信息透出）→ **要改底层**（出参扩展 + 缓存结构调整）。
- **排期事实**（慧记）：崔兆明「最快 10 月 29 号，大促封版可能插不进，大概率开门红之后发版，10月27日版本可能上不了」。

## GE-5 前台过滤+角标为 C 端集成侧工作（积分商城边界外）

- **需求点**：前台（大商超 feed 组件）拿人群包ID→调经海路判命中→命中展示/未命中过滤→角标文案展示
- **原始证据**：慧记 00:07:16/00:17:00：吴茂林「前台拿用户PIN+人群包ID去经海路判断是否命中，返回是/否即可，前台不存人群包」；孙叙社「会有开关控制，最兜底不过滤也能看到标签，点进去跟兑换详情页一致」；崔兆明「如果业务配了两个ID，两个ID去查」「建议设计一下文案」。CMS 水滴后台配置（Tab名/图标/素材ID 116901）也全在大商超侧系统。
- **业务翻译**：命中判定、feed 过滤、角标渲染、CMS 配置均为大商超前台侧工作；积分商城职责=把配置好的字段**如实下发**。兑换提交时的人群拦截积分商城已实现（GE-1），不动。
- **覆盖判断**：积分商城残余职责=接口下发；其余显式不做（PRD 用显式不做声明块）。

## 补充取证：经海路人群包校验细节（PinGroupCheckServiceImpl）

- 调用形态：JSF 接口「按 pin 批量查多个群组」，返回 Map<群组id, true/false>；实现取「任一群组命中即 true」
- 异常语义：RPC 失败/返回空 → 返回 null → 兑换校验将其当「校验失败」**拦截**（fail-closed，防误放）；PRD 中「无法判断→拦截」的现状口径源于此。前台若复用同语义，兜底策略（无法判断→不展示）与现状一致。
