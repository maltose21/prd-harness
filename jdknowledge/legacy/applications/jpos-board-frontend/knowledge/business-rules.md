# jpos-board-frontend 业务规则（权威正文）

> 本文件为 BR 权威副本，已逐条对源码核验（~/jd-repos/jpos-board-frontend）。锚点改用 文件.函数名（本仓为纯前端 JS，无类），去除行号（行号易腐）。BR ID 前缀 **BR-BDF-**（board domain frontend）。
> ⚠️ board 域前后端共用：后端 jpos-board 已占 **BR-BOARD-**（01..41），本前端用 **BR-BDF-**（01..40）隔离，编号空间互不重叠。
>
> ⚠️ **关键边界**：本仓所有「业务规则」均为**前端展示口径 / 校验规则 / 接口契约**，**不等于后端真实计算逻辑**。分档边界、活跃天数、90%/3天/10次等阈值的真实判定均在 jpos-board（本仓不含），前端只渲染文案与档位标签。后端真值须在 jpos-board 仓核对。

## 归属说明

- 全部 BR-BDF-01~40 → jpos-board-frontend（纯前端 WAR 工程，无 Java 源码）。
- 规则两类：**前端校验/交互规则**（日期上限/PIN 上限/下载上限/权限显隐——前端真正执行，本仓为 SoT）与**展示口径映射**（异常三态文案/分档标签——前端只贴标签，真值在后端）。下表「类型」列标注。

---

## 权限与导航（Permission）

| ID | 规则（业务语言陈述，已对代码验证） | 锚点（文件.函数） | 置信度 |
|----|------------------------------|------|--------|
| BR-BDF-01 | 权限两级制：auth=='all' 为全量权限（可见所有菜单与模块），否则为普通权限；导航项标 `auth:'all'` 者仅当 user.auth=='all' 时渲染（条件 `listNav[i].auth != 'all' || listNav[i].auth==user.auth`，纯 AND/OR 合取，非优先级栈）。普通权限仅见 基础数据/京豆明细/活动明细。 | main.js.initNavList（listNav 常量） | 高 |
| BR-BDF-02 | 无权限处置：getUserInfo 返回 success=false 且 userInfo 仍为 null 时跳转 /html/noauth.html，提示无权限并提供「返回运营平台」按钮。 | main.js.getLoginUserInfo | 高 |
| BR-BDF-03 | 登录异常处置：getUserInfo 请求 error 时跳转 SSO 统一登录 https://ssa.jd.com/sso/login，ReturnUrl 固定指向 dms.jd.com 运营平台首页。 | main.js.getLoginUserInfo | 高 |
| BR-BDF-04 | 普通权限事业部锁定：非全量用户的一~四级事业部下拉锁定为用户自身所属部门（直接渲染单 option=user.firstDeptId/fourthDeptId），不可选其他；全量用户走 initDeptSelect 全量可选。 | activity.html/history.html init 段 | 高 |
| BR-BDF-05 | 无四级部门兜底：用户 fourthDeptId 为 null 时前端置为 0、名称「无四级部门」。 | main.js.resolveNoFourthDept | 高 |
| BR-BDF-28 | 普通权限概览页降级：隐藏年度数据/用户相关数据/活动收发占比/事业部TOP5；业务类型仅展示发豆+回收两个并列 TOP10 表（无 Tab）；data-brief 第三 tab 隐藏、tab 宽度改 50%。 | index.js（auth=='all' 分支 else） | 高 |

## 概览与时间区间（Overview）

| ID | 规则（业务语言陈述，已对代码验证） | 锚点（文件.函数） | 置信度 |
|----|------------------------------|------|--------|
| BR-BDF-06 | 今日实时数据每 30 秒自动刷新（setInterval 30000ms 硬编码，轮询 /realtime；仅渲染 expendSum/incomeSum，expendUv/incomeUv 已注释不展示）。 | index.js.getRealTimeData（setInterval t1） | 高 |
| BR-BDF-07 | 默认统计区间为昨日（T-1=今天减1天，_beginDate=_endDate=addDays(-1)），数据口径日级 T-1。 | index.js（_beginDate 初始化） | 高 |
| BR-BDF-08 | 时间快速档：昨日 / 近7日（今天-7）/ 近30日（今天-30），点击即换算起止日期并触发 change 重查。 | index.js（time-item click） | 高 |
| BR-BDF-30 | 京豆量/UV Tab 切换联动：全量权限切 Tab 重拉历史趋势+触发 TOP10/TOP5；普通权限切 Tab 重拉历史趋势+两个 TOP10 表（发豆/回收 或 领豆UV/花豆UV）。 | index.js（#tab_One li click） | 高 |

## 日期校验（Date Validation）

| ID | 规则（业务语言陈述，已对代码验证） | 锚点（文件.函数） | 置信度 |
|----|------------------------------|------|--------|
| BR-BDF-09 | 概览页自定义日期范围上限 30 天：起始+30天 < 结束 即弹「起始时间不能超过30天！」并阻断。 | index.js.initDate（laydate done） | 高 |
| BR-BDF-10 | 明细页自定义日期范围上限 365 天：跨度（含两端+1）>365 弹「日期范围超过365天。」（仅提示，不阻断写入）。 | table.js.initLaydate（laydate done） | 高 |
| BR-BDF-11 | 可查询日期边界：最早 2016-01-01；概览页 max=-1（最晚昨日），明细页 max:-1 已注释失效（无上限）。 | index.js.initDate / table.js.initLaydate | 高 |
| BR-BDF-29 | 活动明细页时间档多一档：昨日/近7日/近15日/近30日（search-default-value="2" 默认近7日）；与其他明细页（昨日/近7日/近30日）不同。 | activity.html（condition-time） | 高 |

## 活动监控（Activity Monitor）

| ID | 规则（业务语言陈述，已对代码验证） | 锚点（文件.函数） | 置信度 |
|----|------------------------------|------|--------|
| BR-BDF-12 | 活动异常三态判定口径（前端展示文案，真值在后端）：①不活跃=三个月内豆池变化次数少于10次（status=1）②临近阈值=豆池使用量达阈值90%（status=2）③临近过期=活动3天内到期（status=3）。前端只按 status 码贴文案。 | index.js.getActiveStatusNum；activity.html/index.html tipbox | 高 |
| BR-BDF-13 | 活动基础监控 8 指标：生效中总数 / 生效订单活动 / 生效接口活动 / 生效定向活动 / 审批中 / 审批通过 / 审批驳回 / 临期未审批。直接渲染后端 activity/monitor 八字段。 | index.js.getActivityMonitor | 高 |
| BR-BDF-26 | 活动名称跳转：明细表中活动有 activityId 时渲染超链接，指向 http://newadmin.jpos.jd.com/activity/detail?id={activityId}（跨 activity 域，仅跳转）。 | activity.html（render activityId 列） | 高 |
| BR-BDF-33 | 活动异常三态数量可深链：状态卡链接带 ?status=1/2/3 跳活动明细页并预选对应异常状态。 | index.js.getActiveStatusNum | 高 |

## 分层统计（Tier Stats，前端档位标签；落档由后端计算）

| ID | 规则（业务语言陈述，已对代码验证） | 锚点（文件.函数） | 置信度 |
|----|------------------------------|------|--------|
| BR-BDF-14 | 业务类型 TOP10：按 firstBizCategoryId+secondBizCategoryId 聚合，4 排序维度（expend_sum/income_sum/expend_uv/income_uv），不足10行外余量并入「其他」兜底行，每行占比=分项/总和。 | index.js.queryTop10ByBizCategoryId + _buildTable | 高 |
| BR-BDF-15 | 事业部 TOP5：按一级事业部聚合（饼图+排名表），含「其他」兜底，仅全量权限可见。 | index.js.queryTop5ByDeptId | 高 |
| BR-BDF-16 | 用户持豆分15档：<0 / =0 / 1-50 / 51-100 / 101-150 / 151-200 / 201-400 / 401-600 / 601-800 / 801-1000 / 1001-10000 / 10001-99999 / 100000-499999 / 500000-999999 / ≥1000000。 | index.js（select 选项）+ _make7TableForHold | 高 |
| BR-BDF-17 | 用户活跃分5档（按最后活跃距今天数）：高活跃<7天 / 中活跃7-30天 / 低活跃30-90天 / 沉默90-180天 / 极沉默180-365天（旧文案“过期用户”已注释改“极度沉默”）。 | userActive.html 列定义 + index.js._make7TableForActive | 高 |
| BR-BDF-18 | 活动收发豆区间档位：发豆8档（0/1-200/201-400/401-600/601-800/801-1000/1001-5000/>5000）；回收豆5档（0/1-50000/50001-200000/200001-500000/>500000）。 | index.js._make7TableForActivityIncomeExpend | 高 |
| BR-BDF-19 | 用户领花豆区间档位：领豆8档（0/1-5/6-20/21-100/101-200/201-500/501-1000/>1000）；花豆9档（0/1-200/201-400/401-600/601-800/801-1000/1001-2000/2001-3000/>3000）。 | index.js._make7TableForUserIncomeExpend | 高 |
| BR-BDF-23 | 持豆万元用户筛选维度：PLUS 属性（正式100/试用200/非PLUS300）+ 京享值 6 档（0无/1≤200/2:201-4999/3:5000-9999/4:10000-19999/5:>20000）+ 持豆4档（10001-99999/100000-499999/500000-999999/≥1000000）。三轴 AND 组合筛选。 | userBeansDetail.html（plusLevel/scoreLevel/amountRange） | 高 |

## 用户流水与上传（User Flow）

| ID | 规则（业务语言陈述，已对代码验证） | 锚点（文件.函数） | 置信度 |
|----|------------------------------|------|--------|
| BR-BDF-20 | 用户 PIN 批量上限 50：文本框按逗号分隔，>50 个隐藏 common 提示、显示 wrong 提示「已超出50个用户PIN，请修改」（仅标红，不阻断）。 | forupload.js.checkPinsNum | 高 |
| BR-BDF-21 | PIN 文件上传契约：仅接受 .xlsx（accept openxml sheet），XHR multipart POST /userJingBean/uploadPin（FormData files），超时 60 秒，失败/超时弹「重新上传」。 | forupload.js.uploadFile | 高 |
| BR-BDF-31 | 流水页默认不自动查询：initNoloadQuery=true 跳过初始查询，需手动点查询；无结果提示「没有查到京豆流水信息」（noRecordsAlert）。流水页用页内自定义 initTableV3，其余报表页 table.js.initTable/userBeansDetailTable.js.initTableBeansDetail10000 同走 !opts.initNoloadQuery 判定。 | userJingBean.html.initTableV3；table.js.initTable | 高 |
| BR-BDF-34 | 上传文件框复位防失效：每次上传后克隆替换 file input 解决相同文件名连续上传无效（无重试/MAX_TIMES 机制，前端只复位一次）。 | forupload.js.resetUpload | 高 |

## 报表（Report）

| ID | 规则（业务语言陈述，已对代码验证） | 锚点（文件.函数） | 置信度 |
|----|------------------------------|------|--------|
| BR-BDF-22 | 报表下载上限1000条：findPageTotal>1000 弹确认「只能下载前1000条记录，是否下载？」，确认才以表单 POST 提交导出。 | table.js.downloadTable；userBeansDetailTable.js.downloadTableBeansDetail10000 | 高 |
| BR-BDF-32 | 万元用户明细分页固定10条/页（pageSizeArry=[10]，不可调）；普通报表页可选 10/20/30/40/50/60。 | userBeansDetailTable.js.getNumSelectSelectBeansDetail10000 vs table.js | 高 |
| BR-BDF-35 | 明细表排序默认倒序：表头点击默认 dir=desc，箭头点 up=asc/down=desc，sort 参数=sortKey+","+dir 随查询/下载提交。 | table.js.bindSortEvent | 高 |
| BR-BDF-39 | 合计行：配置 sumUrl 的报表页（京豆明细 querySum / 活动明细 querySum）在 totalElements>0 时额外拉取合计并将首列置「合计」追加 total 行。 | table.js.renderSum | 高 |

## 计算口径（Calc，前端展示计算；底层数值来自后端）

| ID | 规则（业务语言陈述，已对代码验证） | 锚点（文件.函数） | 置信度 |
|----|------------------------------|------|--------|
| BR-BDF-24 | 占比/浮动百分比口径：num1/num2*10000 四舍五入÷100=保留两位小数百分比；分母为0返回字符串「0.00」。 | index.js._percentage | 高 |
| BR-BDF-25 | 浮动（环比）= (当日值-前日值)/前日值；正向 tag-up 上箭头、负向 tag-down 下箭头，显示绝对值。 | index_base.js.buidTr / buidTrForActive | 高 |
| BR-BDF-36 | 大额数字展示：金额/UV 经 toLocaleString 千分位格式化，num 为 null 显示 0。 | index_base.js.formatNumb | 高 |
| BR-BDF-38 | 人均持有京豆数量=列表首行 totalBalance/totalNum 取整（toFixed(0)），列表为空显示「人均持有京豆数量：0」；仅 displayAvgNum:true 的页（用户持有/活动收发/用户领花）渲染。 | table.js.renderAvgNum | 高 |
| BR-BDF-40 | 明细单元格格式化：有值且为浮点（非整数）保留两位小数（toFixed(2)），空值显示「--」；列字段可自定义 format 覆盖。 | table.js.formatValue | 高 |

## 集成（Integration）

| ID | 规则（业务语言陈述，已对代码验证） | 锚点（文件.函数） | 置信度 |
|----|------------------------------|------|--------|
| BR-BDF-27 | 跨域请求统一携带 Cookie（ajaxSetup withCredentials=true；XHR 上传单独 withCredentials=true），服务域 board.jpos.jd.com。 | main.js（ajaxSetup）；forupload.js.uploadFile | 高 |
| BR-BDF-37 | 概览页年度/趋势/分层/活动收发占比为全量权限独占接口（yearData/userHold/userActive/userIncome/Top5/activityIncomeExpend），普通权限不发起这些调用。 | index.js（auth=='all' 分支） | 高 |

---

## 前端硬编码常量汇总（无配置中心/降级开关接入）

> 本仓无 Ducc/配置中心接入，所有阈值为前端硬编码常量；真实业务阈值由 jpos-board 计算。

| 常量 | 值 | 落点 | 关联 BR |
|------|----|------|---------|
| 后端服务域 serviceDomain | http://board.jpos.jd.com（另有被注释的 8080/board 测试地址） | main.js | BR-BDF-27 |
| 实时刷新周期 | 30000ms | index.js | BR-BDF-06 |
| 下载条数上限 | 1000 条 | table.js.downloadTable | BR-BDF-22 |
| PIN 批量上限 | 50 个 | forupload.js.checkPinsNum | BR-BDF-20 |
| 上传超时 | 60 秒（1000*60*1） | forupload.js.uploadFile | BR-BDF-21 |
| 日期范围上限 | 概览 30 天 / 明细 365 天 | index.js / table.js | BR-BDF-09/10 |
| 万元页页大小 | 固定 10；普通页 10/20/30/40/50/60 | userBeansDetailTable.js / table.js | BR-BDF-32 |
| 权限降级开关 | auth=='all'（运行时按用户权限分支，非配置中心） | index.js | BR-BDF-01/28 |
