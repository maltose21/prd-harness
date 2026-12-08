# jingbean_erp 接口契约（api）

> 单应用真实接口事实层。来源：docs/training/arch-analysis/07-jingbean_erp.md（§3/§7）+ 源码核实。
> 技术名（Service/方法/alias）仅作 file:line 证据，PRD 输出用业务语言。

## 核心 Service 入口（对外 JSF Provider）

| 入口 | JSF alias | 职责 | 关联规则 | 证据 |
|------|-----------|------|---------|------|
| JingbeanService | `general:0.0.1` | 豆池创建/追加/调拨/调用方注册/业务授权/接口权限设置/查询全套 | BR-BGT-*, BR-AUTH-001~004 | `spring-config-jsf.xml:44-46` |
| PoolBalanceCacheService | `bean_pool` | 豆池余额缓存 增加/扣减/查询 | BR-CACHE-001~004 | `spring-config-jsf.xml:60-62` |
| UseRuleService | `commercialization-bmall-local` | 使用规则 CRUD（商业化 bmall 调用） | BR-CML-001~003 | `spring-config-jsf.xml:50-52` |
| PointInfoRpcFacade | `commercialization-bmall-local` | 积分类型管理（商业化 bmall 调用） | BR-CML-004~006 | `spring-config-jsf.xml:56-58` |
| ActivityAlarmService | `bean_pool_test` | 按豆池主动触发阈值报警（京豆 core 触发） | BR-ALARM-004 | `spring-config-jsf.xml:64-66` |
| BeanPoolQueryJsfService | `bean_pool_test` | 豆池授权查询 + 方法级权限校验（消费方/SDK 调用） | BR-AUTH-005/006 | `spring-config-jsf.xml:69-71` |

> 业务逻辑层入口：对外 JSF Provider（`general:0.0.1`）实际发布的是 `JingbeanServiceJsfImpl.java`（931 行，bean id `jingbeanServiceJsf`，即 spring-config-jsf.xml:10+44-46 的 provider ref）；`JingbeanServiceImpl.java`（923 行，rest/impl，类上为 `@Controller`，走 web/action 路径，**非 JSF provider**）是逻辑等价的双发布版。两者业务规则一致，本文 BR 行号引用统一锁定在 `JingbeanServiceImpl`（行号以该文件为准），变更时两份需同步（见 common-risks 双发布风险）。核心管理逻辑在 `JingbeanManagerServiceImpl.java`（约 450 行）。[arch-analysis §9]

## 豆池创建主流程调用链

```
JingbeanService.createActivity（JingbeanServiceImpl:95-229）
  → 入参强校验（14 项缺一即失败，顺序短路）        [BR-BGT-001]
  → 营销属性默认值回填（is_marketing 缺省 0）       [BR-BGT-002]
  → 默认值回填（site/pointType/tenant，受 defaultSwitch 控制）  [BR-BGT-003]
  → 落库豆池主表（JingbeanManagerServiceImpl:213-282；mysql/BusinessAccount.xml:171-183）
  → 写部门/组织费用分摊明细（JingbeanManagerServiceImpl:222-241）
  → 写余额缓存（set；失败 businessAlarm 告警不阻断，重试一次）  [BR-CACHE-* / 降级]
  → 异步发余额比对 MQ（poolCompareTopic）           [BR-BGT-014]
```

## 豆池额度追加调用链

```
JingbeanService.appendJingbean（JingbeanServiceImpl:420-477）
  → DB 累加 Balance/TotalBalance + 重置 AlarmStatus=0（mysql/BusinessAccount.xml:156-169）  [BR-BGT-008/009]
  → 缓存同步 incrBy（JingbeanServiceImpl:457）
  → 异步发余额比对 MQ
```

## 豆池间调拨调用链（事务 + 幂等）

```
JingbeanService.allocatBalance（JingbeanServiceImpl:744-788）
  → 金额上限校验（>2000000000 直接拒绝）            [BR-BGT-005]
  → VO 自校验（金额>0，uuid/userErp/sourceId/targetId 非空）  [BR-BGT-006]
  → 插 UUID 防重表（主键冲突→"防重未通过"）         [BR-BGT-004]
  → @Transactional：源池扣减(SQL 行级 >=0 保护) + 目标池追加 + 源/目标双明细  [BR-BGT-007/013]
      源池扣减返回 0 行 → 抛异常整体回滚
  → 缓存同步：源 decrBy / 目标 incrBy
  → 异步发余额比对 MQ
```

## 预算审批主流程

```
ApprovalService.add 申请（ApprovalServiceImpl:144-173）
  → 生成交易号 bizNo 作 uuid + 写审批记录 + 逐条写部门分摊明细（同事务）  [BR-BGT-012]
ApprovalService 审批（ApprovalServiceImpl:185-246）
  → 通过(status=2)/驳回(3)/修改通过(4)                [BR-BGT-010]
  → 通过/修改通过：事务化同步豆池（先 update 追加，无记录则 insert 新建；审批记录更新失败整体回滚）  [BR-BGT-011]
```

## 授权与权限校验调用链

```
调用方注册：JingbeanService.createCallerManage（JingbeanServiceImpl:484-528）
  → callerErp 唯一性检查，已注册返回原 callerId      [BR-AUTH-001]
业务授权：JingbeanService.createCallerBusiness（JingbeanServiceImpl:535-593）
  → callerId+businessId 组合唯一校验                  [BR-AUTH-002]
  → 至少勾选一个接口权限位                            [BR-AUTH-004]
  → 颁发 DES3 加密 authorizeKey                       [BR-AUTH-003]
接口级权限校验：BeanPoolQueryJsfService（BeanPoolQueryJsfServiceImpl:66-95）
  → 按 callerId+businessId+site 查授权
  → methodName 映射权限码，按"|"拆分已授权位逐一比对，命中才放行  [BR-AUTH-005/006]
```

## 余额缓存调用链

```
PoolBalanceCacheService（PoolBalanceCacheServiceImpl:38-214）
  增加 incr / 扣减 decr / 查询 get
  → 入参校验（businessId 非空且 amount>0）            [BR-CACHE-002]
  → 扣减后为负 → 立即等额回补 + 返回"超出豆池余额"     [BR-CACHE-001]
  → 查询 miss → businessAlarm 告警 + 降级查 DB 取 Balance 回填  [BR-CACHE-003/004]
```

## 核心入参/出参（业务语言）

- **豆池创建入参**：操作人 ERP、初始额度、业务类型与子类型、业务名称、起止有效期、申请日期、一二级部门 id+名称、启用状态；可选营销标识与营销有效天数、过期规则、报警配置（阈值/类型/邮件/电话）、站点/积分类型/租户。
- **豆池创建出参**：创建结果、豆池标识（businessId）。
- **调拨入参**：防重序列号(uuid)、操作人 ERP、源豆池、目标豆池、调拨金额。
- **调拨出参**：调拨结果、响应码（成功/防重未通过/金额超限/余额不足等）。
- **授权入参**：调用方 ERP/标识、业务标识、站点、勾选的接口权限位集合。
- **授权出参**：授权结果、授权密钥(authorizeKey)。
- **余额缓存入参**：豆池业务标识、操作金额（>0）。
- **余额缓存出参**：响应码（0000 成功/0006 超出豆池余额/0007 豆池不存在 等，见 data-model.md 响应码表）。

## 跨系统接口

接收（作为被调方，对外 Provider）：见上"核心 Service 入口"表。

发起（作为调用方，JSF Consumer）：
| 调用方(jingbean_erp) | 被调方 | alias | 场景 | 证据 |
|---------------------|--------|-------|------|------|
| TransactionResourceJsf 客户端 | 京豆SOA核心 `org.JingBean.core.corejsf` | `general:0.0.1` | 交易资源相关操作（带 token） | `spring-config-jsf.xml:33-36` |
| HistoryDataSearchFacade 客户端 | jpos-rpc `com.jd.jpos.rpc.jsf` | `general:0.0.1` | 历史数据查询 | `spring-config-jsf.xml:74-76` |
| GrantService 客户端 | 咚咚 `com.jd.dd.open.gw.api` | `ee_test` | 推送咚咚消息给活动关注人 | `spring-config-jsf.xml:80-83` |

> HRM SOAP 部门信息查询（jingBeanErp-rpc）当前 `spring-config-rpc.xml` 已整体注释，能力停用。[arch-analysis §7]
