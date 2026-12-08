# jpos-board 核心数据模型与状态机

> 单应用数据模型/状态机事实层。来源：docs/training/arch-analysis/14-jpos_board.md 第 5/8 节 + 8 个 domain enum + 抽样核对源码。
> 全文业务语言为主；表名/枚举类名仅作 file:line 证据。

## 数据源拓扑（双源：自有库写 + 运营平台库只读）

本仓为**读多写少的统计库**，自有库（默认数据源）+ 京豆运营平台库（只读）双源，多数据源动态路由：标注数据源路由注解的方法切到"京豆运营平台库"读取活动信息，方法执行完还原默认数据源（运营平台库**只读不写**）。[BR-BOARD-39, RoutingDataSourceAspect.java:12-33 + spring-database.xml]

- 实时数据：**纯 Redis（无表）**，key 模式 `REAL_EXPEND_SUM/REAL_INCOME_SUM/REAL_EXPEND_UV/REAL_INCOME_UV + 日期 + ERP`（RealTimeDataServiceImpl.java:24-27）。

## 核心表（自有库，聚合派生）

| 表组 | 表（业务语言） | 说明 |
|------|------|------|
| 活动同步与统计 | 看板活动同步表、活动收支统计表、活动状态日表、活动每日发豆表、活动收支阶梯表 | 从运营平台库同步 + 定时聚合写入；看板活动同步表是豆池→ERP 映射来源 [BR-BOARD-06] |
| 用户统计 | 用户活跃阶梯日表、用户持有阶梯日表（新/旧）、用户领花豆阶梯表、高持豆用户明细表（持豆>1万）| 按日聚合占比；高持豆明细查询恒附加 yn=1 [BR-BOARD-28] |
| 报警与权限 | 豆池报警日志表（businessId+date 幂等）、数据权限配置表、用户部门表 | 报警日志对外 JSF 落库；数据权限单 ERP 最多 2 条 [BR-BOARD-07/11] |

> 运营平台库（只读）：京豆运营平台活动表（活动状态/类型/审批/起止时间）。字段细节散落在 jpos-board-domain/model（~22 个）与 MyBatis mapper XML。

## 状态/枚举（取值 + 含义 + 证据）

| 枚举 | 取值 | 说明 | 证据 |
|------|------|------|------|
| 活动状态 ActivityStatusTypeEnum | 0=未进行 / 1=进行中 / -1=已结束 / -2=未进行(停止) | 监控只统计 1=进行中 | enums/ActivityStatusTypeEnum.java |
| 活动审批状态 ActivityAuditTypeEnum | 0=审批中 / 1=已审批 / -1=驳回 | 监控分类计数 [BR-BOARD-17] | enums/ActivityAuditTypeEnum.java |
| 活动类型 ActivityTypeEnum | 1=订单活动 / 2=接口活动 / 3=定向活动 | 监控分类计数 [BR-BOARD-16] | enums/ActivityTypeEnum.java |
| 活动统计活跃态 ActivityStatStatusType | 1=不活跃 / 2=临近阀值 / 3=临近过期 | 活动标志位回填 [BR-BOARD-20] | enums/ActivityStatStatusType.java |
| 数据权限类型 DataAuthType | 1=总权限 / 2=代理人 | 配置校验 + 解析 [BR-BOARD-10] | enums/DataAuthType.java |
| 会员级别 EPlusLevel | 100=PLUS / 200=PLUS试用 / 300=非PLUS | 持有/活跃维度筛选 [BR-BOARD-29] | enums/EPlusLevel.java |
| 京享值级别 EScoreLevel | 1=≤200(企业/风险) / 2=201-4999 / 3=5000-9999 / 4=10000-19999 / 5=≥20000 / 0=无京享值 | 持有/活跃维度筛选 | enums/EScoreLevel.java |
| ReportStatusType | 空枚举（无实际取值，疑似遗留） | — | enums/ReportStatusType.java |

> **本仓无核心京豆生命周期状态机**：发豆/回收数据来自财务 JMQ 流水与京豆明细 JSF，本仓只做累加聚合；上述"状态"主要是活动监控分类与活跃标志位，均为**聚合派生而非业务状态流转**（BR-BOARD-20 活跃态由状态日表回填到活动对象的对应标志位）。

## 统计区间口径（看板派生维度，证据见 business-rules.md）

| 维度 | 档数 | 关联规则 |
|------|------|---------|
| 用户持有量 | 15 档（<0 / =0 / 1-50 / … / ≥1000000；旧版 6 档） | BR-BOARD-24 |
| 用户领豆 / 花豆 | 领豆 8 档 / 花豆 9 档 | BR-BOARD-25 |
| 活动发豆 / 回收豆 | 发豆 8 档 / 回收 5 档 | BR-BOARD-26 |
| 用户活跃度 | 5 档（高活跃/中活跃/低活跃/沉默/过期） | BR-BOARD-27 |
| 高持豆金额区间 | 4 档（amountRange 1=10001-99999 / 2=100000-499999 / 3=500000-999999 / 4=≥1000000） | BR-BOARD-28 |

## statType 拼接规则（统计维度键，BR-BOARD-41）

- **用户维度** statType = 会员级别_京享值（缺位补空段）。
- **活动维度** statType = 一级业务分类_二级业务分类_一级部门_二级部门_三级部门_四级部门（缺位补空段）。
- 证据：web/util/ParamUtil.java（buildUserStatType / buildActivityStatType）。

## UV 口径差异（重要）

UV 在历史明细场景被**退化为 1**（按单流水计，JingBeanBusinessServiceImpl.java:262-270），与实时 Redis UV（hash 去重计数）口径不同。读取/统计 UV 时需区分场景，不可混用。
