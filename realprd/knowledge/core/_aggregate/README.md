# Core 横切聚合层索引

> 本目录是对 knowledge/core/ 9 个模块 Core 的**横切派生视图**，供跨模块知识快速定位。
> **细节以各模块 core 文件为准**；本层与模块 core 冲突时，以模块 core 为真相源。
> 每条聚合条目都带 `[core:{模块}.md §X]` 指针，可回溯到来源。

## 文件清单

| 文件 | 用途 | 何时查 |
|------|------|-------|
| call-chains.md | 调用链路 / 系统关系 / 上下游依赖全景 | 需要跨模块链路、外部系统依赖、MQ 流向时 |
| config-and-rules.md | 配置能力 / 计算规则 / 业务玩法 | 需要推档位/选卡/状态机/活动类型/玩法/开关时 |

## 按问题类型的查询指针

| 我想查... | 看这里 |
|----------|-------|
| 某业务链路完整走了哪几步 | call-chains.md §1 |
| 某链路调用了哪些外部系统 | call-chains.md §2 |
| 卡中台一共依赖哪些外部系统 | call-chains.md §2（业务口径18个 / 代码口径40 Consumer·23命名空间双口径） |
| 某 MQ topic 谁生产谁消费 | call-chains.md §3 |
| 转赠两阶段履约的 MQ 链路 | call-chains.md §3 末 |
| 按SKU查适用卡/vendor按商家批量查的链路 | call-chains.md §1 商详展示域 |
| 哪些能力是可配置的（不发版可调） | config-and-rules.md §1 |
| 某降级开关关闭后的行为 | config-and-rules.md §1.1 |
| 推档位有哪几种模式、怎么算 | config-and-rules.md §2.1 |
| 选卡 PK 的完整优先级 | config-and-rules.md §2.2 |
| 余额/力度比/折扣怎么算（含各场景 scale 精度） | config-and-rules.md §2.3 |
| 状态机门禁、幂等机制 | config-and-rules.md §2.4 |
| 提单档位校验门禁（防错档/篡改） | config-and-rules.md §2.4 |
| 某玩法（信用充/月卡/代我充/膨胀金升级/月卡双余额门禁）的机制 | config-and-rules.md §4 |
| 某活动类型支持哪些操作 | config-and-rules.md §3 |

## 使用约定

- 本层是**快速入口**，不是真相源。PRD 撰写时，先用本层定位，再进对应 core 文件读细节和溯源。
- 本层随 core 层更新：core 变更后，横切视图相关条目需同步（见 index.md 新鲜度）。
- 代码级黑话的业务翻译见 `knowledge/domain/glossary.md`。
