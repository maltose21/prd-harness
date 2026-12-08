# jpos-board-frontend 职责边界（京豆数据看板前端）

> 单应用真实系统事实层。来源：docs/training/arch-analysis/15-jpos_board_frontend.md。
> 本应用为"代码真相"，保留代码级标识符（JS 文件/HTML 页面/接口路径）作 file:line 证据。
> ⚠️ 本仓为纯前端展示层：所有"业务规则"是前端展示/校验口径，**不等于后端真实计算逻辑**（真值在 jpos-board，本仓不含）。

## 一句话定位

京豆数据看板的纯前端展示层（Maven WAR 包，无 Java 后端代码）：为运营人员提供京豆收发实时监控、历史趋势、活动状态预警、用户持有/活跃/收发分层统计等可视化看板与明细报表，按「全量/普通」两级权限差异化展示，所有数据经 HTTP 调用 jpos-board 获取。[arch-analysis §1；pom.xml:6 packaging=war 无 Java 源码]

## Source of Truth

| 维度 | SoT 归属 | 来源 |
|------|---------|------|
| 看板前端展示口径（分档标签 / 异常状态文案 / 排序维度映射） | jpos-board-frontend | index.js / index_base.js / *.html |
| 前端校验规则（日期范围上限 / PIN 批量上限 / 下载条数上限） | jpos-board-frontend | index.js, table.js, forupload.js |
| 运营看板页面与导航权限差异化呈现规则 | jpos-board-frontend | main.js:30-168 |
| 看板数据真值（发收豆量、活跃天数、90%/3天/10次阈值、分档判定计算） | **jpos-board（本仓不含）** | arch-analysis §6,§9 |
| 京豆账务 / 余额 / 活动规则真值 | jifen-soa / marketingbeans / 活动域（非本仓） | arch-analysis §10 |

> 注：本仓是看板「展示层」的 SoT——分档标签怎么切、异常文案怎么写、前端校验上限是多少，以本仓代码为准；但**数值本身、阈值判定、分档边界的真实计算**全在 jpos-board，本仓只渲染文案与档位标签。Core 真值须以 jpos-board 为准。

## 做什么（职责清单）

- **权限框架与导航**：进入任意页面先取登录用户与权限（getUserInfo），按 auth 渲染左侧导航；全量权限见全部菜单，普通权限仅见「基础数据/京豆明细/活动明细」。[main.js:60-168，BR-BDF-01]
- **今日实时数据概览**：今日发豆量/回收豆量，T+0 每 30 秒轮询刷新。[index.js:10,479-492，BR-BDF-06]
- **本年度数据汇总**：发豆/回收豆量、领豆/花豆 UV 年度合计（仅全量权限）。[index.js:558-571，BR-BDF-28]
- **历史趋势折线图**：京豆量/UV 两维度，昨日/近7日/近30日/自定义范围。[index.js:576-588；index_base.js:136-216]
- **业务类型 TOP10 占比**：按一/二级业务类型，4 排序维度，含「其他」兜底行。[index.js:804-814,742-800，BR-BDF-14]
- **事业部 TOP5 占比**（饼图+表，仅全量权限）。[index.js:819-831，BR-BDF-15]
- **活动状态预警**：临近阈值/临近过期/不活跃三类异常活动数量。[index.js:496-519，BR-BDF-12]
- **活动信息基础监控**：生效中（总数/订单/接口/定向）+ 审批（中/通过/驳回/临期未审批）共 8 指标。[index.js:524-553，BR-BDF-13]
- **活动收发豆区间占比**：发豆 8 档/回收豆 5 档阶梯 + 7 天趋势（仅全量权限）。[index.js:595-656，BR-BDF-18]
- **用户持有京豆分层**：15 档持豆阶梯 + 7 天趋势。[index.js:836-895，BR-BDF-16]
- **用户活跃度分层**：5 档活跃等级（按最后活跃距今天数）。[index.js:900-937，BR-BDF-17]
- **用户领花豆区间占比**：领豆 8 档/花豆 9 档。[index.js:663-735，BR-BDF-19]
- **用户京豆流水查询**：按活动编号 + 用户 PIN（支持 Excel 批量上传，≤50 个）。[userJingBean.html:118-137；forupload.js:36-145，BR-BDF-20/21]
- **持豆万元以上用户明细**：按 PLUS 属性/京享值/持豆范围筛选。[userBeansDetail.html:32-105，BR-BDF-23]
- **明细报表**：活动明细（豆池/活动维度多指标多维筛选）、京豆明细（日发/回收豆、领/花豆 UV、人均、用户比）。[activity.html / history.html]
- **通用报表能力**：查询/排序/分页/合计/下载（含 1000 条下载上限）。[table.js:166-657，BR-BDF-22]

## 不做什么（边界）

- 不做任何京豆账务计算、余额扣减、发放/消费/过期落账（全在 jifen-soa / marketingbeans）
- 不做看板数值的真实计算与阈值判定（发收豆量、活跃天数、90%/3天/10次等真值均在 jpos-board）
- 不做活动规则配置/管理（属活动域 newadmin.jpos.jd.com，本仓仅超链接跳转）
- 不做用户认证（委托 SSO ssa.jd.com）、不做运营平台入口（dms.jd.com）
- 无数据库表、无 JSF/MQ/RPC（全部为浏览器侧 HTTP）

## 在组织中的位置

- **上游（谁调我）**：运营人员浏览器，经运营平台 dms.jd.com 入口进入本前端页面。[web.xml:50-52 welcome-file=html/index.html]
- **下游（我调谁）**：
  - **jpos-board**（board.jpos.jd.com）：全部看板数据接口，jQuery ajax HTTP GET/POST，withCredentials 携带 Cookie。[main.js:1-9]
  - **SSO 统一登录**（ssa.jd.com）：登录异常时 302 跳转。[main.js:101-106]
  - **运营平台**（dms.jd.com）：无权限时返回首页链接跳转。[noauth.html:27；main.js:104]
  - **活动管理后台**（newadmin.jpos.jd.com，activity 域）：活动明细中活动名称超链接跳转活动详情（仅跳转，非依赖调用）。[activity.html:166-173]

## 关联知识

- 接口契约 → api.md
- 事件契约 → events.md（本仓无 MQ）
- 数据模型与枚举 → data-model.md（本仓无库表，仅接口数据契约）
- 历史风险 → common-risks.md
- 业务规则（权威）→ business-rules.md
- 产品认知 → product-cognition.md
- 跨应用关系 → ../_overview.md
