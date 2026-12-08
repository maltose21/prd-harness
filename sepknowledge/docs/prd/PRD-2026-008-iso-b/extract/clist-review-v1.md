# extract 清单独立审核 — PRD-2026-008 v1

> Step 4.7 对称 prd-reviewer 的清单审核。含 gap 判定对抗（codegraph 独立 subagent）结论。

## gap 判定对抗（codegraph 独立 subagent，context 干净）

四项 gap 全部 **CONFIRMED**：
1. ① 批量创建/日期展开：查无现成能力（SOA 仅 3 个单条方法；bySpuIdAddStock+updateActivityWareBatchAndSpu 是"同 spu 多商品立即加库存"，非定时任务展开）。
2. ② 批次字段：查无（PO + mapper selectCols 无 batch_id/group_id；uuId 仅缓存查重不落库，不能复用作批次）。
3. ③ 批量撤销：查无（唯一删除入口 editInventoryJob 按 id 单条软删）。
4. ④ **对抗修正采纳**：R3「放开 status 查历史」实为参数级放开（selectByConditions 已支持 status 变量），非新增查询接口 → extract gap 表已按此修正。仅「实际追加量回写」是真底层。
5. ⑤ 伊藤 NEC 分支：查无（追加路径 addStock 无伊藤/NEC 调用）。

## 五维审核

| 维 | 结论 |
|----|------|
| D1 准确性 | 每条 gap 判定档独立复核通过；"要改底层"未漏现成能力（对抗查全两仓+枚举）|
| D2 完整性 | 3 需求点全覆盖，无漏点 |
| D3 反作弊 | 追加量语义 Q1 抓住"偷懒解"（默认每时刻各追加，防"当日分摊"歧义致资损）|
| D4 取舍 | 资损第一：Q1 列为唯一 [产品] 阻塞问；撤回已执行库存追加显式排除 |
| D5 越界 | 撤销未执行任务=域内，撤回已执行=越界已排除；无退款/物流越界 |

**结论**：无严重 findings，✅ 可进入 Phase 2.5 (/design)。
