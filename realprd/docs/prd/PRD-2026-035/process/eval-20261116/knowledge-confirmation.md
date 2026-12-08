# 知识回流确认清单

本清单是待审提议，不代表已批准或已写入。可直接在对话回复批准的条目ID；无需手工改卡。
请确认规则内容、适用范围和目标是否正确。事实依据及项目入库条件仍需核验，不能用勾选替代。
若要填写本文件，请另存为 reviewed 副本作为确认记录；自动生成文件不会覆盖手工修改。

清单来源：/Users/cuizhaoming1/Documents/trae_projects/realprd/docs/prd/PRD-2026-035/process/eval-20261116/feedback.json
来源SHA-256：850953abbc40ca31db65ca79fbddca722af77b808b1bd078a1dcdc05558b9b74

## A1 · 业务知识

- 当前状态：已有，复用
- 待确认内容：品类卡优先级以商详「可再享」的现有实现为准：图书1087 > 家装1086 > 健康1085 > 超市1081，E卡 在品类卡之后。BPRD 419 行的全序与 440-455 行的两两规则不一致时以此为准。
- 适用范围：品类卡（超市/家装/图书/健康）与E卡同时命中同一商品时的选卡顺序
- 例外：后续评审若推翻以评审结论为准
- 目标：/Users/cuizhaoming1/Documents/trae_projects/realprd/knowledge/core/recommendation.md / 可再享楼层（PDP_KEZAIXIANG_FLOOR）选卡规则（代码固化）
- 查重/冲突：检索 knowledge/ 全库「品类PK|图书卡|1087」，命中 core/recommendation.md:134 已有同序记录，本次裁决只是让 PRD follow 它
- 候选比较：{"path": "/Users/cuizhaoming1/Documents/trae_projects/realprd/knowledge/core/recommendation.md", "section": "可再享楼层（PDP_KEZAIXIANG_FLOOR）选卡规则（代码固化）", "decision": "selected", "reason": "该节代码固化记录了品类PK 全序，与本次裁决一致", "evidence_ids": ["E-R134"]}
- 候选比较：{"path": "/Users/cuizhaoming1/Documents/trae_projects/realprd/knowledge/domain/card-platform-constitution.md", "section": "多卡选优兜底", "decision": "related", "reason": "宪法的兜底键（活动ID 最大）本次被裁决改为比卡标识取较小，需另案处理", "evidence_ids": ["E-C4"]}
- 依据ID：E-T16、E-B419、E-B440、E-F3（对应原始位置见feedback.json）
- 写后验证：同一商品同时可用超市卡与健康卡且均过门槛 → 返回健康卡
- 写后验证：商品只可用超市卡与E卡且均过门槛 → 返回超市卡
- 本轮不可直接批准执行：知识库已有同序记录，判为重复，不写入；先处理已有/歧义/来源或冲突状态。

## A2 · 业务知识

- 当前状态：候选，未应用
- 待确认内容：卡中台触点查询只有两类：按商品查（入参带商品）时返回的卡必须是该商品可用的，有余额与推充值两条分支都一样；按店铺查（入参只有商家）时不按商品过滤。
- 适用范围：新增或修改任何按 sku／按商家维度的卡查询触点
- 例外：需求文档明确写出相反约束且经业务确认时除外
- 目标：/Users/cuizhaoming1/Documents/trae_projects/realprd/knowledge/core/shop-display.md / 17.1 两个独立能力入口
- 查重/冲突：检索 knowledge/ 全库「sku 可用|商品可用|按商家查」，现有记录只描述入口与参数，未见这条消费侧统一约束
- 知识读者：卡中台产品与研发
- 下次实际入口：realprd 项目 knowledge/ 目录，PRD 生成流程按 knowledge/index.md 索引读取
- 知识角色/库类型：business_rule / business_domain
- 原生元数据选择：{"mode": "not_applicable"}
- 候选比较：{"path": "/Users/cuizhaoming1/Documents/trae_projects/realprd/knowledge/core/shop-display.md", "section": "17.1 两个独立能力入口", "decision": "selected", "reason": "两类查询入口就定义在该节，统一约束与之同主题", "evidence_ids": ["E-K171"]}

修改前：

> ### 17.1 两个独立能力入口
> 
> | 能力 | JSF 门面方法 | 编排 Service | 执行 Strategy | 出参 |
> |------|------------|-------------|--------------|------|
> | A. 按商家 ID 批量查卡余额 | `MyVirtualCardService.queryCardBalanceByVendor`（+Color 版 `queryCardBalanceByVendorAPI`） | QueryCardBalanceByVendorService | QueryGiftCardBalanceByVendorStrategy | Result\<List\<PropertyVO\>\> |
> | B. 按商家 ID 批量查充值活动+档位 | `MyVirtualCardService.queryRechargeInfoByVendor`（+Color 版） | QueryRechargeInfoByVendorService | QueryGiftCardRechargeInfoByVendorStrategy | Result\<List\<RechargeInfoVo\>\> |
> 
> > ⚠️ 代码与研发 TRD 的差异（以代码为准）：TRD 设计"一个 VendorCardQueryService 承载 A+B"，实际代码拆成**两个独立 Service + 两个独立 Strategy**；TRD 说能力 A 复用 PropertyQueryGroupParam 加字段，实际**新建了独立入参 VendorCardBalanceQueryParam**。
> [core:代码分析 QueryCardBalanceByVendorService.java doBusiness/36-64]
> [core:代码分析 QueryRechargeInfoByVendorService.java doBusiness]
> [core:代码分析 QueryGiftCardBalanceByVendorStrategy.java doBusiness/88-121]

修改后：

> 在该节入口表后补一条：按 sku 维度的入口（含商详、搜索、推荐触点）返回的卡必须是该 sku 可用的，有余额与推充值分支一致；按商家维度的入口不做商品过滤。来源 PRD-2026-035 业务裁决 2026-11-16。

- 依据ID：E-T27、E-I32、E-Fcls（对应原始位置见feedback.json）
- 写后验证：推荐触点下商品可用的卡无余额，该商家另有活动的卡但当前商品不可用 → 返回空，不返回那张卡的活动信息
- 写后验证：商详店铺卡片下用户有余额但当前商品不在该卡可用范围 → 仍返回余额
- [ ] 同意该条内容和范围，允许按项目入库约定执行
- [ ] 修改后再确认
- [ ] 跳过

## A3 · 业务知识

- 当前状态：候选，未应用
- 待确认内容：充赠的风控判定不通过或风控侧不可用时，不返回充赠信息、端不露出；不得因风控异常放行赠金。此为 PRD-2026-035 的目标态，与当前 fail-open 现状相反，需研发改造。
- 适用范围：充值活动查询链路返回赠金信息前
- 例外：改造上线前现状仍为放行，该条上线后才能作为现状描述
- 目标：/Users/cuizhaoming1/Documents/trae_projects/realprd/knowledge/core/shop-display.md / 17.4 风控抹赠金机制（RechargeRiskHelper，充值活动查询链路共用）
- 查重/冲突：与该节记录的现状（风控返回 null 时不抹除、放行赠金）方向相反，属目标态与现状并存
- 候选比较：{"path": "/Users/cuizhaoming1/Documents/trae_projects/realprd/knowledge/core/shop-display.md", "section": "17.4 风控抹赠金机制（RechargeRiskHelper，充值活动查询链路共用）", "decision": "selected", "reason": "该节就是风控抹赠金机制的现状记录", "evidence_ids": ["E-K174"]}

修改前：

> ### 17.4 风控抹赠金机制（RechargeRiskHelper，充值活动查询链路共用）
> 
> 充值活动查询完成后触发一次风控判断，命中即抹掉本次返回的所有卡所有档位的赠品信息。**老的购物卡充值查询链路（QueryGiftCardRechargeInfoStrategy）与新的 vendor 查询链路共用此 helper**（原逻辑从老 Strategy 抽出，避免两份漂移）。
> 
> **2026-11 变更——风控并行化（老购物卡链路独有，vendor 链路保持串行）**：RechargeRiskHelper 由单一入口 checkAndEraseGift 重构为 startRiskControl/completeRiskControl/cancelRiskControl 三段编排。请求 extMap 带 "rechargeInfoParallelRiskControl"=="true" 或全局开关 metaData.isQueryRechargeInfoParallelRiskSwitch()（@LafValue queryRechargeInfoParallelRiskSwitch，默认 false）开启时，风控任务在活动查询前用共享线程池 jsfTaskExecutor 并行提交（此时风控入参故意不设 price/riskScene/sceneTag，不依赖活动结果）；活动查询抛异常时 cancelRiskControl 取消任务。老链路 QueryGiftCardRechargeInfoStrategy 已接入该编排（风控分叉点=开卡查询后、活动查询前）；vendor 两条链路未动，仍走保留的串行兼容入口 checkAndEraseGift（helper 注释明确"确保 vendor 查询等既有调用方保持活动查询后同步风控的时序"）。原私有方法 checkAndPromotionRechargeInfoList 已从老 Strategy 删除（语义挪入 helper，非废弃）。[core:代码分析 2026-11] [core:代码分析 RechargeRiskHelper.java 84-160,214-220; ExpKeyConstants.java 113-114; MetaData.java 239-240; QueryGiftCardRechargeInfoStrategy.java 374-391]
> 
> **2026-11 变更——riskScene 推导优先级**：buildPromotionRiskParam 现在优先用入参 queryParam.activityType 经 RechargeActivityTypeEnum.getRechargeActivityTypeEnum 推导 riskScene；仅当前置未拿到活动类型（riskScene 仍为 null）才走老路径：活动结果 position+cardType 反向索引 getRechargeActivityTypeEnumByPositionCodeAndCardType。并行模式下 riskScene/price/sceneTag 均不设置。调用方传准 activityType 时风控场景判定更精确；不传时回退老逻辑，兼容。sceneTag ext key 从 helper 私有常量迁到 ExpKeyConstants.SCENE_TAG（挪动非删除）。[core:代码分析 2026-11] [core:代码分析 RechargeRiskHelper.java 250-254,275-294; ExpKeyConstants.java 98]
> 
> **短路条件（任一命中即跳过风控，返回原始赠金）**：
> 1. 查询结果为空/首张卡无档位

修改后：

> 在该节末补一条待实施指针：2026-11-16 PRD-2026-035 已裁决风控不通过或不可用时一律不露出，与上述现状相反，待研发改造后再更新现状描述。

- 依据ID：E-T27、E-K174、E-F8（对应原始位置见feedback.json）
- 写后验证：风控判定不通过 → 不返回充赠信息
- 写后验证：风控侧超时不可用 → 不返回充赠信息，不放行赠金
- 本轮不可直接批准执行：目标态未上线，只登记冲突与指针，不改现状正文；先处理已有/歧义/来源或冲突状态。

## A4 · 写作规则

- 当前状态：候选，未应用
- 待确认内容：PRD 的功能拆分轴默认跟随需求文档自己的章节／表格组织方式；要改轴必须先在 design 产物写明理由并取得确认。判断标准是「开发只读一节能不能做出来」，不是「有没有重复」。多触点场景下跨节重复表述属有意为之，聚焦检查报重复候选时做语义复核并记录保留理由。
- 适用范围：design 阶段确定功能点拆分轴，或聚焦检查报出跨节重复时
- 例外：需求文档本身组织混乱、按其组织会导致同一功能点跨多节时可改轴，但须在 design 产物说明
- 目标：/Users/cuizhaoming1/Documents/trae_projects/realprd/knowledge/process/prd-writing-contract.md / 默认正文骨架
- 查重/冲突：该节现有文本只给了 3.1/3.2 的骨架示例，未规定拆分轴来源与改轴前置条件
- 知识读者：卡中台产品与研发
- 下次实际入口：realprd 项目 knowledge/ 目录，PRD 生成流程按 knowledge/index.md 索引读取
- 知识角色/库类型：methodology / methodology
- 原生元数据选择：{"mode": "not_applicable"}
- 依据ID：E-T8、E-T9（对应原始位置见feedback.json）
- 写后验证：BRD 按 7 个展示位逐行组织 → feature-list 的一级条目与之一一对应
- 写后验证：design 产物改用了其他拆分轴 → 产物中存在改轴理由说明段
- [ ] 同意该条内容和范围，允许按项目入库约定执行
- [ ] 修改后再确认
- [ ] 跳过

## A5 · 验证改进

- 当前状态：候选，未应用
- 待确认内容：凡 PRD 含步骤表或决策表，交付前逐表走一遍决策树：①最后一步是兜底 ②每个比较键在并列时有次级判据 ③「有多张」类表述覆盖恰好 1 张 ④无依据的兜底标红并给候选来源，正文给出分支已穷举的显式声明。
- 适用范围：PRD 正文含规则表且进入 deliver 阶段前
- 例外：纯描述性表格（术语对照、信息来源）不适用
- 目标：/Users/cuizhaoming1/Documents/trae_projects/realprd/knowledge/process/prd-writing-contract.md / 写作与审核动作
- 查重/冲突：该节现有动作未包含规则表穷举性自检
- 知识读者：卡中台产品与研发
- 下次实际入口：realprd 项目 knowledge/ 目录，PRD 生成流程按 knowledge/index.md 索引读取
- 知识角色/库类型：methodology / methodology
- 原生元数据选择：{"mode": "not_applicable"}
- 依据ID：E-T25（对应原始位置见feedback.json）
- 写后验证：规则表写完进入 deliver → 正文出现分支已穷举的声明
- 写后验证：存在无依据的兜底 → 该条标红且未决表有对应行
- [ ] 同意该条内容和范围，允许按项目入库约定执行
- [ ] 修改后再确认
- [ ] 跳过

可送审ID：A2、A4、A5（未预选）

回复示例：`批准 F01、F02；F03 跳过。按清单内容执行，并验证能否从原入口查回。`
以上ID只是回复格式示例；请替换为本清单中实际同意的条目。
