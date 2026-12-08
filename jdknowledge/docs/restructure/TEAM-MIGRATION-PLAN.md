# 京豆知识库 → 团队仓 ai-native-assets 迁移规划

> 状态：**规划（未执行）**。本文档是迁移的单一真相源与执行依据，经 PM 决策锁定 + agent-team 四维对抗勘察（2026-06-30）。
> 目标团队仓：`git@coding.jd.com:finance_ai/ai-native-assets.git`（master 分支，已有 billing/ccs/invoice/ledger/ocs/refund/settle 7 应用，无京豆）。
> 团队规范单一真相源：团队仓 `README.md`。本地参照副本勘察自 `/tmp/ai-native-assets-ref`（clone 自团队仓）。

---

## 一、背景与第一性原理

### 1.1 为什么迁移
本地京豆知识库（24 应用代码真相 + finance 域规则 + 23 skill + 节点契约/流程）当前是**本地独立仓**，需并入团队 `ai-native-assets` 统一资产仓，遵守团队规范、走 Git PR 协作。

### 1.2 第一性原理出发点
- **团队规范是约束的根**：所有结构/命名/schema 以团队 `README.md` 为准，不以本地习惯为准。
- **京豆不是无主孤儿**：团队 `domains/finance/knowledge/product-domains/财经/资产域/京豆.md`（productId 1818851490601488385）已存在——京豆是团队 finance 域下「资产域」的既有成员，迁移是**落地充实**既有占位，不是开辟新域。
- **代码真相不可妥协**：京豆刚完成 24 仓代码真相重建（952 BR，~96% 准确率）+ Code-as-Truth 翻转。迁移只改**组织结构**，不得损伤已验证的知识准确性。
- **分期降险**：团队是 PRD→TRD→codegen→test→release 全研发链，京豆现状只到 PRD 段。首次迁移只对齐 PRD 段，全链后续迭代。

---

## 二、PM 锁定的迁移决策（4 项）

| # | 决策点 | 选定方案 | 理由 |
|---|--------|---------|------|
| D1 | BR 正文 + product-cognition 落点 | **扩展 app 结构**：京豆 app 新增 `knowledge/rules/business-rules.md` + `knowledge/product/product-cognition.md` 两子目录 | 保留京豆「代码真相/产品认知分离」硬规则；BR 是 PRD 生成基础，需 app 内可检索；需团队 owner 在 README 补这两个槽位 |
| D2 | 京豆财经域知识命名 | **`domains/finance/knowledge/business-flows/jingbean/`** 子目录 | 与团队 billing/ccs/refund 同构；京豆是 finance 域下一条业务流程；团队已有资产域/京豆.md placeholder |
| D3 | manifest schema 迁移 | **全量重写为团队 schemaVersion:v1** | 团队校验器按 schema 强校验，混 schema 会被全量拒绝；100% 合规 |
| D4 | 6 个非 finance 域安置 | **应用全平铺进 applications/ + 域知识入 product-domains/资产域** | 团队无 domain 分组概念；域级知识对应团队既有 placeholder（预算管理.md 等）深化 |

---

## 三、对抗勘察确认的关键事实（写规划的地基）

> 来源：agent-team 8 agent 四维对抗（structure/skills/compliance/knowledge-integrity），对抗轮纠正了多个一审误判。

### 3.1 结构映射（24 应用 × 每应用）
团队 app 知识层用**子目录分类**，本地是**扁平**。5 类标准文件可直接平移：

| 本地（扁平） | 团队目标（子目录） | 动作 |
|---|---|---|
| `knowledge/responsibilities.md` | `knowledge/overview/responsibilities.md` | 平移 |
| `knowledge/api.md` | `knowledge/contracts/api.md` | 平移 |
| `knowledge/events.md` | `knowledge/contracts/events.md` | 平移 |
| `knowledge/data-model.md` | `knowledge/model/data-model.md` | 平移 |
| `knowledge/common-risks.md` | `knowledge/risk/common-risks.md` | 平移 |
| `knowledge/business-rules.md` | `knowledge/rules/business-rules.md`（**D1 新建槽位**） | 新建 |
| `knowledge/product-cognition.md` | `knowledge/product/product-cognition.md`（**D1 新建槽位**） | 新建 |
| `pack.yaml` | `pack.yaml`（**D3 按团队 schema 重写**） | 重写 |

### 3.2 团队 application pack.yaml schema（重写目标）
```yaml
schemaVersion: v1
kind: AssetPack
id: <app>            # 必须与目录名一致；含点的京豆 app 名需归一化（见 4.4 风险）
name: <应用资产包中文名>
version: v0.2.0      # v- 前缀，非 semver
type: application
contains:
  knowledge:
    - knowledge/overview/responsibilities.md
    - knowledge/contracts/api.md
    - knowledge/contracts/events.md
    - knowledge/model/data-model.md
    - knowledge/risk/common-risks.md
    - knowledge/rules/business-rules.md       # 京豆扩展槽位（D1）
    - knowledge/product/product-cognition.md  # 京豆扩展槽位（D1）
  skills: []         # 首次迁移空（PRD 段不含 app reviewer，D2 分期）
  templates: []      # 首次迁移空（复用 common/templates，README §220 允许）
```
> 本地 pack.yaml 独有字段 `sourceOfTruth`/`repo`/`businessRules`(BR-ID 清单)/`domain`/`gitRemote`/`consumesBeanSoT` 团队 schema **无承接字段**。处置：SoT 已在 responsibilities.md 表中；BR-ID 清单保留在 business-rules.md 头部；domain 归属记入 responsibilities.md。

### 3.3 skill 归类（23 skill，本次只迁 PRD 段 13 个）
团队 skill 按产研阶段分层：`common/skills/{00-knowledge,01-main-prd,02-sub-prd,...}` + `domains/finance/skills/`。

**本次迁（PRD 段，约 13 个）**：
| 本地 skill | 团队落点 | 动作 |
|---|---|---|
| `domains/finance/skills/prd-writer` | `common/01-main-prd/main-prd-generator`(通用骨架) + `domains/finance/skills/01-main-prd/jingbean-main-prd-writer`(京豆增强) | 拆分 |
| `domains/finance/skills/prd-reviewer` | `common/01-main-prd/prd-reviewer`(通用) + `domains/finance/.../jingbean-main-prd-evaluator`(京豆 D7 思维检查) | 拆分 |
| `domains/finance/skills/scope-filter` | 团队 `01-main-prd/finance-core-responsibility-reviewer` **填京豆 24 应用边界数据**（对抗纠正：非 new-skill，是 fill-data） | 填充 |
| `domains/finance/skills/extract-pipeline` | 对应团队 `finance` 的 `main-prd-clarify-*` 四件套（对抗补漏：团队已有澄清编排） | 合并 |
| `common/skills/knowledge-loader` | `common/00-knowledge/memory` | 合并 |
| `common/skills/constitution-checker` | `domains/finance/skills/01-main-prd/jingbean-constitution-checker` | 新建 |
| `common/skills/language-compliance` | 团队 `prd-reviewer` 增「纯业务语言」检查层（京豆 no-code 原则） | 合并/PM 定 |
| ...（draft-pipeline/deliver-pipeline 等编排类落 node-contract + pipeline-templates，不占 skill 槽） | | 解耦 |

**本次不迁（知识沉淀/治理/训练段，约 10 个）**：chat-intake/chat-parser（对话摄入=知识段）、rule-graduation/rule-learning/knowledge-distill（学习段）、prd-thinking-extractor（训练段）、ground-check/contradiction-detector/terminology-verifier 等。

> 对抗补漏：团队 `domains/finance/skills/02-sub-prd/assets/` 是「资产域子 PRD」桶（当前是 CCS stub 空占位），是京豆 per-app 子 PRD writer 的天然落点——后续扩 sub-prd 段时用。

### 3.4 域知识合并（domains/finance/knowledge/business-flows/jingbean/，D2）
| 本地 | 团队目标 |
|---|---|
| `bean-types.md` | `business-flows/jingbean/bean-types.md` |
| `reverse-semantics.md` | `business-flows/jingbean/reverse-semantics.md` |
| `constitution.md` | `business-flows/jingbean/constitution.md`（CONST 通用条是否上提 core/ 待 D2 细化时定，当前整份留 jingbean） |
| `glossary.md` | `business-flows/jingbean/glossary.md`（若要进团队 clarify 词典需转 yaml 格式，见冲突） |
| `jingbean-factors.md` / `cross-app-rules.md` / `business-rules-registry.md` / `learned-rules.md` | `business-flows/jingbean/<同名>` |

### 3.5 必须解决的真冲突（迁移中处理）
1. **术语「回滚」同词不同义**：京豆=消费回滚（资产动作）vs 团队 settle/billing=结算/发布回滚。迁入后京豆 Rollback 须限定为「京豆消费回滚」，加交叉引用，不混名。
2. **「逆向」概念重叠**：京豆 reverse-semantics（资产3语义）vs 团队 analysis/clarification/reverse-flow-types（订单逆向7类型）。视角不同非矛盾，须交叉引用，否则 clarify checker 命中「退款是否含虚拟资产」时缺京豆退豆下钻。
3. **product-domains 京豆三分类口径冲突**：团队 placeholder（事业部/商家/批次京豆）vs 本地代码真相（普通豆/营销豆/POP豆）。定 jingbean/ 为权威，placeholder 降级为索引指针。
4. **common 纯度红线**：本地 common/knowledge 含 224 行/15 文件京豆专属校准数据（M强度校准/CN5实证）。M1-M17 机制通用可留 common，**校准数据+实证样本须移 domains/finance/jingbean**（团队红线⑥：common 不携带领域专属）。
5. **glossary.md 含代码级开关名**：`chargeBackDowngradeSwitch`/`newTaskFlag` 等 11+ 行（团队红线⑦：domains 不放系统事实）。迁移时清理或下沉到 app 层。

---

## 四、迁移执行方案（分阶段）

### 阶段 0：前置确认（PM + 团队 owner）
- [ ] 团队 owner 确认在 README 应用知识结构补 `knowledge/rules/` + `knowledge/product/` 两槽位（D1 依赖）
- [ ] 团队 owner 确认含点 app id 命名规范（admin.shoppingbeans.jd.local 等，见 4.4）
- [ ] 确认走 fork+PR 还是直接 branch+PR

### 阶段 1：域知识迁移（domains/finance/knowledge/business-flows/jingbean/）
- [ ] 建 jingbean/ 子目录，迁入 8 个域知识文件（3.4 表）
- [ ] 处理 5 个真冲突（3.5）：回滚/逆向交叉引用、口径权威化、common 校准数据下沉、glossary 开关名清理
- [ ] product-domains/资产域/京豆.md placeholder 改为指向 jingbean/ 的索引

### 阶段 2：24 应用迁移（applications/）
- [ ] 24 应用按 3.1 表平移 5 类标准文件 + 新建 rules//product/ 两槽位（D1）
- [ ] 24 份 pack.yaml 按团队 schema 重写（3.2），独有字段按处置规则降级
- [ ] `applications/_overview.md`（29KB 跨应用总览，孤儿文件）落点：建议 `domains/finance/knowledge/business-flows/jingbean/_overview.md`（PRD Phase 0 边界过滤依赖，不可丢）
- [ ] 6 非 finance 域的域级知识入 product-domains/资产域对应条目（D4）

### 阶段 3：skill 迁移（PRD 段 13 个，D2 分期）
- [ ] 按 3.3 表拆分/合并/填充/新建
- [ ] 编排类（*-pipeline）逻辑落 node-contracts + pipeline-templates，能力落 skill
- [ ] 知识/治理/训练段 10 skill 本次不迁，记录待后续

### 阶段 4：manifest 与契约（D3 全量重写）
- [ ] asset-index.yaml 按团队 schemaVersion:v1/kind:AssetIndex 重写，京豆 24 app + jingbean 域注册进 packs
- [ ] node-contracts PRD 段（extract/draft/deliver 对应）按团队 NodeContract schema 重写，归入 scenario/requirements
- [ ] pipeline-templates 京豆 PRD 流程按团队 PipelineTemplate schema，归 pipeline-templates/finance/ 或新 jingbean 流程
- [ ] 知识段 contract（distill/learn/sync-core 等）本次不迁

### 阶段 5：合规校验 + PR
- [ ] 团队 README §361-369 八项更新检查全过（pack/asset-index/contract/skill 引用一致性）
- [ ] tests/ 目录（Claude Code 适配层 CI 物）归 keep-local-only 或 resources/
- [ ] 提 PR，团队 review

---

## 五、风险登记

| 风险 | 影响 | 缓解 |
|---|---|---|
| 含点 app id（admin.shoppingbeans.jd.local 等 5 个） | 团队 pack id 须与目录名一致，含点是否合法未知 | 阶段 0 与 owner 确认；可能需归一化（shoppingbeans-admin 等） |
| `_overview.md` 孤儿 | 团队 applications/ 根无文件槽位；丢失则 PRD Phase 0 边界过滤失效 | 落 jingbean/_overview.md，不丢弃 |
| pack.yaml 元数据丢失 | sourceOfTruth/BR-ID 清单/domain 团队 schema 无字段 | 降级进文件正文（SoT→responsibilities，BR-ID→business-rules 头部，domain→responsibilities） |
| 24×多文件移动易错位 | api.md/data-model.md 跨子目录重名，批量脚本易错路由 | 按目标子目录精确路由，迁移后逐 app 校验文件数 |
| 知识准确性回归 | 迁移改结构不应改内容，但移动/重写易引入误差 | 迁移后用 eval-ask-correctness + 24 仓 BR 抽样比对，确保 ~96% 准确率不退化 |
| 团队规范理解偏差 | 本文基于 /tmp 参照副本，团队仓可能更新 | 执行前重新 pull 团队仓，复核 README |

---

## 六、未决项（需 PM / 团队 owner 进一步定）

1. D1 的 `knowledge/rules/` + `knowledge/product/` 槽位——团队 owner 是否接受扩展 README 结构？若拒，回退到「BR 随域层 business-flows/jingbean/05-business-rules/」。
2. D2 中 constitution 通用条（CONST-001~004）是否上提团队 core/ 层惠及其他财经应用，还是整份留 jingbean。
3. language-compliance（纯业务语言）作为通用层并入团队 prd-reviewer，还是降级为 jingbean 域专属检查。
4. 含点 app id 的命名归一化规则。
5. 迁移采用人工执行还是 agent-team 自动执行（涉及 24×8 文件操作 + 5 冲突处理 + 13 skill 改造，建议 agent-team 分阶段执行 + 每阶段对抗校验，与本次重建同范式）。

---

## 附：执行时的对抗校验设计（建议）
迁移**执行**阶段（非本规划阶段）建议沿用本次重建的 agent-team 对抗范式：
- **结构校验组**：迁移后逐 app 校验文件数/路径与团队 schema 一致
- **内容保真组**：对照迁移前快照，确保知识正文零损伤（diff 只应是路径变化）
- **合规校验组**：跑团队 README §361-369 八项检查
- **准确性回归组**：用 eval-ask-correctness 5 道 gold + 24 仓 BR 抽样，确保 ~96% 不退化
