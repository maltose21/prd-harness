# 知识关联图索引

> 基于 codegraph 分析和知识库内容自动生成。记录知识节点之间的引用关系。

## 业务规则 → 代码实现 映射

| 规则 ID | 规则名称 | 实现位置 | 验证状态 |
|---------|---------|---------|---------|
| BR-INC-001 | 发放风控校验 | jifen-soa: IncomeJfRiskExt | ✅ |
| BR-INC-002 | 发放前置检查 | jifen-soa: IncomeJfCheckExt | ✅ |
| BR-INC-003 | 业务方扩展隔离 | jifen-soa: extension-jd/huaguan/bq | ✅ |
| BR-CSM-001 | 消费前置检查 | jifen-soa: ConsumeJfCheckExt | ✅ |
| BR-CSM-002 | 普通+强制两种消费 | jifen-soa: Consume + EnforceConsume | ✅ |
| BR-CSM-003 | 消费支持回滚 | jifen-soa: RollbackJfDomainService | ✅ |
| BR-BAL-003 | 过期定时触发 | jifen-soa-job: ExpireJfDomainService | ✅ |
| BR-POP-001 | 商家先充后发 | pop-bean: BeanAccountWriteService | ✅ |
| BR-POP-005 | 发放校验 | pop-bean: BeanValidateService | ✅ |
| BR-POP-006 | 异常回收 | pop-bean: BeanRecoverPlanWriteService | ✅ |
| BR-POP-008 | 实际入账调用核心引擎 | pop-bean: RPC调用链 → jifen-soa | ✅ |
| BR-ACT-003 | 接口白名单 | jifen-soa: ActivityInterfaceWhiteService | ✅ |

## 宪法 → 业务规则 映射

| 宪法条目 | 关联的业务规则 | 关系 |
|---------|-------------|------|
| CONST-001 幂等保障 | BR-INC-004, BR-POP-008 | constrains |
| CONST-004 风控前置 | BR-INC-001, BR-INC-002, BR-CSM-001 | implemented_by |
| CONST-005 扩展点隔离 | BR-INC-003 | implemented_by |
| CONST-006 先充后发 | BR-POP-001 | implemented_by |
| CONST-007 计划审核制 | BR-POP-002, BR-POP-003 | implemented_by |
| CONST-008 异常可回收 | BR-POP-006, BR-CSM-002 | implemented_by |

## 模块 → 代码系统 映射

| 模块 (MOD-) | 主要代码系统 | 关系 |
|------------|------------|------|
| MOD-income | jifen-soa (core + general-service) | implemented_by |
| MOD-consume | jifen-soa (core + general-service) | implemented_by |
| MOD-balance | jifen-soa (core + job) + marketingbeans | implemented_by |
| MOD-pop-bean | pop-bean + pop-bean-man | implemented_by |
| MOD-activity | jifen-soa (service + common-service) | implemented_by |

## 悬空节点（有引用但未填充）

| 引用 ID | 被谁引用 | 状态 |
|---------|---------|------|
| BR-INC-004 | CONST-001 | ⚠️ 规则内容待细化（发放入口统一收敛） |

## 矛盾检测

| 节点 A | 节点 B | 矛盾描述 | 状态 |
|--------|--------|---------|------|
| — | — | 暂未发现矛盾 | ✅ |
