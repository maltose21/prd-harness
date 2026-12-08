---
name: jdbean-ground-check
description: |
  京豆知识库健康检查流程。/ground-check 命令、新 session 开始或季度回顾时调用,查 8 维度:文件完整性/L0索引一致性/路由网关覆盖/内容质量/过期/能力地图一致性/概念覆盖/评测资产就绪。
  过期项需询问 PM(有交互),不 fork。只读检查+报告(仅追加 _meta),不改知识内容、不写业务规则。
when_to_use: |
  - /ground-check 命令、新 session 开始想确认知识库状态、季度回顾
  - 用户说"检查知识库健康/有没有过期/格式对不对/图谱一致吗"
  - system_facts 变更后想确认 L0 索引没有漂移
  - 不用于:写入知识(harvest/distill)、矛盾检测(contradiction-detector)、PRD 验证(completeness-checker)
effort: max
---

# Ground Check — 知识库健康检查

> 检查对象是 P5 现行结构：`applications/<repo>/system_facts/`（7 类文件 + README 稳定ID索引表）、`product-prd-framework/`（9 层 + route_index 网关）、`capability-map/`、`knowledge/_index/cards.json`（L0 派生索引）。
> 旧结构（`applications/<repo>/knowledge/`、`domains/*/knowledge/`、`common/knowledge/`、`legacy/`）不是检查对象，命中只提示"旧路径残留"，不按缺失报错。

## 检查维度

### 1. 文件完整性

应用列表以 `capability-map/repo-domain-registry.yaml` 为准（26 仓：24 可用 + asset/asset-shop BLOCKED）。

```
对每个应用：
  applications/<repo>/system_facts/ 存在且含七类文件（README / responsibilities / capabilities / business-rules / data-model / events / common-risks）→ ✅
  缺任一 → ❌ 标记缺失
  asset / asset-shop → 只检查 BLOCKED 标记是否存在（README 标 BLOCKED_source_missing），不检查内容
```

额外检查：
- 总账层：`REPO-MAP.md`、`asset-index.yaml`、`README.md`、`CLAUDE.md`、`docs/PROGRESS.md` 存在且相互不打架
- 治理层：`product-prd-framework/_meta/`（index.yaml、source-registry.yaml、freshness.yaml + 4 个留痕文件 evolution-log/conflicts/scope-filter-log/graph——存在且表头未被破坏）
- 域包层：7 个域目录（finance/mall/sep/shoppingbeans/jobs/budget/board）各有 README + 11 模块文件

### 2. L0 索引一致性（本次新增）

跑 `bash hooks/build-card-index.sh`，看构建告警：

```
1. README 登记漂移
   构建告警 "在 README 索引表登记但未在正文定位到" > 0 条 → ❌ Error: 登记与正文漂移，逐条列出
   → 修复：改 README 表或正文（以正文为准），再重建

2. 索引新鲜度
   cards.json 的 generated_at 距今超过 system_facts 最后修改时间 → ⚠️ Warning: 索引过期，需重建
   → 修复：bash hooks/build-card-index.sh

3. 抽查查询通道
   bash hooks/query-cards.sh --id <任一稳定ID> 有命中 → ✅
   bash hooks/query-cards.sh --anchor <任一代码锚点> 有命中 → ✅
   无命中（索引损坏）→ ❌
```

### 3. 路由网关覆盖

读 `product-prd-framework/00_global/route_index.yaml`：

```
1. entries 的 required_sources 里每个 path → 文件真实存在
   不存在 → ❌ Error: "route {route_id} 的 required_source {path} 不存在（路由命中即失败）"

2. 高风险关键词覆盖
   capability-index by_business_action 的 action → route_index 有对应 entry
   缺失 → ⚠️ Warning: "能力地图有 {action} 但 route_index 无对应路由"

3. BLOCKED 仓引用
   required_sources/optional_sources 引用 asset / asset-shop 且未标 BLOCKED → ❌
```

### 4. 内容质量

- business-rules 规则行没有 `last_verified:` → ⚠️ 缺少验证时间
- TRD 节的规则没有 `(来源:TRD-批次N` → ⚠️ TRD 事实缺来源标记
- 域包正文规则引用旧路径（`knowledge/`、`legacy/`）→ ❌ 旧口径污染
- 域包 02_terms 出现代码类名（面向 PM 的文档）→ ⚠️ 技术细节泄漏

### 5. 过期检查

读 `product-prd-framework/_meta/freshness.yaml` 的 TTL 规则，比对 system_facts 各条 `last_verified`：

```
code_fact 超 30d / trd_verified 超 90d / trd_desc 超 60d / business_rule 超 90d → 转 stale 提示
超期项列表 → 询问 PM：确认仍有效（刷新 last_verified）/ 已变（走 /sync-core 重提）/ 下线
```

### 6. 能力地图一致性

读 `capability-map/capability-index.yaml` + `repo-domain-registry.yaml`：

```
1. Dangling repos
   capability-index 引用的 repo → repo-domain-registry 有登记
   找不到 → ❌ Error: "能力地图引用 {repo} 但仓域登记不存在"

2. 边的来源标记
   inferred 边未显式标 [需确认] → ❌ Error: 推断边混入 source_backed

3. BLOCKED 仓
   asset / asset-shop 出现在任何 source_backed 边 → ❌

4. route_index 与 capability-map 对齐
   route_index 条目的 route_id → capability-map by_business_action 有同 id 条目
   缺失 → ⚠️ Warning: 两套索引路由 id 漂移
```

### 7. 概念覆盖检查

对照 7 个域包的 `02_terms_and_concepts.md` 与 system_facts 高频词：

```
1. 规则概念可解释
   business-rules 中高频业务名词（豆种/账户/回滚/逆向/过期/豆池/积分/预算/看板等）→ 所属域 02_terms 有定义
   无定义 → ⚠️ Warning: "概念 {concept} 在规则中高频出现但术语表无定义"

2. 模糊同义词
   回滚/退豆/退款/冲正/过期、普通豆/营销豆/POP豆、豆池/预算 等易混词 → 02_terms 有辨析
   无辨析 → ❌ Error: "高风险概念 {concept} 缺少辨析，可能污染 PRD 口径"

3. 别名可达
   route_index aliases 里的别名（如"洗豆"）→ query-cards 关键词能命中对应规则
   命中不了 → ⚠️ Warning: "别名 {alias} 在 L0 索引不可达"
```

### 8. 评测资产就绪

读 `product-prd-framework/08_regression_tests/`：

```
1. eval-method-map.md 存在且十法映射无 TODO → ✅
2. adversarial-cases.md 的关联规则卡 → bash hooks/query-cards.sh --id <ID> 全部可达
   不可达 → ❌ Error: 对抗样本引用了不存在的规则卡
3. eval_cases.yaml 引用的 brd/gold 文件 → 真实存在
4. docs/training/DATASET-SPLIT.md 训练/测试隔离 → 无交叉（测试集 PRD 出现在知识层引用 → ❌ 泄漏）
```

## 输出报告模板

```
## 知识库健康报告 — {date}

总体评分：{N}/10（8 个维度各占权重）

### ✅ 通过项（{N}）
### ⚠️ 警告项（{N}）
### ❌ 错误项（{N}）

### 文件状态
| 目录 | 文件 | 状态 | 问题 |
|------|------|------|------|

### L0 索引
| 检查项 | 状态 | 详情 |
|--------|------|------|
| README 登记漂移 | ✅/❌ | {N} 条 |
| 索引新鲜度 | ✅/⚠️ | generated_at={date} |
| 查询通道抽查 | ✅/❌ | id/anchor 各 1 条 |

### 路由网关
| 检查项 | 状态 | 详情 |
|--------|------|------|
| required_sources 存在性 | ✅/❌ | {N} 条断链 |
| 高风险关键词覆盖 | ✅/⚠️ | {N} 个缺口 |

### 能力地图一致性
| 检查项 | 状态 | 详情 |
|--------|------|------|
| Dangling repos | ✅/❌ | {N} 个 |
| 边来源标记 | ✅/❌ | {N} 条违规 |
| route/能力 id 对齐 | ✅/⚠️ | {N} 条漂移 |

### 概念覆盖
| 检查项 | 状态 | 详情 |
|--------|------|------|
| Glossary Coverage | ✅/⚠️/❌ | {N} 个未定义/未辨析概念 |
| 别名可达 | ✅/⚠️ | {N} 个不可达别名 |

### 评测资产
| 检查项 | 状态 | 详情 |
|--------|------|------|
| 十法映射 | ✅/⚠️ | {N} 个 TODO |
| 对抗样本规则卡可达 | ✅/❌ | {N} 条断链 |
| 数据集隔离 | ✅/❌ | - |

### 建议操作
1. {action1}
2. {action2}
```
