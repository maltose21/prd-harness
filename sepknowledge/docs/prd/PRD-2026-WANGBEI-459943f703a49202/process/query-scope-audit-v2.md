# 查询与本期范围复核（2026-10-29）

仅使用本轮原始材料、当前本地源码和当前知识库；不使用历史PRD或memory判断业务。本文是过程证据，不是正式完整Reviewer报告。

## 已核对的事实

1. 代码中的活动概要查询与活动商品查询是不同能力。`SepService.java:24-51`分别定义queryActivity与queryActivityWareByActivityId/ByActivityTime；`QueryActivityHandler.java:35-49`仅查询活动并返回Activity列表，`QueryActivityResult.java:12-17`没有商品列表。不能写成“一次查询活动列表及关联商品”的结构。
2. `QueryActivityParam.java:10-31`是时间节点和分页参数；`QueryActivityWareByActivityTimeParam.java:15-117`是时间、类目、活动状态等既有条件；`BaseParam.java:10-33`没有店铺/商户字段。`QueryActivityHandler.java:35-42`使用协议解析的businessType。没有依据新增“商户条件”或把素材编码、商户编码、shopId视为同义。
3. 商品查询的公开结果为活动商品列表和总数，见`QueryActivityWareResult.java:15-23`。本轮已查看当前公开ActivityWare字段，未找到人群限制五项；候选列表组装`QueryActivityWareByActivityTimeHandler.java:447-469`也未追加该配置。它是本地候选代码证据，不等于已确定商超线上调用此方法。
4. 人群限制是已保存的活动商品配置，见`ActivityWareExtInfoEnum.java:18,64-68`；完整现有五项见`ExchangeRestrictionDTO.java:8-31`。启用标记已有，见`ActivityWareFlagBitEnum.java:31-33`。本期不新增这些配置项或配置校验。

以上代码锚点均位于 `/Users/cuizhaoming1/jd-repos/jd-sep/`：API定义在`jd-sep-api/src/main/java/com/jd/sep/api/`；查询处理在`jd-sep-web-soa/src/main/java/com/jd/sep/soa/api/handler/api/`；配置模型与枚举在`jd-sep-domain/src/main/java/com/jd/sep/domain/`。

## 知识与原始材料

- 当前KB `applications/ware-stock/knowledge/responsibilities.md:20-25`确认活动/商品主数据管理归属积分商城；本期新增返回不等于重新开发或验收shop已有配置。
- `domains/finance/knowledge/product-scope.md:6-19`用于职责边界。知识摘要更新时间较早，不替代当前源码或证明现网上线。
- 原始会议`extract/meeting-asr.txt:19-22`明确现有调用已经返回商品，新增诉求是返回每个商品的人群包和不可兑文案；`:23-52`同时使用“活动商品列表”“活动列表”两种简称，并明确需对齐实际调用。不得只凭名称把活动概要查询当作商超实际入口。
- 上游正文`extract/upstream-prd.md:33`要求商品、人群包ID、兑换限制类型、不可兑标题/描述；策略方向来源于会议00:11:05和现有配置模型。

## 收敛结论

PRD保留用户所称“现有活动列表查询”的调用场景，仅要求随当前商品返回补充现有人群限制信息。不写未证实的新增入参、活动/商品嵌套结构、SKU合并、全量规则、6包数量、20/40位文案或页面/兑换验收。

本期验收只比较查询新增返回与已有配置是否一致；不验配置填写、shop保存/开关、商超匹配和筛选、文案长度或兑换资格。未启用的人群限制不作为有效配置下发，是查询输出条件，不新增配置状态或配置操作。

## 证据边界

未取得商超实际调用代码及线上参数样例，因此不声称锁定具体方法、素材编码映射或线上版本。代码核验代理遇API流中断，恢复仍无完整报告；主流程对已定位源码进行了直接读取补核。知识库核验代理返回了独立事实摘要（调用记录call_Sp1BOsYxihgxzZl66iZxnvU0），主流程已直接读取其关键知识锚点。正式extract/draft/deliver独立报告仍未齐全，不能宣称全流程审核通过。
