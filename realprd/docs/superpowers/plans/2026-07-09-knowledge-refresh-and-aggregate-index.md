# 知识库刷新 + 横切聚合 + 索引 实施计划

> 历史参考：本计划曾按 Superpowers 执行流编写；当前仅作演进记录，不是当前执行指令源。若要恢复其中方案，必须先回到 `docs/superpowers/README.md` 的边界说明和当前 `commands/`、`skills/`、`hooks/`、`knowledge/` 核验。

**Goal:** 刷新卡中台代码快照到远端最新，对有实质变更的模块刷新 Core 层，横切聚合出 2 个视图（链路依赖 + 配置计算玩法）并补齐术语，建索引接进 skill 三处加载路径。

**Architecture:** 复用现有 `/sync-core` 机制刷新变更模块 Core，不重扫 775 个 Java 文件；三类聚合横切现有 9 个 Core 文件抽取；索引层接进 knowledge-loader / draft-pipeline / CLAUDE.md 三处加载路径，让聚合视图能被 PRD 生成流程准确引用。

**Tech Stack:** Markdown 知识库、git（coding.jd.com 代码库）、Claude Code plugin（commands/agents/skills）。

**已探明的事实（写计划时已验证，执行时以实际为准）：**
- 本地 `master` 落后远端 **71 个 commit**（`c31bdc97f` → `43de5317c`，2026-05-28 → 2026-07-01），本地干净可安全 pull。
- 变更主题：「推荐月卡增加校验项」+「vendor 充值活动接入风控+抹赠金」（新增 `RechargeRiskHelper`）。
- 受影响模块（按变更 Java 文件映射）：
  - **shop-display / recommendation**：`QueryMonthlyCardRechargeInfoStrategy`、`QueryGiftCardRechargeInfoByVendorStrategy`、新增 `RechargeRiskHelper`
  - **my-cards**：`QueryGiftCardBalanceByVendorStrategy`、`VendorCardBalanceQueryParam`
  - **recharge**：`CommonRechargeInfoServiceImpl`、多个 helper（`RechargeHelper`/`RechargeInfoCalculateMethodHelper` 等）
  - **transfer-gift**：`MqGiveGiftReceiveMsgHandler`、`MqGiveGiftReturnMsgHandler`
  - **meal-card**：`MonthlyCardRulesDTO`、`MonthlyCardCouponDTO`
- `virtual-card-sdk/docs/`（研发文档）远端已更新，`knowledge/code-context/dev-docs/` 是其 6-11 旧快照，需同步。
- realprd 本身非 git 仓库，知识库产物不提交 git。

---

## 文件结构

| 文件 | 责任 | 动作 |
|------|------|------|
| `knowledge/code-context/virtual-card-sdk/` | 代码快照 | git pull 刷新 |
| `knowledge/code-context/dev-docs/*.md` | 研发文档快照 | 从代码库 docs/ 同步最新 |
| `knowledge/core/{module}.md` | 变更模块 Core 层 | 条件刷新（5 个模块） |
| `knowledge/core/_aggregate/call-chains.md` | 链路/依赖全景（横切） | 新建 |
| `knowledge/core/_aggregate/config-and-rules.md` | 配置/计算/玩法（横切） | 新建 |
| `knowledge/core/_aggregate/README.md` | 横切索引指针表 | 新建 |
| `knowledge/domain/glossary.md` | 术语表 | 追加代码级黑话 |
| `knowledge/index.md` | 知识库状态表 | 更新 |
| `agents/knowledge-loader.md` | 加载路由 | 加聚合视图加载规则 |
| `skills/draft-pipeline/SKILL.md` | Layer 4 加载层 | 加聚合视图入口 |
| `CLAUDE.md` | 项目规则 | 更新加载/引用索引表 |

---

## Task 1：刷新代码快照 + 同步研发文档

**Files:**
- Modify: `knowledge/code-context/virtual-card-sdk/`（git pull）
- Modify: `knowledge/code-context/dev-docs/*.md`（从 docs/ 同步）

- [ ] **Step 1：pull 前再次确认本地干净**

Run:
```bash
cd knowledge/code-context/virtual-card-sdk && git status -s && git rev-parse master
```
Expected: 无输出（工作区干净），HEAD = `c31bdc97f...`。若有未提交改动 → 停止，先问用户如何处理。

- [ ] **Step 2：pull 远端 master**

Run:
```bash
cd knowledge/code-context/virtual-card-sdk && GIT_SSH_COMMAND="ssh -o ConnectTimeout=15 -o BatchMode=yes" git pull origin master 2>&1 | grep -v "Welcome\|Hi, "
```
Expected: 更新到 `43de5317c...`，Fast-forward。

- [ ] **Step 3：确认代码已到最新**

Run:
```bash
cd knowledge/code-context/virtual-card-sdk && git rev-parse HEAD && git log -1 --format="%ci %s"
```
Expected: HEAD = `43de5317c...`，日期 2026-07-01。

- [ ] **Step 4：同步研发文档到 dev-docs**

代码库 `docs/01~10` 是最新研发文档，覆盖到 `knowledge/code-context/dev-docs/`（文件名去掉编号前无变化，直接覆盖同名文件）。逐个用 Read 对比差异后再决定是否覆盖；若远端 docs 有新增文件（如 vendor 相关），一并拷入。

Run（列出差异供判断）：
```bash
cd knowledge/code-context/virtual-card-sdk && for f in docs/0*.md docs/1*.md; do echo "=== $f ==="; done && ls docs/
```
然后对每个有实质变更的 doc，用 Write 覆盖 `knowledge/code-context/dev-docs/` 对应文件。

- [ ] **Step 5：记录代码变更清单（供 Task 2 使用）**

Run:
```bash
cd knowledge/code-context/virtual-card-sdk && git diff --name-only c31bdc97f..HEAD | grep '\.java$' | grep -v '/test/' | sed -E 's#.*/java/##' | sort
```
Expected: 输出变更 Java 类清单。人工核对映射到的模块（shop-display/recommendation/my-cards/recharge/transfer-gift/meal-card）。

**验证：** `git rev-parse HEAD` = `43de5317c`；dev-docs 与代码库 docs 内容一致。

---

## Task 2：刷新变更模块的 Core 层

> 对 Task 1 Step 5 识别出的变更模块，逐个调用 `/sync-core`。纯代码事实可作为变更包批量确认，业务语义变更逐条让 PM 确认；未确认不写入（遵循 `/sync-core` 现有约定）。

**Files:**
- Modify: `knowledge/core/recommendation.md`
- Modify: `knowledge/core/shop-display.md`
- Modify: `knowledge/core/my-cards.md`
- Modify: `knowledge/core/recharge.md`
- Modify: `knowledge/core/transfer-gift.md`
- Modify: `knowledge/core/meal-card.md`（如 MonthlyCard DTO 变更影响饭卡域）

- [ ] **Step 1：确认变更热点，确定刷新模块清单**

基于 Task 1 Step 5 输出，变更集中在：
- 月卡校验项（`QueryMonthlyCardRechargeInfoStrategy`）→ recommendation / meal-card
- vendor 充值风控（新增 `RechargeRiskHelper`、`QueryGiftCardRechargeInfoByVendorStrategy`）→ recommendation / shop-display
- vendor 余额查询（`QueryGiftCardBalanceByVendorStrategy`、`VendorCardBalanceQueryParam`）→ my-cards / shop-display
- MQ Handler 变更（收礼/退回）→ transfer-gift

- [ ] **Step 2：逐模块 diff，判断是否有实质语义变更**

对每个候选模块，先看该模块相关文件的具体 diff，判断是"新增能力/改规则"还是"重构/改名不影响业务语义"：

Run（以 recommendation 相关为例）：
```bash
cd knowledge/code-context/virtual-card-sdk && git diff c31bdc97f..HEAD -- '*QueryMonthlyCardRechargeInfoStrategy.java' '*RechargeRiskHelper.java' '*QueryGiftCardRechargeInfoByVendorStrategy.java' | head -200
```
Expected: 看到具体新增校验/风控逻辑。仅纯重构（如「删除未使用的私有方法」）不触发 Core 更新。

- [ ] **Step 3：对有实质变更的模块调用 /sync-core**

对确认有语义变更的模块逐个执行（一次一个，便于 PM 审核）：
```
/sync-core recommendation
```
按 `/sync-core` 流程：提取代码事实 → 对比现有 Core → 展示 diff → PM 确认 → 写入。重复到所有变更模块处理完。

- [ ] **Step 4：更新每个刷新过的 Core 文件的「最后更新」行**

每个被 `/sync-core` 更新的 `core/{module}.md`，确认头部 `> 最后更新：2026-07-09` 已更新，且新增条目带 `[core:代码分析 类名/行号]` 溯源。

**验证：** 每个刷新的模块，新增的月卡校验/vendor 风控事实在对应 Core 文件中可查，且有代码行号溯源；无实质变更的模块 Core 文件未被改动。

---

## Task 3：横切聚合视图 1 —— 链路依赖全景

**Files:**
- Create: `knowledge/core/_aggregate/call-chains.md`
- Read（数据源）: `knowledge/core/*.md`（9 个）、`knowledge/_meta/graph.md`、`knowledge/code-context/dev-docs/08-外部系统依赖.md`

- [ ] **Step 1：建目录**

Run:
```bash
mkdir -p knowledge/core/_aggregate
```

- [ ] **Step 2：从 9 个 Core 文件横切抽取「对外接口 / RPC依赖 / MQ」章节**

逐个 Read `knowledge/core/{module}.md`，抽取每个模块的：
- 对外接口（JSF 入口方法 + 委托链）
- RPC 依赖表（调用的外部系统接口 + 用途）
- MQ 消费/生产（topic + handler + 触发场景）

- [ ] **Step 3：写 call-chains.md**

按以下结构写（业务语言为主，代码类名仅作 core 溯源标签）：

```markdown
# Core 横切聚合：调用链路与上下游依赖全景

> 横切派生自 knowledge/core/ 9 个模块 Core 文件 + _meta/graph.md + dev-docs/08。
> 本文件是链路/依赖的横切入口，细节以各模块 core 文件为准。
> 最后更新：2026-07-09

## 1. 业务链路全景（按域）

### 充值域
入口 → 委托链 → 下游 RPC/MQ → 外部系统
[core:recommendation.md §X] ...

### 转赠域（两条独立链路）
...

## 2. 外部系统依赖总表

| 外部系统 | 调用方模块 | 调用方式 | 用途 | 稳定性 |
|---------|-----------|---------|------|-------|
| 礼品卡系统 | shop-display/recharge/transfer-gift | RPC | 查卡/下单/本金 | ... |
| 红包系统 | ... | ... | ... | ... |
| 激励系统 | ... | ... | ... | ... |
| 交易账户服务 | transfer-gift | RPC | 转赠次数 | ... |
| XBP审批 | claim-fund | — | 认款审批 | ... |

## 3. MQ 消息流全景

| Topic | 方向 | 生产/消费方 | 触发场景 |
|-------|------|-----------|---------|
| ... | ... | ... | ... |

## 4. 跨模块共用链路

（如充值/转赠共用的提交管线 CommonSubmitRechargeServiceImpl、履约管线）

## 5. 溯源指针

| 链路 | 详细 Core 文件 | Section |
|------|--------------|---------|
| ... | core/xxx.md | §X |
```

每条链路/依赖必须带 `[core:{module}.md §X]` 指回来源。

- [ ] **Step 4：验证可回答目标问题**

自测：打开 call-chains.md，能否回答「转赠域的完整上下游依赖有哪些外部系统、走什么方式」？每条能否溯源回具体 core 文件 section？

**验证：** 文件覆盖 9 个模块的链路；外部系统依赖总表完整（至少含礼品卡/红包/激励/交易账户/XBP）；每条有 core 溯源。

---

## Task 4：横切聚合视图 2 —— 配置能力与计算规则

**Files:**
- Create: `knowledge/core/_aggregate/config-and-rules.md`
- Read（数据源）: `knowledge/core/*.md`（9 个，重点 recharge/recommendation/shop-display/meal-card）

- [ ] **Step 1：从 9 个 Core 横切抽取「业务规则 / 状态机 / 配置」**

逐个 Read，抽取：
- 可配置项（激励侧配置、开关、阈值表）
- 硬编码计算规则（推档位算法、选优比例、余额阈值、分摊计算、取整规则）
- 状态机门禁（nextOptSet）、幂等机制
- 活动类型矩阵（卡类型 × 充值方式）
- 业务玩法（代我充、超级月卡、贴边档位、信用充、周期充）

- [ ] **Step 2：写 config-and-rules.md**

按「可配置 vs 硬编码」两大类归纳：

```markdown
# Core 横切聚合：配置能力与计算规则

> 横切派生自 knowledge/core/ 9 个模块 Core 文件。
> 区分「可配置项」（运营/激励可调）与「硬编码规则」（代码固化，改需发版）。
> 最后更新：2026-07-09

## 1. 可配置能力

| 配置项 | 归属系统 | 影响 | 卡类型范围 | 溯源 |
|-------|---------|------|-----------|------|
| 充值档位（固定/贴边/算法） | 激励系统 | 推档位结果 | ... | [core:recommendation.md §X] |
| 余额阈值表 | 代码配置 | 楼层展示下限 | ... | ... |
| 各类开关（降级/切V2等） | LAF/MetaData | ... | ... | ... |

## 2. 硬编码计算规则

### 推档位
### 选优（赠金/本金比例）
### 余额=本金+赠金
### 分摊/取整
...每条含：输入 → 计算逻辑 → 输出 → 溯源

## 3. 状态机与门禁

| 域 | 状态机 | 门禁机制 | 溯源 |
|----|-------|---------|------|
| 充值/转赠 | RechargeOrderStatusEnum | nextOptSet 双重判断 | [core:transfer-gift.md §5] |

## 4. 活动类型矩阵

（卡类型 × 充值方式 = 活动类型，支持的操作集）

## 5. 业务玩法

| 玩法 | 机制 | 涉及模块 | 溯源 |
|------|------|---------|------|
| 代我充 | ... | meal-card | ... |
| 超级月卡 | ... | meal-card | ... |
| 贴边档位 | ... | recommendation | ... |

## 6. 溯源指针
```

- [ ] **Step 3：验证**

自测：能否回答「推档位有哪几种模式、各自计算规则、哪些可配置」？「代我充的完整玩法机制」？

**验证：** 可配置 vs 硬编码分类清晰；覆盖推档位/选优/状态机/活动类型/玩法五类；每条有 core 溯源。

---

## Task 5：补齐术语表（代码级黑话）

**Files:**
- Modify: `knowledge/domain/glossary.md`（追加，不新建）

- [ ] **Step 1：扫描 9 个 Core 中出现但 glossary 未收的代码级黑话**

Read 9 个 core 文件，收集频繁出现的枚举/常量/集合名，与现有 glossary.md 48 条比对，找出未收的。候选（写计划时已见）：
- `E2G_TRANSFER_RECHARGE` / `EXPANSION_TRANSFER_TYPE_LIST`（膨胀金转）
- `RECHARGE_FULFILL_ACTIVITY_SET`（履约路由集）
- `nextOptSet`（状态机门禁）
- `orgFlag`（体系标记）
- `preAllocate`（预占）等操作类型
- `RechargeRiskHelper`（新增，风控+抹赠金）

- [ ] **Step 2：追加到 glossary.md 表末**

用业务语言解释每个，按现有表格式（业务术语 | 业务定义 | 易混淆点）追加。代码名放"业务定义"里作说明，主列用业务语言。保持文件末尾 `<!-- 新增术语追加在表格末尾 -->` 注释位置。

- [ ] **Step 3：验证**

Run:
```bash
grep -c "|" knowledge/domain/glossary.md
```
Expected: 行数比原来（约 50）增加，新增黑话可查到业务解释。

**验证：** 代码级黑话在 glossary 中有业务语言解释；未新建平行术语表。

---

## Task 6：建横切索引 README

**Files:**
- Create: `knowledge/core/_aggregate/README.md`

- [ ] **Step 1：写 README（横切索引指针表）**

```markdown
# Core 横切聚合层索引

> 本目录是对 knowledge/core/ 9 个模块 Core 的横切派生视图，供快速定位跨模块知识。
> 细节以各模块 core 文件为准；本层冲突时以模块 core 为真相源。

## 文件清单

| 文件 | 用途 | 何时查 |
|------|------|-------|
| call-chains.md | 调用链路/系统关系/上下游依赖全景 | 需要跨模块链路、外部依赖、MQ 流向时 |
| config-and-rules.md | 配置能力/计算规则/业务玩法 | 需要推档位/选优/状态机/活动类型/玩法时 |

## 按问题类型的查询指针

| 我想查... | 看这里 |
|----------|-------|
| 某链路调用了哪些外部系统 | call-chains.md §2 |
| 某 topic 谁生产谁消费 | call-chains.md §3 |
| 推档位有哪几种、怎么算 | config-and-rules.md §2 |
| 哪些是可配置的、哪些改需发版 | config-and-rules.md §1 |
| 某状态机的门禁规则 | config-and-rules.md §3 + core/{module}.md |
| 某玩法（代我充等）的机制 | config-and-rules.md §5 |
```

**验证：** README 指针表覆盖两个聚合视图的主要 section。

---

## Task 7：更新知识库状态表 index.md

**Files:**
- Modify: `knowledge/index.md`

- [ ] **Step 1：在状态表加聚合层行**

在 `knowledge/index.md` 的知识源表格加：
```markdown
| Core 横切聚合 | Core | 2 视图（链路+配置规则） | 2026-07-09 | 30天 | ✅ 有效 |
```
在文件清单表加 3 个新文件（call-chains.md / config-and-rules.md / _aggregate/README.md）。

- [ ] **Step 2：更新代码快照与研发文档的「最后更新」**

把「代码知识索引」「研发技术文档」行的日期从 2026-06-02 / 2026-06-11 更新为 2026-07-09（Task 1 刷新后）。更新被 Task 2 刷新的模块 Core 行的日期。

- [ ] **Step 3：更新术语表条目数**

术语表行条目数从 42/48 更新为实际值（Task 5 追加后）。

**验证：** index.md 状态表与实际文件、日期一致。

---

## Task 8：接进 skill 加载路径（关键，否则索引形同虚设）

**Files:**
- Modify: `agents/knowledge-loader.md`
- Modify: `skills/draft-pipeline/SKILL.md`
- Modify: `CLAUDE.md`

- [ ] **Step 1：更新 knowledge-loader.md**

在「Your Core Responsibilities」和「Process」加一条：
```
- 涉及跨模块链路/上下游依赖问题时，加载 knowledge/core/_aggregate/call-chains.md
- 涉及配置能力/计算规则/业务玩法问题时，加载 knowledge/core/_aggregate/config-and-rules.md
```
在 Output Format 的「已加载知识」清单加「横切聚合：✅/⬜」行。

- [ ] **Step 2：更新 draft-pipeline SKILL.md 的 Layer 4**

把 Layer 4 描述从「code-context/ 现有能力验证」扩展：
```
Layer 4: code-context/ + core/_aggregate/ — 现有能力验证 + 跨模块链路/配置规则快速入口
```

- [ ] **Step 3：更新 CLAUDE.md**

- 「知识库加载」section 加：
```
- knowledge/core/_aggregate/call-chains.md + config-and-rules.md — 需要跨模块链路/依赖/配置规则时加载（横切派生自 core 层）
```
- 「引用索引」表加两行：
```
| 链路依赖全景 | → knowledge/core/_aggregate/call-chains.md |
| 配置计算玩法 | → knowledge/core/_aggregate/config-and-rules.md |
```

- [ ] **Step 4：验证三处引用路径正确**

Run:
```bash
grep -rl "_aggregate" agents/knowledge-loader.md skills/draft-pipeline/SKILL.md CLAUDE.md
```
Expected: 三个文件都匹配到。

**验证：** knowledge-loader / draft-pipeline / CLAUDE.md 三处均登记聚合视图，路径 `knowledge/core/_aggregate/` 正确。

---

## Task 9：终检

- [ ] **Step 1：产物完整性检查**

Run:
```bash
ls -la knowledge/core/_aggregate/ && echo "---" && grep -c "|" knowledge/domain/glossary.md && echo "--- index 是否登记 ---" && grep "_aggregate\|横切" knowledge/index.md
```
Expected: 3 个文件存在；glossary 增行；index 已登记。

- [ ] **Step 2：溯源抽查**

抽 call-chains.md 和 config-and-rules.md 各 3 条，确认每条的 `[core:xxx.md §X]` 指针指向的 core 文件确实有对应内容。

- [ ] **Step 3：PRD 引用可用性自测**

模拟一个跨模块问题（如「充值失败后走什么补偿链路、涉及哪些外部系统」），验证能通过 _aggregate 索引 → call-chains.md → core 文件三级定位到答案。

**验证：** 全部产物就位、溯源可回溯、能支撑 PRD 生成时的准确引用。

---

## 自查记录（写计划后回看 spec）

- **Spec 覆盖**：阶段一（代码刷新）→ Task 1；阶段二（Core 刷新）→ Task 2；阶段三三类聚合→ Task 3/4/5；阶段四索引→ Task 6/7/8。全覆盖。
- **占位符**：无 TBD；每个聚合文件给了具体结构模板和数据来源。
- **一致性**：目录统一 `knowledge/core/_aggregate/`；术语统一追加 glossary 不新建；溯源标签统一 `[core:{module}.md §X]`。
- **待确认**：Task 2 的 `/sync-core` 是否逐条 PM 确认依现有命令约定（纯代码事实自动、语义变更逐条）。
