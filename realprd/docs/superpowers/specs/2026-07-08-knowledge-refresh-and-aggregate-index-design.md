# 知识库刷新 + 横切聚合 + 索引 设计方案

> 历史参考：本设计是 RealPRD 能力演进记录，不是当前业务事实源、不是当前执行指令源；若要恢复其中方案，必须先回到 `docs/superpowers/README.md` 的边界说明和当前 `commands/`、`skills/`、`hooks/`、`knowledge/` 核验。

> 日期：2026-07-08
> 范围：刷新代码快照 + 补 gap + 建可被 skill 精准引用的横切索引
> 方案：B（横切聚合现有 Core 层，不重扫代码）

---

## 1. 背景与问题

用户要从 coding 代码库（`git@coding.jd.com:app/virtual-card-sdk.git`）以代码为准蒸馏三类知识，服务于 skill 生成、在 PRD 输出中能被准确引用：

1. 调用链路、调用关系、系统关系、上下游依赖
2. 黑话、术语表补齐
3. 配置能力、计算规则、业务玩法

### 探索发现（现状，决定"补 gap"而非"从零蒸馏"）

- **代码库已在本地**：`knowledge/code-context/virtual-card-sdk/` 是完整 git 仓库（775 个 Java 文件），SSH 连通，本地 `master` 干净，快照停在 **2026-05-28**（距今 40 天，超 30 天保鲜期）。
- **三类知识大多已存在，但无横切入口**：
  - 链路/依赖散在 4 处：`_meta/graph.md`、`dev-docs/08-外部系统依赖.md`、`code-context/index.md`、9 个 core 文件各自的"RPC依赖/MQ"章节。
  - 术语表 `domain/glossary.md` 已有 48 条业务术语，但代码级黑话（枚举/常量/活动类型 code）未收全。
  - 配置/计算/玩法散落在 9 个 core 文件（推档位、选优、状态机门禁、幂等、活动类型矩阵）。
- **已有专门工具**：`/sync-core` 命令 + `knowledge-distill` skill 就是"从代码刷新 Core 层"的机制。
- **skill 引用机制是固定的**：`draft-pipeline` 走 Layer 0-5 分层查询（learned-rules → 术语/业务规则 → Constitution → core/ → modules/ → code-context/ → codegraph）；`knowledge-loader` agent 按模块关键词路由加载。

**结论**：真正要做的是 **刷新代码 + 横切聚合已有 Core + 补代码级术语 + 建索引并接进 skill 加载路径**，而非从零蒸馏。这符合项目 CLAUDE.md 的奥卡姆剃刀原则（复用现有机制、不新建冗余实体）。

---

## 2. 目标与非目标

### 目标（可验证成功标准）

1. 代码快照刷新到远端最新，并识别出 5-28 后有实质变更的模块。
2. 变更模块的 Core 层经 `/sync-core` 刷新。
3. 产出 2 个横切聚合视图 + 术语表补齐，覆盖用户要的三类知识。
4. 聚合视图能被 skill 加载路径引用（knowledge-loader / draft-pipeline / CLAUDE.md 三处登记）。
5. `knowledge/index.md` 登记新产物。

### 非目标（奥卡姆边界，明确不做）

- 不重扫 775 个 Java 文件、不重做已蒸馏好的 9 个 Core 文件。
- 不新建 agent / command / skill（复用 `/sync-core`）。
- 不碰 Product 层（`knowledge/modules/`）。
- 不新建第三张术语表（代码级黑话追加进现有 `glossary.md`）。

---

## 3. 实施步骤

### 阶段一：代码刷新（前置）

1. `git fetch origin`，对比本地 `master` HEAD（`c31bdc97f`, 2026-05-28）与远端最新。
2. 若远端有新提交：`git log --stat` 列出变更的 `.java` 文件。
3. 用 `_meta/graph.md` 的"模块 → 代码系统"映射表，把变更文件归到受影响模块。
4. 若远端 = 本地（代码没更新）：跳过刷新，记录"代码无变更"，直接进入阶段三。

**风险处理**：pull 前确认本地无未提交改动（已确认干净）；代码目录与知识目录分离，pull 只动 `virtual-card-sdk/`，不碰 `knowledge/`。

### 阶段二：变更模块 Core 层刷新（条件执行）

- 仅对**有实质代码变更**的模块跑 `/sync-core {module}`。
- 无变更模块不动，保留现有高质量 Core（如 transfer-gift.md 440 行）。
- 若阶段一判定代码无变更，整个阶段二跳过。

### 阶段三：三类聚合（横切现有 Core，核心产物）

#### 产物 1：`knowledge/core/_aggregate/call-chains.md`

**调用链路 / 系统关系 / 上下游依赖全景**

- 每条业务链路：入口（对外接口/MQ）→ 委托链 → RPC/MQ 下游 → 外部系统。
- 跨模块串联（如充值→转赠共用的提交/履约管线）。
- 外部系统依赖总表（礼品卡/红包/激励/交易账户/XBP 等 + 调用方式 + 用途）。
- 数据来源：横切 9 个 core 的"对外接口/RPC依赖/MQ"章节 + `graph.md` + `dev-docs/08`。
- 每条保留 core 溯源标签，指回具体 core 文件 section。

#### 产物 2：`knowledge/core/_aggregate/config-and-rules.md`

**配置能力 + 计算规则 + 业务玩法**

- 按"可配置项 vs 硬编码规则"两类归纳。
- 覆盖：推档位（固定/贴边/算法）、选优规则、余额阈值表、状态机门禁（nextOptSet）、幂等机制、活动类型矩阵（卡类型×充值方式）、代我充/超级月卡等玩法。
- 数据来源：横切 9 个 core 的"业务规则/状态机/配置"章节。
- 每条保留 core 溯源标签。

#### 产物 3：术语表补齐（追加进 `knowledge/domain/glossary.md`）

- 扫 9 个 core 里出现但 glossary 未收的代码级黑话（如 `E2G_TRANSFER_RECHARGE`、`nextOptSet`、`orgFlag`、`RECHARGE_FULFILL_ACTIVITY_SET` 等）。
- 用业务语言解释每个黑话，追加到现有表末尾，保持格式一致。
- **不新建平行术语表**，避免双写漂移。

### 阶段四：索引层（让 skill 能准确引用）

1. **新建 `knowledge/core/_aggregate/README.md`** — 横切索引：
   - 每个聚合视图的用途。
   - "查 X 类问题看哪个文件哪个 section"的指针表。
2. **更新 `knowledge/index.md`** — 登记 3 类新产物的层级/条目数/更新时间。
3. **接进 skill 加载路径**（关键，否则索引形同虚设）：
   - `agents/knowledge-loader.md` — 加"涉及跨模块链路/依赖问题时加载 call-chains.md；涉及配置/计算规则时加载 config-and-rules.md"。
   - `skills/draft-pipeline/SKILL.md` Layer 4 — 把聚合视图作为"现有能力验证"的快速入口。
   - `CLAUDE.md` 的"知识库加载"和"引用索引"表 — 登记新文件。

---

## 4. 产物清单

| 产物 | 路径 | 动作 |
|------|------|------|
| 代码快照 | `knowledge/code-context/virtual-card-sdk/` | git fetch/pull 刷新 |
| 变更模块 Core | `knowledge/core/{module}.md` | 条件刷新（仅变更模块） |
| 链路依赖聚合 | `knowledge/core/_aggregate/call-chains.md` | 新建 |
| 配置计算聚合 | `knowledge/core/_aggregate/config-and-rules.md` | 新建 |
| 术语补齐 | `knowledge/domain/glossary.md` | 追加 |
| 横切索引 | `knowledge/core/_aggregate/README.md` | 新建 |
| 知识库状态 | `knowledge/index.md` | 更新 |
| 加载路由 | `agents/knowledge-loader.md` | 更新 |
| skill 加载层 | `skills/draft-pipeline/SKILL.md` | 更新 |
| 项目规则 | `CLAUDE.md` | 更新 |

---

## 5. 验证

1. 打开 `call-chains.md` 能回答"某业务链路的完整上下游依赖是什么"，且每条可溯源回 core 文件。
2. 打开 `config-and-rules.md` 能回答"某玩法有哪些可配置项、计算规则是什么"。
3. glossary.md 补齐后，代码级黑话能在表中查到业务解释。
4. knowledge-loader / draft-pipeline / CLAUDE.md 三处均有新产物的加载引用，路径正确。
5. index.md 状态表与实际文件一致。

---

## 6. 待确认事项

- 阶段二 `/sync-core` 是否需要 PM 逐条确认变更（现约定：纯代码事实可作为变更包批量确认，业务语义变更逐条确认；未确认不写入）。
