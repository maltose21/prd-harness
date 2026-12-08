# 产物识别与用途

| 文件 | 本轮用途 | 边界 |
|---|---|---|
| extract/v2.md | 本轮更新的需求清单 | 不是PRD初稿 |
| draft/v3.md | 本轮首份完整Writer稿 | 6342字节；初稿比较基准 |
| draft/v4.md | 两项独审问题的修复稿 | 6872字节；不覆盖v3 |
| deliver/final.md | 编号修正后的阅读稿 | 3839字节；最终比较基准 |
| deliver/final.docx | 当前Word | 13030字节；编号修正双版一致 |
| numbering-fix/before.md、before.docx | 编号修改前快照 | 只对照格式纠偏 |
| review-report-v3.md | 独立业务审查原报告 | 严重1、一般1，未通过 |
| review-report-v4.md | 执行失败留痕 | 不是有效业务复审 |
| deliver/validation-report.md | 主流程交付检查 | 不替代独立审查 |
| process/events.jsonl、snapshots | 本地事件与历史快照 | 旧首次交付不得重设 |
| 旧v1/v2及旧评估 | 历史背景 | 不计本轮稿数/采纳/耗时 |

哈希及存在性见artifact-hashes.json。其两项根规则探测的相对路径层级用错，探测未命中不表示规则缺失；正确根为需求目录向上三级，AGENTS.md已直接读取，正确根规则保护哈希另见protected-baseline.json。

process/knowledge-reads.md和process/revision-20261103/knowledge-load.md当前不存在，不用扫描里的文本提及假装文件已落地。知识明细由本轮主调用及Writer/Reviewer实际自报还原，写入新评估的kb-inventory.md。
