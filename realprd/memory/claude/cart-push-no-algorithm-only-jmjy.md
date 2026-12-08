---
name: cart-push-no-algorithm-only-jmjy
description: 卡中台购物车推卡现状无算法/无试金石实验分流，只有即买即用有；深查推档位机制时必区分场景级supportAlgorithm开关，勿把即买即用能力错安到购物车
metadata: 
  node_type: memory
  type: feedback
  originSessionId: 3a0ad24a-e805-48af-a901-b4dfca1bbcdf
  modified: 2026-09-21T02:18:14.790Z
---

购物车推卡（cartShoppingCardRechargeInfoRecommend / groupRecommendRechargeInfoFromCart）现状**没有算法、没有试金石实验分流在生效**。只有即买即用（checkOutWithRechargeShoppingCard）才有。

**Why**：2026-09-20 做 PRD-2026-031（购物车推卡加实验）时，我 v1 写了"doDecideCalMode 已把 pin→组key 跑通"，把即买即用的能力错安到购物车头上。PM 一句"购物车应该没有算法，只有即买即用有，你真的查出来了吗？"点破。回查代码坐实：`RecommendRechargeBizSceneConfig.supportAlgorithm` 默认 false（.java:126），全仓无任何 setSupportAlgorithm(true)/配置文件置 true；`doDecideCalMode` 首行 `if(!supportAlgorithm) return`（CommonRechargeInfoServiceImpl.java:3282-3284），购物车场景直接返回，`getJmjyGroupKey`（唯一业务调用点 :3315，在闸门后）在购物车链路从未执行。

**How to apply**：
1. 深查"某推档位能力现状有没有"时，**必区分场景级开关**——即买即用/商详/购物车共用同一套策略 bean（MetaData.java:845-846），但能力是否生效由 config 的场景级开关（supportAlgorithm 等）决定，**代码路径共用 ≠ 能力生效**。别看到"策略类里有这段逻辑"就认定所有调用场景都有。
2. 判"复用现有分流"前，先确认该分流在**目标场景**真的跑起来了，而不是只在别的场景跑。购物车加实验分流选卡范围，性质是"从零在购物车链路接入分流"，不是"复用已跑通链路"。可复用的只有底层工具函数 getJmjyGroupKey 本身（与场景无关）。
3. 现有 `supportAlgorithm` 闸门语义是"档位算法开关"，不能拿来兼控"卡范围实验"——否则连带触发算法档计算，需独立开关。
4. 更深的教训：PM 反问"你真的查出来了吗"时，别嘴硬，回代码坐实。GroupRecommendRechargeInfoStrategy（分组推荐）也全类无试金石，自有算档逻辑（:583-631）。

关联：[[core-sync-lag-risk]]（代码快照可能滞后，判关键改动回源码复核）、[[clean_context_verification_for_prd]]（干净上下文agent查代码）
