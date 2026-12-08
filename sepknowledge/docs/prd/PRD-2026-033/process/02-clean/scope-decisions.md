# 范围决策 · PRD-2026-033

## 纳入
- 主生成会话 44b9a9e9（归档版，1391 行）：extract→draft→deliver 完整生成 + 11-27 会话坏掉前的自动重试段
- sepknowledge PRD-2026-033 全部阶段产物（extract/draft/deliver/process）
- Desktop/已完成 交付版（终版镜像）

## 剔除
- 当前复盘会话本身（2026-11-27 接手收敛、删编造内容、发布、本次复盘）——不属于 PRD 生成过程
- 并行会话（PRD-2026-034/035 同城急送等）——编号不同，跨任务
- 自动重试 prompt（hidden+systemSubtype=auto_retry_prompt）——非真人消息，已由转换器识别

## 生成结束行
- 主 transcript 的 PRD 生成实质在 L1308「方案定了，复用家政地址接口」之前完成；L1308 之后为「继续」+ 自动重试风暴（模型不可用），属环境故障段，不计入互动
