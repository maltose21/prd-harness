---
name: sepknowledge-multisubsystem-restructure
description: 知识库从2系统重构为京豆/积分生态23仓代码可验证模型；架构+域+应用层已完成，4卫星仓库待补
metadata: 
  node_type: memory
  type: project
  originSessionId: 147dab34-6cfc-4468-859d-982ae7766e32
---

知识库生态全景重构（2026-06-26 完成主体）。

**事实**：PM 给部门架构清单(13子系统)，发现 KB 把平台错误压成2系统。本地已 clone+codegraph 索引整个京豆/积分生态26仓。重构后 KB 覆盖23仓代码可验证模型。设计 spec：`docs/superpowers/specs/2026-06-26-knowledge-base-multisubsystem-restructure-design.md`；完整事实底稿：`docs/superpowers/specs/2026-06-26-verified-code-facts-archive.md`。

**已完成核心结论**（全 [from:代码] + 独立 review 核实）：
- 积分商城=京豆/积分生态23仓：sep核心4(jd-sep/fin-point-mall/point-shop-sep/point-shop-sep-score) + 京豆中台8 + 运营SOA看板5 + 商业化2 + 返豆4
- jd-sep=22模块monorepo产出7部署WAR(soa枢纽/man运营后台/shop=login4shop/client/mq/worker/jsf泛化)，权威源ApplicationNameEnum；路由770=man369+shop293+client68+soa22+worker9+jsf5+mq4
- **积分余额分层模型**(非外部黑盒)：京豆计价租户→门面jifen-soa→账本jingbean-core(UserAccounts分表乐观锁扣减)
- **老链路真·多后端**(关键，勿过度泛化)：京豆租户(七鲜)落jingbean-core，但千喜→omni.membership/互动→niffler/万家→xstore.point各落各自系统；"积分扣减落京豆账本"仅对京豆租户成立
- 兑换两链路入口都是jd-sep web-soa(纠正"用户→fin-pm→jd-sep")；Path A老链路硬编排无Saga，Path B新链路转fin-pm有Saga
- 积分渠道双层并存非迁移；两层余额(C端用户京豆余额 vs 业务方发豆预算池jpos.work最终一致)
- "6个代码可验证系统(直接构成积分商城)" 嵌套在 "23仓生态" 内——两数都对，scoping清晰

**Why**：PM /goal 要求每层每文件准确、不丢不错、符合部门架构、agent team 修改审查分离。

**How to apply**：
- 已提交 commit 3e92fe8(架构层8+23生态code-context)；第二次提交含域+应用+顶层+多后端修正(本次会话末)。
- 路径在五层结构([[sepknowledge-five-layer-architecture]])：系统拓扑→domains/finance/knowledge/architecture/*；单模块→applications/*/knowledge/*；系统归属行内[arch:...]（取值表在 common/rules/knowledge-format.local.md；旧[arch:jingbean]作废→jingbean-core账本+jifen-soa门面）。新溯源标签[from:部门架构清单]与[from:代码]并存(见_meta/source-registry.yaml)。
- **方法论验证有效**：Workflow写作+独立review agent分离，review逐文件抓出多处agent幻觉(藏经阁上报死代码/createActivityForJpos 0调用/cron误读/多后端过度泛化)。agent总结是"意图"非"已验证事实"，承重结论必须回源码核实([[feedback-core-update-from-code]])。
- **仍待办**：4卫星仓库(sep-account/sep-stat-service/sep7f/login4shop静态前端)未拿到URL，全KB标⚠️待补未编造；PM拿到URL后clone到 `~/jd-repos/` 补档（⚠️旧文写的 `.repos/` 已删除弃用，勿再用，见 [[feedback-core-update-from-code]]）。jingbean-core迁移半态(余额是否完全以其为准)待统一支付平台源码。
- 26仓本地在~/jd-repos/(gitignored)，clone清单_clone_manifest.tsv；统一克隆/校验位置 `~/jd-repos/`（项目内 `.repos/` 副本已删，不再作为克隆位置）。
