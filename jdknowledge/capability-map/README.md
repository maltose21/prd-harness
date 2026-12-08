# 能力地图

> 能力地图只做“业务能力 ↔ 模块/仓库 ↔ 调用链”的索引，不承载业务规则本体。业务规则本体在 `product-prd-framework/03_domain_packs/<域>/`，代码事实在 `applications/<仓>/system_facts/`。

## 阶段边界

- P0+P1：建立目录、数据契约和仓库域归属清单。
- P2：逐仓源码重提每仓能力清单，写入 `applications/<仓>/system_facts/`，并向 `p2-capability-inbox.yaml` 追加候选能力。
- P4：把候选能力整理成可路由的能力图，并用真实需求验证。

## Route Index 契约(v0.5)

`capability-index.yaml` 的 `route_indexes.by_business_action` 已对齐 v0.5 route_index 契约；它不是普通能力清单，而是 G2 场景路由读取的业务动作索引。每条路由必须保留现有 `matched_capabilities`，并补齐以下字段：

| 字段 | 作用 | 示例 |
|---|---|---|
| `route_id` | 稳定 ID，便于跨文档引用 | `ROUTE-FIN-001` |
| `id` | v0.5 语义 ID，便于机器按域检索 | `finance.rollback_correction` |
| `action` | 主业务动作 | `回滚/冲正` |
| `keywords` | 主关键词集合 | `["回滚", "冲正"]` |
| `aliases` | 同义词/用户说法，扩大命中面 | `["退京豆", "消费回滚"]` |
| `domain` | 默认命中的主业务域 | `finance` |
| `risk_tags` | 风险标签，决定加载哪些风险规则 | `["资损", "幂等性"]` |
| `load_mode` | 知识加载强度 | `必加载` |
| `freshness` | 最近业务事实验证日期 | `2026-09-06` |
| `confidence` | 路由准确率 | `high` |
| `lane_default` | 默认评审泳道 | `standard` |
| `fallback_strategy` | 未命中时的兜底策略 | `检查 aliases 后加载全域` |

### 使用方式

1. G2 读取用户需求，先匹配 `action` 和 `keywords`，未命中再匹配 `aliases`。
2. 命中后返回 `domain`、`secondary_domains`、`matched_capabilities` 和 `risk_tags`，供后续加载域包与系统事实。
3. 根据 `lane_default` 建议评审泳道；命中 `full` 或 `BLOCKED_source_missing` 时不得降级为快车道。
4. `freshness` 超过 3 个月的条目进入复核队列；复核前只能作为 `needs_confirmation` 线索。
5. 命中 `asset`、`asset-shop` 相关条目时，只能输出 `BLOCKED` 和已可证京豆侧影响，不得补写资产侧规则。

### 维护规则

- 新增业务动作时，必须补齐上表字段，不得只追加 `matched_capabilities`。
- `route_id` 使用 `ROUTE-<域前缀>-<三位数>`，同域递增且不得复用。
- `aliases` 优先从 `03_domain_packs/<域>/02_terms_and_concepts.md` 和对应 `system_facts` 提取；新增 PM 现网说法后要回填来源。
- `risk_tags` 从 `03_domain_packs/<域>/09_common_mistakes.md` 和对应 `common-risks.md` 归纳，保持业务风险术语一致。
- 不得删除 `primary_repo`、`supporting_repos`、`matched_capabilities` 或既有 source-backed 调用边。

## 禁止

- 禁止从 `legacy/` 抽旧规则当能力事实。
- 禁止在没有源码事实时推断调用链。
- `asset`、`asset-shop` 源码未到前，相关能力必须标 `BLOCKED`。
