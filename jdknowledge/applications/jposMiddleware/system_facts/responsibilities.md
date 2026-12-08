# jposMiddleware responsibilities

> P2 源码重提；来源只使用 `~/jd-repos/jposMiddleware`。本文件用于 PM 判断需求是否落在本仓职责内。

## 做什么

- 作为中间层封装京豆抵扣规则、过期查询、逆向发放数量查询和活动规则 RPC。
- 适配普通豆过期查询、渠道/规则表达式查询、退豆查询等老服务。
- 在多系统间提供防腐和统一异常/缓存处理。

## 不做什么

- 不直接提供前端页面。
- 不负责兑换订单编排。
- 不作为京豆账本最终存储。

## 职责边界判断

- 若需求需要“JPOS 中间层京豆/积分适配”，优先纳入 `jposMiddleware` 影响范围。
- 若需求只涉及上游页面文案或下游账本最终落账，应继续顺调用方向定位，不把所有变更都压到 `jposMiddleware`。
- 跨仓事实以本目录 capabilities.md 的 upstream/downstream 为入口，无法从本仓源码确认的具体调用方已标 `[需确认]`。

## [TRD-批次4-jposMiddleware]

- TRD-2025-Q2-32职责：jposMiddleware负责对外SDK/门面方法升级和分批发布观察，底层MyBeanColorService实现若在jifen-soa需跨仓确认。
- TRD-2025-Q3-12职责：jposMiddleware负责流水展示口径的对外适配，隐藏规则不得改变底层账本事实。
- TRD-2025-Q3-余额汇总职责：jposMiddleware负责包装BeanQueryJsfFacade#queryUserBeanSummary入参、异常和返回。
- TRD-2025-其他-PC前后端分离职责：jposMiddleware负责PC前台与京豆核心之间的网关/JSF门面，不负责前台页面交互。
- TRD-2026-H1-6职责：jposMiddleware负责识别并替换老登录态调用方式，治理逾期风险按WQ规则提示业务方。

## [TRD-批次6-jposMiddleware]

- TRD-2026-其他京喜迁移DUCC要求pop应用接入DUCC，并在`applicationContext.xml`引入`spring-config-ducc.xml`，支持dbconfig与DUCC配置中间件随时切换；jposMiddleware职责是中间层配置承接和灰度切换，不改变底层账本规则(来源:TRD-2026-其他-京喜迁移ducc)。
- TRD-2025-Q2-25客服工作台升HTTPS涉及官方客服工作台嵌入页面从HTTP同步支持HTTPS；若JPOS中间层暴露给客服工作台的页面或接口仍为HTTP，需归为兼容治理风险，而非新增京豆业务能力(来源:TRD-2025-Q2-25-客服工作台https,业务描述未代码确认)。
- TRD-2025-Q3-1 app英文版涉及流水文案查询接口按语言标返回文案；jposMiddleware如作为门面适配层，职责是透传语言标和返回展示文案，不负责翻译任务落库(来源:TRD-2025-Q3-1-app英文版设计,业务描述未代码确认)。
