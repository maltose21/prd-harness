# 知识库重构方案（2026-09-28）

> 依据：《评测方法地图》《AI Native 落地&实践》两份文档 + realprd 最新代码现状。
> 原则：不推翻双层架构（Core/Product + judgment-cards + _meta，PM 多轮确认的成果），在其上引入卡片化组织层和评测闭环。**外推前提**：文档方法论来自 CCS 成本分摊系统团队实践，realprd 是卡中台 PRD 生成系统，域不同——只取"组织方式与校验机制"，不照搬 CCS 的九目录结构。

## 一、差距分析

| # | 维度 | 文档要求 | realprd 现状 | 差距 |
|---|------|---------|-------------|------|
| 1 | 知识粒度 | 一卡一问题，最小按需加载单元 | 模块大文件（core 288-518 行），loader 整文件加载 | 大 |
| 2 | 卡片元信息 | frontmatter：schema_version/id/type/title/domain/tags/summary/confidence/source_refs/last_verified/related/fields | 无卡片级元信息（仅文件级"来源/最后更新"两行） | 大 |
| 3 | 渐进式披露 | L0 目录→L1 命中卡片全文→L2 related/code_refs 展开 | 无 L0 索引 | 大 |
| 4 | 双语言检索 | 业务语言给 RAG，系统语言（fields/code_refs）给 grep | 双层架构已有此分工，但无卡片级 code_refs | 中 |
| 5 | Schema 自动校验（方法九） | 入库前自动闸门：必填字段/枚举/状态-证据规则 | hooks 只有文件级检查 | 大 |
| 6 | 证据反查（方法三） | confirmed/主责域/强规则入库前强制回原文定位 source_refs，标记 direct/partial/weak/unsupported | confidence 分级存在（source-registry.yaml），无反查步骤 | 中 |
| 7 | 评测闭环 | 最小组合：Schema 校验+证据反查+抽样质检+小金标+历史回放 | 对抗样本测试有（test-adversarial-bypass-cases.sh）；金标/抽样/回放缺 | 中 |
| 8 | 过程留痕 | .analysis/ 记录检索命中（retrieval-hits） | 读取清单约定已有（engine nodes 强制），知识侧无命中记录 | 中 |
| 9 | open-questions | 未确认统一收敛 | gaps.md 存在但空表 | 小 |

## 二、重构设计（7 项）

### A. 卡片规范（新增 `knowledge/templates/card-template.md`）

卡片 = 一卡一问题，五段正文 + 标准元信息：

```markdown
---
schema_version: 1
id: REC-JDG-001              # {域缩写}-{类型缩写}-{序号}，全库唯一
type: judgment | glossary | business-rule | integration | case | faq | learned
title: 判断点/问题一句话
domain: recommendation        # 所属域（8 域之一或 global）
tags: [推档位, 上浮, 赠金]
summary: 一句话概述（L0 索引展示用）
confidence: confirmed | code_backed | inferred | stale   # 对齐 source-registry.yaml 四级
source_refs:                  # 证据锚点，反查目标
  - "knowledge/core/recommendation.md#推档位前置条件"
last_verified: 2026-09-22
related: [REC-JDG-002]        # L2 展开入口
code_refs:                    # grep 侧语言（可选）
  - symbol: doDecideCalMode
    grep_hint: "doDecideCalMode|supportAlgorithm"
---
# {标题}
## 定义 ... ## 结构 ... ## 边界 ... ## 动作 ... ## 路由 ...
```

ID 域缩写：SET/MYC/REC/TRA/CLM/SHD/MEA/GLB（8 域+全局）。类型缩写：JDG(判断)/GLS(术语)/RUL(规则)/INT(集成)/CASE/FAQ/LR。

### B. L0 索引（新增 `knowledge/_index/cards.json` + 生成脚本）

`hooks/build-card-index.sh`（确定性，可持续跑）扫描：
1. `knowledge/judgment-cards/*.md` —— 卡片级（读 frontmatter）
2. `knowledge/core/*.md`、`knowledge/product-facts/*.md`、`knowledge/domain/*.md` —— **节级锚点**（每个 `##` 标题一条，记录起始行号，不拆文件）

输出统一 JSON：`{id, title, domain, type, path, anchor, line, tags, summary, confidence}`。
Core 大文件不拆（/sync-core 流程不破坏），用"节级锚点"实现 L1 按需加载——Read offset/limit 读节。

### C. Loader 升级为渐进式披露（改 `skills/card-knowledge-loader/SKILL.md`）

- Step 0（新）：读 `knowledge/_index/cards.json`（L0）
- 模块匹配后：L1 按节加载（Read 文件的对应行区间），L2 沿卡片 related/code_refs 展开
- **回退策略**：索引缺失/JSON 解析失败/节锚点失效 → 回退整文件加载（向后兼容，先能跑）
- 输出格式增加"本次命中卡片/锚点清单"（过程留痕，对齐 .analysis/retrieval-hits 精神）

### D. Schema 校验 hook（新增 `hooks/validate-card-schema.sh`，评测方法九）

校验：frontmatter 必填字段齐全、confidence 枚举合法、ID 全库唯一且格式正确、source_refs 非空（confirmed/code_backed 卡必须带证据锚点）、related 引用的 ID 存在（悬空引用检测）。
接入 check-knowledge-postwrite 路由 + /ground-check 必跑脚本清单。advisory 不自动改。

### E. 证据反查（评测方法三，扩展 `card-ground-check` + 确定性脚本部分）

脚本可自动化部分（进 D 的 hook 或独立）：source_refs 指向的文件存在、`#锚点` 在目标文件中可定位。语义级反查（证据是否充分支持结论）保留给 ground-check skill 的语义判断 + PM 抽检。

### F. 判断卡升级样板（改 3 个文件，内容不动）

`knowledge/judgment-cards/*.md` 3 张卡补标准 frontmatter，正文逐字节不动。这是卡片化的第一批样板，验证格式跑通后，后续新卡（/learn、深查沉淀）按模板走。

### G. 评测地图落地（新增 `docs/eval/README.md`）

10 方法 → realprd 现状映射 + 补缺清单：

| 方法 | realprd 承接 |
|------|-------------|
| 1 金标对比 | 判断卡"来源快照"已是雏形；补缺：5-10 份历史 BRD 小金标集 |
| 2 抽样人工质检 | 补缺：/ground-check 报告中抽 N 条 confirmed 卡供 PM 逐条判 |
| 3 证据反查 | 本方案 E |
| 4 对抗样本 | 已有 tests/test-adversarial-bypass-cases.sh |
| 5 多模型/多轮一致性 | 已有 Writer-Reviewer loop（两独立上下文）；可扩：同 BRD 双轮生成对比 |
| 6 专家评审会 | 已有 PM 评审环（终版确认闸） |
| 7 历史任务回放 | 已有 prd-process-analyzer / prd-eval |
| 8 消融实验 | 补缺：无 KB vs 有 KB 对比（后续任务） |
| 9 Schema 校验 | 本方案 D |
| 10 运行期反馈 | 已有 skill-observer 采集 + Grafana |

## 三、不变项（红线）

- 双层架构、模块清单单一真相源（modules/global.md）、PRD 阶段不写知识库、知识写入 PM 确认闸门——全部不动。
- 命令面（/ask /extract /design /draft /deliver /distill /harvest...）与 pipeline skill 调用契约不动。
- 判断卡正文、Core/Product 知识内容不动（只加元信息/锚点索引）。

## 四、执行顺序

1. 方案落盘（本文件）
2. A 卡片模板
3. B 索引脚本 + 生成 cards.json
4. D Schema 校验 hook + 测试（先于卡升级，保证升级时有门禁）
5. F 判断卡 frontmatter 升级（过 D 校验）
6. C loader 升级三层加载
7. E ground-check 扩证据反查维度
8. G 评测地图文档
9. CLAUDE.md/AGENTS.md 引用索引同步
10. tests/run-all.sh 全绿

---

## 对抗性检查记录（2026-09-28 第三轮 /goal）

### 攻击团队产出（5 个 agent：索引脚本/Loader指引/测试联动/消费闭环/R2复攻）+ 主线独立验证 R1-R11

**修复的确认 BUG**（按严重度）：
1. 🔴 cards.json 4136 行超 Read 2000 行限制 → 紧凑单行格式 291 行 + build 超 1900 行告警 + 原子写（tmp+rename+PID 后缀防并发）
2. 🔴 索引盲区：core/_aggregate、03_domain_packs 不在扫描 glob（横切/域包查不到）→ 补 glob，251→284 条
3. 🔴 validator 对孤儿列表值崩溃（list in set TypeError）→ id/type/confidence 列表值防崩+报 schema 错误
4. 🔴 query-cards 零参数 bash 3.2 unbound 崩 → 提前 usage exit
5. 🟡 正文关键词（如"信用充"）不在节标题 → query-cards --grep 兜底（命中行折算到节）+ 4 个 SKILL 指引同步 Grep 路径
6. 🟡 code_refs 嵌套 dict 解析丢失 grep_hint → 缩进感知 frontmatter 解析（"symbol: X | grep_hint: Y" 进索引）
7. 🟡 围栏内 ## 误判节锚点 → builder 跳过 ``` toggle 块
8. 🟡 判断卡 end_line 差一（尾换行文件）→ splitlines()
9. 🟡 inline 数组尾注释（tags: [a] # 备注）解析成垃圾 scalar → 剥注释
10. 🟡 --grep 空查询返回全部 → 拒绝空查询
11. 🟡 domain/ 目录 domain 字段错标 global → 按 stem 保留 slug（business-rules 等可按域查）

**修复的闭环缺口**：
- card-draft-pipeline Phase 2a 无 loader 入口（engine 路径绕过索引）→ Step 1 加 loader 调用
- reviewer D5"读完整内容"与"按节读"自相矛盾 → D5 明示整文件豁免
- postwrite 只重建索引不校验 schema → run_card_schema_check（exit 2/3 分级文案）
- last_verified 过期无常态检查 → validator 第三趟扫描（30d ttl）
- commands/ask.md 整文件口径 → 按节口径同步
- ground-check 命令层必跑清单补 validate-card-schema + build-card-index
- query-cards --refresh 写入违只读承诺 → 删除（build 独立入口）
- index.md 登记派生索引行（不固化条目数）+ .gitignore 排除 _index（派生物，postwrite 自动重建）
- docs/eval 方法3 "✅已落地" 诚实性降级为 🟡（语义分级流程就绪但未运行）
- 判断卡 related 空链 → 补真实互指（REC-JDG-001↔003）

**验证**：test-card-schema-index 24/24、loader-module-sync 12/12、postwrite 18/18、boundary 34/34、format 31/31、index-consistency 11/11；run-all 37 suites 33 PASSED + 4 既有失败（HEAD worktree 对照坐实，与本次无关）。

### R2 复攻补充修复（第 5 个攻击 agent 复审产出）
12. 🟡 build-card-index code_refs 中途 flush 不做 `" | "` 合并（`meta[key] = sub[:]` 绕过 merge；现网 3 卡因 code_refs 恰为末键幸免，未来卡在其后加键即触发 symbol/grep_hint 打散）→ 抽出 flush_sub() 统一中途/EOF 两处合并，fixture 复现（code_refs 后跟 related）验证配对完整，锁定用例 "builder merges code_refs pairs even when not last key"
13. 🟡 测试 fenced fixture 的 ``` 直书反引号违反 script-syntax 存量 lint → 改 printf '\140\140\140' 转义构造，新违规清零（全仓仅剩 workflow-portability 2 处存量）

### Known issues（记录不修，有触发条件再处理）
- 判断卡 REC-JDG-001/002 last_verified 2026-07-21 超 30d ttl（validator 现 exit 3 提醒）——等 PM 复核，不静默改日期
- 判断卡 frontmatter anchor 字段恒空（判断卡是整卡读，无节内锚点需求）
- TSV title 含 TAB 会错列（当前知识标题无 TAB，出现时再修）
- 全角 ＪＤ 不折叠成 jd（大小写折叠对全角无效，中文场景无影响）
- card-deliver-pipeline 4 处 skills/02-sub-prd 悬空引用 + Bash 允许（会话前既有，属财经 sub-PRD 迁移未完成，PM 未裁决不动）

### 2026-09-29 补注：4 个失败 suite 的构因变化
数字口径仍是 4 个（script-syntax / plugin-assets / command-skill-wiring / workflow-portability），但 workflow-portability 的 home-path 泄漏面从 HEAD 时的 1 处（engine/HANDOFF.md）扩大到 16 文件——其中 14 个是后续轮次新增的 PRD process/draft 产物（024/031/032 的 eval/深查文件含本机绝对路径）。属新增产物的卫生问题，非工程机制缺陷；后续如需清零，可在 PRD 产物落盘时统一用仓库相对路径。
