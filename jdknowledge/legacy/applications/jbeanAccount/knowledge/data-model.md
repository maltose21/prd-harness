# jbeanAccount 核心数据模型与状态机

> 单应用数据模型/状态机事实层。来源：docs/training/arch-analysis/11-jbeanAccount.md §5/§8 + 实体注解 + 路由策略。
> 本仓**自有**：HBase 收支汇总 + MySQL 过期任务库；**外部只读依赖**：财务库（三源分库分表）。

## 自有存储

### HBase（月度收支与过期计算的核心存储，本仓写入）

- **jpos_transaction_detail**（JposTransactionDetail.java:21-49）：
  - rowkey 模式 `pin_YYYYMM_income` / `pin_YYYYMM_expand`（月度收/支汇总；注：支出桶代码拼写为 `expand` 而非 expend，KeyUtil.java:27）
  - 列 `b:value`（金额，Long）
  - 另含特殊 rowkey `lyb_{年}_{pin}`（去年余额，主过期链路在用；旧前缀 `lastYearBalance{pin}` 仅存于已弃用/手动 Action，读到需兼容，BR-JBA-10）
- **jpos_user_jingbean_year**（UserJingbeanYear.java:16-58）：
  - rowkey `year##{年}##{pin}`
  - 列 `b:pin/income/expend/month/created`（年度收支明细，供前台「年度京豆收支」展示）

### MySQL — 过期任务库（本仓自有 SoT）

- **expire_account_N**（N=1..12，过期账户表）：字段 pin、expireNum（过期数）、type（ExpireTypeEnum 主状态机）、year；Step2 落地、Step3/4/5 流转
- **expire_jpeas_account_success / expire_jpeas_account_fail**（扣除成功/失败台账）：字段 pin、year、expireNum、deductNum、status（ExpireJpeasTaskStatusEnum）、message

### 缓存（Jimdb）

| 用途 | key 模式 | 有效期 |
|------|----------|--------|
| 月度判重 | `JING_BEAN_MONTH_MQ_REPEAT_{pin}_{交易码}` | 1 天 |
| 月度收支 | `{年}_{月}_{pin}_income/expend` | 63 天 |
| 过期落地幂等 | `expire_t{pin}` | 默认 5 天（可配 expireTime） |
| 年度收支 | `year_{年}_{pin}` | — |
| 推送断点 | `START_ROW_{库}` | — |
| 多机抢占 | `EXPIRE_RE_ASSIGN_*` | — |

## 外部只读依赖（财务库，归财务/JPOS 域；本仓仅持有路由策略）

- **useraccounts_NNNN**（NNNN=0001..0200，用户账户）：用于遍历用户 pin
- **transactiondetail_NNNN**（当前交易明细，**24 库×200 表**）：逐笔收支明细
- **transactiondetailback_NNNN**（结转交易明细，**12 库×200 表**，含特殊结转双库）：历史结转明细
- 交易明细关键字段：pin、amount（正收负支）、transactionCode（交易码，去重用）、createDate（交易时间，过期判定用）、id（分页游标）

### 分库分表路由（本仓持有，BR-JBA-26/27/28）

- 定位：`|pin.hashCode|` 对（库数×表数）取模 → 库表索引
- 三源三策略：当前财务库（24×200）→ FinancialRouterStrategy；结转库（12×200，hashCode 正号 +6 偏移）→ FinancialBackRouterStrategy；特殊结转库（再做对侧偏移解决同 pin 撞库）→ FinancialBackSpecialRouterStrategy
- 特殊结转库仅在「双库查询开关」开启时查

---

## 状态机 1：过期账户处理状态 ExpireTypeEnum（主状态机）

> 落库于过期账户表 expire_account_N，驱动 Step3/4/5 处理。ExpireTypeEnum.java:1-61

| 值 | 含义 | 流转 | 终态 |
|----|------|------|------|
| 0 INIT | 初始值（Step2 落地时） | 待 Step3/4/5 处理 | 否 |
| 3 NO_EXPIRE_JPEAS | 无过期京豆（前期有，过期前已用掉） | Step4 核验后置 | 是 |
| 4 GAP | 过期数有误差（HBase 与 MySQL 双维度不一致） | Step4 二次比对仍不等 | 是（需人工） |
| 5 FAIL | 扣除失败 | Step5 回写 / 可重试 | 否（可重试） |
| 6 SUCCESS | 扣除成功 | Step5 回写 | 是 |
| 10 GENERAL_AGENT | 总代用户（永不过期，regType=130） | Step3 置 | 是 |

```
INIT(0) ─Step3─> GENERAL_AGENT(10) [总代豁免，终态]
INIT(0) ─Step4─> NO_EXPIRE_JPEAS(3) [最新过期数≤0，终态]
              └> GAP(4) [双维度不一致，终态需人工]
INIT(0) ─Step5─> SUCCESS(6) [扣除成功，终态]
              └> FAIL(5) [扣除失败，可重试]
```

> 历史遗留分支：Step5 主链路 deductUserExprieJpeas 用 SUCCESS(6)/FAIL(5) 回写账户表（CalculateImpl:968）；旧的 queryExpriePinDeduct finally 块硬编码 setType(2)（CalculateImpl:1013），与枚举不完全一致，属历史遗留（详见 common-risks.md）。

## 状态机 2：扣除台账状态 ExpireJpeasTaskStatusEnum（扣豆结果流水）

> 落库于成功表/失败表，记录每次扣豆调用结果。ExpireJpeasTaskStatusEnum.java:1-57

| 值 | 含义 | 说明 |
|----|------|------|
| 1 SUCCESS | 扣除成功 | 落成功表 |
| 2 FAIL | 扣除失败 | 落失败表 |
| 3 ROLL_BACK | 回滚 | 回滚已扣过期豆，同 SN（BR-JBA-22） |
| 4 REPEAT | 重复扣除 | 幂等命中，**视为成功**落成功表（BR-JBA-14） |
| 5 NO_DEDUCTIONS | 没有可扣的京豆 | HBase 算出的过期数≤0（用户无过期京豆，旧 queryExpriePinDeduct 路径 CalculateImpl:996，与余额无关）；注：BR-JBA-15 的「余额≤0」走 SUCCESS(1) 非本状态 |

## 枚举 3：双维度比较模式 compareType（Step4，BR-JBA-17）

- 1 = 只以财务 MySQL 计算为准
- 2 = 只以 HBase 计算为准
- 3 = HBase 与 MySQL 相等才为准（**默认，最严格**）

## 枚举 4：交易类型 TransactionEnum（风控转发用，BR-JBA-08）

- 1 INCOME（增收）、2 CONSUME（支出）

## 枚举 5：扣除台账表名 ExpireJpeasTaskTableNameEnum

- expire_jpeas_account_success（成功任务台账）、expire_jpeas_account_fail（失败任务台账）

## 关联知识

- 状态流转触发规则 → business-rules.md（BR-JBA-16~23）
- 接口调用链 → api.md（五步流水线）
