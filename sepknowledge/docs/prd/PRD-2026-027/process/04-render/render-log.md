# 渲染与准入日志

- 过程MD来自阶段3分析、知识查询表和建议，未手拼HTML。
- 使用prd-process-analyzer/scripts/render_html.py成功生成process-report.html。
- 首次check_process_report exit2：耗时值已有正确2.97但未标“活跃”；已补主数标签，没有改数字或脚本。
- 重新渲染后check_process_report exit0：八项同序、无旧口径、第一部分无分数、活跃主数正确、v2两率一致。
- 同响应usage去重由本地辅助脚本完成；修正nullable思考细分字段后运行成功，不改技能。
- 两侧评分成功：内容净35、过程扣14，固定合并得到+21；原始判定和依据均保留。
- 首次文本保真检查发现过程渲染器将Markdown链接原样呈现；只调整MD链接/证据与列表续行形态，不改HTML/CSS或技能，重渲染后保真通过。
- 最终process/eval两份MD/HTML逐句与表格单元一致，超200字节行0，无脚本/远程资源，有局部表格滚动与打印CSS；结果见final-validation.json。
- 4份027/028原PRD与WordSHA全部不变；根AGENTS.md和CLAUDE.md一致。
- neat-freak工具入口返回Unknown skill；读取已安装说明后按本轮评估范围执行文档核对和历史/当前状态同步，不扩展到全项目整治。
- 桌面/窄屏实际视觉未核：此前浏览器本地文件访问被拒，不通过换访问路径或浏览器绕过；明确保留未核状态。

PRD/Word与知识库未变更。过程报告准入通过不等于原PRD独立审核通过。
