---
name: sepknowledge-l0-index-adversarial-hardening
description: 2026-09-29 L0卡片索引对抗加固10轮全记录——B1召回29/29、B2解析器、B3一致性、B4端到端四红队消化完毕，测试沙箱化铁律
metadata: 
  node_type: memory
  type: project
  originSessionId: 59498240-2d39-43f0-b25f-a753ae4af0e2
  modified: 2026-09-29T08:23:20.600Z
---

2026-09-29 对 sepknowledge L0 卡片索引系统做了两波共 19 轮对抗验证-优化循环（/goal 3 + /goal 4），8 个红队 agent（B1 召回 25 问 / B2 解析器 / B3 一致性 / B4 端到端 + C1 冷启动指令执行仿真 / C2 变异测试 / C3 全仓登记 / C4 鲁棒性漂移）+ 主对话自主轮替。提交链 cf002f6→7614cea 共 19 个。

**最终态**：索引 1097 卡（finance 798 = 规则/术语/宪法/案例/失效模式行卡/因子行卡 67/错误码行卡 433/能力卡 35 + common 147 + 三模块 152）；B1 召回 29/29 + C1 场景 5/5 全命中；27 断言 / run-all 20 suites 0 failed；最小信息集 -71%。

**关键教训（写测试/索引者必读）**：
1. 索引摘要抽取：**头部截断必漏中后部业务词**——案例卡三轮修复（key_lines 优先/280字/全文600字）才让「待生效」（第5个关键行）命中。短体全文进 blob 优于任何截断策略。
2. 表头识别：词表黑名单永远落后于新表格（B2 建议采纳）——markdown 表 = 表头行 + `|---|` 分隔行，**分隔行的上一行必是表头**（结构性判据）。
3. 守卫测试不得改写被测物：card-index 测试曾无条件重建真盘索引（S1），修为临时沙箱 + 真盘 md5 零写入守卫断言。
4. kb-status 数字自动同步：build 脚本重建时更新该行（人肉维护必漂移）；同步开关用 mktemp 沙箱特征注入 BUILD_KB_SYNC，勿猜路径。
5. 因子定位链路：节名不含因子编号（「消费/核销类因子」节无 CN 字样）——节卡从正文抽因子编号进 tags + 因子行级卡（finance-factor-STK1）双保险。
6. query-cards 的 --domain/--arch/--type 是**可组合过滤器**（非互斥 MODE）——从 jdknowledge 移植时曾退化。
7. 同义词双向映射（积分不够↔积分不足/退钱↔退款/补库存↔追加库存 等 15 组）治口语 miss；错误码行级卡（码号+双文案入 blob）治报码号查询。
8. **节点体加了不回填反查表=死内容**（C1 卡点2）：capability-graph 加 slug 必同步 indexes 四表，validator 加闸9「slug 必被引用」防再犯。
9. **知识面 vs 检索面缺口分开治**（C1 卡点1）：graph/能力不入 L0 → 建能力卡（finance-cap-*）让口语词直达；知识本体缺（英雄联盟只在 memory）→ /intake 采集，别在索引层硬修。
10. 未来漂移防护三件套（C4）：新模块 WARN（MODULE_META 外含 knowledge/）、主干文件改名 exit 1（MAINSTAY 登记核对）、原子写（.tmp+os.replace 防并发半写）。

**Why**: 两波红队发现数曲线（12→25+→建议级→0）证明收敛；停止条件以 8 份报告全消化+复测全命中达成。
**How to apply**: 改 build-card-index.sh 时同步改 test-card-index-consistency.sh（schema 纪律，27 断言含变异守卫）；知识文件编辑后必须重跑 build（SessionStart --check 查漂移 + query-cards mtime 预警双兜底）；新增模块/改名知识文件会被告警拦截。
关联 [[sepknowledge-project]] [[sepknowledge-harness-subtraction-method]]
