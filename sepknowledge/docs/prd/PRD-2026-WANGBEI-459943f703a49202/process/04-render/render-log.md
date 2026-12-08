# 评估报告渲染记录

复核日期：2026-11-06。生成指标只覆盖2026-10-28至2026-10-29，不包含评估、重试提醒或后续会话。

- 过程报告由当前prd-process-analyzer/scripts/render_html.py生成。
- 合并报告由当前prd-eval/scripts/render_html.py生成，未手拼HTML或改官方CSS。
- check_process_report.py最终exit 0，八项同序、活跃耗时主数与v2两率通过。
- 首次准入因耗时值没有明确写“活跃”被拒；在报告生成源中修正后重渲染，没有修改数值。
- 本地HTML导航被浏览器工具阻止；没有换入口、另起服务器或换浏览器绕过。
- 桌面、窄屏、打印实际视觉检查未完成。静态CSS包含响应式、局部滚动和打印规则，但不等于实际版式实测。
- 静态文本/数值/字节行长/远程资源/星号漏出检查已通过，详见static-checks.json。
- 初次自检将过程报告也要求有details标签，属于测试要求不当；修正为仅合并报告公式必须折叠，不改变报告内容或官方脚本。

## 交付文件

- process-report.md / process-report.html：生成过程分析。
- changepoint-score/changepoints.json、scored.json、changepoint-score.md：内容初判与脚本账。
- eval-report.md / eval-report.html：固定模板合并报告。

两侧独立评分已执行。4个删除型根因在两本账重合，且没有真实fixed_later映射目标；综合参考分降级为不可算。
不将删除伪标为后来改对，不手改净扣分；原始账和accounting-audit.json保留。
