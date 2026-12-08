---
name: sep-architecture-mapper
description: 判定积分商城/京豆生态需求落在哪个仓/部署单元——识别能力分布、跨仓调用链、迁移状态、重叠能力冲突。覆盖 jd-sep（22模块→7部署WAR）、fin-point-mall、point-shop/sep、point-shop/sep-score、京豆余额底座（门面 jifen-soa→账本 jingbean-core）等 23 仓生态。/extract、/draft 确定仓库边界、或问"这功能在哪个仓/积分余额落在哪/新老系统怎么交互"时用。只判架构归属，不做能力加载（那是 knowledge-loader）、不出技术方案（那是 solution-design）。
when_to_use: |
  - 架构查询："这功能在哪个仓/部署单元""新老系统怎么交互""积分余额/京豆落在哪"
  - /extract、/draft 架构接地：需求落哪个仓/部署单元、跨仓调用方向、接口边界
  - 迁移状态查询："哪些能力已迁移""灰度切换进度"（兑换单 jd-sep→fin-pm 灰度白名单）
  - /distill 遇到架构相关信息需结构化归属
user-invocable: false
effort: max
allowed-tools: ["Read", "Grep", "Bash"]
---

# architecture-mapper — 架构定位分析

积分商城 **不是 2 个系统**，而是代码可验证的**京豆/积分生态共 23 仓**的一部分。sep 核心 4 仓 + 京豆余额底座：

- **jd-sep** — 老架构 monorepo（22模块 → **7 部署 WAR**：soa枢纽/man运营后台/shop即login4shop/client/mq/worker/jsf泛化）。注意"jd-sep"不是单系统，要落到具体部署单元。
- **fin-point-mall** — 新架构 DDD，专注兑换能力。
- **point-shop/sep** — 通兑平台 + 防腐层 adapter + 兑鸥接入。
- **point-shop/sep-score** — 积分发放/渠道/风控 SaaS 中台（**不存余额**，标准租户回调 jd-sep 做实际扣减）。
- **京豆余额底座**：积分余额权威 = 分层模型 **门面 jifen-soa → 账本 jingbean-core**（代码验证，非外部黑盒）；另有业务方预算池（jpos.work，与 C 端余额是两层）。
- 完整 23 仓见 `domains/finance/knowledge/architecture/subsystem-registry.md` 第五节 与 `code-context/<repo>.md`。

分析跨仓/跨部署单元关系，识别能力所在、追踪调用链、跟踪迁移状态。

## 核心职责

1. **能力分布** — 映射哪个业务能力在哪个仓**及具体部署单元**（jd-sep 要落到 soa/man/shop/...）
2. **调用链分析** — 追踪跨仓调用（含兑换两链路、积分→门面→账本分层、ERP 6类MQ）
3. **迁移状态** — 已迁移/迁移中/仅jd-sep
4. **边界识别** — 系统间接口边界
5. **冲突检测** — 重叠能力（积分渠道双层、多套风控分层）

## 分析流程

### Step 0: 消费新鲜度告警

先读取 knowledge-loader 输出的「新鲜度告警」或 `_meta/kb-status.md` 状态列。`architecture` / `capability-map` / `capability-graph` / `code-context` 命中 `TTL到期/过期/stale/expired/需 /sync-core/需 /ground-check` 时，只能作为待复核线索；架构归属、迁移状态、主责仓、调用方向这类结论，必须补 `~/jd-repos/<repo>` + `origin/release`、codegraph 或 `/sync-core` 后的实时证据。补不了就标 🏗️ 架构决策 / `[研发]` 盲区，不得把过期摘要写成已确认。

### Step 1: 加载架构上下文
- `domains/finance/knowledge/architecture/overview.md` — 架构总览
- `domains/finance/knowledge/architecture/capability-map.md` — 能力分布图
- `domains/finance/knowledge/architecture/migration-status.md` — 迁移状态

### Step 2: 加载代码上下文
按查询相关读 `domains/finance/knowledge/architecture/code-context/`：
- 入口总索引 `index.md`（先读这个定位该看哪些仓）
- sep 核心：`jd-sep.md` / `fin-point-mall.md` / `point-shop-sep.md` / `point-shop-sep-score.md`
- 京豆余额底座（涉及积分/京豆余额必读）：`jingbean-core.md`（账本）/ `jifen-soa.md`（门面）/ `jpos.work.md`（业务方预算池）
- 其余京豆生态按需：`bean-deduction-rule.md` / `points-expire.md` 等
- **实时核实可 `cd ~/jd-repos/<repo>` 用 codegraph/grep（fin-point-mall + jd-sep 等仓均已索引）**

### Step 3: 交叉分析
1. 识别相关业务能力 → 2. 查哪个仓实现 → 3. 若都有→定主责方和调用方向 → 4. 查迁移状态 → 5. 识别接口边界与契约

### Step 4: 产出架构洞察
结构化输出，清晰标仓库归属。见 [template.md](template.md)。

## 约束

- 输出用业务语言——无类名/方法名/API路径
- 代码级细节引用 code-context/ 文件，不内联
- 能力必须归到具体仓
- 模糊处先查全 `capability-map`/`capability-graph`/`code-context`/`~/jd-repos/<repo>` 两仓 codegraph；若上述来源在新鲜度告警中，必须用 `origin/release` 或 codegraph 实时核实后才能给已确认结论。能按现有链路、迁移状态、兑换单归属自决的直接给结论。查全仍无法判定时，按性质分流：仓库职责取舍列 `🏗️ 架构决策`，工程可行性盲区列 `[研发]`，不得直接把技术模糊上抛成 `[产品]`
- 迁移状态须事实（代码或PM确认），不假设
