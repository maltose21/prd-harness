---
name: jdbean-kb-burn-rebuild-2026-08
description: 2026-08 京豆知识库烧库重建工程——旧库不可用(判断不出需求涉及哪些模块)，按产品PRD框架从零重建为 product-prd-framework，7域+能力地图+Reviewer全齐
metadata: 
  node_type: memory
  type: project
  originSessionId: 45e11569-f47a-452e-a4f5-f673d8ffb786
  modified: 2026-08-29T12:54:59.510Z
---

# 京豆知识库烧库重建（2026-08-28-29）

PM 决定烧掉旧知识库重做。**病根（PM原话）**：旧库判断不出一个需求到底涉及哪些模块，内容不可信。

**Why**：从"写一篇 plus 积分回滚流水 PRD"这个真需求出发，发现旧库定位不到该流水在哪个仓 → PM 判定旧库不可用 → 借机烧库重建，参考 `~/Desktop/产品PRD生成效果提升框架与改造方案.md`（通用框架，非圣经，缺的自己补）。

**How to apply**：新库结构与旧库完全不同，后续任何 PRD 相关工作以新库为准，不要再引用 legacy/ 下的旧结构。

## 新库结构（product-prd-framework/ 为核心）
- `legacy/` — 旧5层(applications/domains/common/node-contracts/pipeline-templates) git mv 归档，**不可信、不当事实源**
- `product-prd-framework/` — 框架9层：00_global散在根(PM_AGENT.md/protocol/evidence/output)、01_input_intake、02_requirement_taxonomy、03_domain_packs(**内容本体**)、04-09
- `product-prd-framework/03_domain_packs/<7域>/` — 每域11文件(_template规格)，7域=finance/jobs/budget/mall/board/sep/shoppingbeans 全齐
- `capability-map/` — 能力地图(索引层)：capability-index.yaml(status=P4_ready,24能力)、p2-capability-inbox.yaml、repo-domain-registry.yaml。解决"需求→涉及哪些模块+主辅+调用链"
- `applications/<26仓>/system_facts/` — P2 从 ~/jd-repos 源码重提的代码真相(PM不直接看，是支撑材料)，锚点 ClassName.method
- `docs/PROGRESS.md` — 全工程进度台账
- `docs/training/` — 保留的20篇真PRD+2套eval(输入料，已接进08_regression回归网)

## 硬缺口（唯一未完成）
`market-base/asset` + `asset-shop` 两仓：卡在 **PM账号cuizhaoming1对这两仓无coding权限**(SSH认证通过但 no permission)，非技术问题。源码到 ~/jd-repos/ 后才能建 system_facts + 转正路由5处BLOCKED。plus回滚流水PRD的完整闭环依赖它。

## 执行方式（leader skill 出任务书）
用 leader skill 拆成 总纲+分册1-6，每份≤4000字 /goal 独立跑，串行、一份验收过才发下一份。PM手动开对话跑(不起并行agent，会死)。全程管理者(本会话)亲验收：明卷复跑+暗卷抽查(回源码核实锚点真实性、防作弊填空)。

## plus回滚流水真需求（暂搁置，PM说不重要）
需求：plus积分回滚流水，从"每执行一个任务操作一次余额"改成"一条流水所有任务执行完再统一写流水"。京豆侧模块已路由出(见 docs/route-test-plus-rollback.md)，asset侧BLOCKED。
