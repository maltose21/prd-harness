# PRD-2026-011 流程指标

## Phase 1 extract
- 需求点：3（批量创建=薄封装 / 批次归组+批量撤销=要改底层 / 执行结果可见=要改底层）
- [产品] 问题：1 个当场问（Q-产品-1，已代拍默认 A）+ 7 项代拍
- [研发] 机制项：4（F-放大存量坑 R-1~R-3 + 分钟幂等 R-4，不阻塞）
- 越界过滤：0；伊藤自查：不影响（追加链路无伊藤分支）
- gap 判定对抗：Explore 独立查代码复核，确认非浅查

## Phase 2.5 design（需求点 2/3 走）
- 五段证据链 + 两阶段对抗；对抗结论致命0/中等0/小1（已补）
- 核心改动：表加 3 字段（批次号/实际追加量/执行时间）+ 批量事务方法 + 放开列表过滤 + worker 回写；不新建服务、不动执行内核
- 工作量档次：中

## Phase 2 draft
- v1.md（26K，Writer-Reviewer loop round 1）+ v1.reasoning.md
- 3 功能点类型路由：消费写/状态流转/展示聚合
- Layer 7 风险落点闸：design 影响面5处 + 放大坑R-1/2/3 + 需确认 全部落 §6/§5.2/§7
- prd-reviewer 独立审（后台）

## Phase 3 deliver
- final.md（18K）+ final.docx（1.4M，pandoc 转，8 张原型图全嵌入 word/media/）
- §3A：3 个功能点 §3A.1/3A.2/3A.3 逐一映射，引 8 张真图
- 原型：7 必需帧齐（现状真实渲染3 + 新能力手写高保真5）
- hook Check9：§3A + 真图 png 校验通过（落盘未被拦）
- 2 维验证：language-compliance + completeness-checker（进行中）

## 产出清单
- extract/v1.md, extract/baseline-code-facts.md
- design/批量定时追加库存任务.md + .reasoning.md
- draft/v1.md + v1.reasoning.md
- deliver/final.md + final.docx
- prototypes/PRD-2026-011/*.png（8 张）
