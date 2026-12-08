# jingbean-data-work 数据模型与枚举（data-model）

> 单应用数据模型/枚举事实层。来源：arch-analysis §5/§8 + domain 实体/DTO/枚举源码确认。

## 无独立数据模型（落库委托台账系统）

本服务**不持有任何数据库**：启动类显式排除 DataSource 自动装配，无 ORM/DAO 层。[Application.java:18]
统计数据本体落库全部委托京豆台账系统（接口 org.JingBean.core.corejsf.UserStatisticsJsf，JSF 实现在 marketingbeans，alias=consume）。本仓涉及的"数据模型"均为**内存传输对象**（消费时反序列化 / 出站时组装），不落本地库。

## 内存数据结构

### 交易流水实体（JingbeanSysmessEntity，消费侧入参）
> 主站源用前半字段；商业化源额外补充 site/pointsType/accountNo/tenantId 等。[JingbeanSysmessEntity.java:86 注释]

| 字段 | 含义 | 备注 |
|------|------|------|
| transactionCode | 交易号 | 参与幂等键拼接 |
| pin | 用户pin | 参与幂等键 + 互斥锁键 |
| amount | 交易金额 | 正=收入，≤0=支出；整型 |
| marketingAmount | 营销豆金额 | null 按 0；普通豆额=amount−marketingAmount |
| createDate | 创建日期 | 收支统计的日期口径；过滤判定依据 |
| businessId / callerId | 交易业务方Id / 调用方Id | 商业化源解析 |
| accountNo | 账户号 | 互斥锁键组成；可空（回退） |
| site | 站点(buId) | 空回退 301 |
| pointsType | 积分类型 | 空回退 0 |
| tenantId | 租户 | 空回退 1024 |
| transType | 交易类型 | 商业化源解析 |
| afterBalance | 操作后余额 | 商业化源解析，统计不直接用 |
| operType | 操作类型（变更类型序号） | 商业化源由 binlog 事件类型存入，**下游不按其分支** |
| topBusinessID / secondBusinessID / businessBill1 / businessBill2 / orgId / userVisible / userVisibleInfo / operator / memo | 业务归属/单据/可见性等附属字段 | 统计主链不直接用 |

### 日收支台账请求（UserStatisticsRequestDTO，出站组装结果）

| 字段 | 含义 | 取值逻辑 |
|------|------|---------|
| uniqueId | 幂等键 | = pin + 交易号 |
| pin | 用户pin | 透传 |
| accountNo | 账户号 | 透传 |
| income / incomeNormal / incomeMarketing | 收入三值（总/普通/营销） | 仅金额>0 时填，沿用正号 |
| expend / expendNormal / expendMarketing | 支出三值（总/普通/营销） | 仅金额≤0 时填，沿用负号 |
| date | 统计日期 | = 交易创建日期 |
| statType | 统计类型 | — |
| pointsType / buId / tenantId | 积分类型/站点/租户 | 空时回退 0/301/1024 |
| oldVersion | 版本（乐观锁，台账侧用） | — |

### 月收支台账请求（重跑补录，UserMontStatDrcMqMessageListener 组装）
> 来源月统计表读取列：income/income_normal/income_marketing/expend/expend_normal/expend_marketing、stat_type、bu_id、tenant_id、unique_key、date、points_type、account_no。[UserMontStatDrcMqMessageListener.java:71-88]
> 复用 UserStatisticsRequestDTO；date 按 yyyyMM 解析；account_no 为空或字面量 "null"（不分大小写）时不回填。

### 台账响应（UserStatisticsResponseDTO）
> 关键字段 responseCode：判成功/重复/失败的依据（见下方枚举）。[UserStatisticsResponseDTO.java:10]

## 无状态机

本服务为无状态消费 worker，**无业务状态机**（无生命周期流转、无终态概念）。变更类型(operType)虽从 binlog 读取，但不参与任何分支流转。[arch-analysis §5]

## 关键枚举

### 消息处理类型（IncomeExpendHandlerMessageTypeEn）

| 值 | 名称 | 含义 | 来源 |
|----|------|------|------|
| `1` | MAIN_SITE_JING_DOU | 主站京豆，处理 topic JingbeanSysmess 的 JSON | IncomeExpendHandlerMessageTypeEn.java:10 |
| `2` | COMMERCIALIZATION_POINTS | B商城与宠粉币数据台账库，处理交易流水 binlake | IncomeExpendHandlerMessageTypeEn.java:11 |

> 无第三态；配置非 1/2 时抛异常拒绝处理。[IncomeExpendMqListener.java:161-164]

### 台账返回码（MarketingBeansResultEn）

| 值 | 名称 | 含义 | 处理 | 来源 |
|----|------|------|------|------|
| `0000` | SUCCESS | request success | 视为成功 | MarketingBeansResultEn.java:8 |
| `0004` | REPEAT | repeat transaction | **视为成功**（幂等重复） | MarketingBeansResultEn.java:9 |
| 其余 | — | — | 视为失败 → 抛异常 → MQ 重投 | IncomeExpendServiceImpl.java:47-51 |

### 日期格式约定（DateUtils）

| 用途 | 格式 | 来源 |
|------|------|------|
| 日维度 binlog 交易日期解析 | yyyy-MM-dd HH:mm:ss | IncomeExpendMqListener.java:99 + DateUtils.java:15 |
| 月维度日期解析 | yyyyMM | UserMontStatDrcMqMessageListener.java:83 + DateUtils.java:13,22-33 |
| 过滤时间范围解析 | yyyy-MM-dd HH:mm:ss | IncomeExpendMqListener.java:241 + DateUtils.java:15 |

## 遗留未用工具

- **DbRuleUtils（按 pin 哈希分 200 表/库）**：被 UserMontStatDrcMqMessageListener import 但**未实际调用**，属上游分库分表约定的遗留工具，对本服务无效（本服务不持库）。[DbRuleUtils.java + UserMontStatDrcMqMessageListener.java:10 import 未用]
