# 证据映射（judgements 依据索引）

| 证据 | 位置 | 支撑的判定 |
|---|---|---|
| 「太啰嗦了」 | 主会话 L625 | verbose_after_correction #1 |
| 「还是啰嗦」 | 主会话 L662 | verbose_after_correction #2 |
| 「感觉写的还是复杂，核心就是…」 | 主会话 L688 | verbose_after_correction #3 |
| 「兑换限制开关是什么」 | 主会话 L719 | ai_expression_corrected #1 |
| 交付版四版行数 103→65→50→33 | Write 调用 L521/L631/L668/L698 | 三轮精简证据 |
| validate 脚本相对路径失败 | L536 | env_failure #1 |
| grep+record-artifact cwd 失败 | L601 | env_failure #2 |
| 评估指令首次处理失败（压缩连接拒绝） | L739 | env_failure #3 |
| 一次工具调用被 PM 拒绝 | L643 前 | 摩擦记录（不计扣，改道成功） |
| 三轮精简无 trace correct | L631/668/698 无对应 skill-observer 事件 | 采集缺口记录 |
| extract 阶段未走 skill | skill_calls 仅 4 个（L26/58/317/492），无 sep-extract-pipeline | 流程偏差记录（不计扣，产物完整） |
