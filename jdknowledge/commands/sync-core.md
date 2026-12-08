---
description: P5 源码事实同步入口 — 从权威源码刷新 system facts 与能力候选
argument-hint: 仓库名或能力范围
allowed-tools: ["Read", "Grep", "Bash"]
---

# /sync-core — P5 源码事实同步入口

> 当前按 P5 新库执行：只从 `~/jd-repos/<仓>` 权威源码刷新 `applications/<仓>/system_facts/` 和能力候选，不从 `legacy/` 回填业务规则。

## 必读

1. `docs/PROGRESS.md`：确认当前阶段、已完成域和阻塞仓库。
2. `capability-map/p2-input-contract.md`：按源码事实输入契约同步。
3. `capability-map/repo-domain-registry.yaml`：确认仓库归属域。
4. `capability-map/p2-capability-inbox.yaml`：追加或核对能力候选。
5. `capability-map/capability-index.yaml`：同步后检查能力路由是否需要更新建议。
6. 目标仓库归属的 `product-prd-framework/03_domain_packs/<域>/10_system_fact_links.md`。

## 域包路由

- 按 `repo-domain-registry.yaml` 把目标仓库归到 finance、jobs、budget、mall、board、sep、shoppingbeans 中的一个或多个域。
- 只读归属域的 `product-prd-framework/03_domain_packs/<域>/10_system_fact_links.md` 和 `product-prd-framework/03_domain_packs/<域>/01_scope_and_boundary.md`，确认事实写入位置和边界。
- `asset`、`asset-shop` 仍无源码时直接标 `BLOCKED`，不得伪造 system facts。

## 能力地图使用

- `/sync-core` 必须维护能力地图输入：新增能力写入 `p2-capability-inbox.yaml`，并记录来源仓库和证据锚点。
- 不直接把推断边写成 `source_backed`；缺证据的调用链只能列为待补。
- 若影响 `capability-index.yaml`，先列出更新建议，避免把未验证事实混入 P4 路由。

## Reviewer 使用

- `/sync-core` 不使用 PRD Reviewer 生成产品结论；它同步的是源码事实，不是 PRD 文案。
- 同步完成后用目标域包 `product-prd-framework/03_domain_packs/<域>/07_review_checklist.md` 做覆盖自检，确认职责、链路、数据、任务和风险没有漏项。
- 如果同步结果会影响 PRD 输出，再交给 `/draft`、`/deliver` 使用 Reviewer。

## 输出规则

- 输出本次读取的源码仓、写入或建议写入的 system facts、能力候选、待补证据和阻塞项。
- 禁止读取 `legacy/` 旧业务规则生成新结论。
- `asset`、`asset-shop` 源码未到；相关能力、链路或 PRD 前提必须标 `BLOCKED`。
- PM 版输出必须使用业务语言；代码符号只允许进入 `system_facts` 或内部证据说明。

## L0 索引重建（写入后必跑）

`system_facts` 变更（新增/修改规则行、README 索引表）后，L0 索引会与正文漂移。收尾必跑：

```bash
bash hooks/build-card-index.sh
```

- 构建会校验 README 稳定ID登记与正文零漂移，有漂移会列 WARNING，先修复再交付。
- 不重建索引 = 下游 loader 查到旧行号，精确读取读错行。
