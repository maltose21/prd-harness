# PRD 过程规则 — 积分商城域专属补充（domain overlay）

> 本文件是 `common/knowledge/prd-process-rules.md` 的领域补充。
> 通用文件定义"追问路由分类、模块聚焦方法、待产研讨论格式"等跨域方法；
> 本文件提供积分商城双架构（jd-sep 老 / fin-point-mall 新）下的域专属判定规则。
> 加载时：通用文件 + 本域文件合并使用。

---

## 一、架构路由补充规则（对应通用 §一）

当问题涉及 jd-sep 和 fin-point-mall 交叉的技术约束时：
- 功能归属不明确 → `🏗️ 架构决策`（需要明确落在哪个系统）
- 已有架构原则可判定 → 直接引用 `domains/finance/knowledge/architecture/capability-map.md` 标注归属
- 新老系统切换期的兼容性问题 → `🔧 待产研讨论` + `🏗️ 架构决策` 双标记

---

## 二、积分商城模块清单（对应通用 §三 模块聚焦）

- **兑换**（exchange）— 积分兑换商品的核心交易流程，见 `applications/exchange/knowledge/`
- **商品库存**（ware-stock）— 商品管理、SKU、库存分片与预占，见 `applications/ware-stock/knowledge/`
- **积分支付**（point-pay）— 积分扣减、回滚、混合支付、台账，见 `applications/point-pay/knowledge/`

涉及 jd-sep 和 fin-point-mall 交叉的技术约束时，需在模块聚焦阶段明确：
- 当前需求主要落在哪个仓库
- 是否涉及跨仓库调用（参考 `domains/finance/knowledge/architecture/cross-calls.md`）
- 迁移状态是否影响本次需求（参考 `domains/finance/knowledge/architecture/migration-status.md`）

---

## 三、积分商城典型待产研讨论场景（对应通用 §四）

- 新老架构切换期间的数据一致性问题 → 影响兑换结果的可靠性
- 库存分片跨仓库预占的延迟 → 影响用户下单体验
- jd-sep 和 fin-point-mall 接口兼容性 → 影响功能上线节奏

---

## 四、能力归属交叉校验（对应通用 §六.2 术语表验证）

术语表验证系统归属时，积分商城额外执行：
- 同时读取 `domains/finance/knowledge/architecture/capability-map.md`，校验能力归属于 jd-sep 还是 fin-point-mall
- BRD 中标注的系统归属与能力矩阵不一致时，标记为 `🏗️ 架构决策` 待确认
