---
name: jdbean-repo-inventory-architecture
description: 京豆部门完整代码架构 — 7域/24应用/24仓全部已clone+codegraph索引、域→仓库映射(旧"30应用/5无权限"已于2026-06-26推翻)
metadata: 
  node_type: memory
  type: project
  originSessionId: 01d7f9de-93b6-4d92-8c38-ae2e27c9c7d5
  modified: 2026-08-12T01:35:10.964Z
---

# 京豆部门完整架构与本地仓库清单（2026-06-25 建立）

**事实**：京豆系统按部门架构分 **7 个域 / ~30 个应用 / ~20 个 git 仓库**（多应用同仓）。此前知识库只覆盖 4 仓库（jifen-soa/marketingbeans/pop-bean/pop-bean-man），属"蒸馏不全"。PM 要求按域全面重组、以真实代码为准。

**Why**：知识库要符合部门架构、每层每文件准确，作为 PRD 生成基础。任意内容丢失/错误需修复。

**How to apply**：做 core 层 / architecture / code-context 时以 `~/jd-repos` 真实代码为准，全 codegraph 索引 + file:line 引证。

## 本地仓库（~/jd-repos，19 个已 clone+索引，~16500 文件/~344k nodes）

| 域 | 仓库 | git 路径 | 备注 |
|----|------|---------|------|
| 京豆预算 | jingbean_erp | app/jingbean_erp.git | 含商业化_ERP同仓 |
| 京豆 | jifen-soa | jifen-general/jifen-soa.git | soa读写(03/04同仓) |
| 京豆 | marketingbeans | jingbean/marketingbeans.git | 台账(05/06+商业化_台账/work同仓) |
| 京豆 | newadmin.jpos | app/newadmin.jpos.git | 02运营后台 admin-jifen/jpos-admin |
| 京豆 | jingbean-binlake | jingbean/jingbean-binlake.git | 07回源(+商业化_回源同仓) |
| 京豆 | bean-deduction-rule | jingbean/bean-deduction-rule.git | 08订单抵扣规则平台 |
| 京豆 | jingbean-core | jingbean/jingbean-core.git | 09京豆用户服务 |
| 京豆任务 | newsoa.jpos | app/newsoa.jpos.git | 01运营平台任务 |
| 京豆任务 | jingbean.dataBack.worker | app/jingbean.dataBack.worker.git | 02数据迁移 |
| 京豆看板 | jpos-board | app/jpos-board.git | 数据看板 |
| 积分(商业化) | dispatchsvc | jingbean/dispatchsvc.git | 豆池报警job2 |
| 积分(商业化) | jposMiddleware | app/jposMiddleware.git | 对外服务 points-sep-biz-soa |
| 积分(商业化) | jd-sep | app/jd-sep.git | 主仓 448MB/132k nodes |
| 购物返豆 | admin.shoppingbeans.jd.local | app/admin.shoppingbeans.jd.local.git | 后台+中间件+work三应用同仓 |
| POP营销 | pop-bean | app/pop-bean.git | POP京豆服务中心 |
| POP营销 | pop-bean-man | app/pop-bean-man.git | POP运维平台 |
| 表外(本地有) | fin-point-mall | finance-asset-group/fin-point-mall.git | 京豆商城?待PM确认归属 |
| 表外(本地有) | point-shop-sep | point-shop/sep.git | 积分商城SEP |
| 表外(本地有) | point-shop-sep-score | point-shop/sep-score.git | 积分发放 |

## ✅ 全部权限已到位（2026-06-26 PM 申请权限后解决）

此前 5 个仓 "no permission" 已全部可访问、已 clone+索引。**现在 24 个仓全部本地齐全**（19 + 下列 5），无任何代码缺口。

| 仓库 | git 路径 | 域 | 重要性 |
|------|---------|----|----|
| points-expire | jingbean/points-expire.git | 京豆任务 | **高**：普通豆过期核心(03+05 SOA同仓) |
| jbeanAccount | app/jbeanAccount.git | 京豆任务 | **高**：收支明细-普通豆过期 |
| jpos.work | app/jpos.work.git | 京豆任务 | 豆池同步任务 jposwork |
| jingbean-data-work | jingbean/jingbean-data-work.git | 京豆任务 | 数据支持work(+商业化同仓) |
| jpos-board-frontend | app/jpos-board-frontend.git | 京豆看板 | 看板前端 |

相关：[[jdbean-core-extraction-audit]] [[jdbean-no-core-edit-rule]]
