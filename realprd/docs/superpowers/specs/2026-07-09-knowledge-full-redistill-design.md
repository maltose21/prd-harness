# 知识库全面重蒸馏设计（以代码为准）

> 历史参考：本设计是 RealPRD 能力演进记录，不是当前业务事实源、不是当前执行指令源；若要恢复其中方案，必须先回到 `docs/superpowers/README.md` 的边界说明和当前 `commands/`、`skills/`、`hooks/`、`knowledge/` 核验。

> 日期：2026-07-09 ｜ 代码快照：`43de5317c`（= 远程 master，已 fetch 确认无新提交）
> 目标产物：调用链路/系统依赖库、术语黑话库、配置能力/计算规则/业务玩法库 —— 服务于 skill 生成与 PRD 输出时的准确引用。

## 1. 背景与真实目标

用户初始诉求："git 代码下来，以代码为准，蒸馏出三类知识库（链路依赖 / 术语黑话 / 配置计算玩法），建索引，PRD 输出时能准确引用。"

**探索发现（与初始预期的偏差）：**
- 代码已在本地：`knowledge/code-context/virtual-card-sdk/` 即 `git@coding.jd.com:app/virtual-card-sdk.git` 的克隆，本地 HEAD = 远程 master = `43de5317c`（2026-07-01），工作区干净，fetch 无新提交。**"git 下来"这步已是最新，无需重拉。**
- 三类目标库均已存在，且都在 2026-07-09 基于这份代码更新过：
  - 链路依赖 → `knowledge/core/_aggregate/call-chains.md`
  - 配置计算玩法 → `knowledge/core/_aggregate/config-and-rules.md`
  - 术语黑话 → `knowledge/domain/glossary.md`（59 条）
- 索引/引用机制已存在：`knowledge/index.md` + `knowledge/core/_aggregate/README.md`。

**用户决策（4 次澄清确认）：**
1. 真实目标 = **全面重蒸馏**（不信任现有产物，以代码为唯一准绳独立重建，再与现有库 diff）。
2. 范围 = **全 9 模块**。
3. 落地 = **diff 后确认再合并**（不直接覆盖）。
4. 引擎 = **串行 `/sync-core`**（逐模块重建，用户更能把关）。
5. 确认粒度 = **汇总一次性审**（9 模块全跑完，汇总成一份报告给用户圈选）。

**重蒸馏的价值定位**：代码 HEAD 未变、现有库也是今天基于同一份代码所建，所以价值**不在"跟进代码更新"，而在"独立重建 → 与现有库 diff → 暴露现有库的遗漏/错误"**。这是比"拿现有库去代码里找茬"更彻底的对抗性验证，符合项目"第一性原理 + 多源对抗验证 + 最强配置"元原则。

## 2. 范围

**In scope：**
- 9 个业务域 core 重建：`global, settlement, my-cards, recharge, recommendation, transfer-gift, claim-fund, shop-display, meal-card`。
- 三个横切库重聚合：`call-chains.md`（链路/依赖）、`config-and-rules.md`（配置/计算/玩法）、`glossary.md`（术语，仅代码符号增量补全）。
- 索引更新：`index.md`、`_aggregate/README.md`、`_meta/evolution-log.md`、`_meta/freshness.yaml`。

**Out of scope：**
- 不重拉代码（已最新）。
- 不改 Product 层 `knowledge/modules/*`（重建只报冲突，不写）。
- 不改 process/domain 下的思维模式、规则、因子（learned-rules / thinking-factors / constitution 等 —— 非代码派生）。
- 不导入 customer-qa / prd-archive / competitors / meetings（本任务无关）。

## 3. 两个核心回归风险（本方案的存在理由）

### R1 — 人工知识不得被误判为"重建缺失"而删除
重建只读代码，而现有库含 PM 人工补充的历史决策、踩坑、"不做什么"（代码中不存在）。diff 中这些落入 `[库独有]`。

**铁律：`[库独有]` 默认保留，绝不进删除候选。** 它只有两种归属，汇总时必须分开标注：
- (a) **重建漏掉的代码事实** → 补回重建侧（是重建 agent 的失误，非库的多余）。
- (b) **人工业务知识** → 原样保留（代码里本就没有，不是"缺失"）。

对应项目铁律：知识库变更必须 PM 确认、不静默写入；`/sync-core` 第 6 步"不修改 Product 层"。

### R2 — 术语表非纯代码派生，只补不重写
`glossary.md` 59 条大量是业务黑话，代码里只有类名/枚举名。因此 **glossary 不重写，只做代码符号补全**（新枚举/新策略类 → 对应黑话增量），现有业务翻译全部保留。

### 其余降噪约定
- diff 只报**事实差异**（数字/枚举值/链路步骤/依赖增减/状态机门禁），措辞不同不算 diff。
- 每条重建结论必须带代码溯源（文件+类/方法），无溯源不写入 core。
- 技术符号（类名/接口名/行号）仅存于 core 层供内部验证，PRD 输出不出现（核心原则第 2 条，由 hooks 门禁兜底）。

## 4. 执行流程（串行 + 汇总审 + 重聚合）

### Phase 0：准备（已完成大部分）
- [x] 确认代码最新、工作区干净。
- [x] 验证 9 业务域 → 代码入口映射可行（见 §5）。
- [ ] 建临时工作区 `knowledge/_meta/rebuild-2026-07-09/`，重建草稿落此处，**不覆盖现有 core**。

### Phase 1：串行逐模块重建 + diff（9 轮）
对每个模块，顺序执行：
1. **给定代码入口清单**（§5 映射表 + dev-docs 对应章节），派 distill-extractor 类 agent **只读代码**独立重建该域 core 草稿，落 `rebuild-2026-07-09/{module}.core.md`。
2. **与现有 `knowledge/core/{module}.md` 做事实性 diff**，产出 `rebuild-2026-07-09/{module}.diff.md`，分四类：
   - `[新增]` 代码有、库没有 → 候选补入。
   - `[变更]` 两边事实不一致（数字/枚举/步骤）→ 展示 旧→新，候选修正。
   - `[库独有]` 库有、代码没有 → **默认保留**，标注 (a) 疑似重建漏 / (b) 疑似人工知识。
   - `[无变化]` 事实一致 → 跳过，仅计数。
3. 落进度到 plan 文件（断点续传锚点：跑到第几个模块）。

> 串行必然跨上下文压缩，进度与草稿全部落文件，断了能续。

### Phase 2：汇总一次性审
- 9 模块 diff 合成一份 `rebuild-2026-07-09/SUMMARY.md`：按模块分节，每节列四类条目，`[变更]`/`[库独有]` 逐条给出判断建议。
- 交用户**一次性圈选**：接受哪些 `[新增]`/`[变更]`、`[库独有]` 中哪些是漏建需补回。
- 用户不确认，不写入 core。

### Phase 3：合并 + 重聚合
- 按用户圈选结果写入 `knowledge/core/{module}.md`（含 global）。
- 从重建后的 9 模块 core **统一重派生**三个横切库：
  - `call-chains.md`：9 域链路 + 外部系统总表 + MQ 全景（每条带 `[core:{模块}.md §X]` 指针）。
  - `config-and-rules.md`：可配置能力/降级开关 + 推档/选卡/计算规则 + 活动类型矩阵 + 玩法机制。
  - `glossary.md`：仅增量补全新代码符号对应黑话，保留现有业务翻译。
- Cross-Layer 扫描：core 变更若与 `modules/{module}.md` 产生新冲突 → 输出告警（不自动改 Product 层）。

### Phase 4：索引与元数据
- `index.md`：更新 Core 层条目数/时间、快照号。
- `_aggregate/README.md`：如横切结构有增补，同步查询指针。
- `_meta/evolution-log.md`：记录本次重蒸馏。
- `_meta/freshness.yaml`：刷新 core 层新鲜度时间戳。

## 5. 业务域 → 代码入口映射（重建地基）

> 代码按 Maven 技术分层（export/service/rpc/server），业务域横切多层。每个重建 agent 以下表为起点深挖，不各查各的。

| 业务域 | 主 Service 入口（`service/api/`） | 策略目录（`service/strategy/`） | dev-docs 参照 |
|--------|-----------------------------------|--------------------------------|--------------|
| recommendation | RecommendRechargeInfoService, GroupRecommendRechargeInfoService | recharge/* | 03/04 |
| recharge | SubmitVirtualCardRechargeService, QueryVirtualCardRechargeInfoService, QueryRechargeOrder* | recharge/* | 03/05/06 |
| settlement | UseVirtualCardService, BatchUseVirtualCardService, BatchRollbackVirtualCardService | gift/hongbao/* | 03 |
| my-cards | QueryVirtualCardService, QueryVirtualCardForPageService, QueryVirtualCardDetailByIdService, QueryPropertyHistoryForPageService | brand/gift/* | 03/07 |
| shop-display | QueryAllVirtualCardsBySkusService, QueryVirtualCardBaseInfoService, QueryCardBalanceByVendorService, QueryRechargeInfoByVendorService | shopcard/* | 03/接口文档-vendor |
| transfer-gift | ApplyTransferRechargeService, SelectVirtualCardService | gift/* | 03/05 |
| claim-fund | claimfund/CreateClaimFundService, QueryClaimFundDetailService, QueryOrderClaimFundService, xbp/ClaimXbpApiCallBackService | — | 03/05/06 |
| meal-card | RecommendRechargeInfoService（月卡策略分支）, SignUserAgreementService, QueryUserAgreementService | recharge/Monthly* | 03 |
| global | 跨域：ResultCodeEnum、MethodConstants、卡类型枚举、RPC 22 实现类、DUCC 配置 | 全部 | 01/02/08/09 |

**共用横切代码**（多域引用，重建时注意归属）：
- RPC 层 22 个 `*RpcImpl` → 外部系统依赖总表（`virtual-card-sdk-rpc/.../service/impl/`）。
- MQ 消费者/生产者 → dev-docs 05（生产代码定位由 agent 自查 server 模块）。
- Worker 定时任务 → dev-docs 06（如 AsyncRechargeDaemonJob）。
- Helper：`RechargeHelper`（提交/履约管线共用，recharge + transfer-gift）。

## 6. 成功标准（可验证）

1. `rebuild-2026-07-09/` 下有 9 份 `.core.md` + 9 份 `.diff.md` + 1 份 `SUMMARY.md`。
2. 每份 diff 四类齐全，`[库独有]` 均标注 (a)/(b) 归属，无一进删除候选。
3. 用户圈选后，写入 core 的每条新增/变更均可回溯到代码文件+类/方法。
4. 三个横切库从重建后 core 重派生，条目带 `[core:{模块}.md §X]` 指针；glossary 现有 59 条业务翻译零丢失。
5. `index.md` 快照号/时间/条目数更新，与实际文件一致（`/ground-check` 不报新的不一致）。
6. PRD 引用可用性：三库的查询指针（README.md）能定位到具体 core 章节，PRD 撰写按现有加载规则（CLAUDE.md「知识库加载」）可准确引用。

## 7. 断点续传

- 进度锚点写入本 spec 同目录的 plan 文件；跨会话续跑时先读 plan 确定"跑到第几模块"。
- 草稿与 diff 全部落 `rebuild-2026-07-09/`，不进正式 core，中断不污染现有库。
