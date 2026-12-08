---
name: kb-code-sync-workflow
description: 代码→知识库增量同步的完整流程与坑（2026-11-03 首跑成功：28仓拉取+79新卡+10更新卡+freshness批量刷新）
metadata:
  node_type: memory
  type: project
  originSessionId: bc46a28e-71c3-4e80-81ad-f636d466d68f
  modified: 2026-11-02T16:23:41.617Z
---

代码同步知识库的已验证流程（2026-11-03 首跑，verify-all 21/21）：

1. 拉取：Workflow 每仓一个 agent `git pull --ff-only`（dispatchsvc 曾因 API 400 失败需手动补拉；jdreact-jsbundle 本地改动阻塞 pull 不强推）。
2. 分析：只对有业务变更的仓派 agent（本次 11/28），产出提案到 /tmp/kb-sync/<repo>.md——新增卡/更新卡/不纳入三分类，锚点必须 grep 验证（提案者自称验证过，主线仍抽查复核）。
3. 落库：新卡追加 `## [代码同步YYYY-MM-<repo>]` 小节 + README 稳定ID索引行；既有卡更新走 Edit。
4. 收尾必跑：`bash hooks/build-card-index.sh`（README↔正文日期漂移会告警）+ `bash hooks/verify-all.sh`；evolution-log.md 和 docs/PROGRESS.md 各追加一批记录。

**Why**: freshenss 30d TTL 的 code 卡到期是设计内信号（[[jdbean-kb-burn-rebuild-2026-08]] 后的约定），批量刷新前必须逐锚点验证。

**How to apply**:
- 批量刷 last_verified 的脚本必须按 cards.json 的 source 字段过滤（TRD 卡 90d 不刷）；曾因只按行内容过滤误刷 109 行 TRD 卡——正文行有 `来源:TRD` 标记但特殊格式行（如 point-shop-sep-R018/R017）无标记，靠 build-card-index 的日期漂移告警兜底抓回。
- E 枚举卡在 data-model.md 里是裸 `[E001]` 格式（无仓前缀），与 R 卡的 `[repo-R001]` 格式不同，刷日期要分开处理。
- XML mapper 锚点（MarketingBeanDetailMapper 等）find -name "*.java" 找不到，要在 resources/mapper/*.xml 里验 id；BaseController 等常见类名多仓多模块同名，find 取第一个文件可能取错，需核对包路径。
- jingbean-core-R028 类锚点迁移（buildCustomerDetail→setExpireDateAndAmount）是重构常态：锚点验证失败≠规则失效，先找逻辑搬到哪个方法。
