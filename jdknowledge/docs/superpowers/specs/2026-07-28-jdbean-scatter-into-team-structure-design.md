# 京豆资产散入团队 ai-native-assets 部门标准结构设计

> 设计时间:2026-07-28
> 状态:待评审
> 前置:京豆已作为独立 `jdbean/` 目录上传(分支 feature/jdbean-import,commit 87c7d36)。本设计**推翻**独立目录方案,改为完全散入团队顶层。

## 一句话目标

把京豆(JD-Bean)知识库/skill 从当前扁平结构,按团队 ccs 应用标准范式重排,**完全散入**团队库顶层目录(applications/domains/common),与 ccs/billing 等团队资产平级,形成一次新的 MR。

## 关键约束(用户明确指令)

1. **不改本地京豆源项目** `/Users/cuizhaoming1/Documents/trae_projects/jdknowledge`。所有结构转换只在上传用的克隆 `/tmp/ai-native-assets-jdbean` 里做。
2. 参考团队 ccs 及其他应用(billing/ocs/ledger/refund/invoice/settle)的最新 origin/master 结构范式。
3. 开 MR 不合并,交团队 review。

## 已确认的五条方向性决策

| # | 决策点 | 选择 |
|---|--------|------|
| 1 | 京豆特有的 business-rules.md / product-cognition.md(团队 5 维里没有) | **新建子目录保留**:`knowledge/rules/business-rules.md` + `knowledge/product/product-cognition.md` |
| 2 | 京豆整体落位 | **完全散入团队顶层**(放弃 jdbean/ 独立目录) |
| 3 | 京豆 7 个域 vs 团队只有 finance 域 | **24 应用全散入 applications/ 不分域**(域区分只体现在 domains/ 层) |
| 4 | 京豆 16 个 common/skills(扁平命名) vs 团队 NN-阶段编号 | **按团队 NN-阶段编号归类** |
| 5 | 京豆 node-contracts / pipeline-templates(编排层) | **不散入**(只散 applications/domains/common 三层资产) |

## 团队标准范式(来自 origin/master 遍历)

### 应用标准结构(以 ccs 为基准,billing/ocs/ledger/refund 一致)
```
applications/<app>/
├── pack.yaml                              # AssetPack 声明(必备)
├── knowledge/
│   ├── overview/responsibilities.md       # 职责边界(必备)
│   ├── contracts/api.md                   # 接口(必备)
│   ├── contracts/events.md                # 事件(必备)
│   ├── model/data-model.md                # 数据模型(必备)
│   └── risk/common-risks.md               # 常见风险(必备)
├── skills/
│   ├── README.md
│   └── 03-design-trd/reviewers/<app>-reviewer/SKILL.md   # 应用级 reviewer(ccs/billing/ocs 都有)
└── templates/
    ├── requirements/sub-prd.md
    ├── design/app-trd.md
    ├── delivery/codegen-plan.md
    └── delivery/task-package.md
```
可选扩展(部分应用有):`knowledge/config/`、`knowledge/flows/`、`knowledge/overview/code-index/`、`knowledge/architecture/`、`knowledge/testing/`。

### 京豆当前应用结构(7 个扁平文件)
```
applications/<repo>/
├── pack.yaml
└── knowledge/
    ├── responsibilities.md      → 团队 overview/responsibilities.md
    ├── api.md                   → 团队 contracts/api.md
    ├── events.md                → 团队 contracts/events.md
    ├── data-model.md            → 团队 model/data-model.md
    ├── common-risks.md          → 团队 risk/common-risks.md
    ├── business-rules.md        → 京豆特有 → rules/business-rules.md(决策1)
    └── product-cognition.md     → 京豆特有 → product/product-cognition.md(决策1)
```

## 落位映射方案

### A. applications/(24 个京豆应用散入,与团队 14 应用平级,零重名已验证)

每个京豆应用 `applications/<repo>/` 内部按下表重排 knowledge:

| 京豆当前 | 团队目标路径 |
|---------|-------------|
| `knowledge/responsibilities.md` | `knowledge/overview/responsibilities.md` |
| `knowledge/api.md` | `knowledge/contracts/api.md` |
| `knowledge/events.md` | `knowledge/contracts/events.md` |
| `knowledge/data-model.md` | `knowledge/model/data-model.md` |
| `knowledge/common-risks.md` | `knowledge/risk/common-risks.md` |
| `knowledge/business-rules.md` | `knowledge/rules/business-rules.md`(京豆特有,新子目录) |
| `knowledge/product-cognition.md` | `knowledge/product/product-cognition.md`(京豆特有,新子目录) |
| `pack.yaml` | `pack.yaml`(更新 contains 路径指向新位置) |

- **skills/templates 层**:京豆应用当前无应用级 skill / templates。**不强造**团队的 `<app>-reviewer`、`templates/*`(京豆只到 PRD 段,没有 TRD/codegen/delivery 阶段,强造会是空壳)。保持应用只有 pack.yaml + knowledge/。
- **pack.yaml 更新**:contains.knowledge 路径改为新的分子目录路径。

### B. domains/(京豆 7 域并入团队 domains/)

| 京豆 | 团队目标 |
|------|---------|
| `domains/finance/knowledge/*.md`(9 个扁平文件:bean-types/constitution/glossary/cross-app-rules/reverse-semantics/gap-judgment/jingbean-factors/learned-rules/business-rules-registry) | **整体放 `domains/finance/knowledge/product-domains/jingbean/`**(决策6:不打散进 core/business-flows,保清晰边界。团队已有 product-domains/ 容纳子域如 paydecision/财经) |
| `domains/finance/skills/8 个` | 按 NN-阶段归类到团队 `domains/finance/skills/NN-*/`(见 D 表) |
| `domains/finance/templates/*` | 并入团队 `domains/finance/templates/` |
| `domains/{sep,mall,board,budget,jobs,shoppingbeans}/`(每个含 glossary.md + responsibilities.md) | **各放 `domains/finance/knowledge/product-domains/<域名>/`**(决策7:与 jingbean 子域并列,不强塑 finance 语义) |

**决策6/7 定案:京豆全部领域知识进 `domains/finance/knowledge/product-domains/`**,结构如下:
```
domains/finance/knowledge/product-domains/
├── jingbean/          # 京豆 finance 域 9 文件(豆种/宪法/逆向语义/跨应用规则/因子/术语等)
├── sep/               # glossary.md + responsibilities.md
├── mall/
├── board/
├── budget/
├── jobs/
└── shoppingbeans/
```
理由:京豆 finance 知识(积分豆)与团队 finance 知识(支付/结算/发票)是两套体系,整体保留在 product-domains/jingbean 边界最清晰,不与团队核心知识混淆。

### C. common/(京豆通用方法并入团队 common/)

| 京豆 | 团队目标 |
|------|---------|
| `common/knowledge/*`(思维框架/因子/骨架/质量标准等 ~30 文件) | 并入团队 `common/knowledge/`(团队 common/knowledge 已有内容,按文件名去重,京豆文件名不撞车则直接加) |
| `common/templates/*`(draft-prd/deliver-prd/prd-design-template 等) | 并入团队 `common/templates/` |
| `common/skills/16 个` | 按 NN-阶段归类(见 D 表) |

### D. common/skills 16 个 + domains/finance/skills 8 个 → 团队 NN-阶段编号

团队阶段语义(实测 origin/master):`00-knowledge`=知识加载/记忆;`01-main-prd`=主PRD生成/澄清/评审/reviewer;`02-sub-prd`=子PRD/领域结构化;`91-governance`=治理审计。

| 京豆 skill | 职能 | 团队目标阶段 |
|-----------|------|-------------|
| knowledge-loader | 加载知识上下文 | common/skills/00-knowledge/ |
| knowledge-distill | 知识蒸馏 | common/skills/00-knowledge/ |
| distill-extractor | 提取产品知识 | common/skills/00-knowledge/ |
| chat-intake | 对话知识摄入 | common/skills/00-knowledge/ |
| chat-parser | 解析对话材料 | common/skills/00-knowledge/ |
| rule-learning | 规则学习 | common/skills/00-knowledge/ |
| rule-graduation | 规则毕业 | common/skills/00-knowledge/ |
| prd-thinking-extractor | 从PRD提取思维模式 | common/skills/00-knowledge/ |
| completeness-checker | PRD结构完整性校验 | common/skills/01-main-prd/ |
| language-compliance | PRD语言合规校验 | common/skills/01-main-prd/ |
| terminology-verifier | PRD术语校验 | common/skills/01-main-prd/ |
| source-annotator | PRD溯源标注校验 | common/skills/01-main-prd/ |
| constitution-checker | 宪法合规校验 | common/skills/01-main-prd/ |
| question-router | 追问路由 | common/skills/01-main-prd/ |
| contradiction-detector | 知识矛盾检测 | common/skills/91-governance/ |
| ground-check | 知识库健康检查 | common/skills/91-governance/ |
| prd-writer(domains/finance) | 京豆PRD写作 | domains/finance/skills/01-main-prd/ |
| prd-reviewer(domains/finance) | 京豆PRD评审 | domains/finance/skills/01-main-prd/ |
| extract-pipeline(domains/finance) | 需求提取编排 | domains/finance/skills/01-main-prd/ |
| draft-pipeline(domains/finance) | 产品PRD编排 | domains/finance/skills/01-main-prd/ |
| deliver-pipeline(domains/finance) | 交付PRD编排 | domains/finance/skills/01-main-prd/ |
| knowledge-harvest(domains/finance) | 终版PRD知识采集 | domains/finance/skills/00-knowledge/ |
| solution-design(domains/finance) | 方案设计 | domains/finance/skills/02-sub-prd/ |
| scope-filter(domains/finance) | 越界追问过滤 | domains/finance/skills/02-sub-prd/ |

### E. 不散入(决策5)

- `node-contracts/{program,scenario}/*`:京豆编排契约,不并入团队 node-contracts(团队编排到 codegen,京豆只到 PRD 段,机制不同)。
- `pipeline-templates/jingbean-prd-v1.yaml`:不并入。
- `asset-index.yaml`(京豆自己的):不作为独立文件散入;京豆应用改为在团队根 `asset-index.yaml` 注册(见 F)。

## 需处理的技术风险

### 风险1:pipeline skill 引用死链(决策4×决策5 的交互)→ 已定案:改自包含(决策8)
extract-pipeline/draft-pipeline/deliver-pipeline/knowledge-harvest 这些 skill 内部会引用 node-contracts 路径。既然编排层不散入(决策5),这些 skill 散入后会指向不存在的 node-contract → 死链。
- **处理(决策8)**:散入前逐个检查这 4 个 pipeline skill 的 SKILL.md,把引用的 `node-contracts/...` / `pipeline-templates/...` 编排步骤**改写进 skill 正文(自包含)**,不依赖未散入的编排层。散入后死链检查(auditor 检查14)= 0。

### 风险2:skill 内部相对路径引用失效
京豆 skill 大量引用 `domains/finance/knowledge/xxx.md`、`common/knowledge/xxx.md`。散入后这些路径变了(如 domains/finance/knowledge 文件进了子目录)。
- **处理**:重排后全量扫描所有散入 skill 的 `Read`/`@` 相对路径引用,批量修正为新路径。这是散入后死链检查(auditor 检查14)的重点。

### 风险3:CLAUDE.md / hooks 等 plugin 适配层
京豆源项目的 `.claude-plugin/`、commands/hooks/rules 是 Claude Code 适配层。按原 HANDOFF 范围,**不散入**(团队库是纯资产库,执行靠 ai-native-finance-sdlc 仓的 commands)。

### 风险4:与团队 common/domains 现有文件真实撞名
京豆 common/knowledge 并入团队 common/knowledge 时,虽然抽样文件名不撞车,但需散入前做一次全量文件名 diff,撞名的加 `jingbean-` 前缀或评审确认。

## 执行策略

1. **全程在 `/tmp/ai-native-assets-jdbean` 克隆里操作,不碰本地源项目**(约束1)。
2. 新开分支 `feature/jdbean-scatter`(不复用 feature/jdbean-import,那个是独立目录方案,保留作对比)。或在评审确认后废弃旧分支。
3. 用 `git mv`/文件移动做结构转换(保留 git 历史)。
4. 全部散入后,跑团队 asset-placement-auditor 自检(检查2/3/10/12/14/21 等),清零硬伤。
5. push + 开 MR,不合并。

## 验证标准

- [ ] 24 应用全部散入 applications/,每个应用 knowledge 按团队 5 维 + rules/product 两京豆子目录组织,pack.yaml 路径已更新
- [ ] 京豆 7 域知识并入 domains/finance/(finance 打散或 product-domains/jingbean 整体保留,按评审定)
- [ ] 24 个 skill 全部落入团队 NN-阶段编号目录,无扁平游离
- [ ] 所有 skill 内部相对路径引用无死链(auditor 检查14 = 0)
- [ ] node-contracts/pipeline 未散入,团队编排层零改动
- [ ] 团队 asset-placement-auditor 全量扫描:硬伤类(2/10/12/14/8)= 0
- [ ] MR 已开,未合并

## 已定案的开放问题(原待评审,已全部确认)

1. **domains/finance 并入方式**(风险 B):京豆 finance 知识**整体放 `product-domains/jingbean/`**,不打散进 core/business-flows。(决策6)
2. **6 个非 finance 域**:各放 `product-domains/<域>/`,与 jingbean 子域并列。(决策7)
3. **pipeline skill 的编排引用**(风险1):**改为自包含**,把编排步骤写进 skill 正文,不依赖未散入的编排层。(决策8)

## 落位后团队 domains/finance 全景(京豆部分)
```
domains/finance/
├── knowledge/product-domains/
│   ├── jingbean/       # 京豆 finance 9 文件
│   ├── sep/ mall/ board/ budget/ jobs/ shoppingbeans/   # 6 非finance域各2文件
├── skills/
│   ├── 00-knowledge/   # knowledge-harvest
│   ├── 01-main-prd/    # prd-writer, prd-reviewer, extract/draft/deliver-pipeline(自包含)
│   └── 02-sub-prd/     # solution-design, scope-filter
└── templates/          # 京豆 draft/deliver/design 模板
```
