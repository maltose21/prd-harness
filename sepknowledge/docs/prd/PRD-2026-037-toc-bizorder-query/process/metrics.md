# 流程指标 — PRD-2026-037-toc-bizorder-query

## Phase 1 extract

| 指标 | 值 |
|---|---|
| 需求点数 | 1（R1：新增 to c 查询接口） |
| 产品阻塞 [产品] 问题 | 0（全代拍，无够格问 PM 的问题） |
| [研发] 非阻塞项 | 4（RD-1 口径 / RD-2 覆盖范围 / RD-3 鉴权 / RD-4 性能） |
| 🏗️ 架构决策项 | 1（AR-1 接口落点与调用方向） |
| gap 判定 | 复用（底层能力现成，对外接口层薄包装） |
| 形态 shape | feature |
| 清单独立审核（sep-extract-reviewer） | 未完成（子 agent API 中断/非重试错误，未取得独立结果，已如实标注） |
| 判定对抗（Step 4.5） | 未完成（同上，Writer 直接代码取证兜底） |

## Phase 2 draft

| 指标 | 值 |
|---|---|
| draft 版本 | v1.md + v1.reasoning.md |
| Writer-Reviewer loop | 未执行独立 Reviewer（子 agent 不可用，self-check 兜底） |
| 正文行数（draft） | 精简（纯后端查询接口） |

## Phase 3 deliver

| 指标 | 值 |
|---|---|
| final.md 行数 | 约 35 行 |
| 技术术语残留 | 0（已 grep 校验） |
| 来源/不确定性标记残留 | 0（已 grep 校验） |
| final.docx | 已生成（pandoc 3.9.0.2，exit=0，12.4 KB） |
| 原型 | 豁免（纯后端无页面变更，final.md 已显式声明「本需求无页面变更」） |
| 2 维精简验证 | 未执行独立验证（sep-language-compliance / sep-completeness-checker 子 agent 不可用；已手工 grep 校验语言合规） |
