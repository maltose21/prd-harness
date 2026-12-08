---
name: jdbean-deliver-pipeline
description: |
  京豆 PRD Phase 3 交付版生成执行指引。/deliver 命令启动时调用，从 draft 收敛结果裁剪出简洁交付版——去分析过程和溯源标注，保留主体+结构化块(L1-6 不可降级)。
  读 draft 产物裁剪，不 fork。不写知识库(采集是 harvest，且 harvest 用带标注的 draft 版非 final.md)。
when_to_use: |
  - /deliver 命令启动，且 draft 已纠错清零、Reviewer 达 L1+、D7 通过
  - 需把带分析/溯源的 draft 裁成交付给研发/评审的简洁版时
  - 不用于:draft 未达标(先 draft)、知识采集(harvest 用标注版)、需求提取(extract)
effort: max
---

# Deliver Pipeline — Phase 3 交付版PRD

## 北极星指标
更少纠错 + 更准确PRD。交付版应一次裁剪到位，简洁准确。

## 前置
draft 阶段纠错清零、**Reviewer D1-D8 验证（含 D7 思维完整性 + D8 独立底线追问）全通过、质量层级达 L1+**。读取 docs/prd/{prd_id}/draft/ 最新版本。

## 执行流程

### Step 0: 识别骨架族（裁剪前必判）
先判 draft 用的是哪个骨架族（A 运营后台四列表 / B 标准feature / C 登记列schema / D stub，见 common/templates/draft-prd.md + domains/finance/templates/jingbean-blocks.md）。**§6-§10 裁剪规则仅适用骨架A**；B/C/D 骨架无 §6-§10，按其形态裁剪"分析过程"，主体与结构化块原样保留。

### Step 1: 裁剪
按 common/templates/deliver-prd.md 裁剪规则，从 draft 最新版生成：

去掉（仅分析过程/溯源，不动业务内容）：
- §6 待产研讨论（技术分析）
- §7 三方路由问题清单（结论性未决项移入精简版 §6 待确认事项）
- §8 溯源记录
- §9 知识库变更提议
- §10 迭代状态
- 每条规则的 `[from:xxx]` / `[ref:xxx]` / `[来源:xxx]`、置信度标注、`⚠️ [需确认]` / `⚠️ [需验证]` 路由标记（**只去标注，不去规则本身**）
- ⚠️ 隐式关联提醒（draft 中的系统提醒，交付版不保留）
- 交叉验证列

保留（**含 L1-6 不可降级内容，绝不降维**）：
- §1-§5 主体（背景/用户故事/功能需求/验收标准/非功能需求）
- 功能点的场景/规则/边界/异常（去标注）+ 需求类型标注
- **§3 功能点内的结构化块原样保留**：状态流转表 / 错误码对照表 / 逆向语义辨别声明块 / 多维屏蔽叠加裁决表 / 扣减顺序+幂等(SN)块 / 计算举例块 / 到账双时钟块 / 配置治理块 / 审批决议表。**这些是 L1-6 核心模式的承载（京豆专属块定义见 domains/finance/templates/jingbean-blocks.md），去 [from:]/置信度即可，绝不拍平成散文或删除——删了就是丢失研发可实现性。**
- 结论性待确认事项

### Step 2: 输出
写 docs/prd/{prd_id}/deliver/final.md。

### Step 3: 4维精简验证
并行启动 4 个验证 skill：

| Skill | 维度 | 为何保留 |
|-------|------|---------|
| common/skills/jdbean-language-compliance | 语言合规 | 交付版尤其不能有技术术语 |
| common/skills/jdbean-completeness-checker | 结构完整 | 确保裁剪没丢失必要内容**含结构化块** |
| common/skills/jdbean-terminology-verifier | 术语一致 | 防普通豆/营销豆、回滚/逆向退豆、系统归属混写 |
| common/skills/jdbean-constitution-checker | 宪法合规 | 防交付版违反幂等/账务一致/来源可追溯/风控前置等硬原则，且确认已去来源/路由标注 |

### Step 4: 指标 + 收尾
更新 docs/prd/{prd_id}/process/log.md 的 Phase 3 记录（裁剪后行数/4维通过率；若用 metrics.md 则该 session 须先建）。
输出提示："✅ 交付版已生成 docs/prd/{prd_id}/deliver/final.md。⚠️ 注意：/harvest 知识采集须用带 [from:] 标注的 draft/output 版本，不是去标注的 final.md。"

## 约束
- 交付版零技术术语、零来源标注
- 裁剪不得丢失功能需求的场景/规则/边界/异常**及结构化块（L1-6 不可降级）**
- 不同骨架族用不同裁剪规则，不硬套骨架A的§6-§10
- 不自动触发 /harvest，仅提示（且提示 harvest 用标注版非 final.md）
