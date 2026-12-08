# 知识卡片 v2.0 迁移报告

- 规范：JoySpace《知识卡片知识库通用方案 v2.0》，pageId `hN82IVEYpqsvxgz26p5F`。
- 迁移启动：2026-12-07；代码落库与复核：2026-12-08。
- 旧索引：`knowledge/_index/cards.json`；迁移 298 条，另补旧索引未覆盖的源码/能力/冲突卡 0 张；当前 298 张，索引条数与卡片文件数一致。
- 原知识文档、旧索引和旧查询脚本均保留；v2 卡片是新增结构层，不覆盖历史事实。
- 所有迁移卡均为 `tentative` / `owner: 待确认`；未经领域 owner 评审不得直接升 confirmed。

## 类型分布

| type | 数量 |
|---|---:|
| business-rule | 269 |
| integration | 21 |
| open-question | 8 |

## 溯源与验证

- 原文日期：0 张沿用原卡 last_verified；298 张只能沿用旧索引 generated_at，并在 fields.last_verified_basis 明示，不冒充人工新核对。
- 含规范格式 code_refs 的卡：0 张；旧 symbol/code_anchor 无法升级为 file:line 时保留在 fields.code_anchor，code_refs 留空。
- 11 项硬校验已执行通过：YAML/18 键、文件名与 ID、有序槽位、必填槽位、gaps、非空节、related、grep 精确集合、H2 切块、索引/槽位映射、隔离的使用日志与评级自测。
- 旧原文中“视情况/一般/可能”等措辞仅登记为 warning；保留原文用于追溯，后续由 owner 改成条件分支。

## 代码来源基线（已 fetch，未 checkout/pull）

| 仓库 | 原 HEAD | origin/master | origin/release |
|---|---|---|---|
| virtual-card-sdk | d64d594a8635 | 872c5a57a6a1 | f41c63748061 |

## 使用与边界

```bash
bash hooks/kb-v2.sh lint
bash hooks/kb-v2.sh read --query "关键词" --scene prd-review
```

- Core/Product 分层和 freshness 继续以 knowledge/_meta/ 为准。
- 卡片迁移不替代 /sync-core 的代码事实确认。
- `_usage/usage.jsonl` 只记录真实后续读写；本次迁移没有写入伪造的 read/up/down 事件。
