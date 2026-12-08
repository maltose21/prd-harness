# 更正报告渲染记录

输入为新阅读稿采纳与同周期过程、评分台账。输出为process-report.md/html和eval-report.md/html，首次用户阅读稿替代内部v3作为主采纳率起点。
实际执行当前技能的dialogue_check、adoption_rate、rework_trace、score、process_score、check_process_report和两类render_html；HTML不手拼、不修改CSS。

本轮拼装修正counts嵌套字段读取；主表36/39、39/39均从源账搬入。原10.3%/93.1%只作内部演进补充。评估执行的失败及恢复不计回本次PRD生成。

视觉检查：桌面八项指标完整展示，0澄清、92.3%文本与100%语义可见；390px首屏文字无重叠。打印CSS和折叠规则静态核验。
全纸张分页和窄屏所有宽表滚动位置未测试。只读预览没有开放任意目录，服务已停止、用户原标签已恢复。
完整复算结果见static-verification.json；受限资料收尾见recheck-render-log.md。
