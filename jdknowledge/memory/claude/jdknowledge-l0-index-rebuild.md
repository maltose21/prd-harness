---
name: jdknowledge-l0-index-rebuild
description: L0卡片索引体系(948卡)+对抗审查修复的完整架构与关键教训(路径替换≠内容存在)
metadata:
  type: project
---

# jdknowledge L0 索引体系（2026-09-29 重建+对抗审查）

## 架构
- `hooks/build-card-index.sh`：24 仓 system_facts → `knowledge/_index/cards.json`（948 卡 = 324 规则 + 104 E 枚举 + 520 节锚点）；PID 唯一 tmp + os.replace 原子写；README 登记与正文双向漂移告警；route_index 别名按 required_sources 仓级保序注入 tags（≤12，防 domain 级污染）
- `hooks/query-cards.sh`：关键词(语义)/--anchor(精准)/--id/--repo/--domain/--source/--limit/--grep(正文兜底) 组合查询；关键词走 QCARDS_QUERY 环境变量防 glob 偷换；索引缺失**或损坏**都自愈重建
- `hooks/verify-all.sh`：18 项全量回归（每次改动必跑）；`hooks/check-skill-refs.sh` 断链校验；`hooks/check-freshness.sh` TTL（428 条规则+枚举）
- 写入类 skill 的写入路由按域包 11 模块各司其职：规则→04/05、术语→02、踩坑→09、决策/复盘→11 追加日志行、原则→01_scope
- 流程方法论资产在 `docs/prd-sources/`（spines 族 7 文件从 legacy 迁入）；宪法 CONST-001~008 在 finance/01_scope；三档定性闸门在 finance/05_decision_trees

## 关键教训
1. **路径替换 ≠ 内容存在**：批量替换只保证文件存在，引用的"列/锚点/章节"可能不存在（触发列、类型：排除规则、「普通豆」vs「普通京豆」锚点）——替换必须逐引用验证目标内容。
2. **写死数字必腐化**（321→324→948）：文档写"以 count 为准"。
3. **set 无序截断丢词**：别名注入用保序 list，别用 set[:N]。
4. **非原子写在并发下必交错**：自愈/重建场景都存在并发，一律 tmp+rename。
5. 派生索引 gitignore（build 可重建），但脚本必须提交。

相关：[[jdbean-kb-burn-rebuild-2026-08]]
