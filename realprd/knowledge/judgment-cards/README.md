# 判断卡（Judgment Cards）

> 服务于"合理性判断 + 要不要改"两道闸门的**判断依据层**。介于 Core（代码全量事实）和源码（全细节）之间：Core 是"代码里有什么"的全量描述，判断卡是"从判断角度提炼出的、拿来定性的最小事实集 + 常见误判"。

## 为什么需要这一层

Core 层是代码事实的全量描述（接口/策略/前置条件），粒度偏概括——"有 additionAmount 留余量"这种。但判断"BRD 要的上浮是不是现成"时，需要更精确的一句："additionAmount 是加法（+固定值）不是乘法（×比例）"。这句藏在源码里，Core 概括没写到。

没有判断卡，每次判断都要重新下钻源码 grep 一遍，慢且易跑偏（同一个坑反复踩）。判断卡把"踩过的、查全过的"事实钉死，下次直接读卡，不重查。

## 判断卡 ≠ Core 层复制

- **Core 层**：代码里有什么。全量、按模块组织、给写 PRD 当首要事实来源。
- **判断卡**：拿这个事实去定性时，答案是什么 + 别踩哪个坑。按"高频判断点"组织，给合理性/gap 判断当依据。

判断卡引用 Core/源码的行号，不重写 Core 的内容。冲突时以 Core（及其指向的源码）为准，并更新判断卡。

## 判断卡怎么长出来（重要：不许空想）

判断卡**只从真实判断里沉淀**，不预先空想一堆。流程：
1. 跑一次真实需求判断（reality-gap-checker 深查 + brd-logic-critic 质疑）
2. 查全代码得出的"现状有没有 X 能力 / 常见误判点"，沉淀成卡
3. 下次同类判断先读卡；卡不够或过时，回源码补，再更新卡

## 卡片格式

每张卡一个 `.md`，覆盖一个"高频判断点"（如"推档位·上浮与赠金"）。**文件头必须带 frontmatter**（id/type/domain/tags/summary/confidence/source_refs/last_verified，规范与校验见 `knowledge/templates/card-template.md`，入库前跑 `bash hooks/validate-card-schema.sh`）。正文结构：

```
---
{frontmatter，见 card-template.md；判断卡 id 格如 REC-JDG-001}
---

# 判断卡：{判断点名称}

> 覆盖判断：{这张卡能帮判什么，如"推档位类需求的上浮/赠金/选档 gap 定性"}
> 来源快照：{code_ref commit} / {沉淀日期} / {沉淀自哪个 PRD 的判断}

## 现状能力清单（定性依据）
- {能力X}：现状 {有/没有/部分有} — {一句话事实} → BRD 若要 {Y}，定性 {复用/配置/真新增}
  - 证据：{文件:行 或 core/xxx.md}

## 常见误判（防跑偏）
- {坑}：{为什么容易错，正确认知是什么}

## 关联
- Core 全量：[[core/xxx]]
- 相关规则：[[learned-rule-NNN]]
```

frontmatter 的 `source_refs` 指向 Core 层锚点（如 `knowledge/core/recommendation.md#推档位前置条件（逐条）`），是证据反查（ground-check 维度 8）的定位目标；卡片写入后 postwrite hook 会自动重生成 `knowledge/_index/cards.json` 索引。

## 现有卡片

| 判断点 | 文件 | 覆盖 |
|--------|------|------|
| 推档位·上浮与赠金 | [recommendation-recharge-tiers.md](recommendation-recharge-tiers.md) | 即买即用推档位的上浮/赠金精度/选档/新老区分 gap 定性 |
| 月卡多单元聚合与次数分配 | [monthly-card-multi-unit.md](monthly-card-multi-unit.md) | 月卡多商家/多波次/多单元的聚合维度(mid=业务类型-venderId)、次数分配、即买即用上限 gap 定性 |
| 购物车分堆推卡 vs 即买即用·算法/试金石差异 | [cart-group-recommend-vs-jmjy.md](cart-group-recommend-vs-jmjy.md) | 购物车推卡实验/分流/按卡种过滤的 gap 定性；场景级开关、bean共用≠能力共用、挂点已有只换取值来源、对照组语义等价 |
