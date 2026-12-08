# jpos-board-frontend 代码知识索引（京豆数据看板前端）

> 新建2026-06-26 [from:代码 jpos-board-frontend @ master]
> 本地路径：`~/jd-repos/jpos-board-frontend`（codegraph 已索引 `.codegraph/codegraph.db`，但本仓为纯前端，价值有限）
> 仓库：`com.jd.jpos:jpos-board-frontend`（war 包）｜ 分支：业务在 `master`（== `dev_20240516`，最新提交 2024-05-16；**无 origin/release**，master 即最新代码）；其余分支均更旧：dev_20230629=2024-03、dev-fix-log-on=2022、bamboo=2021、dev/two/three/test/secondPhase=2018-2019 [from:代码]
> 系统归属：[arch:jpos-board-frontend]（京豆运营/看板 生态，前端展示层）

---

## 一句话定位

[arch:jpos-board-frontend] 是**京豆数据看板（board.jpos.jd.com）的纯静态前端**：用 jQuery + ECharts 把京豆的**发豆 / 回收（花豆）、活动、用户阶梯**等运营统计，按「事业部 × 业务品类 × 活动」维度可视化成图表 + 明细表 + Excel 导出。**本仓无任何后端逻辑**，所有数据靠跨域 Ajax 调后端 [arch:jpos-board]（数据看板后端，本仓未含）取数。[from:代码]

> ⚠️ 虽打成 `war`，但 `web.xml` 只映射 default servlet 处理 `*.js/*.css/*.html/*.png` 等静态资源，**无 servlet、无 Java 文件（`find -name *.java` = 0）、无 Mapper/JSF/MQ/定时任务** → 它只是静态资源容器，真正的查询/库表/取数全在后端 jpos-board。[from:代码]

## 工程结构（极简，无构建）

| 项 | 内容 | 溯源 |
|------|------|------|
| 打包 | Maven `war`，`finalName=jpos-board-frontend`，无任何依赖、无 npm/构建链 | [from:代码 pom.xml] |
| 技术栈 | 原生 jQuery + `echarts.js`(图表) + `laydate.js`(日期) + `jquery.mCustomScrollbar`(滚动) + `jquery.cookie`，无框架无打包器 | [from:代码 javascripts/] |
| 目录 | `src/main/webapp/{html, javascripts, stylesheets, img}` 全静态资源 | [from:代码] |
| 后端域名 | `var serviceDomain = "http://board.jpos.jd.com"`（全局 Ajax `withCredentials:true` 跨域带 cookie）| [from:代码 main.js:2,5] |
| 鉴权 | 启动调 `/getUserInfo` 取登录人；失败跳 `noauth.html`；异常跳 SSO `ssa.jd.com/sso/login`（回 `dms.jd.com`）| [from:代码 main.js:80-110] |

## 核心能力（主要页面 = 左侧导航）

| 页面 | 导航名 | 看什么（关键列/维度） | 溯源 |
|------|--------|----------------------|------|
| index.html | 概览 | 实时数据、活动监控、年度统计、近7天发/花豆趋势、品类Top10、事业部Top5 | [from:代码 index.js] |
| history.html | 京豆明细 | 日期 / **发豆量** / **回收豆量** / 领豆UV / 花豆UV / 人均领豆 / 人均花豆 / 用户比 | [from:代码 history.html] |
| activity.html | 活动明细 | 活动维度发/收豆统计 | [from:代码 activity.html] |
| activityIncomeExpend.html | 活动收/发豆阶梯占比 | 活动发豆/花豆阶梯分布 | [from:代码] |
| userActive.html | 用户活跃阶梯占比 | 用户活跃度阶梯 | [from:代码] |
| userHold.html | 用户京豆持有阶梯占比 | 用户持豆量阶梯 | [from:代码] |
| userIncomeExpend.html | 用户领/花豆阶梯占比 | 用户领豆/花豆阶梯 | [from:代码] |
| userJingBean.html | 用户京豆流水 | 日期/活动ID/活动名/一二级事业部/申请人/用户账号/类型(花·领豆)/豆量；支持上传 pin 批量查 | [from:代码 userJingBean.html, forupload.js] |
| userBeansDetail.html | 持豆超过1万以上用户 | 大额持豆用户明细 | [from:代码 userBeansDetail.html] |

> ⚠️ **口径是「平台视角」**：列名 `expendSum=发豆量`（平台发出/用户领取）、`incomeSum=回收豆量`（平台回收/用户花费）—— 与积分商城**用户视角**（用户领=收入、用户花=支出）相反。引用看板数据时务必对齐口径。[from:代码 history.html 列定义]

## 对外接口（前端 → 后端 jpos-board，serviceDomain=board.jpos.jd.com）

> 这些不是本仓提供的接口，而是本仓**消费**的后端 HTTP 接口；可反推 jpos-board 后端契约。[from:代码]

| 模块 | 接口（相对 serviceDomain） | 用途 |
|------|----------------------------|------|
| 鉴权 | `/getUserInfo` | 取登录人/权限/事业部 |
| 京豆明细 | `/jingBeanBusiness/{queryByPage, querySum, excel, queryTop10ByBizCategoryId, queryTop5ByDeptId}` | 发/回收豆汇总+Top榜 |
| 活动 | `/activityStatus/{queryByPage, querySum, excel, queryActivityStatusNum}`、`/activity/monitor` | 活动统计+监控 |
| 活动收支 | `/activityIncomeExpendStat/{queryByPage, query7Days, excelExpend, excelIncome}` | 活动发/花豆阶梯 |
| 用户阶梯 | `/userActiveRatioNew/*`、`/userHoldRatioNew/*`、`/userIncomeExpenditureStat/*`（含 `/query7Days`,`/excel*`）| 活跃/持有/领花豆阶梯占比 |
| 用户流水 | `/userJingBean/{queryByPage, excel, uploadPin}` | 单用户流水 + **上传 pin 批量查** |
| 大额持豆 | `/userBeansDetail/{queryByPage, excel}` | 持豆>1万用户 |
| 概览 | `/realtime`、`/yearData/queryYearDataStat` | 实时/年度大盘 |
| 维度下拉 | `/dept/{queryFirstDeptList...queryfourthDeptList}`、`/bizCategory/{queryFirstCategory, querySecondCategory}` | 事业部/业务品类四级联动筛选 |

## 下游依赖

| 依赖 | 关系 | 溯源 |
|------|------|------|
| [arch:jpos-board] 数据看板后端 | **唯一数据来源**，全部 Ajax 取数（board.jpos.jd.com）。本仓未含其代码，库表/MQ/取数逻辑需查 jpos-board 仓 | [from:代码 main.js] |
| 京东 SSO（ssa.jd.com / dms.jd.com） | 登录/单点鉴权 | [from:代码 main.js:104] |
| 无数据库 / 无 MQ / 无 JSF | 纯前端，不持有任何状态 | [from:代码] |

## 与积分商城 / 京豆中台的关系

- **它是京豆生态的「运营 BI 展示层」**，不是发放方也不是账本：把京豆的**发豆（发放）/ 回收（花豆）流水**按「**活动 × 事业部 × 业务品类**」聚合可视化。数据上游是后端 jpos-board，最终源头应为京豆中台流水（待后端确认）。[from:代码]
- **对积分商城的价值**：看板的维度模型揭示了「京豆发放来源」的运营归因口径 —— 每笔发豆都挂在**活动ID + 申请人 + 一/二级事业部 + 业务品类**上（见 userJingBean 列）。积分商城兑换扣减落到京豆后，若要回答"豆从哪个活动/部门发出"，这套维度即是运营侧答案。index.js 内嵌的样例数据还枚举了真实**业务品类口径**：购物返利、购物送京豆-自营/POP、订单取消京豆退还、营销活动类、客服售后发放、评价奖励等 —— 对应本批建档的 admin.shoppingbeans（购物返豆）/ marketingbeans（营销返豆）/ pop-bean（POP京豆）等发放方 [from:代码 index.js:806 样例数据，⚠️仅前端注释样例非实时取数]。
- **与积分商城无直接代码调用**：积分商城（jd-sep / fin-point-mall）不调本前端；二者仅通过京豆中台流水在数据层间接相关。

## 本地路径 & codegraph

- 本地：`~/jd-repos/jpos-board-frontend`
- codegraph：`.codegraph/codegraph.db` 已建，但纯前端 JS/HTML，结构化查询价值低；取数契约直接看 `src/main/webapp/html/*.html` 底部 `serviceDomain + "/..."` 与 `javascripts/index.js`、`main.js`、`selectNew.js`、`forupload.js`。

## ⚠️ 待补

- **后端 jpos-board 未分析**：所有库表、取数 SQL、MQ、统计口径计算、数据是否直连京豆中台流水（jingbean-core / jingbean-data-work），均在后端仓 —— 本前端无从证实。⚠️[待补：另建 jpos-board 后端档]
- `board.jpos.jd.com` 数据的真实源头（是否 == jingbean-core 交易流水 / jpos-board 自有统计库）⚠️[待补：后端确认]
- 「发豆/回收」是否含积分商城兑换产生的京豆流水、能否按来源系统区分 ⚠️[待补：后端确认]
