# R 卡一卡一文件改造设计（对齐卡中台卡片形态）

> 2026-10-12 · brainstorming 产物 · 用户已确认目标=「存储形态统一」、选法=A（卡片文件=真相源，business-rules.md 降级为派生索引）

## 背景与目标

- 现状：326 张 R 卡以"一行一规则"散在 24 仓 `applications/<repo>/system_facts/business-rules.md`，与卡中台（realprd）一卡一文件形态不一致。
- 目标：规则卡迁移为一卡一文件（YAML frontmatter + 正文），卡片文件成为规则唯一真相源；`business-rules.md` 改为由脚本自动再生成，保留"一文件看全仓规则"的扫描性，所有既有引用（PRD 稳定ID、README 锚点表、校验 hook）零破坏。
- 铁原则：**frontmatter 数据全部来自现有 cards.json / 规则行原文，零编造**；增厚段不批量生成，留待真实 PRD 用到哪张补哪张，格式由各域按需自定（卡中台"只从真实判断沉淀"原则 + 京豆"编造系统事实 0"铁律）。

## 摸底事实（设计依据，2026-10-12 实测）

1. `knowledge/_index/cards.json`：326 规则卡（13 字段齐全）+ 518 节锚点（分布在 business-rules/capabilities/data-model/events/responsibilities/common-risks 六类文件，**节锚点体系本次不动**）。
2. 24 仓 business-rules.md 结构完全规整：H1 标题（仅仓名不同）+ 前言 1 行（仅仓名不同）+ 若干**纯规则节** + 1 个「使用提示」节。**零混合节**（326 规则行、48 叙述行=24 仓前言+24 个使用提示节，使用提示全库 md5 唯一）。使用提示位置不固定（可能在 TRD 节之前）。
3. 读方：`build-card-index.sh`（行扫描）、`query-cards.sh`（索引寻址 + grep 兜底）、`loader`（jdbean-knowledge-loader）、4 个 command（ask/extract/design/draft）；写方：`/sync-core`、TRD 灌料流程；校验方：`validate-prd-source-coverage.sh`（check 3.6 按稳定ID grep source 文件——再生成后内容不变即兼容）、`verify-all.sh`、`check-card-health.sh`、`check-freshness.sh`。
4. git 工作区有未提交改动（6 张新卡 R033/R016/R012/R028/R029 等）——迁移前必须先 commit 现状，否则新卡漏迁。

## 设计

### 1. 卡片文件（真相源）

路径：`applications/<repo>/system_facts/cards/R005.md`（目录已按仓隔离，文件名用短 ID；全库唯一完整 ID 在 frontmatter）。

```markdown
---
schema_version: 1
id: jifen-soa-R005        # 全库唯一稳定ID，= 现有 cards.json id，不改不复用
type: rule                # 本批全部为 rule；后续判断卡/术语卡可扩类型
title: 过期查询覆盖近N天到年底（DUCC配置）
section: 业务规则要点      # 原所在节名
order: 5                  # 原行号序（仓内全局自增；新卡追加 max+1）
---

- [jifen-soa-R005] `JingBeanQueryRpcServiceImpl.daysToYearsEndExpiresBeans`：过期查询覆盖"近 N 天（DUCC 配置 getExpireDaysNumConfig，非硬编码）到年底"的过期豆，过期提醒类需求不能只按单日余额理解(last_verified:2026-09-29)。

## {增厚段——名称与结构完全开放}
- ……
```

**单一真相源纪律**：正文第一行 = 原规则行**逐字节**（含内联来源/last_verified）。frontmatter 只放身份与排序字段（id/type/title/section/order）；tags、code_anchor、source、last_verified、domain、repo 这些**不进 frontmatter**——build-card-index 继续按现有逻辑从规则行原文解析（今天它就是这么做的），避免同一事实两处存放产生漂移。

**增厚段格式不预设骨架**：卡中台"现状能力清单/常见误判/关联"是它月卡域跑真实需求长出来的形态，不是通用模板。本次迁移只定"信封"（frontmatter 身份字段 + 第一行规则行 = 真相，进再生成），**"信纸"完全留给域/功能自定**——财务域长资损边界、过期域长口径对照、营销域长配置开关清单，各域真实沉淀时自己演化，本设计不规定任何增厚段名称。增厚内容何时产生同铁原则：真实 PRD 用到才补，零编造。

### 2. 节序清单 `_sections.yaml`

每仓 `cards/_sections.yaml`：按原文件顺序列出全部节名。再生成器按此排序；「使用提示」节名出现在哪个位置就在哪 emit 内置模板（全库逐字节一致，已验证）。没有此文件或新节未登记 → 再生成失败报错（fail loud，不静默丢节）。

### 3. 再生成器 `hooks/sync-business-rules.sh`（新增）

输入：`cards/_sections.yaml` + `cards/R*.md`（frontmatter 取 section/order，正文取第一行）→ 输出再生成 `business-rules.md`。

- 前言/H1/使用提示：内置模板 + 仓名插值。
- **文件本身不加"自动生成"横幅**——加了就破坏 round-trip 验收；"勿手改"写进 CLAUDE.md 与 loader 说明。
- 硬验收：迁移当天 24 仓 round-trip `diff` = 0；此后每次改卡跑完必须同样 diff=0（对 git 上一次 commit 的 business-rules.md）。

### 4. `build-card-index.sh` 改造

- 规则卡数据源：从"扫 business-rules.md 行"改为"读 `cards/*.md`（frontmatter id/section/order/title + 正文行解析）"。解析逻辑本身不变（tags/code_anchor/source/last_verified 仍从行原文出）。
- 规则卡 `path` 改为卡片文件路径，`line=1`、`end_line=文件总行数`（整卡 ≤20 行，query 侧直接整文件 Read，不再做行数学）。
- 节锚点：保持原样扫六类文件（business-rules.md 再生成后节仍在，节锚点数据不变）。
- README 稳定ID登记零漂移校验保留（再生成文件内容不变 → 校验照过）。

### 5. `query-cards.sh` 改造

- 五种查询模式读 cards.json，逻辑不变；命中输出 path 变为卡片文件。
- `--grep` 兜底：grep 范围增加 `cards/` 目录，命中折算到卡片（而非节锚点）——增厚段写进卡后也能被 grep 到。

### 6. 写入口改造

- `/sync-core`（commands/sync-core.md）：新规则 → 新建/修改卡片文件 → 跑 `sync-business-rules.sh` → 跑 `build-card-index.sh`。三步连写，缺一步即脏。
- TRD 未来批次灌料：同上。
- CLAUDE.md 铁律措辞更新：`business-rules.md` 为派生产物勿手改，规则卡真相在 `cards/`。

### 7. 校验与兼容（逐一过，不许"应该兼容"）

| 依赖方 | 改动 |
|---|---|
| `validate-prd-source-coverage.sh` | **零改动**（再生成文件 ID/内容逐字节不变，check 3.5/3.6 照过）——迁移后用现有 PRD 草稿实测确认 |
| 各仓 `system_facts/README.md` 稳定ID表 | **零改动**（锚点仍指向再生成文件的节） |
| `engine/skills/jdbean-knowledge-loader/SKILL.md` | 源码事实入口描述补 `cards/`；"勿手改 business-rules.md"声明 |
| `commands/{ask,extract,design,draft}.md` | query-cards 输出说明微调（path=卡片文件） |
| `check-card-health.sh` / `check-freshness.sh` / `verify-all.sh` | 实现时逐一审计假设，`verify-all.sh` **新增一致性检查**：cards 与 business-rules.md 同步（对每仓跑再生成到临时文件 diff=0），防绕过写入口 |

### 8. 不做什么

- 不批量下钻源码为 326 张卡编增厚正文，也不预定义增厚段骨架（违反沉淀原则、有编造风险；格式留给各域真实沉淀时自定）。
- 不动 518 节锚点体系、README 稳定ID表、6 批 TRD 历史灌料内容。
- 不照搬卡中台 ID 格式（域缩写-类型-序号）：保留 `<repo>-R<N>`，PRD 既有引用全部兼容。
- `asset` / `asset-shop`（BLOCKED）：business-rules.md 不存在或为占位的直接跳过，实现时确认。

## 迁移步骤

0. **先 commit 当前工作区**（6 张新卡等未提交改动，否则漏迁）。
1. 跑 `build-card-index.sh` 刷新 cards.json（保证索引含最新 6 卡，迁移脚本以 cards.json + business-rules.md 双源校对）。
2. 一次性迁移脚本（写 `/tmp`，不进仓库）：24 仓 → `cards/*.md` + `_sections.yaml`；每仓迁完立即 round-trip 验收。
3. `build-card-index.sh` 改造上线 → 重建索引 → 断言：326 规则卡 ID 集合不变、518 节锚点不变。
4. smoke：query-cards 原关键词抽查命中同一批卡；validate-prd 对现有 PRD 草稿跑通；`verify-all.sh` 全绿。
5. 独立 commit（与步骤 0 分开，回滚粒度干净）。

## 验收标准（可机器判）

1. 24 仓 round-trip `diff` = 0。
2. cards.json：326 规则卡 ID 集合与迁移前完全一致；518 节锚点不变。
3. `query-cards.sh` 用迁移前的典型查询词（如 `--anchor deduct`、`--repo jifen-soa 过期`）命中同一批卡（ID 级）。
4. `validate-prd-source-coverage.sh` 对现有含 Claim Ledger 的 PRD 草稿通过。
5. `bash hooks/verify-all.sh` 全绿（含新增的 cards↔business-rules 一致性检查）。

## 风险与回滚

- 内容丢失风险：由 round-trip diff=0 硬验收兜底，对不上即失败不算完成。
- 绕过写入口造成 cards 与 business-rules 脱钩：verify-all 一致性检查兜底。
- 回滚：迁移是独立 commit，`git revert` 即回。
- 临时风险窗口（迁移完成 → 全部读方改造完成的中间态）：迁移与 hook 改造放同一批完成、同 commit 提交，不留长期中间态。
