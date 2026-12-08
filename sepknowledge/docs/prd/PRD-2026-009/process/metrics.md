# PRD-2026-009 过程指标

> 需求：活动商品定时追加库存任务 单条→批量。全程 jd-sep 商家后台。

## Phase 1（extract）
| 指标 | 值 |
|------|-----|
| 需求点 | 3（R1 批量创建 / R2 批次管理+撤销 / R3 执行结果可见，R3 拆 a/b）|
| 改动点 | 8 |
| gap 判定 | R1/R2/R3-a/R3-b 四点全部要改底层 → /design |
| [产品]问题 | 1（规模上限，代拍默认 500）|
| [研发]问题 | 4 | 
| [业务]问题 | 1 |
| 判定对抗（Step4.5）| 通过，无现成批量能力被漏 |
| extract-reviewer（Step4.7）| 1 项严重（R3-a 基线阻断）→ 已回修改判 R3-a 要改底层 |
| scope-filter | 通过，0 越界 |

## Phase 2.5（design）
| 指标 | 值 |
|------|-----|
| 出方案需求点 | R1/R2/R3-a/R3-b |
| 两阶段对抗 | 1 致命（撤销竞态）+ 2 中等（9处非6处 / remark无PO落点+漏copy方法），全部回修 |
| 置信 | 中（对抗后下调）|
| 工作量档次 | 中偏大 |

## Phase 2（draft）
| 指标 | 值 |
|------|-----|
| 功能点 | 3 |
| Writer-Reviewer 轮次 | 1 |
| prd-reviewer 质量层级 | L1（0 项严重）|
| D8 上游风险闭环 | 9/9 有落点，0 丢失，0 未闭环 |

## Phase 2.5（prototype）
| 指标 | 值 |
|------|-----|
| 入口上下文页 | 真实渲染（fed.shop-brand + playwright，00-entry-activity-ware-list.png）|
| 状态图 | 8 张（入口/现状单条2/批量表单/结果反馈/批次列表/撤销确认/空态）|
| 渲染路径 | A（真实渲染入口页）+ 弹窗按真实组件 StockTaskSetting.vue 结构复刻 |

## Phase 3（deliver）
| 指标 | 值 |
|------|-----|
| final.md | 已出，§3A 引 8 张真图 |
| final.docx | 已出，8 张图嵌入 |
| 硬闸门 Check9 | 通过（§3A + 真图 png 存在）|
| 2维验证 | language-compliance + completeness-checker（进行中）|
