# 分析记录（八项提效事实对账）

1. ①耗时：活跃 5.22 小时（9 个活跃块，间隔≤30分连块累加），日历跨度 172.64 小时≈7.2 天（含多次隔夜与上下文压缩）。
2. ②token：未缓存输入 40,009；缓存读 45,484,146；缓存写 3,981,148；输出 508,245；思考 231,554（括注）。输入处理量合计≈49,505,303。口径=Anthropic 风格 usage，子助手缺口未计。
3. ③对话次数 15 = ④纠偏4 + ⑤澄清0 + ⑥其他11，来自 dialogue-summary。
4. ⑦文本采纳率 6.8%（5/73）；⑧语义采纳率 39.7%（29/73）。分母=初版 73 内容单元，rule_version=v2，排除无业务内容 4 条。跨层比较（工作稿→交付版）。
5. skill_calls 为空：无显式 Skill 工具调用；Agent 工具 general-purpose 5次(4成1败)、Explore 1次(1成)。
6. 知识检索：knowledge_accesses 56 次；kb_files 命中 139 个去重文件；code_repo_hits 中 admin.shoppingbeans.jd.local 90 次。
7. hooks_fired 空；memory_slugs 显式提及 product-prd-framework×16 等。
8. 数据可得性：提问✅/token耗时✅/skill agent✅/hooks❌/memory✅下限/subagent自报清单❌/知识库命中✅。
