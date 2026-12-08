# 交付前自检

## 本地内容自检

- [x] 四阶段记录齐全：01-collect（来源/扫描/产物/初版快照/scan.json）、02-clean（清洗/范围/分桶/token去重/版本链）、03-analyze（八项对账/互动/根因/流程/证据映射/两率）、04-render（格式/渲染/本清单）
- [x] 八项指标齐全同序，任一不可得也保留行并写原因
- [x] 耗时主数为活跃时长；token 按 message.id 去重并注明口径差异与子助手缺口
- [x] 对话数 13 = 纠偏 4 + 澄清 0 + 其他 9，dialogue_check 校验通过（35 轮全覆盖）
- [x] 两率用 v2 口径（rule_version=units-2026-10-24），7 条 changed 均写 difference
- [x] 每个结论挂 transcript 行号或文件位置
- [x] 过程扣分由脚本算出（29），未手填；4 条已映射改造点只记录不扣
- [x] 结论中未把"启动成功"当"审核完成"；未把主流程自检当独立审核
- [x] 数据缺口逐条如实列出（子助手 token、费用、人工基线、主段 hook 事件、Word 分页、独立审核）
- [x] 建议按独立根因去重，覆盖 4 次纠偏、2 条本可避免回合、环境故障、交付校验缺口
- [x] prd-eval 准入闸 check_process_report.py exit 0

## 未完成项（如实记录）

- [ ] HTML 桌面/窄屏/打印三态目视检查：本轮未执行
- [ ] 独立审核报告：0 份完整报告，13 次尝试全部 API 错误；旧 10 次预算未重开
- [ ] Word 全部分页校验：PDF 导出两次失败、soffice 未装

## 自动上报

- [x] 已执行 `report_to_joyspace.py --new-run`
- 目标目录：2026.11.02-2026.11.08（id 7WqARMTwC6dS2OjiaGiI），按执行日 2026-11-06（Asia/Shanghai）唯一匹配
- 创建人 ERP：cuizhaoming1（服务端验证）
- 文档：https://joyspace.jd.com/pages/uHLDQYYGKYsORuMRY7rM
- 正文为完整 Markdown（body_sha256 cfae6f1a…），附件 process-report.html（37,126 字节，fileId pXJaLlQ6aEc7IvsrSAkU）
- 结果记录：04-render/joyspace-upload.json
