# 卡中台 Worker 定时任务能力文档

## 概述

卡中台使用 Quartz 调度框架管理定时任务，共 **5 个活跃 Worker Job**（1个已废弃）。所有任务使用 `SimpleTrigger` 固定间隔触发，通过 `CustomJobFactory` 支持 Spring 依赖注入，使用分布式锁防止并发执行。

---

## 调度配置总览

| 任务 | 执行间隔 | 启动延迟 | 分布式锁时长 |
|------|---------|---------|------------|
| AsyncRechargeDaemonJob | **5秒** | 1秒 | 配置化 |
| AbnormalDataMonitorJob | **90秒** | 1秒 | 30秒 |
| ClaimFundFlowRetryJob | **60秒** | 1秒 | 30秒 |
| ClaimFundRetryCountJob | **60秒** | 1秒 | 30秒 |
| ClaimFundXbpAgentAskJob | **120秒** | 1秒 | 120秒 |
| ~~SubmitRechargeJob~~ | ~~未调度~~ | - | - |

---

## 一、AsyncRechargeDaemonJob — 异步充值守护任务

| 项目 | 内容 |
|------|------|
| **类路径** | `com.jd.trade.card.integrate.service.job.AsyncRechargeDaemonJob` |
| **执行间隔** | 每 5 秒 |
| **开关** | `metaData.isAsyncRechargeOn()` |
| **用途** | 扫描待充值/断点续传订单，异步提交充值执行，管理重试次数 |

### 核心处理逻辑

```
1. 检查开关（isAsyncRechargeOn），降级则跳过
2. 获取分布式锁（锁时长由 metaData.getAsyncRechargeTaskLockPeriod() 配置）
3. 遍历所有分表（tableNum 张），调用 cardRechargeOrderService.pullSubmitableOrderList 扫描待执行订单
4. 对每个订单检查重试次数：
   - 超过限制（metaData.getRechargeRetryTimesLimit()）→ 标记为终态 RETRY_FINAL_DONE，不再重试
   - 未超限 → 重试次数+1，更新数据库
5. 根据订单活动类型获取对应 RechargeService（通过 RechargePipLineUtils 路由），
   提交到 asyncRechargeTaskExecutor 线程池异步执行充值
```

### 依赖服务

| 服务 | 用途 |
|------|------|
| CardRechargeOrderService | 查询待充值订单/更新订单状态和重试次数 |
| RechargePipLineUtils | 根据活动类型路由到对应 RechargeService |
| RechargeService.doSubmitRecharge | 实际充值执行 |
| LifeCacheUtil | 分布式锁 |
| MetaData | 配置中心（开关、锁时长、重试限制） |
| asyncRechargeTaskExecutor | 线程池 |

### 异常处理/重试机制

- **业务级重试**: 通过订单 ext 字段中的 `retryTimes` 计数，超阈值后标记终态
- **任务级**: 每张表独立 try-catch，单表异常不影响其他表
- **全局**: 外层 try-catch + UMP 错误上报
- **周期兜底**: 每 5 秒自动重新扫描

---

## 二、AbnormalDataMonitorJob — 异常数据监控任务

| 项目 | 内容 |
|------|------|
| **类路径** | `com.jd.trade.card.integrate.service.job.AbnormalDataMonitorJob` |
| **执行间隔** | 每 90 秒 |
| **开关** | `metaData.isExceptionJobSwitch()` |
| **用途** | 扫描充值订单中的异常数据，通过 error 日志触发告警 |
| **部署环境** | 预发环境 |

### 核心处理逻辑

```
1. 获取分布式锁（30秒），防止并发
2. 检查开关（isExceptionJobSwitch），关闭则跳过
3. 遍历所有分表（tableNum 张），对每张表执行两类异常扫描：
   a. processExceptionStatus：扫描"部分成功后未继续"的订单
      - 根据配置的异常状态列表和时间段筛选
      - 以 logger.error 输出（触发日志关键词监控告警）
   b. processLongTimeStayStatus：扫描"长时间停留在等待状态"的订单
      - 根据配置的等待状态列表和时间段筛选
      - 以 logger.error 输出
```

### 依赖服务

| 服务 | 用途 |
|------|------|
| CardRechargeOrderService | 查询异常状态订单列表 |
| LifeCacheUtil | 分布式锁 |
| MetaData | 配置（开关、异常状态列表、时间段） |

### 异常处理/重试机制

- 每张表独立 try-catch，单表异常不影响其他表
- 外层 try-catch + UMP 错误上报
- 无自动重试，依赖 90 秒周期性执行

---

## 三、ClaimFundFlowRetryJob — 自助认款流水重试任务

| 项目 | 内容 |
|------|------|
| **类路径** | `com.jd.trade.card.integrate.service.job.ClaimFundFlowRetryJob` |
| **执行间隔** | 每 60 秒 |
| **开关** | `metaData.isClaimFundRetryOn()` |
| **用途** | 处理认款流程中 XBP 流水的异常/积压数据，进行重试 |

### 核心处理逻辑

```
1. 通过 ApplicationContextUtils 手动获取 Bean（init方法）
2. 检查开关（isClaimFundRetryOn），关闭则跳过
3. 获取分布式锁（带环境标识的 lockKey，30秒）
4. 调用 claimFundBizService.processBacklogExceptionForXbp() 处理积压的异常认款数据
5. finally 中主动释放锁 lifeCacheUtil.unLock(lockKey)
```

### 依赖服务

| 服务 | 用途 |
|------|------|
| ClaimFundBizService.processBacklogExceptionForXbp() | 核心认款积压重试逻辑 |
| LifeCacheUtil | 分布式锁（带环境标识） |
| MetaData | 配置/开关 |
| EnvHelper | 环境标识（区分多环境锁key） |

### 异常处理/重试机制

- 外层 try-catch + UMP 错误上报
- finally 确保释放锁
- 无单次内重试，依赖 60 秒周期重复执行

---

## 四、ClaimFundRetryCountJob — 自助认款异常重试任务

| 项目 | 内容 |
|------|------|
| **类路径** | `com.jd.trade.card.integrate.service.job.ClaimFundRetryCountJob` |
| **执行间隔** | 每 60 秒 |
| **开关** | `metaData.isClaimFundRetryOn()` |
| **用途** | 处理认款流程中的异常数据（非积压型，错误计数相关） |

### 核心处理逻辑

```
1. 通过 ApplicationContextUtils 手动获取 Bean
2. 检查开关（isClaimFundRetryOn），关闭则跳过
3. 获取分布式锁（带环境标识的 lockKey，30秒）
4. 调用 claimFundBizService.processExceptionForXbp() 处理认款异常数据
5. finally 中主动释放锁
```

### 依赖服务

| 服务 | 用途 |
|------|------|
| ClaimFundBizService.processExceptionForXbp() | 核心认款异常处理逻辑 |
| LifeCacheUtil | 分布式锁 |
| MetaData | 配置/开关 |
| EnvHelper | 环境标识 |

### 异常处理/重试机制

- 外层 try-catch + UMP 错误上报
- finally 确保释放锁
- 周期 60 秒自动重复

### 与 ClaimFundFlowRetryJob 的区别

| 维度 | FlowRetryJob | RetryCountJob |
|------|-------------|---------------|
| 调用方法 | processBacklogExceptionForXbp() | processExceptionForXbp() |
| 处理目标 | 积压数据（长时间未处理） | 异常数据（处理出错） |
| 配合关系 | 两者共同保障认款流程的可靠性 | |

---

## 五、ClaimFundXbpAgentAskJob — XBP智能审核轮询任务

| 项目 | 内容 |
|------|------|
| **类路径** | `com.jd.trade.card.integrate.service.job.ClaimFundXbpAgentAskJob` |
| **执行间隔** | 每 120 秒（2分钟） |
| **开关** | `metaData.isXbpAgentOn()` |
| **用途** | 定期轮询 XBP Agent 智能审核的异步结果 |

### 核心处理逻辑

```
1. 通过 ApplicationContextUtils 手动获取 Bean
2. 检查开关（isXbpAgentOn），关闭则跳过
3. 获取分布式锁（带环境标识，锁时长 2 分钟）
4. 调用 claimFundBizService.processAgentCall() 处理 Agent 审核调用
   - 查询待审核的认款单
   - 向 XBP Agent 发起审核请求
   - 处理审核结果并更新认款单状态
5. finally 中主动释放锁
```

### 依赖服务

| 服务 | 用途 |
|------|------|
| ClaimFundBizService.processAgentCall() | 核心 Agent 轮询逻辑 |
| LifeCacheUtil | 分布式锁 |
| MetaData | 配置/开关 |
| EnvHelper | 环境标识 |

### 异常处理/重试机制

- 外层 try-catch + UMP 错误上报
- finally 确保释放锁
- 周期 2 分钟自动重复

---

## 六、SubmitRechargeJob — 提交充值任务（已废弃）

| 项目 | 内容 |
|------|------|
| **类路径** | `com.jd.trade.card.integrate.service.job.SubmitRechargeJob` |
| **状态** | **未调度（已被 AsyncRechargeDaemonJob 替代）** |
| **用途** | AsyncRechargeDaemonJob 的早期版本，无重试计数管理 |

### 说明

此 Job 代码仍存在，但 `spring-config-worker.xml` 中的 `submitRechargeTrigger` 实际绑定的是 `AsyncRechargeDaemonJob`，因此 SubmitRechargeJob 当前未被调度。

与 AsyncRechargeDaemonJob 的主要区别：
- **无重试次数管理**（不会标记 RETRY_FINAL_DONE）
- 直接调用 `CommonSubmitRechargeServiceImpl.doSubmitRecharge`（无策略路由）

---

## 七、CustomJobFactory — 自定义Job工厂（基础设施）

| 项目 | 内容 |
|------|------|
| **类路径** | `com.jd.trade.card.integrate.service.job.CustomJobFactory` |
| **用途** | 解决 Quartz Job 实例无法使用 Spring 依赖注入的问题 |
| **继承** | `SpringBeanJobFactory` |

### 实现方式

```java
@Override
protected Object createJobInstance(TriggerFiredBundle bundle) throws Exception {
    Object job = super.createJobInstance(bundle);
    beanFactory.autowireBean(job);  // 对 Quartz 创建的实例执行 Spring 自动注入
    return job;
}
```

---

## 八、公共设计模式

| 模式 | 说明 |
|------|------|
| **分布式锁** | 所有 Job 通过 `LifeCacheUtil.tryLock/unLock` 保证单机执行，防止多实例并发 |
| **配置化开关** | 所有 Job 可通过 MetaData 配置中心实时关闭（降级） |
| **环境隔离** | ClaimFund 系列 Job 的 lockKey 带环境标识，支持多环境部署 |
| **分表遍历** | 充值类 Job 遍历所有分表，单表异常不影响整体执行 |
| **UMP监控** | 所有 Job 异常时上报 UMP 打点，支持告警 |
| **线程池隔离** | 充值执行通过 `asyncRechargeTaskExecutor` 线程池异步化，不阻塞调度线程 |
| **手动获取Bean** | ClaimFund 系列 Job 通过 `ApplicationContextUtils` 在 init 中手动获取 Bean，规避 Quartz 生命周期问题 |

---

## 九、任务协作关系

```
充值履约链路:
  MQ(收礼/退回消息) → 创建充值订单(INIT状态)
       ↓
  AsyncRechargeDaemonJob(5s) → 扫描INIT订单 → 异步提交充值
       ↓                              ↓
  充值成功 → 终态              充值失败 → retryTimes+1
       ↓                              ↓
  RechargeCompleteMqProducer      超过限制 → RETRY_FINAL_DONE
                                   未超限 → 下一轮重试

认款审批链路:
  createClaimFund(JSF) → 创建认款单 → XBP提交审批
       ↓
  ClaimFundXbpAgentAskJob(120s) → 轮询XBP Agent结果
       ↓
  ClaimFundFlowRetryJob(60s) → 处理积压的XBP流水
       ↓
  ClaimFundRetryCountJob(60s) → 处理异常的XBP数据
       ↓
  MqKaApplyResultHandler(MQ) → 接收KA审核最终结果

监控链路:
  AbnormalDataMonitorJob(90s) → 扫描异常订单 → error日志 → 告警
```
