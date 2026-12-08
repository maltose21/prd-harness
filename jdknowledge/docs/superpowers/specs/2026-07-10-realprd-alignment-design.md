# 设计：把 jdknowledge 的 PRD 生成方法论拉齐到 realprd 标准

> 日期：2026-07-10
> 目标：把同源项目 realprd（卡中台域，方法论已迭代到 7-9）在 6-26 之后的 PRD 生成优化，移植进 jdknowledge（京豆域，方法论冻结于 6-26 的 5 层重构）。
> 原则：**移植方法论骨架，全部京豆化**；不照搬卡中台示例/术语；不降级 jd 已领先的部分。

---

## 背景

realprd 与 jdknowledge 是同源双胞胎：同一套命令（/ask /extract /draft /deliver /harvest /sync-core…）、同一套三段式 PRD 流程、同一套思维模式框架（M/CN/SM/E 因子体系）。

jd 在 2026-06-26 重构成 **5 层部门架构**（common / domains-finance / applications-24仓 / node-contracts / pipeline-templates）后，方法论层就冻结了；realprd 没有重构架构，但把**方法论/质量层**继续迭代到 7-9。

因此差距**只在方法论/质量层**，不在知识架构（架构上 jd 反而更超前）。本设计只动方法论与强制层，**不碰 5 层资产架构、不碰 applications 代码真相**。

### 关键约束（对抗性核验已确认）

1. **jd 的 PreWrite hook 比 realprd 新** — `validate-prd-write.sh` 已含 @reasoning 剥离 + 京豆禁用词 + §8/§9 豁免。**绝不能用 realprd 版覆盖**。强制层只新增 realprd 的 **Stop 阶段 L0 门禁**。
2. **jd 方法论文件已京豆化，不是过时副本** — spines/thinking-factors 比 realprd 大近 2 倍，多出的都是京豆专属内容（SN幂等键、营销豆5分桶、CN5三逆向语义、双时钟、POP商家、MG迁移、京豆特有元类型、20篇京豆PRD样本标注）。**只做外科式插入，逐块保留**。
3. **CN6 编号撞车** — realprd CN6=写前跨系统对账；jd CN6=到账双时钟。决策：realprd 的对账闸在 jd 重命名为 **CN7**，jd 现有 CN6 不动。
4. **jd learned-rules 用 R{NNN} 且是空模板** — realprd analysis-spines 引用的 LR-007 取整规则在 jd 不存在。失效库第8条改指"京豆整数颗粒下的赠金比例/上浮取整方向"，并标为待填 learned-rule 缺口（R 编号）。

---

## 移植清单（9 项）

### A. 思维框架增强（外科式插入现有文件）

**A1. 选取型 vs 非选取型 决策分流**
- 落点：`common/knowledge/requirement-type-spines.md` 决策类 Step 2-2（jd 现有决策类 item 1 之前）
- 机制：决策类先判 选取型（推豆档位/选优，M6 强制）vs 非选取型（透传/规则匹配，改打 M9/M10/M11/TR6，不强制 M6）；**M6 横切触发**：不看子味型标签，看"功能点内有没有'从多候选选一个'的子决策"。
- 京豆化：示例用推豆档位/屏蔽准入/透传规则，不用推卡/E卡。
- 同步：`thinking-model-checklist.md` 决策 A 级拆成两行；`thinking-model-grading.md` M6 说明。

**A2. M-IMPACT（非唯一解方案逐前提扫业务影响）**
- 落点：spines 决策类新增项 + `thinking-model-checklist.md` 新增 #19 + `thinking-model-grading.md` 新增节
- 机制：引入非唯一解方案（随机/取首个/降级/默认档/跨单元约束/依赖系统不保证前提）时，利+弊+缓解；**弊=逐前提扫描**（裁决键/输入结构/端上呈现/时效并发/数据覆盖 逐条"前提不成立→哪个业务目标什么损害"），防早退。
- 京豆化：触发词与示例锚到京豆（如"发豆档位随机取首个""降级直发180天"）。

**A3. LR-010 / LR-011**
- 落点：`thinking-model-checklist.md` #7 + `thinking-model-grading.md` M6 第6勾（5/5→6/6）+ `common/knowledge/thinking-factors.md` M6 行
- LR-010：按矩阵实例枚举因子（M6/M8/M4/M17 在功能点矩阵每个单元逐一下行自检，不按因子类型打勾，防漏同因子第二实例）。
- LR-011：数据源多值择一（查活动/档位/豆池标签可能返回多条时：取哪条/并列/全空）。
- 京豆化：多值场景=查活动/档位/豆池，加京豆实证锚点。

**A4. CN2 冲正 grading 节**
- 落点：`thinking-model-grading.md` 新增节
- 机制：不可逆写校验前置+冲正（写前校验可行性，后续失败用冲正非真回滚；缺写前校验=❌ 资损风险）。通用照搬，京豆同理。

**A5. 🔴 流程退回严重度层级**
- 落点：`thinking-model-checklist.md` + `thinking-model-grading.md` 的 IDEM/幂等项
- 机制：新增 🔴 层级（高于 [严重]）：消费写/状态流转类业务去重语义缺失 → 🔴，Reviewer 直接退回不接受降档。区分"业务去重语义（产品可答）"vs"幂等键字段（研发🔧）"。
- 京豆化：E6=SN，SN 不传即拒绝；仅升级严重度，不改 jd 已有 SN 语义。

**A6. CN7 写前跨系统对账闸（realprd CN6 重命名）**
- 落点：`common/knowledge/thinking-factors.md` 新增 CN7 行 + `thinking-model-grading.md` 新增节 + spines 消费写类
- 机制：写前依赖外系统值时先对账（对账键/不一致处置/校验步骤执行方/对不齐进独立终态非重试，接 M-IMPACT）。
- 京豆化：编号 CN7（避开 jd CN6 双时钟）；跨系统场景=POP商家账户/豆池额度 vs 台账。

### B. 新增能力

**B1. requirement-analysis-spines.md（失效模式库，问题左移到环0）**
- 落点：**新建** `common/knowledge/requirement-analysis-spines.md`
- 定位：把 PRD 检查能力从"检查写好的 PRD"前移到"检查 business 刚提的需求（环0）"，按"不修会捅多大篱笆"（破坏半径 ★1-5）排优先级。证伪视角（哪里会塌），不复述 spines 的建构视角。
- **8 条种子全部京豆化**：
  1. F-幂等缺失（核销/发奖/转充/扣款/计入）→ 调 spines 消费写类 E6=SN
  2. F-失败路由空悬（多步跨系统写：提单+扣减+到账）→ 调 spines SM4
  3. F-方案影响早退（随机/取首个/降级/默认档）→ 调 spines M-IMPACT
  4. F-逆向越界混淆（退/回滚/扣回/冲减）→ 调 CN5 三逆向闸 + `cross-app-rules.md` XM-6；域外=sep/mall 下游不持有 SoT（替换 realprd 的"退款走聚宝盆"）
  5. F-写操作视角缺失（定义了资产范围/有效期/分类但没说先扣谁）→ 调 CN1 四元组
  6. F-数据源空想（查XX系统/用XX标签）→ 对照 applications/<repo>/knowledge 依赖表（jd 无 nonfunc 基线文件，性能项标待研发补）
  7. F-越界依赖（执行方不是本应用）→ 对照 `applications/_overview.md` + XM-1~14
  8. F-取整精度缺方向（比例/×系数算豆数：赠金比例/上浮）→ 京豆整数颗粒下仍需方向（向上/四舍五入/向下）；jd 无对应 learned-rule，标为待填 R 编号缺口
- 破坏半径列全部标"人工预估，待进化飞轮校准"。

**B2. @reasoning 决策注释 + §0.6 功能点蓝图**
- 落点：`common/templates/draft-prd.md`
- 机制：draft 阶段专用，把 PRD 从"结果数据"升级为带推导链的中间产物。4 固定字段 HTML 注释块（decision/why/alt-rejected/confidence）。只注决策点不逐条注。§0.6 功能点蓝图表（#/功能点/需求类型/主拆分轴/核心入参/核心出参）。**deliver 版全部剥离**。
- **修 jd 内部不一致**：jd 的 PreWrite hook 已经在剥离 @reasoning 块，但 draft 模板从没定义过它——补上定义，让 hook 与模板一致。
- 京豆化：示例用推豆档位场景×人群，不用推卡。

### C. 强制层

**C1. L0 Stop 门禁 + 测试**
- 落点：**新建** `hooks/validate-prd-l0.sh` + `hooks/__tests__/`（2 个测试）+ 改 `hooks/hooks.json` 的 Stop 段
- 机制：Stop 时确定性硬卡（exit 2）客观不可绕过的缺陷，让模型自纠再结束；语义检查留给现有 Stop agent。硬卡项：章节完整性（draft §0~§10 / deliver §1~§6）、§8溯源存在且非空、组合矩阵存在、正文技术术语（§8/§9 + @reasoning 块豁免）。矩阵行数 vs 功能点数为软提醒。
- 京豆化：禁用词表去掉卡平台词（BrandCardSumInfo 等），复用 jd PreWrite 已有的京豆禁用词 + 表名 pattern；章节契约 §0~§10 与 jd draft-template 一致。
- Stop 段变为：先跑 `validate-prd-l0.sh`（确定性）→ 再跑现有语义 agent（保留）。
- 测试：draft strip @reasoning 内类名不 BLOCK；deliver 不 strip 泄漏类名仍 BLOCK。

### D. 元规则

**D1. 工作元原则 5 条**
- 落点：`CLAUDE.md` 顶部（核心原则之上）+ **新建 `AGENTS.md`**（Codex 双 harness，内容镜像 CLAUDE.md）
- 5 条：第一性原理 / 拒绝车轱辘话 / 对抗性验证 / 奥卡姆剃刀 / 最强配置。
- 与 jd 现有"说人话"硬规则不冲突（互补：说人话管表达，元原则管推理）。
- AGENTS.md 与 CLAUDE.md 保持同步（realprd 的做法）。

---

## 不做什么（YAGNI + 保护 jd 领先项）

- ❌ 不覆盖 `validate-prd-write.sh`（jd 版已领先）
- ❌ 不动 5 层资产架构、不动 applications 代码真相、不动 24 应用/7 域
- ❌ 不搬 realprd 的 deliverables/ sub-prd-writer-framework（那是 realprd 在做"给别的域生成 sub-writer skill"的独立方向，超出"拉齐 PRD 生成标准"范围）
- ❌ 不搬 realprd 的卡中台 core/ 知识（E卡/购物卡/推档位），jd 有自己的 24 仓代码真相
- ❌ 不删 jd 任何京豆专属块（三逆向语义/双时钟/营销豆分桶/MG迁移/京豆特有元类型/20篇样本）

---

## 影响文件清单

**改（外科插入）**：
- `common/knowledge/requirement-type-spines.md`（A1/A2/A6）
- `common/knowledge/thinking-model-checklist.md`（A1/A2/A3/A5）
- `common/knowledge/thinking-model-grading.md`（A1/A2/A3/A4/A5/A6）
- `common/knowledge/thinking-factors.md`（A3/A6 CN7）
- `common/templates/draft-prd.md`（B2）
- `hooks/hooks.json`（C1 Stop 段）
- `CLAUDE.md`（D1）

**新建**：
- `common/knowledge/requirement-analysis-spines.md`（B1）
- `hooks/validate-prd-l0.sh`（C1）
- `hooks/__tests__/test-l0-reasoning-strip.sh` + `test-reasoning-strip.sh`（C1）
- `AGENTS.md`（D1）

**同步更新引用索引**：`CLAUDE.md` 的「引用索引」「知识库加载」「Plugin 组件」表需登记新文件（analysis-spines / L0 hook / CN7）。

---

## 验证标准

1. `grep "选取型\|非选取型\|M-IMPACT\|LR-011\|CN7" common/knowledge/*.md` 有命中（框架已插入）。
2. `grep "卡中台\|E卡\|购物卡\|聚宝盆\|BrandCardSumInfo"` 在所有新增/修改文件中**零命中**（京豆化彻底）。
3. jd 京豆专属块 grep 仍在（`三条逆向语义`/`双时钟`/`营销豆.*分桶`/`SN`/`京豆特有元类型`）— 无删除。
4. `bash hooks/__tests__/*.sh` 全通过。
5. `bash hooks/validate-prd-l0.sh`（喂一个残缺 draft fixture）exit 2；喂完整 draft exit 0。
6. `validate-prd-write.sh` 与移植前**逐字节一致**（未被降级）。
7. CLAUDE.md 引用索引与实际文件一一对应（无悬空指针）。
