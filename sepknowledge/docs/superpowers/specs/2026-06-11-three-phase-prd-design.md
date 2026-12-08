# 三阶段 PRD 生成流程设计

> 状态：设计已确认，待实现
> 适用范围：sepknowledge / jdknowledge / realprd 三个知识库项目统一适用
> 日期：2026-06-11

## 1. 背景与动机

三个项目的本质都是"基于需求生成 PRD"。当前流程为两段式（`/checklist` 提取 → `/prd` 生成），产出单一完整文档。

本次重构将 PRD 产出拆分为三个可独立交付、可独立迭代的阶段，每个阶段有明确的输入/输出契约和独立的北极星指标。核心目标是建立"越用越好"的飞轮：随着知识库完善和能力提升，逐渐减少提问数量和纠错次数。

**设计原则**：不考虑用户习惯延续，仅为最优效果服务。

## 2. 三阶段定义

| 命令 | 阶段 | 输入 | 产出 | 北极星指标 |
|------|------|------|------|-----------|
| `/extract` | Phase 1 需求提取 | 需求材料（BRD/PRD/会议纪要/片段） | 需求点 + 改动点 + 问题清单 | **更少问题 + 更准确识别** |
| `/draft` | Phase 2 产品PRD | extract产出 + PM回答 | 产品级PRD（含分析+来源） | **更少纠错 + 更准确PRD** |
| `/deliver` | Phase 3 交付PRD | draft产出（PM确认） | 交付版PRD（简洁，无分析无来源） | **更少纠错 + 更准确PRD** |

### 阶段间关系

- 三个阶段**全部支持迭代收敛**，收敛后才进入下一阶段
- Phase 1：录入回答 → 重新分析 → 可能产生新问题 → 循环直到问题清零
- Phase 2：录入纠错 → 重新生成 → 可能还有纠错 → 循环直到纠错清零
- Phase 3：从 Phase 2 收敛结果一次性裁剪生成
- Phase 3 完成后**提示**手动运行 `/harvest`（不自动触发）

## 3. 迭代模型

```
/extract                  /draft                    /deliver
   │                         │                          │
   ▼                         ▼                          ▼
需求材料分析            知识接地+结构化              裁剪精简
   │                         │                          │
   ▼                         ▼                          ▼
产出 v1                  产出 v1                    产出 final
(需求点+问题)            (PRD+分析+来源)             (交付版PRD)
   │                         │                          │
   ▼                         ▼                          ▼
PM带走问题确认           PM审阅纠错                 PM最终确认
   │                         │                          │
   ▼                         ▼                          ▼
录入回答                 录入修改                   ✅完成
→重新分析 v2             →重新生成 v2               →提示 /harvest
→循环直到问题清零        →循环直到纠错清零
```

## 4. 文件结构

```
docs/prd/{prd_id}/
├── meta.yaml              # PRD 元信息（标题、模块、仓库归属、当前阶段）
├── extract/
│   ├── v1.md              # Phase 1 第 1 轮产出
│   ├── v2.md              # Phase 1 第 2 轮（含回答后重分析）
│   └── answers.md         # PM 回答记录（累积）
├── draft/
│   ├── v1.md              # Phase 2 第 1 轮 PRD
│   ├── v2.md              # Phase 2 纠错后第 2 轮
│   └── corrections.md     # PM 纠错记录（累积）
├── deliver/
│   └── final.md           # Phase 3 交付版
└── process/
    ├── log.md             # 全过程日志
    └── metrics.md         # 北极星指标追踪
```

## 5. 各阶段详细设计

### Phase 1: /extract — 需求提取

**职责**：从需求材料中提取需求点、改动点、问题点，迭代收敛至问题清零。

**问题点三类**（沿用现有三方路由）：
- `[产品]` — 需产品确认的方案问题（提供候选答案）
- `[研发]` — 需研发确认的技术问题
- `[业务]` — 需业务确认的业务问题

**复用现有组件**：
- knowledge-loader agent（加载知识上下文）
- architecture-mapper agent（架构定位）
- question-router agent（三方路由）
- Phase 0 职责边界过滤 + Phase 1 提取 + 强制交叉验证（术语归属+已有能力diff+边界确认）

**迭代逻辑**：
1. 首轮分析产出 v1：需求点表 + 改动点表 + 问题清单
2. PM 带问题清单去确认，回答录入 answers.md
3. 重新分析：应用回答 → 更新需求点 → 检测是否产生新问题
4. 若有新问题 → 产出 v2，循环；若问题清零 → 标记可进入 Phase 2

**产出格式**（extract/vN.md）：
```markdown
# 需求提取 — {标题} (v{N})

## 〇、架构定位
涉及仓库：{jd-sep / fin-point-mall / 两者}

## 一、需求点
| # | 需求点 | 来源 | 模块 | 系统现状 | 仓库 | 交叉验证 |

## 二、改动点
| # | 改动对象 | 改动类型(新增/改造/替代) | 影响范围 | 仓库 |

## 三、问题清单
### [产品] (N个) | ### [研发] (N个) | ### [业务] (N个) | ### 🔧待产研讨论

## 四、迭代状态
本轮新增问题：N | 已解决问题：N | 剩余问题：N
是否可进入 Phase 2：是/否
```

### Phase 2: /draft — 产品PRD（含分析+来源）

**职责**：基于 extract 收敛结果生成产品级 PRD，含完整分析过程和溯源标注，迭代收敛至纠错清零。

**前置条件**：extract 阶段问题清零（[产品]问题全部回答）。

**复用现有组件**：
- prd-pipeline 的 Phase 2 GROUND（6层知识源查询）+ Phase 3 STRUCTURE
- 三角验证（PM确认+代码验证+历史来源）
- codegraph 验证
- **5维并行验证全部保留**：constitution-checker, source-annotator, terminology-verifier, completeness-checker, language-compliance

**迭代逻辑**：
1. 首轮生成 v1：完整产品PRD（9章节 + 分析 + 来源标注）
2. PM 审阅，纠错录入 corrections.md
3. 重新生成：应用纠错 → 回溯受影响章节 → 重新验证
4. 若仍有纠错 → 产出 v2，循环；若纠错清零 → 标记可进入 Phase 3

**产出特征**：保留 §8 溯源记录、每条规则的 [from:xxx] 标注、置信度、🔧待产研讨论、§2 架构归属分析。

### Phase 3: /deliver — 交付PRD（简洁准确）

**职责**：从 Phase 2 收敛结果裁剪生成交付版，去掉分析过程和来源标注，以简洁准确为主。

**前置条件**：draft 阶段纠错清零。

**裁剪规则**：
- **去掉**：§8 溯源记录、[from:xxx] 标注、置信度标记、🔧待产研讨论中的技术分析、交叉验证列、迭代状态
- **保留**：背景、用户故事、功能需求（场景+规则+边界+异常）、验收标准、非功能需求、待确认事项（仅保留结论性的）
- **简化**：架构归属从分析降为一句话标注

**验证**（精简版，仅 2 维）：
- language-compliance（语言合规 — 交付版尤其不能有技术术语）
- completeness-checker（结构完整 — 确保裁剪没有丢失必要内容）

**收尾**：生成 final.md 后提示 "✅ 交付版已生成。建议运行 /harvest 采集本次 PRD 的已确认知识。"

## 6. 指标追踪（process/metrics.md）

每轮自动记录，衡量飞轮效果：

```markdown
## Phase 1 指标
| 轮次 | 需求点数 | 问题数 | 知识库自动回答 | 剩余人工确认 |
| v1   | 12       | 8      | 3              | 5            |
| v2   | 14       | 2      | 1              | 1            |

## Phase 2 指标
| 轮次 | 纠错数 | 来源缺失数 | 5维验证通过率 |
| v1   | 4      | 2          | 3/5          |
| v2   | 1      | 0          | 5/5          |

## Phase 3 指标
| 轮次 | 裁剪后行数 | 2维验证通过率 |
| final| 120        | 2/2          |

## 跨PRD趋势（飞轮效果）
知识库条目数：52 → 68 → ...
Phase 1 平均问题数：8 → 5 → ...
Phase 2 平均纠错数：4 → 2 → ...
```

## 7. 与现有机制的改造关系

| 现有组件 | 处理方式 |
|---------|---------|
| `/checklist` 命令 | **替换为 `/extract`** — 功能升级，增加迭代收敛+改动点+指标 |
| `/prd` 命令 | **拆分为 `/draft` + `/deliver`** |
| `prd-pipeline` skill | **重构为 3 个 skill**：extract-pipeline / draft-pipeline / deliver-pipeline |
| 5 个验证 agent | Phase 2 保留全部 5 个；Phase 3 仅保留 language-compliance + completeness-checker |
| knowledge-loader, architecture-mapper, question-router agent | **不变**，extract/draft 复用 |
| 所有 hook | **路径引用需更新**（见下），逻辑全程生效（PreWrite硬拦截/PostWrite溯源/Stop验证/Goal监控） |
| 所有 rule | **不变**（no-code-in-prd / prd-output-format / source-annotation） |
| `/harvest` 命令 | **不变**，Phase 3 完成后提示手动触发 |
| CLAUDE.md | **更新**：原则中的命令列表、Plugin组件表，反映三阶段 |
| prd-template.md | **拆为两个模板**：draft-template（含分析+来源） / deliver-template（精简版） |

## 8. 三项目统一

三个项目（sepknowledge / jdknowledge / realprd）使用相同的三阶段设计。差异点：
- sepknowledge：双仓库架构（jd-sep + fin-point-mall），保留架构定位/归属
- jdknowledge：单领域（京豆），无跨仓库归属，架构定位可简化
- realprd：按其实际知识库结构适配

实现时先在 sepknowledge 完成并验证，再同步到另两个项目。

## 9. 实现顺序

1. 创建三个新 skill（extract/draft/deliver-pipeline）
2. 创建三个新 command（/extract, /draft, /deliver）
3. 拆分 prd-template 为 draft/deliver 两个模板
4. 更新 CLAUDE.md（命令列表、组件表、原则）
5. 删除/归档旧的 /checklist, /prd, prd-pipeline
6. 更新 hooks 中的路径引用（3 处硬编码 `docs/prd/*/output.md` → 新结构）：
   - `hooks.json` PostWrite 溯源检查：`docs/prd/*/output.md` → `docs/prd/*/draft/v*.md`（仅 draft 阶段检查溯源，deliver 无来源标注）
   - `hooks.json` Stop agent 验证：检查 `docs/prd/*/draft/v*.md` 和 `docs/prd/*/deliver/final.md`，§8 溯源检查仅对 draft 适用
   - `hooks/validate-prd-write.sh` 硬拦截：正则改为匹配 `docs/prd/.*/(extract|draft|deliver)/.*\.md$`
7. 测试（用现有 fixtures 跑通三阶段）
8. 同步到 jdknowledge 和 realprd
