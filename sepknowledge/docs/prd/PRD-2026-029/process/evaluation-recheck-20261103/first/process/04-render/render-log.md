# 更正报告渲染记录

输入为新回合、采纳及评分台账；同周期知识与流程分析源账复用，不复用错误10月27日统计范围。输出为process-report.md/html和eval-report.md/html。
实际执行当前技能的dialogue_check、adoption_rate、rework_trace、score、process_score、check_process_report和两类render_html；HTML不手拼、不改CSS。

本轮恢复：扫描脚本在Python -I下无法直接导入同目录包，改为仅加入可信技能脚本目录再runpy执行；拼装器修正counts嵌套字段读取，将版本用途说明放入主指标章节后准入通过。这些是评估执行，不计回PRD生成。

视觉检查：桌面首屏、账本与建议；390px首屏及过程文字。打印CSS与折叠规则静态核验；未测试全纸张分页和窄屏所有宽表滚动位置。
只读预览仅提供四份报告及两个390px容器，未开放任意目录；已停止服务并恢复用户原标签。
完整复算结果见static-verification.json；受限资料收尾见recheck-render-log.md。
