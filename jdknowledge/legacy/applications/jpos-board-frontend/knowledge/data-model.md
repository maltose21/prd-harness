# jpos-board-frontend 核心数据模型与枚举

> 单应用数据模型/状态机事实层。来源：arch-analysis §5,§8。

## 无独立数据模型（读写委托 jpos-board）

本仓为纯前端，**无数据库表、无业务状态机**。所有数据经 HTTP 调用 jpos-board 获取，本仓仅持有：①前端消费的「接口数据契约」（字段名取自 JS 渲染字段与 mock 注释）；②前端读后端 status 码做文案映射的「枚举映射」（无状态流转，无终态）。[arch-analysis §5：「本仓为展示层，无业务状态机」；§8：「本仓为前端，无数据库表」]

## 接口数据契约（前端消费字段，供后端字段对照）

| 数据集 | 核心字段 | 来源 |
|--------|---------|------|
| 实时/年度数据 | expendSum(发豆量)、incomeSum(回收豆量)、expendUv(领豆UV)、incomeUv(花豆UV) | index.js:481,560 |
| 历史明细 | date、expendSum、incomeSum、expendUv、incomeUv、expendAvg(人均领豆)、incomeAvg(人均花豆)、uvRatio(领花用户比) | history.html:142-149；index.js:579 |
| TOP 占比 | sumName、firstDeptId / firstBizCategoryId / secondBizCategoryId、四指标值 | index.js:806,821 |
| 活动明细 | bussinessId(豆池编号)、activityId、name、totalBalance(京豆总量)、balance(余量)、incomeSum、expendSum、incomeUv、expendUv、uvPercent、erpEmail | activity.html:151-163 |
| 用户持有/活跃 | ratioNum1..15(持有) / ratioNum1..5(活跃) 按日 | index.js:838,903 |
| 用户领花 | incomeNum1..8 / consumeNum1..9、totalNum | index.js:666 |
| 万元用户 | userPin、plusType、userType、balance、operation | userBeansDetail.html:99-104 |
| 用户流水 | date、activityId、name、firstDeptName、secondDeptName、erpId、pin、desc(花/领类型)、sum(豆量) | userJingBean.html:125-135 |

## 枚举映射（前端读后端 status 码做文案映射，无流转）

### 活动异常状态码（仅展示映射，BR-BDF-12）

| status 值 | 前端文案 | 判定口径（前端展示文案，真值在后端） |
|-----------|---------|----------------------------------|
| 1 | 不活跃 | 三个月内豆池变化次数少于 10 次 |
| 2 | 临近阈值 | 豆池使用量达阈值的 90% |
| 3 | 临近过期 | 活动 3 天内到期 |

证据：index.js:506-512；activity.html:98-100；index.html:218-232。

### PLUS 用户属性枚举（BR-BDF-23）

| 值 | 含义 |
|----|------|
| 100 | PLUS 会员（正式） |
| 200 | PLUS 会员（试用） |
| 300 | 非 PLUS 用户 |

证据：userBeansDetail.html:34-36（源码核实）。

### 京享值分值区间枚举（BR-BDF-23）

| 值 | 区间 | 标签 |
|----|------|------|
| 0 | 无京享值 | 无京享值用户 |
| 1 | 200 及以下 | 企业用户及风险用户 |
| 2 | 201-4999 | 低价值用户 |
| 3 | 5000-9999 | 一般价值用户 |
| 4 | 10000-19999 | 优质用户 |
| 5 | 20000 以上 | 高价值用户 |

证据：userBeansDetail.html:44-49（源码核实）。

### 持豆万元范围枚举（BR-BDF-23）

| 值 | 区间 |
|----|------|
| 1 | 10001-99999 |
| 2 | 100000-499999 |
| 3 | 500000-999999 |
| 4 | 1000000 以上 |

证据：userBeansDetail.html:58-61（源码核实）。

### TOP 排序维度枚举（BR-BDF-14）

expend_sum（发豆量）/ income_sum（回收豆量）/ expend_uv（领豆UV）/ income_uv（花豆UV）。证据：index.js:749-757（topOrder 四分支比较累加）。

### 时间快速档枚举（BR-BDF-08/29）

- 通用页：1=昨日 / 2=近7日 / 3=近30日。index.js:337-340
- 活动明细页（多一档）：1=昨日 / 2=近7日 / 3=近15日 / 4=近30日，默认近7日。activity.html:32-35

## 前端分档定义（展示标签，真值判定在后端）

> 以下档位边界是前端渲染的标签文案；用户落入哪档由 jpos-board 计算后返回 ratioNum 序号，前端只贴标签。[arch-analysis §9]

| 分层 | 档数 | 档位边界 | 来源 |
|------|------|---------|------|
| 用户持豆 | 15 档 | <0 / =0 / 1-50 / 51-100 / 101-150 / 151-200 / 201-400 / 401-600 / 601-800 / 801-1000 / 1001-10000 / 10001-99999 / 100000-499999 / 500000-999999 / ≥1000000 | index.js:179-195；index_base.js:675，BR-BDF-16 |
| 用户活跃 | 5 档 | 高活跃<7天 / 中活跃7-30天 / 低活跃30-90天 / 沉默90-180天 / 极沉默180-365天 | userActive.html:104-108（源码核实），BR-BDF-17 |
| 活动发豆量 | 8 档 | 0 / 1-200 / 201-400 / 401-600 / 601-800 / 801-1000 / 1001-5000 / >5000 | index.js:72-90,632-652，BR-BDF-18 |
| 活动回收豆量 | 5 档 | 0 / 1-50000 / 50001-200000 / 200001-500000 / >500000 | index.js:632-652；index_base.js:962，BR-BDF-18 |
| 用户领豆量 | 8 档 | 0 / 1-5 / 6-20 / 21-100 / 101-200 / 201-500 / 501-1000 / >1000 | index.js:260-282,701-730，BR-BDF-19 |
| 用户花豆量 | 9 档 | 0 / 1-200 / ... / 2001-3000 / >3000 | index.js:260-282；index_base.js:1266，BR-BDF-19 |
