# jingbean.dataBack.worker 核心数据模型与状态机（data-model）

> 单应用数据模型/状态机事实层。来源：分析 §5（状态机）+ §8（数据模型）+ 源码 SqlMap/TransactionDetail.java。
> 本仓**无独立持久化业务状态**：迁移是无状态幂等的"扫描-搬运-删除"，状态仅存在于内存。在线源表归 balance 域，本仓只读+删；历史归档表为本仓 SoT。

## 核心表（活线）

### 在线源表 `TransactionDetail_XXXX`（balance 域，本仓只读+删）
24 库，每库 N 表，按 pin 哈希分表。本仓不持有该表 SoT，仅作消费者。字段（TransactionDetail_SqlMap.xml:5-12）：

| 字段 | 含义 |
|------|------|
| id | 自增主键（迁移用作时间单调代理，分页/删除键，BR-DBW-003/19） |
| TransactionCode | 交易号（一致性校验三字段之一） |
| Pin | 用户标识（分库分表路由键 + 校验键） |
| Amount | 交易金额（一致性校验三字段之一） |
| AccountType | 账户类型：1=用户 / 2=业务（双路由判定，BR-DBW-13/14） |
| BusinessId / BusinessBill1/2 / Operator / CallerId / TopBusinessId / SecondBusinessId | 业务归属/单据/操作方字段（随记录一并结转） |
| UserVisible / UserVisibleInfo / Memo / OrgId | 展示/备注字段 |
| CreateDate / UpdateDate | 创建/更新时间（CreateDate 用于截止时间安全闸 BR-DBW-07） |
| begin_time / end_time / marketing_amount | 营销豆扩展字段（普通豆为空，BR-DBW-20） |

### 历史归档表（本仓 SoT，12 库×200 表）

| 表族 | 承载 | insert 是否含 id | 校验回查方式 | 来源 |
|------|------|-----------------|-------------|------|
| `TransactiondetailBack_XXXX` | 用户明细（accountType=1） | **不含 id**（库自增） | 按 (pin+交易号) getByTrans | BR-DBW-13/14；TransactiondetailBack_SqlMap.xml:4-13,37-43 |
| `BusinessTransdetailBack_XXXX` | 业务明细（accountType=2） | 含 id | 按 id getById | BR-DBW-13/14；BusinessTransdetailBack_SqlMap.xml:4-12 |

> 校验键随类型而异的根因：用户历史表 insert 不带 id（库自增），故不能按 id 校验，只能按 (pin+交易号) 回查；业务历史表保留 id 故按 id 回查。[BR-DBW-14]

### 历史库分库分表路由口径（继承自 balance 域，本仓实现）

| 维度 | 口径 | 来源 |
|------|------|------|
| 表下标 | abs(pin.hashCode) % 200 + 1，格式化为 _0001~_0200（每库 200 表） | BR-DBW-15；JingBeanDBRouterImpl.java:72-78 |
| 库下标（12 库） | dbIndex=(abs(hash) % 1200)/200，再按 hashCode 正负偏移半数库(+6)——按 pin 哈希符号二分落入前 6/后 6 库（"原库 db1 迁到 db1 和 db6"的改造规则） | BR-DBW-16；JingBeanDBRouterImpl.java:84-91 |

## 状态机 / 枚举

### 活：迁移内存状态（非持久化）
每实例持有 `stopMoveDataIds`（表号 → 截止 id 快照）。**无 DB 状态字段**，迁移无状态幂等。表在两种情况下被移出集合、停止本轮结转：

| 触发 | 含义 | 来源 |
|------|------|------|
| 抓取为空 | 该表本轮无更多待迁记录（视为迁完） | BR-DBW-06；backOneTab :119-123 |
| 本批有超期数据 | 任一记录 CreateDate>截止时间，安全闸停转（防误迁未到期数据） | BR-DBW-07；hasMoreEndDate :125-129 |

### 账户类型枚举（活线 BR-DBW-13/14 使用）
| 值 | 名称 | 常量 |
|----|------|------|
| 1 | 用户 | Constants.ACCOUNTTYPE_USER（Constants.java:9） |
| 2 | 业务 | Constants.ACCOUNTTYPE_COMPANY（Constants.java:10） |

### 死/遗留：任务执行状态机（TaskInfo，遗留死代码）
> ⚠️ 以下状态机属遗留死代码（TaskInfo 的 SQL 在外部 WorkerTask 命名空间，本仓不可见），**不入产品规则**，仅作演进记录。[分析 §5, BR-DBW-21]

`0 未完成(UNFINISHED) → 1 锁定(LOCK) → 2 成功(SUCCESS) / 3 失败(FAILED)`（Constants.java:42-56）。实际写库时失败态写回 0（UNFINISHED）而非 3，靠时间延迟（syncCount×3 分钟）实现重试。

## 死/遗留表（不入本仓模型）
- `Businesstransdetail_XXXX`(源) / `BusinessTransdetailBack_2_XXXX`(历史)（BusinesstransdetailServiceImp 死线）
- 明细宽表 `TransactionDetail`(单表，含部门字段) / `BusinessAccounts` / `CallerBusiness`（Analyze_SqlMap，未接通）
- 任务表 `TaskInfo`（SQL 在外部 WorkerTask 命名空间，本仓不可见）
[分析 §8]

## 关联知识

- 业务规则（权威）→ business-rules.md
- 接口/调用链 → api.md
- 死代码全貌 → common-risks.md
