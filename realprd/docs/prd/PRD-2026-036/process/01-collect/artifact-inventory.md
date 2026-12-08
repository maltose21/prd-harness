# PRD-2026-036 产物与版本认定

| 文件 | 用途 | 能否当正式终版 |
|---|---|---|
| brd.md | 唯一原始需求 | 否，输入 |
| extract/v1.md | 提取与范围工作稿 | 否 |
| design/feature-list-v1.md | 未独立放行功能清单 | 否 |
| draft/v1.md | 首份完整未审核PRD工作稿 | 否；可作为初稿 |
| draft/reading-v1.md | 用户要求精简后生成的当前阅读副本 | 否；只作当前稿观察对象 |
| draft/review-log.md | 未完成审核及确定性检查记录 | 否 |
| process/full-run/status.json | 完整流程blocked，最新恢复5/10 | 否 |
| process/reading-regeneration-2026-10-29.md | 压缩生成方式与302字检查记录 | 否 |

没有 extract/v2.md、design/feature-list-v2.md、draft/v2.md 或 deliver/final.md。
没有真实人工定稿、评审通过或上线证据。

两率正式初终版比较不可算：有初稿但无正式终版。
不把“给我当前稿”“重新生成”当采纳，不把阅读副本改名冒充终版。
初稿至阅读副本的体量收缩只用于说明返工/压缩，不作为采纳率或准确性。

rework_trace.py识别固定阶段目录中的两个v1工作版本；reading-v1命名不在其标准版本规则内，已人工补入本清单。
保留旧需求、元数据、工作稿、失败日志；本轮只新增评估产物。
