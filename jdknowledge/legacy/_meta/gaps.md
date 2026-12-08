# 知识缺口追踪

> 记录 /ask 或 /extract、/draft 过程中无法回答的问题，作为知识库补充的优先级参考。

| 日期 | 问题 | 缺失知识 | 状态 |
|------|------|---------|------|
| 2026-06-05 | JingBeanReverseGeneralService.reverseBeansQuery 的实际使用场景？ | 不在退款主链路上，具体谁在调和为什么调 | ⚠️ [待确认] |

## 2026-08-16 知识库体检待处理项（全方位优化会话）

> 本节记录本次健康检查发现、但**不能当场手改**的项（code-truth 只能经 /sync-core；挂载/补内容需 PM 决策）。pack.yaml 索引层坏链已当场修复，不在此列。

### 待 /sync-core 修复：code-truth 层漏级坏链

| 文件:行 | 问题 | 正确值 |
|---------|------|--------|
| applications/bean-deduction-rule/knowledge/responsibilities.md:18 | 跨应用去重引用漏 `knowledge/` 级 | `domains/finance/knowledge/cross-app-rules.md` |
| applications/jingbean-core/knowledge/business-rules.md:12 | 豆种机制引用漏 `knowledge/` 级 | `domains/finance/knowledge/bean-types.md` |
| applications/jifen-soa/knowledge/business-rules.md:5 | 宪法正文引用漏 `knowledge/` 级 | `domains/finance/knowledge/constitution.md` |

> 这些文件属于 applications code-truth 层，不能在普通治理会话中手改；一致性测试 5b 对已登记项豁免硬失败，待 `/sync-core` 刷新时一并修正。

### 待 /sync-core 重新索引（保鲜时间戳）

- 24 仓 code-truth 内容为 2026-06-29/07-10 重建版，距今 37–48 天超 `app_code_truth` 30d TTL。`_meta/source-registry.yaml` 已记 `last_status_verified: 2026-08-16`（24/24 索引可用），但 `last_indexed` 仍为 2026-06-26——**真正重跑 codegraph 全量提取时才刷新 last_indexed**，本次未重建故不动。下次业务有实质代码变更时重跑。

### ✅ 已修：宪法 / 术语 checker 挂入验证 wave

- `jdbean-constitution-checker`（财经宪法 8 条门禁）与 `jdbean-terminology-verifier`（术语一致性维度）已挂入 draft/deliver 验证 wave；deliver 从 2 维精简验证升级为 4 维（语言/结构/术语/宪法）。`jdbean-source-annotator` 的格式级功能已被 draft source-annotation-coverage hook 覆盖，保持 manual 备用。

### 待 PM 补充：产品认知 / 历史坑缺口

- `applications/newadmin.jpos/knowledge/product-cognition.md` 整篇为待确认骨架（finance 核心 8 仓之一，运营后台）。骨架问题已列好（OA 审批边界、过期规则口径），PM 逐条拍板即可。
- 9 仓 common-risks.md「历史坑与已排除方案」为 `- [待PM补充]` 空洞占位（jd-sep/jifen-soa/jingbean-binlake/jingbean_erp/jpos-board/marketingbeans/point-shop-sep-score/pop-bean-man/pop-bean）。历史运维踩坑，代码推不出，需 PM/运维一轮访谈沉淀。
