# 知识加载输出格式

```
## 已加载知识
- 已学习规则：✅（必加载）
- 全局层：✅
- 产品边界：✅/⬜
- 术语表：✅/⬜
- 宪法：✅/⬜
- 业务规则：✅/⬜
- 需求判定案例库：✅/⬜（/extract、/design、/draft 必加载）
- 需求失效模式库：✅/⬜（/extract、/design、/draft 必加载）
- 需求类型骨架：✅/⬜（/extract、/design、/draft 必加载）
- 因子索引：✅/⬜（/extract、/design、/draft 必加载）
- 域因子详解：✅/⬜（/extract、/design、/draft 需加载；**节级加载**——按类型路由命中的因子族节，如 ✅（节级：STK/LIM））
- 通用因子详解：✅/⬜（同上节级；如 ✅（节级：T/C））
- gap 判定：✅/⬜（/extract、/design、/draft 必加载）
- 需求维度：✅/⬜（/extract、/design、/draft 必加载）
- 跨模块规则：✅/⬜（多模块需求加载）
- PRD 写作标准：✅/⬜（/draft 必加载）
- 来源标注标准：✅/⬜（/draft 必加载）
- 业务语言指南：✅/⬜（/draft 必加载）
- Reviewer/Writer 自检：✅/⬜（/draft 必加载）
- 架构认知：✅/⬜
- 能力贯通线索引：✅/⬜（capability-graph indexes+disambiguation，PRD分析时加载；未命中/文件缺→⬜跳过）
- 前端渲染档案：✅/⬜（/prototype 必加载 design-tokens + 命中的 frontend-context 页面；未命中真实入口锚须明示）
- 模块：{module1}, {module2}, ...（或 "⬜ 模块文件尚未创建"）
- 代码上下文：{repo}, ...

## 实际读取台账（所有读取均记录，由主流程追加process/knowledge-reads.md）
| 文件 | 已读行／章节 | 命中词／模块 | 来源层／新鲜度 | repo/ref/commit | 补证位置 | 复读理由／同轮复用位置 |
|------|-------------|-------------|---------------|-----------------|---------|-----------------------|
| {path} | {start-end或章节；未读不填已读} | {word/module} | {fact/product,状态} | {origin/release+commit或无代码源} | {file:line} | {理由；已读范围同版本复用} |

## 新鲜度告警（必须输出）
| 已加载知识源 | 状态 | 处置 |
|--------------|------|------|
| {source} | ✅在保鲜期 / ⚠️TTL到期 / ⚠️过期 / ⚠️需 /sync-core / ⚠️需 /ground-check | 代码/架构/前端过期→仅作待复核线索，需 `~/jd-repos/<repo>` + `origin/release` 实时取证或 `/sync-core` 后才可写成已确认；产品规则过期→按自决闸代拍或建议复核 |

## L0 命中清单（检索留痕，spec-kit retrieval-hits；走了索引查询时必输出）
| 卡片 ID | 位置 | 命中通道/词 | 标题 |
|---------|------|------------|------|
| {finance-R001} | {path}:{line}-{end_line} | {关键词 幂等 / --anchor submitExchange} | {title} |
（未命中时显式写：`L0 未命中（关键词：…），回退整文件加载`；索引缺失写：`cards.json 缺失，回退整文件`）

## L2 展开记录（沿 related/code_anchor 深挖时输出）
| 起点 | 指针 | 展开到的内容 |
|------|------|------------|
| {卡ID/规则} | {related/code_anchor} | {卡/代码事实摘要} |

## 全局层内容
{content of system-overview.md}

## 已学习规则（必加载）
{content of learned-rules.md}

## 产品边界（如加载）
{content of product-scope.md}

## 宪法与业务规则（如加载）
### constitution.md
{content of constitution.md}

### business-rules.md
{content of business-rules.md}

## 需求分析框架（如加载）
### requirement-judgment-cases.md
{content of requirement-judgment-cases.md}

### requirement-analysis-spines.md
{content of requirement-analysis-spines.md}

### requirement-type-spines.md
{content of requirement-type-spines.md}

### factor-index.md
{content of factor-index.md}

### thinking-factors.md
{content of thinking-factors.md}

### thinking-factors-generic.md
{content of common/knowledge/thinking-factors-generic.md}

### gap-judgment.md
{content of gap-judgment.md}

### requirements-dimensions.md
{content of common/knowledge/requirements-dimensions.md}

### requirements-dimensions-domain.md
{content of requirements-dimensions-domain.md}

### cross-module-rules.md（多模块需求）
{content of cross-module-rules.md}

## PRD 写作标准（如加载）
### prd-standard.md
{content of common/knowledge/prd-standard.md}

### source-annotation-standard.md
{content of common/knowledge/source-annotation-standard.md}

### business-language-guide.md
{content of common/knowledge/business-language-guide.md}

### thinking-model-checklist.md
{content of thinking-model-checklist.md}

### thinking-model-grading.md
{content of thinking-model-grading.md}

### writer-step-checklist.md
{content of writer-step-checklist.md}

## 架构认知（如加载）
{content}

## 前端渲染档案（如加载）
### design-tokens.md
{content of architecture/frontend-context/design-tokens.md}

### frontend-context/{端}/{页面}.md
{content of matched frontend-context page}

## 术语表（如加载）
{content}

## 模块详情（如加载）
### {module1}
{content}
```
