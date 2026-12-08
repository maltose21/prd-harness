# gap 证据链 v1（第 2 轮修订：修正入口穷举 + 补 fin-point-mall）

> 本文件存放原始代码取证（类名/file:line/枚举），extract/v1.md 正文只写业务语言。
> 修订记录：v1 初版把「默认回滚 AbstractSupplier 发 MQ」误判为 businessBill1 写入点（实际 MQ map key 是 exchangeId，非 businessBill1），且漏了 fin-point-mall 的真实写入点。本轮据 sep-prd-reviewer F1/F2 修正。

## 需求点 R1：统一「业务单号1」为兑换单号格式

判定：**配置/字段级可解决（复用现有积分接口 + 改造 businessBill1 传值逻辑）**，不新增接口/数据模型/新服务，不触发 /design。

### 入口穷举表（「业务单号1」的全部写入者 × 各自取值）

**jd-sep（老架构）**

| 入口（业务链路） | 业务单号1 取值格式 | 方向 | 代码位置 |
|---|---|---|---|
| 兑换扣减（积分适配，新版） | `exchangeId_{兑换单号}` 或 `scorePlanId_{积分计划号}` | 扣减 | ScoreAdapterNewSupplier.java:369,372 |
| 兑换回滚（积分适配，新版） | `exchangeId_{兑换单号}` 或 `scorePlanId_{积分计划号}` | 退回 | ScoreAdapterNewSupplier.java:402,405 |
| 青绿计划扣减 | `exchangeId_{兑换单号}` | 扣减 | JdGreenScoreServiceImpl.java:113 |
| 青绿计划回滚 | `exchangeId_{兑换单号}` | 退回 | JdGreenScoreServiceImpl.java:164 |
| 发京豆（兑换履约发放） | `{兑换单号}` 裸数字，无前缀 | 发放 | SendJingBeanHandler.java:128 |

**fin-point-mall（新架构）**

| 入口（业务链路） | 业务单号1 取值格式 | 方向 | 代码位置 |
|---|---|---|---|
| 兑换扣减 | `exchangeId_{兑换单号}` | 扣减 | ScoreParamConverter.java:46（活跃写入） |
| 兑换回滚 | **不传**（赋值被注释，`//todo 下单扩展字段`） | 退回 | ScoreParamConverter.java:77,80（注释，未写 businessBill1） |

**关于「默认回滚（非京豆租户）」的更正**：jd-sep 的 AbstractSupplier.rollBackScore 通过 MQ 消息回滚，消息体里放的是 `map.put("exchangeId", ...)`（key 为 exchangeId，非 businessBill1 字段），下游消费方如何映射到 businessBill1 未取证。**此路不直接写 businessBill1，已从写入点表中剔除**，其 businessBill1 最终取值需研发在联调中核实。

关键常量：
- `ScoreAdapterNewSupplier.EXCHANGE_ID = "exchangeId_"`（ScoreAdapterNewSupplier.java:50）、`SCORE_PLAN_ID = "scorePlanId_"`（:52）
- `JdGreenScoreServiceImpl.EXCHANGE_ID = "exchangeId_"`（JdGreenScoreServiceImpl.java:45）
- `fin-point-mall ScoreParamConverter.EXCHANGE_ID = "exchangeId_"`（ScoreParamConverter.java:17）

### 京豆账本（jingbean-core）侧回滚处理

- 回滚退豆时，`transactionCode`（交易号）加 `_BACK` 后缀，`businessBill1` 沿用原扣减明细的值（不额外拼接）。
  - file: ConsumeBeansService.java:1194（transactionCode + "_BACK"）；ConsumeBeansService.java:789（businessBill1 原样拷贝）
- 回滚定位原交易时，用 `businessBill1` 作为查询键（`QueryTransByBillVo.builder().pin(pin).businessBill1(orderId)`）。
  - file: RollbackBeanService.java:163

> 业务含义：京豆账本「退回」按「业务单号1」反查原扣减明细，**业务单号1 是回滚反查键**。正逆向取值不一致 → 查不到原交易、无法精准溯源。这正是「业务单号1 正逆向要一致」的业务根因。

### 截图观察（「用户积分流水」页面，jpos 后台展示）

- 正向扣减：业务单号1 = `exchangeid_xxx`
- 逆向退回（取消兑换）：业务单号1 = `exchangeid_xxx_BACK` 或 `bdef7581-...`（UUID）
- 测试发放：业务单号1 = `3d76a2b...`（32 位 hex）

> ⚠️ 待核实（Reviewer F4）：截图中 businessBill1 的 `_BACK` 后缀与 UUID 的具体产生链路，在 master 分支未定位到（jd-sep/fin-point-mall 各 supplier 回滚传值均为 `exchangeId_{id}`，`_BACK` 仅见于京豆账本 transactionCode 层；UUID 疑来自「无兑换单号/人工调账」等旁路）。**此项须在 release 分支核实，是「退回流水不再带 _BACK 后缀/UUID」验收成立的前置**，已列为 §6 待产研讨论首项。

### 覆盖判断

- 不覆盖（现状多套取值 + fin-point-mall 回滚不传，gap = 「业务单号1」传值口径不统一）。
- 需改造：把 jd-sep 各写入点 + fin-point-mall 扣减/回滚统一为「兑换单号」格式，正向扣减与逆向退回保持一致。
