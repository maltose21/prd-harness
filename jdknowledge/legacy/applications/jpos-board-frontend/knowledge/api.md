# jpos-board-frontend 接口契约（api）

> 单应用真实接口事实层。来源：arch-analysis §3,§7,§8。
> 本仓为纯前端：无对外 Service，「入口」指页面 + 页面内的数据拉取脚本；「跨系统接口」指本前端调 jpos-board 的 HTTP 端点（jQuery ajax，withCredentials 携带 Cookie，服务域 board.jpos.jd.com）。
> 接口路径/字段名为后端契约证据，PRD 输出中不出现。

## 页面入口（10 个 HTML + 业务 JS）

| 页面 | 职责 | 关联脚本 | 关联规则 |
|------|------|---------|---------|
| index.html | 数据概览首页（welcome-file，实时/年度/趋势/TOP/活动/分层） | index.js, index_base.js, main.js | BR-BDF-06/07/28/30 |
| history.html | 京豆明细报表（日发/回收豆、领花 UV、人均、用户比） | table.js | BR-BDF-04 |
| activity.html | 活动明细报表（豆池/活动维度多指标多维筛选） | table.js | BR-BDF-26/29 |
| activityIncomeExpend.html | 活动收发豆区间占比明细 | table.js, index_base.js | BR-BDF-18 |
| userActive.html | 用户活跃度分层（5 档） | table.js | BR-BDF-17 |
| userHold.html | 用户持有京豆分层（15 档） | table.js | BR-BDF-16 |
| userIncomeExpend.html | 用户领花豆区间占比 | table.js | BR-BDF-19 |
| userJingBean.html | 用户京豆流水查询（活动编号 + PIN，支持 Excel 批量） | forupload.js | BR-BDF-20/21/31 |
| userBeansDetail.html | 持豆万元以上用户明细（PLUS/京享值/持豆范围筛选） | userBeansDetailTable.js | BR-BDF-23/32 |
| noauth.html | 无权限提示页（返回运营平台按钮） | — | BR-BDF-02 |

> 业务 JS 分工：main.js=框架/导航/权限；index.js=概览页数据拉取；index_base.js=图表构建/分档定义；table.js=通用表格/查询/分页/下载；forupload.js=PIN 批量上传；userBeansDetailTable.js=万元用户明细表格。indexEntry.js 为 RequireJS demo，未被任何页面引用。[arch-analysis §2]

## 主流程调用链

### 进入看板（权限初始化）

```
浏览器进入任意页面（经 dms.jd.com 运营平台入口）
  → main.js 调 GET /getUserInfo（withCredentials 携带 Cookie）  [main.js:85]
  → 成功且有用户信息：
      取 auth（'all'=全量 / 其他=普通）+ 所属一~四级事业部
      fourthDeptId 为空 → 置 0、名称「无四级部门」  [main.js:112-117，BR-BDF-05]
      按 auth 渲染左侧导航（auth:'all' 项仅全量可见）  [main.js:30-54,139，BR-BDF-01]
  → 失败且无用户信息 → 跳 /html/noauth.html  [main.js:92-99，BR-BDF-02]
  → 请求 error（异常）→ 跳 SSO 统一登录 ssa.jd.com/sso/login（ReturnUrl 指向 dms.jd.com）  [main.js:101-106，BR-BDF-03]
```

### 概览页数据拉取（index 页）

```
index.js 初始化（默认统计区间=昨日 T-1）  [index.js:8-9,335-336]
  → 实时数据：GET /realtime，每 30 秒轮询  [index.js:480,10，BR-BDF-06]
  → 全量权限额外拉：
      GET /yearData/queryYearDataStat（年度汇总）  [index.js:559]
      GET /activityIncomeExpendStat/query7Days（活动收发区间，仅全量）  [index.js:596]
      GET /userHoldRatioNew/* /userActiveRatioNew/* /userIncomeExpenditureStat/*（用户分层）  [index.js:837,902,665]
      GET /jingBeanBusiness/queryTop5ByDeptId（事业部 TOP5，仅全量）  [index.js:820]
  → 全/普通均拉：
      GET /jingBeanBusiness/queryByPage（历史趋势）  [index.js:578]
      GET /jingBeanBusiness/queryTop10ByBizCategoryId（业务类型 TOP10）  [index.js:805]
      GET /activityStatus/queryActivityStatusNum（活动异常三态数量）  [index.js:497]
      GET /activity/monitor（活动基础监控 8 指标）  [index.js:525]
  → Tab 切换（京豆量/UV）联动重拉趋势+TOP  [index.js:15-48，BR-BDF-30]
```

### 明细报表查询（table.js 通用）

```
明细页查询（history / activity / activityIncomeExpend / userActive / userHold / userIncomeExpend）
  → 校验日期范围 ≤365 天（超出弹「日期范围超过365天。」）  [table.js:149-158，BR-BDF-10]
  → GET /{module}/queryByPage（分页查询）+ GET /{module}/querySum（合计行）
  → 下载：POST /{module}/excel（表单提交）；总记录 >1000 弹确认「只能下载前1000条记录，是否下载？」  [table.js:381-384，BR-BDF-22]
```

### 用户流水 + PIN 批量上传

```
userJingBean 页（默认不自动查询，initNoloadQuery=true）  [userJingBean.html:121-123，BR-BDF-31]
  → 手动输入活动编号 + PIN（逗号分隔，≤50 个，超出标红）  [forupload.js:136-145，BR-BDF-20]
  → 或 Excel 批量：选 .xlsx 文件 → POST /userJingBean/uploadPin（multipart，超时 60 秒）  [forupload.js:52-59，BR-BDF-21]
      上传失败/超时 → 弹「重新上传」
  → GET /userJingBean/queryByPage 查询流水；无结果提示「没有查到京豆流水信息」
```

## 核心入参出参（业务语言）

| 流程 | 核心入参 | 核心出参 |
|------|---------|---------|
| 进入看板 | 登录态 Cookie | 用户权限级别（全量/普通）、所属一~四级事业部 |
| 实时概览 | 无（当日 T+0） | 今日发豆量、回收豆量 |
| 历史/明细查询 | 统计区间（起止日期）、维度筛选（事业部/业务类型/活动状态）、排序维度、分页 | 多指标明细行 + 合计行 |
| 用户流水查询 | 活动编号 + 用户 PIN（手填 ≤50 或 Excel 批量上传） | 流水明细（日期/活动/事业部/收花类型/豆量） |
| 万元用户明细 | PLUS 属性 + 京享值区间 + 持豆范围 | 用户 PIN、PLUS 类型、京享值类型、余额 |
| 报表下载 | 当前查询条件 | 文件（前 1000 条上限） |

## 跨系统接口

接收（作为被调方）：本仓无对外接口；唯一"入口"是浏览器加载页面（welcome-file=html/index.html）。[web.xml:50-52]

发起（作为调用方）：

| 调用方(本前端) | 被调方 | 方式 | 场景 | 来源 |
|---------------|--------|------|------|------|
| main.js / index.js / table.js / forupload.js | jpos-board（board.jpos.jd.com） | HTTP GET/POST（jQuery ajax，withCredentials） | 全部看板数据拉取 / 下载 / PIN 上传 | arch-analysis §7 |
| main.js | SSO 统一登录（ssa.jd.com） | HTTP 302 跳转 | 登录异常 | main.js:104 |
| noauth.html / main.js | 运营平台（dms.jd.com） | 链接跳转 | 无权限返回首页 | noauth.html:27 |
| activity.html | 活动管理后台（newadmin.jpos.jd.com，activity 域） | 超链接跳转 | 活动名称→活动详情（仅跳转） | activity.html:166-173，BR-BDF-26 |

> 本仓**不涉及 JSF/MQ/RPC**，全部为浏览器侧 HTTP（GET 拉数 + 表单 POST 下载/上传）。[arch-analysis §7]

## 后端 HTTP 端点清单（jpos-board 契约，供后端字段对照）

| 模块 | 端点（GET 除注明外） | 来源 |
|------|---------------------|------|
| 用户/权限 | /getUserInfo | main.js:85 |
| 概览 | /realtime、/yearData/queryYearDataStat | index.js:480,559 |
| 历史/业务类型/事业部 | /jingBeanBusiness/queryByPage、/queryTop10ByBizCategoryId、/queryTop5ByDeptId、/querySum、/excel(POST) | index.js:578,805,820,357；history.html:138-140 |
| 活动状态/监控 | /activityStatus/queryActivityStatusNum、/activity/monitor、/activityStatus/queryByPage、/querySum、/excel(POST) | index.js:497,525；activity.html:148-150 |
| 活动收发占比 | /activityIncomeExpendStat/query7Days、/queryByPage、/excelExpend(POST)、/excelIncome(POST) | index.js:596；activityIncomeExpend.html:134-169 |
| 用户分层 | /userHoldRatioNew/*、/userActiveRatioNew/*、/userIncomeExpenditureStat/*（含 excelIncome/excelConsumeNum） | index.js:837,902,665 |
| 用户流水/万元用户 | /userJingBean/queryByPage、/excel(POST)、/uploadPin(multipart POST)、/userBeansDetail/queryByPage、/excel(POST) | userJingBean.html:119-120；forupload.js:52；userBeansDetail.html:95-96 |
