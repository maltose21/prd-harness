# 知识卡片 v2.0 迁移报告

- 规范：JoySpace《知识卡片知识库通用方案 v2.0》，pageId `hN82IVEYpqsvxgz26p5F`。
- 迁移启动：2026-12-07；代码落库与复核：2026-12-08。
- 旧索引：`domains/finance/knowledge/_index/cards.json`；迁移 1139 条，另补旧索引未覆盖的源码/能力/冲突卡 68 张；当前 1207 张，索引条数与卡片文件数一致。
- 原知识文档、旧索引和旧查询脚本均保留；v2 卡片是新增结构层，不覆盖历史事实。
- 所有迁移卡均为 `tentative` / `owner: 待确认`；未经领域 owner 评审不得直接升 confirmed。

## 类型分布

| type | 数量 |
|---|---:|
| business-rule | 1075 |
| case | 14 |
| glossary | 45 |
| integration | 63 |
| open-question | 10 |

## 溯源与验证

- 原文日期：518 张沿用原卡 last_verified；621 张只能沿用旧索引 generated_at，并在 fields.last_verified_basis 明示，不冒充人工新核对。
- 含规范格式 code_refs 的卡：68 张；旧 symbol/code_anchor 无法升级为 file:line 时保留在 fields.code_anchor，code_refs 留空。
- 11 项硬校验已执行通过：YAML/18 键、文件名与 ID、有序槽位、必填槽位、gaps、非空节、related、grep 精确集合、H2 切块、索引/槽位映射、隔离的使用日志与评级自测。
- 旧原文中“视情况/一般/可能”等措辞仅登记为 warning；保留原文用于追溯，后续由 owner 改成条件分支。

## 代码来源基线（已 fetch，未 checkout/pull）

| 仓库 | 原 HEAD | origin/master | origin/release |
|---|---|---|---|
| jd-sep | 4841d4baa1f0 | 0fc07665df02 | 0fc07665df02 |
| fin-point-mall | d0e737787f8c | 7a757f6ecbfc | 7a757f6ecbfc |
| point-shop-sep | 099f744d33c8 | 099f744d33c8 | — |
| point-shop-sep-score | eb8c56e2d21b | eb8c56e2d21b | — |
| jingbean-core | ab904c140982 | ab904c140982 | ab904c140982 |
| bean-deduction-rule | 671553a85f00 | 671553a85f00 | 671553a85f00 |
| jbeanAccount | c3a939990af8 | c3a939990af8 | — |
| points-expire | c66e8ba974ad | c66e8ba974ad | 67e6e6eb2de4 |
| jingbean-binlake | d4c04c32ee1c | d4c04c32ee1c | d4c04c32ee1c |
| jpos.work | 0d8a38f2bf52 | 0d8a38f2bf52 | — |
| jingbean-data-work | cf688961a813 | cf688961a813 | — |
| jingbean.dataBack.worker | 19a70c970005 | 19a70c970005 | — |
| jifen-soa | ef99c2f3a76e | 3d7f56006d39 | 3d7f56006d39 |
| newsoa.jpos | a78d5ca5c1d8 | 03e8fcc33252 | 03e8fcc33252 |
| newadmin.jpos | 46ed84b719f2 | 6296ee46f2e0 | 6296ee46f2e0 |
| jpos-board | 76fa31806705 | 76fa31806705 | 76fa31806705 |
| jpos-board-frontend | 285d9ed32c85 | 285d9ed32c85 | — |
| jposMiddleware | 2ec6f1972e6a | 2ec6f1972e6a | 2ec6f1972e6a |
| dispatchsvc | 592ef15979d5 | 592ef15979d5 | — |
| marketingbeans | 70a035a27fbe | 10fea262e579 | 10fea262e579 |
| pop-bean | d8c16ad79f7a | d8c16ad79f7a | e451c3df38e2 |
| pop-bean-man | 27fff8db9f97 | 27fff8db9f97 | 6cf8128e411f |
| admin.shoppingbeans.jd.local | f956145331dd | f956145331dd | f956145331dd |
| fed.shop-brand | 490ce25053d8 | 85f6e2af9cdd | — |
| jdreact-jsbundle-JDReactSEP | f2d93892033e | 2e577efd1b89 | — |
| sep-man-fe | 2c817e3ca155 | 2c817e3ca155 | c8f44d6fa218 |

## 使用与边界

```bash
bash common/hooks/kb-v2.sh lint
bash common/hooks/kb-v2.sh read --query "关键词" --scene prd-review
```

- release 双基线仍是代码事实更新前提；master 不动不代表 release 不动。
- 前端和代码事实必须分别溯源，卡片迁移不消除待补仓库。
- `_usage/usage.jsonl` 只记录真实后续读写；本次迁移没有写入伪造的 read/up/down 事件。
