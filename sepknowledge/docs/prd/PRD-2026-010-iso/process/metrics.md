# PRD-2026-010-iso 流程指标

## Phase 1 extract
- 需求点：3（R1 批量创建 / R2 批次归组+批量撤销 / R3 执行结果透出）
- [产品]问题：1（Q1 每日追加量语义，符合全流程单问题上限）
- 代拍决策：7（D1-D7）
- [研发]机制项：5（F1/F2 放大存量坑强制项+缓解、F3 缓存一致、F4 伊藤已自查、F5 业务线一视同仁）
- gap 判定：4 缺口经干净上下文 codegraph 对抗子代理核实全 CONFIRMED（against origin/release）→ 全判"要改底层"→ 走 /design

## Phase 2.5 design
- 五段证据链：现状/gap/改造/影响面/验证 全落地
- 5A 自身失效 + 5B 放大存量坑（两坑各≥1缓解建议）
- 对抗两阶段：致命0/中等0/小1（符号级impact盲区诚实标）→ 不回退
- 工作量档次：中

## Phase 2 draft
- 质量层级：L1
- 功能点：3，各带需求类型+架构归属+专项因子扫描（reasoning外化）
- Writer-Reviewer 轮次：1（design对抗已前置打穿gap）

## Phase 2.7 prototype
- 路径：A(真实渲染入口真图×2) + C(批量新能力高保真示意，design-tokens真值，⚠️非真实渲染已标)
- 7必需帧全covered：帧1入口发起(真图锚)/帧2填写/帧3异常/帧4提交结果/帧5列表含空态/帧6二次确认/帧7确认后结果
- 产出：batch-stock-task.html + full png + frame-01~07.png + 2张现状真图

## Phase 3 deliver
- 2维验证：language-compliance(零技术术语✅) + completeness(§3A 3功能点一一映射✅)
- §3A：现状入口真图 + 3A.1/3A.2/3A.3 逐一映射，字段级控件规格，引9张真图
- hard-hook Check9：png引用全磁盘存在✅，无半成品标记✅
- 双版：final.md + final.docx（图内嵌，986KB）

## 隔离说明
- 本运行落 -iso 后缀目录，避免与并发冷启动运行（写 docs/prd/PRD-2026-010/）冲突
