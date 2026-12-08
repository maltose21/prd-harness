---
name: card-solution-design
description: |
  Phase 1.5 产品方案设计的 all-in-one 内联参考。
  吃 extract 收敛后的需求池，拆成产品级 feature list（功能点清单），再由 solution-reviewer 独立审核后供 draft 照着写正文。
allowed-tools: ["Read", "Write", "Edit", "Grep", "Glob", "AskUserQuestion", "TodoWrite"]
---

# Solution Design — Phase 1.5 产品方案设计（feature list）

## 北极星指标

feature list 定得准 → draft 照着写就不返工。把结构性错误（漏功能点/拆错轴/判错类型/越界）在"只有一张清单"时暴露，而不是等 §3 正文全写完才发现。

## 定位（红线，先读）

`/design` 产出的是**产品方案**（feature list：功能点清单），**不是技术方案**。
- ✅ 做：把需求池拆成功能点，判类型、定拆分轴、列输入业务信息 / 输出业务结果、标复用/配置/真新增
- ❌ 不做：接口/数据模型/类名/服务/codegraph（那不是 realprd 职责）
- ❌ 不做：写 PRD 正文（那是 /draft）、写知识库（PRD 阶段一律不写）
- feature list 是**业务语言文件**，禁止类名/接口名/file:line/英文标识

## 前置

extract 阶段 `[产品]` 问题已收敛（可自决项已代拍留否决，仍不可自决的已回答）。读取：
- `docs/prd/{prd_id}/extract/` 最新版本 v{N}.md（需求点 + 改动点 + 三档定性 + 合理性判断）
- `docs/prd/{prd_id}/extract/answers.md`（PM 累积回答）
- `docs/prd/{prd_id}/meta.yaml`（阶段状态）

若缺 extract 结果或仍有未回答的 `[产品]` 阻塞 → 回 /extract 收敛，不得跳过。

## 执行流程

### Step 1: 加载知识

读取 `references/knowledge-loader.md` 的知识加载规则，加载本需求相关知识：`global` + 涉及模块 Core/Product 两层 + `learned-rules` + `requirement-type-spines.md` + `thinking-factors.md`。消费 loader 输出的「新鲜度告警」：过期 Core 只作查证线索，不当已确认事实。

### Step 2: 需求池 → 功能点映射

对 extract 每个需求点，判它拆成几个功能点。**拆分轴按需求类型选，不是固定"场景×人群"**：

| 主类型 | 主拆分轴 | 举例 |
|--------|---------|------|
| 决策类（推卡/屏蔽） | 调用场景 × 用户分群 | 结算新人/商详新人/结算老用户/商详老用户 |
| 状态流转类（充值/退卡/认款） | 生命周期阶段 / 触发来源 | 充值：预占/下单/支付/履约；退卡：用户主动/超时/风控回滚 |
| 消费写类（核销/用卡） | 操作枚举 | 查/勾/用/回滚 |
| 展示聚合类（卡包/店铺） | 展示位 × 数据维度 | 卡包列表/卡明细/店铺楼层 |
| 转移变体（转赠） | 操作枚举 | 转赠/收礼/退回/过期退回 |

拆分判断流程：①判需求类型 → 选主拆分轴 ②沿主拆分轴识别独立单元（场景不同/状态不同/操作不同 → 拆）③识别策略/配置选项（同一单元的互斥配置 → 不拆，放同一功能点）。

什么不拆：
- 互斥配置选项（同一活动"策略A or 策略B"二选一）→ 同一功能点内用规则表描述，不拆
- 同一逻辑的不同参数值（不同上浮比例）→ 配置表覆盖，不逐个拆
- 不属于本模块核心职责的需求 → 不独立成功能点，在相关功能点输出业务信息中一笔带过或写入排除声明

生命周期整历程：需求涉及实体完整历程（充值→展示→使用→回滚）时，生命周期阶段是拆分维度，每阶段独立成功能点，即使"暂无改动"也显式声明。

### Step 3: 每个功能点定字段

对每个功能点填清单一行 + 承接 extract：
- 需求类型（决策类/状态流转类/消费写类/展示聚合类 + overlay）
- 主拆分轴（本功能点沿哪个轴切出来的）
- 输入业务信息（业务语言，传什么，不写字段名）
- 输出业务结果（业务语言，返回什么）
- 复用/配置/真新增（直接承接 extract 的三档定性，不重新深查）
- 来源（`[from:extract-v{N} 需求点X]` / `[from:core]` / `[from:BRD]`）

### Step 4: 拆分决策注释（@reasoning）

每个**拆分决策**（拆几个、为什么这么拆、排除了什么拆法、为什么判这个类型）产出 @reasoning 块，紧贴清单表下方。规范见 `knowledge/templates/draft-template.md`「@reasoning 决策注释规范」（decision/why/alt-rejected/trade-off/confidence）。

只注决策点，不逐条注。重点注：为什么这么拆、为什么排除某个"看似该做"的拆法、为什么判这个类型。

### Step 5: 对称性 + 排除声明

- 对称性检查：BRD 对多分群/多场景描述的能力，拆分后交叉验证完整性。遗漏标 ⚠️ 不自行假设。
- 排除声明：看似该做但不做的功能点，显式列出 + 为什么（越界/别系统/BRD 明确排除）。不静默删。

### Step 6: 输出 feature list（全量快照）

写 `docs/prd/{prd_id}/design/feature-list-v{N}.md`，结构见「产出格式」。**全量快照死规矩**：每版把全部功能点写全，不写"只记变化""详见上版"。

### Step 7: 独立 reviewer 审核（强制）

读取 `references/solution-reviewer.md` 并严格以其角色/纪律执行（内联子步骤，切换到独立视角，见 SKILL.md「内联对抗纪律」），对整份 feature-list-v{N}.md 做五维审核，产出 `docs/prd/{prd_id}/design/review-v{N}.md`。

处置：严重 findings（漏功能点/越界/类型判错/拆分粒度错/误拆互斥配置）→ 回 Step 2-5 重拆，重审出 v{N+1}；一般/提醒 → 标注不阻塞进 draft；3 轮不收敛 → 降级标 `⚠️ feature list 审核3轮未收敛，剩余严重findings交人拍板`。

## 迭代收敛逻辑

1. reviewer 审核意见 / PM 审核意见 → 录入（累积）
2. 重新拆分：应用意见 → 更新功能点 → 重审
3. 若 reviewer 严重 findings 清零（或 3 轮降级）→ 文件末尾标注 `✅ 可进入 Phase 2 (/draft)`
4. 每轮更新 `docs/prd/{prd_id}/process/metrics.md` 的 Phase 1.5 指标（功能点数/reviewer findings 数/收敛轮次）

## 产出格式

`docs/prd/{prd_id}/design/feature-list-v{N}.md`：

```
## 需求池映射（extract 需求点 → 功能点）
   | extract 需求点 | 拆出的功能点 # | 拆分依据 |

## 功能点清单
   | # | 功能点 | 需求类型 | 主拆分轴 | 输入业务信息 | 输出业务结果 | 复用/配置/真新增 | 来源 |

### 拆分决策注释（@reasoning）
   <!-- @reasoning ... -->（每个拆分决策一块）

## 组合矩阵（多维拆分时列出每个单元）

## 排除声明（看似该做但不做的点 + 为什么）

## 迭代状态
   - reviewer findings：{严重}/{一般}/{提醒}
   - 收敛轮次
   - 是否可进入 Phase 2（draft）
```

## 约束

- 此阶段不写入知识库
- feature list 全业务语言，禁止类名/接口名/file:line/HTTP状态码/表名/英文标识
- 不新增 `[产品]` 追问名额：design 拆分决策全部自决 + @reasoning 留否决供事后否决，不占用追问名额
- 三档定性直接承接 extract，不重新深查
