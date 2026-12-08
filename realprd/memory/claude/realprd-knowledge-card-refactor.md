---
name: realprd-knowledge-card-refactor
description: 2026-09-28 知识库重构落地——卡片规范/L0索引/渐进式披露/Schema校验/证据反查，方法论来源两份桌面PDF
metadata: 
  node_type: memory
  type: project
  originSessionId: 29bd6a43-7f84-4184-8441-beeaae2bc87a
  modified: 2026-09-28T09:20:16.189Z
---

2026-09-28 realprd 知识库重构（依据桌面《评测方法地图》《AI Native 落地&实践》两 PDF，/goal 指令执行）：

1. **卡片规范** `knowledge/templates/card-template.md`：frontmatter（schema_version/id/type/domain/tags/summary/confidence/source_refs/last_verified/related/code_refs）+ 正文五段（定义/结构/边界/动作/路由）。ID 规则 `{域缩写}-{类型缩写}-序号`（SET/MYC/REC/TRA/CLM/SHD/MEA/GLB × JDG/GLS/RUL/INT/CASE/FAQ/LR）。confidence 对齐 source-registry.yaml 四级。
2. **L0 索引** `knowledge/_index/cards.json`（251 条=3 判断卡+248 节级锚点），生成脚本 `hooks/build-card-index.sh`（确定性）。Core 大文件不拆，用节级锚点实现 L1 按需读（Read offset/limit）。
3. **Loader 渐进式披露**：card-knowledge-loader 升级 L0 索引→L1 节级→L2 related/code_refs，索引缺失回退关键词整文件；输出加"命中清单"（retrieval-hits 留痕）。
4. **Schema 校验**（评测方法九）`hooks/validate-card-schema.sh`：必填字段/枚举/ID 唯一/confirmed·code_backed 必带 source_refs 且锚点可解析/悬空 related。已接 /ground-check 必跑。
5. **证据反查**（评测方法三）card-ground-check 维度8：direct/partial/weak/unsupported 分级+抽检 3-5 条。
6. 3 张判断卡已补 frontmatter（REC-JDG-001/MEA-JDG-002/REC-JDG-003），正文零改动。
7. 评测地图 `docs/eval/README.md`：10 方法×realprd 映射；**方法8消融实验未做**（同 BRD 无KB/只BRD/双层加载三条件盲比，后续任务）；小金标集待建（桌面历史 BRD 抽 5-10 份）。
8. 测试 `tests/test-card-schema-index.sh` 12 用例；run-all 37 suites，4 失败全部为既有（worktree HEAD 对照坐实：card-deliver-pipeline 4 处 skills/02-sub-prd 悬空引用、.DS_Store 噪音、PRD-031/032 产物 home 路径泄漏——**这 4 处待修**）。

**Why**: 外推前提——文档方法论来自 CCS 团队实践，只取组织/校验机制不照搬九目录结构；realprd 双层架构是 PM 多轮确认成果不推翻。
**How to apply**: 新增卡片型知识必带 frontmatter 走 card-template；改判断卡正文后跑 `bash hooks/build-card-index.sh` 刷新索引 + `bash hooks/validate-card-schema.sh` 校验。

**2026-09-28 第二轮（skill/hooks 精确获取配套）**：
- cards.json 每条带 `end_line`；新增 `hooks/query-cards.sh`（关键词 AND/--id/--domain，TSV 输出 path/line/end_line/id/title）。
- loader Process 重写为三层渐进式披露；**skills 禁 Bash 是测试红线**（test-command-skill-wiring），loader 走 Read JSON 不跑脚本。
- writer/reviewer/reality-gap-checker 加"按节精确读"段：单功能点/单主张→查索引→读节，不预读整模块。
- postwrite hook 对 judgment-cards/core/product-facts/domain 写入自动重生成 cards.json。
- 教训：macOS bash 3.2 + 中文关键词 + 嵌套引号排错时，`awk gsub` 会改 $0 造成假象、head 截断二分会因切在字符串中间产生假阳性——用 python 数引号最可靠；手误漏闭合路径引号是本轮最大时间坑。

**2026-09-28 第三轮（对抗性检查/5 agent 攻击团队）**：
- 修 11 BUG：cards.json 超读截断（4136→291 行紧凑+原子写+PID）、glob 盲区（+_aggregate/domain_packs，251→284）、validator 孤儿列表崩、query-cards 零参崩、--grep 正文兜底、code_refs 缩进感知解析、围栏##、end_line 差一、尾注释、空查询、domain slug。
- 修 10 闭环：draft-pipeline 补 loader 入口、D5 整文件豁免、postwrite 补 schema 校验、last_verified 30d 扫描（exit 3=advisory 分级）、--refresh 删除守只读、_index 进 .gitignore、eval 方法3 降 🟡 诚实性。
- 教训：5 处同型手误（Edit 写 `"$REPO/xx.sh" 关键词` 漏闭合路径引号）——写完 Edit 必须 python 数引号验证；已知 Known issues 5 项挂 PLAN.md。
- R2 复攻（第5 agent）：7/8 通过 + 1 潜伏 bug（code_refs 中途 flush 不合并，末键幸免）已修 flush_sub() 统一；测试反引号用 printf \140 转义构造围栏。24/24 锁定。对抗循环收敛：无剩余可优化点。

**2026-09-28 第四轮（PRD 质量全量验证）**：
- PM 手删规律：@reasoning/[from:]/分析腔标签/AC/非功能/待确认/溯源/迭代状态全删；保留骨架=背景/故事/功能(规则+边界+异常+输入输出)/非功能(简短2条)；同批异常表合并引用不重复。
- 018V 裁判结论：系统版 52/60 vs PM 精修 42/60——达到并超过 PM 手动水平（规则密度+完备性胜；输上线日期与配图）。
- 031 事故教训：deliver 无产物自检时 base64 截图/空节/断引用全漏过→pipeline 加 Step 3a 五项卫生硬闸（体积>60KB/内嵌二进制/空节/断引用/章节完整）。
- 交付版裁剪"保留实质"判据：draft 的边界表（1档/0档/全档≥1000）是业务规则不是分析过程，漏裁=丢正文（032 曾空节）。

**2026-09-29 第五轮（多视角综合收敛）**：
- 新增：SessionStart 判断卡过期告警；harvest 类型表补判断卡行（frontmatter+校验+索引指引）；08_feedback_loop 过期副本归档。
- 教训：**改 SKILL.md 措辞必须全仓 grep tests/ 的断言耦合**（"并行"→"依次"曾致 test-parallel-skills 红了没发现）。
- 验证一致项：CLAUDE/AGENTS 镜像差异全为工具名替换；中间环节（design/extract）经 loader/gap-checker 已同步渐进披露，无需直接改。

**2026-09-29 第八轮（下游消费链）**：
- harvest 标注回退：deliver 剥 [from:] 后路由空转——final 规则 + draft 标注两腿读，修结构缺口。
- 教训：**改产物形态（如 deliver 裁剪规则）必须 grep 下游消费者的输入假设**（harvest 路由表按标注路由、eval 报告锚定旧文本）。
- 032 eval CP5 -10 属错账（边界表被补回终版），已注记待重评。
