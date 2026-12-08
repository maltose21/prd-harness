# 需求分析必确认维度 — 积分商城域专属（domain overlay）

> 本文件是 `common/knowledge/requirements-dimensions.md` 的领域补充。
> 通用兜底维度（D1/D2/D3/D5/D6）在 common 文件；本文件提供积分商城域专属的兜底维度。
> 加载时：先读 common 通用表，再合并本表，构成积分商城的完整兜底维度集。
> 来源：移植自卡中台维度规范，按积分商城双架构（jd-sep/fin-point-mall）适配。

---

## 积分商城域专属兜底维度

> 任何积分商城需求分析，除通用维度外，以下域维度也必须有明确答案。

| # | 维度 | 追问形式 | 判断依据 |
|---|------|---------|---------|
| D4 | 商品类型范围 | 涉及哪些商品类型（实物/虚拟/权益/卡券）？ | 积分商城所有需求必问（不同类型路径不同，见 `applications/ware-stock/knowledge/` 27 商品类型） |
| D7 | 架构归属 | 落在 jd-sep（老）/ fin-point-mall（新）/ 两者协作？是否涉及迁移期双写？ | 积分商城双架构必问，影响实现边界（参考 `architecture/capability-map.md`、`architecture/migration-status.md`） |

> 编号 D4/D7 与 common 通用表对齐（通用表跳过这两个编号，由本域表补齐）。

---

## 与模块级维度的关系

- 通用维度（common）+ 域维度（本文件）= 无模块知识时的完整兜底集。
- 模块级维度（`applications/<module>/knowledge/` 中的「需求分析必确认维度」section）优先于兜底维度；命中模块维度时以模块维度为准，未命中再退回兜底集。
- D4 商品类型的具体取值以 `applications/ware-stock/knowledge/` 的商品类型体系为单一真相源。
- D7 架构归属的判定依据以 `domains/finance/knowledge/architecture/capability-map.md` 能力矩阵为准。
