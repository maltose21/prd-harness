# RealPRD 新增 /design 环节（产品方案层 feature list）

> 历史参考：本设计是 RealPRD 能力演进记录，不是当前业务事实源、不是当前执行指令源；若要恢复其中方案，必须先回到 `docs/superpowers/README.md` 的边界说明和当前 `commands/`、`skills/`、`hooks/`、`knowledge/` 核验。

> 设计日期：2026-08-20
> 状态：待 PM 审阅

## 一句话

在 `/extract` 和 `/draft` 之间新增 `/design` 环节：吃 extract 的需求池，产出一张**产品方案层 feature list（功能点清单）**，独立审核通过后，draft 照着它写正文。类比：coding 参考 TRD，写 PRD 参考这张 feature list。

链路从 `extract → draft → deliver` 变为 **`extract → design → draft → deliver`**。

## 为什么做

- **现状**：功能点拆分（`§0.6 功能点蓝图`）藏在 draft 内部第一步，Writer 自己拆自己写，拆错没人独立审，错误传导到整篇正文。
- **目标**（PM 原话）：把重点放到"拆解需求、制定方案"两步。清单先定死、审过，写 PRD 就准。
- **注意**：这里的"方案"是**产品方案**（feature list），不是 sep 那种技术方案（接口/数据模型/codegraph）。realprd 核心原则第 1 条：只产出产品级 PRD，不做技术方案。**realprd 的 `/design` 与 sep 的 `/design` 同名但本质不同**——sep 出技术改造草案，realprd 出产品功能清单。

## 关键设计决策（已与 PM 确认）

| 决策 | 选定 | 理由 |
|------|------|------|
| /design 是否必经 | **每个 PRD 必经** | design 产出是 draft 的地基；realprd 的 feature list 几乎每个 PRD 都用得上，按需走会多出"何时该走"的判定负担 |
| draft §0.6 功能点蓝图归属 | **整个迁入 design** | 职责单一、不重叠；draft 不再自拆功能点，只读 feature list 写正文 |
| 是否加独立审核闸 | **加**（对齐 sep-extract-reviewer） | feature list 产出后起独立上下文 agent 审一遍，审过才进 draft——这正是"清单定下来写 PRD 更准"的机制保障 |

## 环节职责边界（红线）

`/design` 做什么：
- 吃 extract 收敛后的需求点/改动点/三档定性（复用/配置/真新增）
- 把需求池拆成功能点清单（feature list），每个功能点判需求类型、定主拆分轴、列输入业务信息/输出业务结果
- 拆分决策带 `@reasoning` 注释（why 这么拆、排除了什么拆法）
- 起独立 reviewer 审这张清单（准确/完整/越界/取舍）

`/design` **不做**什么（红线）：
- 不出技术方案（接口/数据模型/类名/服务）——那不是 realprd 的职责
- 不写 PRD 正文（那是 /draft）
- 不写知识库（PRD 阶段一律不写，Rule 11）
- feature list 是**业务语言文件**，禁止类名/file:line

## 产出物

```
docs/prd/{prd_id}/design/
  feature-list-v{N}.md        # 功能点清单（全量快照，业务语言）
  review-v{N}.md              # 独立 reviewer 审核报告（五维）
```

`feature-list-v{N}.md` 结构（迁移自现 draft-template §0.6）：

```
## 需求池映射（extract 需求点 → 功能点）
## 功能点清单
| # | 功能点 | 需求类型 | 主拆分轴 | 输入业务信息 | 输出业务结果 | 复用/配置/真新增 | 来源 |
### 拆分决策注释（@reasoning）
## 组合矩阵（多维拆分时）
## 排除声明（看似该做但不做的点 + 为什么）
## 迭代状态
```

## 新增/改动清单（6 处）

### 新增（2）
1. **`skills/card-solution-design/SKILL.md`** — design 环节执行指引：吃 extract 产物 → 判类型/拆功能点/定拆分轴 → @reasoning → 交独立 reviewer → 收敛输出 feature list。
   - 复用现有单一真相源：`requirement-type-spines.md`（类型路由）、`thinking-factors.md`（因子）、`draft-template.md` 的拆分原则。
   - 独立 reviewer 用 `context:fork`（对齐 card-prd-reviewer / sep-extract-reviewer），不许主流程自审。
2. **`commands/design.md`** — `/design` 命令入口。命令目录自动发现，无需改 manifest。

### 改动（4）
3. **`skills/card-extract-pipeline/SKILL.md`** — 收尾从"标注可进入 /draft"改为"可进入 /design"；交棒对象改为 design。
4. **`skills/card-draft-pipeline/SKILL.md`** — 输入入口从"extract 产物"改为"design 的 feature-list + extract answers"；Writer 首轮**不再自拆功能点**，直接读 feature list 写正文；删除"输出含 §0.6 蓝图"的表述。
5. **`knowledge/templates/draft-template.md`** — §0.6 功能点蓝图段落**移除**（迁到 design 产出）；draft 正文从 §1 起，功能点结构（§3.N）保留。`@reasoning` 规范中"蓝图拆分决策"部分挪到 design。
6. **`CLAUDE.md` + `AGENTS.md`（双轨镜像必须一致）** — 更新命令列表加 `/design`；硬规则表加一行"制定产品方案/拆 feature list → `card-solution-design`"；链路描述改四段。

## 数据流

```
/extract → docs/prd/{id}/extract/v{N}.md（需求点+改动点+问题点，三档定性）
              ↓ 收敛（[产品]问题清零）
/design  → 读 extract 最新版 → 拆功能点 → feature-list-v{N}.md
              ↓ card-solution-design 内部起独立 reviewer 审
              ↓ 审过 → review-v{N}.md 标 ✅
/draft   → 读 feature-list（骨架）+ extract answers（细节） → 写 §1+ 正文
/deliver → 裁交付版
```

## 独立审核（reviewer）五维

对齐 sep-extract-reviewer，但只审**产品 feature list**（不审技术）：
- **D1 准确性** — 每个功能点的需求类型判定对不对、拆分轴选对没有
- **D2 完整性** — extract 需求点有没有漏拆成功能点、生命周期阶段全不全
- **D3 越界** — 有没有拆出范围外/别系统的功能点（用 global.md「不做什么」过滤）
- **D4 取舍** — 功能点间冲突、拆分粒度是否合理（该合的合、该拆的拆）
- **D5 复用判定** — 标"真新增"的功能点，现状是否真没有（承接 extract 的三档定性，不重复深查，只复核结论）

处置：严重 findings（漏功能点/越界/类型判错/拆分粒度错）→ 回 design 重拆出 v{N+1}；一般/提醒 → 标注不阻塞进 draft；3 轮不收敛 → 降级标注交人拍板（对齐 draft loop MAX_ROUNDS=3）。

## 风险与对抗

1. **职责重叠没拆干净**（最大风险）：迁移 §0.6 时若 draft 里残留自拆逻辑，会两地各拆一遍。**对策**：改动 4、5 必须同时落地，draft-pipeline Writer 首轮明确写"读 feature list，不自拆"。落地后 grep 验证 draft-template 无 §0.6、draft-pipeline 无"拆功能点"表述。
2. **PM 交互次数**：extract 已经和 PM 迭代收敛，design 再拆功能点是否又要问 PM？**对策**：design 不新增 `[产品]` 追问名额——PRD 全流程单问题上限不变，design 拆分决策全部自决 + @reasoning 留否决，不占用追问名额。
3. **双轨镜像漂移**：CLAUDE.md 和 AGENTS.md 必须字字一致（memory: RealPRD Slimming Pattern）。**对策**：改动 6 两文件同步改，改完 diff 比对。

## 验证（success criteria）

- [ ] `/design PRD-xxx` 能吃 extract 产物、产出 feature-list-v1.md
- [ ] feature list 全业务语言，无类名/file:line（跑现有术语门禁）
- [ ] 独立 reviewer 起 context:fork，产出 review-v1.md 五维报告
- [ ] draft-template 无 §0.6；draft-pipeline Writer 首轮读 feature list 不自拆（grep 验证）
- [ ] CLAUDE.md / AGENTS.md 命令列表含 /design，两文件 diff 一致
- [ ] 用一个历史 PRD（如 PRD-2026-009）跑通 extract→design→draft，产出质量不低于现状
