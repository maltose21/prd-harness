# 架构横切聚合层索引

> 本目录是对积分商城代码来源知识（`code-context/` 各仓 + `business-rules.md` + `capability-map.md`）的**横切派生视图**，供跨模块/跨仓知识快速定位。
> **细节以各来源文件为准**；本层与来源冲突时，以来源为真相源。
> 每条聚合条目带 `[← 来源文件 §X]` 指针，可回溯。
> 遵循奥卡姆：已有完整横切视图的维度（调用链）不重复造，做薄指针指向来源。

## 文件清单

| 文件 | 用途 | 何时查 | 形态 |
|------|------|-------|------|
| call-chains.md | 调用链路 / 系统关系 / 上下游依赖 / MQ 流向 | 需要跨仓链路、外部系统依赖、MQ 流向时 | **薄指针** → 指向已有 `architecture/cross-calls.md`（13 节完整视图）|
| config-and-rules.md | 配置能力 / 计算规则 / 业务玩法（库存/限购/扣减/幂等/状态机/降级）| 需要"某玩法怎么算/某开关关了怎样/状态机门禁"时 | **新聚合** → 派生自 business-rules + code-context |

## 按问题类型的查询指针

| 我想查... | 看这里 |
|----------|-------|
| 兑换两链路（老/新）怎么分流 | call-chains.md → cross-calls §1 |
| 某链路调了哪些外部系统 | call-chains.md → cross-calls §10 |
| 积分商城依赖哪些外部系统 | call-chains.md → cross-calls §10 + §7（京豆余额分层）|
| ERP 6 类 MQ 谁监听 | call-chains.md → cross-calls §8 |
| 京豆余额扣减落到哪（门面/账本）| call-chains.md → cross-calls §7 |
| 京豆生态 23 仓内部关系 | call-chains.md → cross-calls §11 |
| 库存怎么扣、缓存 vs DB 谁是真相 | config-and-rules.md §1 |
| 限购在哪几级限、怎么算 | config-and-rules.md §2 |
| 兑换 Saga 状态机门禁/幂等 | config-and-rules.md §3 |
| 积分扣减顺序、多后端路由规则 | config-and-rules.md §4 |
| 某商品类型支持哪些操作（可取消/需支付）| config-and-rules.md §5 |
| 某降级开关关闭后行为 | config-and-rules.md §6 |

## 使用约定

- 本层是**快速入口**，不是真相源。PRD 撰写时先用本层定位，再进来源文件读细节和溯源。
- 本层随 code-context 更新：`/sync-core` 写完 code-context 后，需同步本层相关条目（见 `/sync-core` Step6.3）。
- 代码级黑话的业务翻译见 `domains/finance/knowledge/glossary.md`。
