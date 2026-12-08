# 真实流程与成败 — PRD-2026-038

## 显式调用顺序

| 原始行 | 调用 | 工具层返回 | 实际结果 |
|---:|---|---|---|
| 19 | Agent Explore，指定Fable | 启动 | 目标模型不存在，未取得探索结论 |
| 87 | card-extract-pipeline | 失败 | Unknown skill |
| 143 | card-extract-pipeline | 加载 | 主流程执行提取，不等于独立闸门通过 |
| 149 | card-brd-logic-critic | 返回 | 155行限流失败 |
| 150 | card-reality-gap-checker | 返回 | 158行限流失败 |
| 151 | card-knowledge-loader | 加载 | 主流程实际读知识/索引/源码 |
| 291 | card-question-router | 加载 | 产品阻塞0；技术/日期非阻塞 |
| 292 | card-scope-filter | 返回 | 301行独立有效报告 |
| 307 | card-brd-logic-critic | 返回 | 311行流式无事件失败 |
| 308 | card-reality-gap-checker | 返回 | 314行限流失败 |
| 327 | card-solution-design | 加载 | 主流程制作两个功能点清单 |
| 377 | card-draft-pipeline | 加载 | 主流程按模板产分析稿、阅读稿 |
| 378 | card-prd-writer | 返回 | 397行限流，无独立Writer产物 |
| 448 | card-solution-reviewer | 返回 | 450行限流，无独立设计审查 |
| 481 | card-prd-reviewer | 返回 | 485行限流，无独立PRD审查 |
| 482 | neat-freak | 加载 | 主流程一致性核查 |

## 次数与成功率

| 名称 | 次数 | 工具成功/失败 | 实质成功/失败 |
|---|---:|---|---|
| Explore | 1 | 启动1 | 有效结果0，目标不可用1 |
| extract-pipeline | 2 | 1/1 | 加载恢复1，不统计成独立审查 |
| logic-critic | 2 | 2/0 | 0/2 |
| reality-gap-checker | 2 | 2/0 | 0/2 |
| scope-filter | 1 | 1/0 | 1/0 |
| prd-writer | 1 | 1/0 | 0/1 |
| solution-reviewer | 1 | 1/0 | 0/1 |
| prd-reviewer | 1 | 1/0 | 0/1 |
| knowledge-loader/question-router/solution-design/draft-pipeline/neat-freak | 各1 | 各1/0 | 说明书加载，具体执行由产物验证 |

显式Skill合计15，工具层14次成功返回、1次失败；独立fork8次，有效范围报告1、失败7。
不能把14/15外层成功率当审查通过率。独立Reviewer、Writer均未完成。

## 循环与恢复

- 提取两次：注册故障恢复，不是用户返工。
- 逻辑两次、现状两次：失败后有限重试，仍未成功，不是两轮有效审查。
- 两轮用户修订：阅读稿V0.1→V0.2→V0.3，分别删待确认/补日期、纠表达/删范围。
- 网络读取、图片链接恢复：依据原始块找到可用文件链接；不是新需求互动。
- OCR尝试未成功，不当作有效核对；最终截图由实际读图和放大核对。
- 初次结构自检不通过后自行补齐，再验通过；属于正常自检修复。

## 实际链路

```text
BRD请求
  -> Explore启动后目标不可用，主流程定位
  -> 提取入口恢复 + 主流程读知识/源码
  -> 独立范围过滤有效，逻辑/现状审查失败
  -> 主流程两个功能点清单，独立设计审查失败
  -> 主流程分析稿/阅读稿，独立Writer/PRD审查失败
  -> 结构、来源、Markdown自检与状态核查
  -> 用户删待确认、明确11.24 -> V0.2
  -> 用户纠表达/范围 -> V0.3
  -> 正式deliver未执行
```

项目理想提取→方案→撰写→正式交付没有完整走通。已有指引和产物，但独立环节没有通过。
最新评估时项目有11月2日新增写作契约；不把后来的规则倒推为10月29日已存在。
