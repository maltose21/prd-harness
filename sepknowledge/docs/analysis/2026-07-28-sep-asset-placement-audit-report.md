# 资产存放合规审计报告 — sep 上传内容

> 审计对象：`feat/points-mall-assets` 分支上传到 `finance_ai/ai-native-assets` 的积分商城（sep）资产
> 审计工具：`common/skills/91-governance/asset-placement-auditor`（目标仓自带，23 项检查）
> 审计范围：仅本次上传的 sep/ 内容（164 文件），不评审目标仓原有资产
> 日期：2026-07-28

## 概览

| 结论 | 数量 |
|------|------|
| 真问题（已修） | 1 |
| 通过 | 6 类关键检查 |
| 非违规（判定不改） | 2 |

## 一、真问题（已修复）

### 检查17：pipeline 引用的 node-contract 断链【高优先级 · 已修】

- **问题**：搬 node-contracts 到 `sep/` 子命名空间时，漏改 `pipeline-templates/finance/sep-prd-flow-v1.yaml` 里的 11 条 `contract:` 引用，仍指向旧路径 `node-contracts/scenario/extract.yaml`（实际在 `.../scenario/sep/extract.yaml`），11 条全断。
- **根因**：目录搬迁与引用订正分两步，node-contracts 内部引用已订正，但 pipeline 层的引用漏了。
- **修复**：`contract: node-contracts/{scenario,program}/` → 加 `sep/`，核验 11 条全部接通。
- **提交**：`15b1ead fix(sep): 订正 pipeline 契约路径指向 sep/ 子目录`

## 二、通过的检查（sep 内容合规）

| 检查 | 结果 |
|------|------|
| 1 SKILL.md 混入 knowledge | 通过（无） |
| 2 应用 skill 未在 skills/ 下 | 通过（sep 未往 app 放 skill） |
| 7 目录名含空格/大写 | 通过（全 kebab-case） |
| 8 skill name 重复 | 通过（24 个 sep- 无重名；命中的 pop-billing-prd-writer 等是目标仓原有问题，非本次引入） |
| 10 绝对路径引用 | 通过（无 /Users 等） |
| 12 frontmatter 缺字段 | 通过（name/description 齐全） |
| 16 node-contracts 引用无效 skill | 通过（引用的 sep- skill 全部存在） |

## 三、非违规项（判定：不改）

### 检查22：description 未以 "Use when" 开头【判定不改】

- **审计命中**：24 个 sep skill 的 description 都不以 `Use when` 开头。
- **不改理由**：目标仓**自己的 skill 无一遵守**此规范——连 audit skill 自身、`main-prd-generator`、`prd-reviewer` 都是中文摘要式 description。这是该 audit skill 单方面的"理想规范"，非全仓实际约定。改了反而与全仓风格不一致。
- **留档**：如目标仓维护者要求统一，再批量改。

### 检查11/19：应用缺 skills/templates 层、知识文件名不符标准【判定不改】

- **审计命中**：`applications/sep/{exchange,ware-stock,point-pay}` 只有 `knowledge/`，无 `skills/`、`templates/`；知识文件名是 `responsibilities.md/business-rules.md/common-risks.md`，非标准的 `overview/responsibilities.md`、`contracts/api.md`、`model/data-model.md`。
- **不改理由**：结构差异非错误。积分商城应用层只沉淀业务事实、本就无应用专项 skill；文件名是本项目既有口径。强行套目标仓的 `contracts/api.md`（接口契约）等维度会造出空壳。
- **留档**：PR 正文已列为"需维护者确认"项，由维护者决定是否要求对齐。

## 四、后续

- 其余非违规项本次不动（PM 确认）。
- PR 由人工点击 compare 链接创建（gh 不支持 coding.jd.com 非 GitHub 主机）。
- compare 链接：https://coding.jd.com/finance_ai/ai-native-assets/compare/master...feat%2Fpoints-mall-assets
