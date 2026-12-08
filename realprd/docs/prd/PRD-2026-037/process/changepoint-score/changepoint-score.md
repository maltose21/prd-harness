# 改造点质量分 · PRD-2026-037

> **判定和扣分均可人工修改后重算**:改 changepoints.json 里对应项(状态/依据/attribution/verdict),重跑 score.py 即可。分不是黑箱——每一分都在下方依据表里有对应行。
> 权重来源:`/Users/cuizhaoming1/Library/Application Support/Relay/Electron/resources/SKILLs/prd-changepoint-scorer/scripts/weights.json`(可调,改完重算)。评分口径:**只看改造点对/错/漏/多余,不含任何文本采纳率**。

## 总分

| 项 | 值 |
|---|---|
| **产物侧净分** | **70**(做对赚 80 − 救援费 10 − 终版缺陷 0;主分基座,合并层减②过程噪声得净提效分) |
| **改造点质量分** | **100 / 100** |
| AI 被扣总分 | 0 |
| 评估模式 | 有独立初版,评改造点 + 初版→终版演进 |
| 大改造点数 | 5 |
| 需人工核 | 12 条 |
| 输入不足(不扣AI) | 0 条 |
| 复核状态 | ⏳ 含 AI 初判项,**最终分以人复核后为准** |

## 依据表(逐条,可改后重算)

| 改造点 | 大/细 | 状态 | 演进 | 扣分 | 依据 | 置信 | 复核 |
|---|---|---|---|---|---|---|---|
| 取齐资料后按顺序选一条权益 | 大 | 对 | 一次做对 | 0 | deliver/final.md:17–29、61–67；process/01-collect/initial-draft-v1.md共用C1至C4已有全局后细化、有效余额、首个命中和异常原则。V6分组改连续是已知状态等价表达，不据措辞改写判业务错误；同轮取齐细节见独立细规则。 | medium | AI初判 |
| &nbsp;&nbsp;└ 只在全局推出超市卡后进入 | 细 | 对 | 一次做对 | 0 | deliver/final.md:29总图；materials/main/source.md:22、27、53及process/01-collect/initial-draft-v1.mdC1；其他卡保持既有全局逻辑。 | medium | AI初判 |
| &nbsp;&nbsp;└ 有效余额取全部有效本赠合计 | 细 | 对 | 一次做对 | 0 | deliver/final.md:21、27；process/01-collect/initial-draft-v1.mdC2含充值和营销赠金，失效资产不计；process/gap-review-final.md:13及30–32提供既有基础与完整性边界。 | medium | AI初判 |
| &nbsp;&nbsp;└ 判断前取齐，不到兜底再补查 | 细 | 对 | 后来改对 | 0 | deliver/final.md:17、53；process/revision-review-v4.md:16明确中稿曾暗示到普通优先级才补查，修后改为已取得候选中选择。当前保留同轮先取齐；这是中稿修复，不冒称首次就做对。 | medium | AI初判 |
| &nbsp;&nbsp;└ 五条相对顺序，首个命中停止 | 细 | 对 | 一次做对 | 0 | deliver/final.md:27–53；materials/main/source.md:141–204、319–359原相对顺序与process/01-collect/initial-draft-v1.mdC3；暂停后保留活跃条目的顺序。过程64个明确状态等价仅作表达旁证。 | medium | AI初判 |
| &nbsp;&nbsp;└ 存钱罐与抽奖不查询不参与 | 细 | 对 | PM后补 | 0 | deliver/final.md总图五条且正文8；真实用户第59回合补“抽奖、存钱罐暂时不做”，原始BRD本来包含，故删除不判多余。 | high | AI初判 |
| &nbsp;&nbsp;└ 正常未中向下，最终空无权益 | 细 | 对 | 一次做对 | 0 | deliver/final.md:61–63、53；process/01-collect/initial-draft-v1.mdC4及无有效权益行已有明确未中继续、全空不伪造默认档。 | medium | AI初判 |
| &nbsp;&nbsp;└ 必要未知失败不冒充正常空 | 细 | 对 | 一次做对 | 0 | deliver/final.md:65；process/01-collect/initial-draft-v1.mdC4和错误结果已有原则；process/gap-review-final.md:31–34证明部分成功不能当完整资产。限时异常空冲突另列待核。 | medium | AI初判 |
| &nbsp;&nbsp;└ 单订单失败不影响其他订单 | 细 | 对 | 一次做对 | 0 | deliver/final.md:65；process/01-collect/initial-draft-v1.md结果状态及V14已有问题单不露出、另一单正常，未改整批失败。 | medium | AI初判 |
| 由资产资料生成三类使用提醒 | 大 | 对 | 一次做对 | 0 | deliver/final.md:31、43、49；materials/main/source.md:141、173、197和process/01-collect/initial-draft-v1.mdB0/B2/B4已有48/72窗口、1元提醒与余额使用。只肯定原始已给的骨架，不把精确端点、未用识别及本期供给当… | medium | AI初判 |
| &nbsp;&nbsp;└ 临期赠金48小时合计至少1元 | 细 | 对 | 一次做对 | 0 | deliver/final.md:31；materials/main/source.md:141及process/01-collect/initial-draft-v1.mdB0/D2。有效余额>0、有效临期剩余赠金合计X≥1的核心已在初稿；本次列表计算方式另列。 | medium | AI初判 |
| &nbsp;&nbsp;└ 新到账72小时本赠至少1元 | 细 | 对 | 一次做对 | 0 | deliver/final.md:43；materials/main/source.md:173及process/01-collect/initial-draft-v1.mdB2。已有余额、实际到账、本金或赠金、未使用与1元的原始骨架保持。部分使用不作已确认结论。 | medium | AI初判 |
| &nbsp;&nbsp;└ 调用时刻按全部符合结果合计 | 细 | 对 | PM后补 | 0 | deliver/final.md:21、31、43；真实用户第63回合明确调用时刻查红包列表、全部符合条件的结果，新到账同上。红包赠金与同轮本金分开保留，不推断红包列表已含本金。 | high | AI初判 |
| &nbsp;&nbsp;└ 未使用及本金到账关联可识别 | 细 | 需人工核 | — | 0 | deliver/final.md:45、21；process/gap-review-final.md:14、17、32。实际到账关联、未用/部分使用剩余映射未取得；初稿整笔未用仅是代拍候选，当前回退待核，没有人核足以判候选业务对错。 | medium | AI初判 |
| &nbsp;&nbsp;└ 临期48小时精确端点 | 细 | 需人工核 | — | 0 | deliver/final.md:33；process/01-collect/initial-draft-v1.mdD1初有含边界候选，真实用户只补调用时刻和全符合结果，未确认等于当前或48小时的端点。 | medium | AI初判 |
| &nbsp;&nbsp;└ 新到账72小时精确端点 | 细 | 需人工核 | — | 0 | deliver/final.md:45；process/01-collect/initial-draft-v1.mdD1有端点候选，用户未确认72小时恰等边界及当前时刻的具体归属。 | medium | AI初判 |
| &nbsp;&nbsp;└ 余额待用不另设1元门槛 | 细 | 对 | 一次做对 | 0 | deliver/final.md:49；materials/main/source.md:197与process/01-collect/initial-draft-v1.mdB4明确有效余额>0即用完整余额X；前3条明确未中时使用。 | medium | AI初判 |
| &nbsp;&nbsp;└ 已有查询基础不等于本期接通 | 细 | 对 | 一次做对 | 0 | deliver/final.md:17、21；process/gap-review-final.md:5、13–17、31–44。既有本金/赠金/流水基础与本期完整供给明确分开；本次没有判定线上实现或底层真新增。 | medium | AI初判 |
| 接入超市已选的限时充权益 | 大 | 对 | 一次做对 | 0 | deliver/final.md:22、37；materials/main/source.md:157、319及process/01-collect/initial-draft-v1.md共用T/B1/Z0原本已有两种余额下可享限时充。超市返回一档加文案属于后补分工；零档去向在中稿修正，单列细规则。 | medium | AI初判 |
| &nbsp;&nbsp;└ 限时充不以有无余额为门槛 | 细 | 对 | 一次做对 | 0 | deliver/final.md:37；materials/main/source.md:157、319两组均有；process/01-collect/initial-draft-v1.mdB1/Z0共用T已支持，当前合并表达。 | medium | AI初判 |
| &nbsp;&nbsp;└ 超市选第一有效档，卡中台透传 | 细 | 对 | PM后补 | 0 | deliver/final.md:22、37、71；用户第57/59回合及超市供给材料后补超市选好一个档＋文案。当前X/Y同档，不重复卡中台排序。 | medium | AI初判 |
| &nbsp;&nbsp;└ 正常零个可享档继续下一条 | 细 | 对 | 后来改对 | 0 | process/revision-review-v4.md:15明确首次定点审查的1任务/0可享档去向未清，修后补正常未中下行，未知不能当零；deliver/final.md:37、63保留该去向。 | medium | AI初判 |
| &nbsp;&nbsp;└ 异常空与正常空能区分 | 细 | 需人工核 | — | 0 | deliver/final.md:65–67明确超市PRD把超时/熔断也返回空，尚未决定能否区分及异常继续还是不展示；不能将当前条件性错误约定当已经联调可执行。 | medium | AI初判 |
| &nbsp;&nbsp;└ 百分号标红的内容与消费方 | 细 | 需人工核 | — | 0 | deliver/final.md:39；用户聊天仅“先这么暂定”“晚点给结论”。整句或片段、谁识别形成展示均未取得最终样例。 | medium | AI初判 |
| &nbsp;&nbsp;└ 限量说明是否保留及供给 | 细 | 需人工核 | — | 0 | materials/main/source.md:168原有＋限量说明，deliver/final.md:39仍标待确认；后补只谈一档/文案，不能当原要求已被明确取消。需业务确认及供给样例。 | medium | AI初判 |
| &nbsp;&nbsp;└ 限时入口和公域渠道准确对应 | 细 | 需人工核 | — | 0 | deliver/final.md:73；原统一链接只是线索，新场景渠道标识和配置/随结果返回尚未定，不能独证入口可准确承接。 | medium | AI初判 |
| 选择普通充赠作为最终兜底 | 大 | 需人工核 | — | 0 | deliver/final.md:53–55；无活动/档无权益及同档金额已清楚，但最低按什么、多活动/并列谁给唯一结果仍未定，因此整体选档方案未闭合。 | medium | AI初判 |
| &nbsp;&nbsp;└ 前面明确未中才走普通兜底 | 细 | 对 | 一次做对 | 0 | deliver/final.md:53、63；process/01-collect/initial-draft-v1.mdZ3及C3已有末位普通充赠；移除冗余余额=0不改变明确状态择一结果。 | medium | AI初判 |
| &nbsp;&nbsp;└ 充值赠金额来自同活动同档 | 细 | 对 | 一次做对 | 0 | deliver/final.md:53、71；process/01-collect/initial-draft-v1.mdZ3及金额下发已有禁止不同活动/档位拼X/Y。 | medium | AI初判 |
| &nbsp;&nbsp;└ 普通无活动或展示档无权益 | 细 | 对 | 一次做对 | 0 | deliver/final.md:53、63；process/01-collect/initial-draft-v1.md无有效权益已有不造充0赠0或默认赠金。 | medium | AI初判 |
| &nbsp;&nbsp;└ 多活动和最低并列选唯一结果 | 细 | 需人工核 | — | 0 | deliver/final.md:55；最低按什么比较、多活动或并列时谁选仍未确认，不能把超市限时排序直接套给普通充赠。 | medium | AI初判 |
| &nbsp;&nbsp;└ 无赠金档是否可参与展示 | 细 | 需人工核 | — | 0 | deliver/final.md:55仅待核沿用“无赠金档不参与”；process/revision-review-v4.md:26是历史材料候选不是本期已确认规则。 | medium | AI初判 |
| &nbsp;&nbsp;└ 普通充赠按钮沿用去充值 | 细 | 需人工核 | — | 0 | materials/main/source.md:355–361普通按钮未给；process/01-collect/initial-draft-v1.mdD4初是代拍；deliver/final.md:55仍待核能否沿用，未构造最终按钮结论。 | medium | AI初判 |
| 按订单下发对应权益信息与动作 | 大 | 对 | 一次做对 | 0 | deliver/final.md:69–73；process/01-collect/initial-draft-v1.md功能三已有订单/卡/权益对应、金额文案按钮入口完整一条，下游不按余额猜动作。图标和标红等未定部分单列，未判整个返回能力为现成或真新增。 | medium | AI初判 |
| &nbsp;&nbsp;└ 一订单一卡一权益保持对应 | 细 | 对 | 一次做对 | 0 | deliver/final.md:71；process/01-collect/initial-draft-v1.md当前订单、选中卡及权益类型行已有对应关系和一单一条。 | medium | AI初判 |
| &nbsp;&nbsp;└ 同一权益的金额文案按钮入口 | 细 | 对 | 一次做对 | 0 | deliver/final.md:71；process/01-collect/initial-draft-v1.md功能三已有金额/文案/动作/入口一致，不混不同活动金额；限时透传后补细节已在CP3-R2，不重复计。 | medium | AI初判 |
| &nbsp;&nbsp;└ 超市卡图标及资源内部核对 | 细 | 需人工核 | — | 0 | deliver/final.md:71、73；原BRD图例包含卡视觉，当前标图标资源按点位核；具体资源及供给责任未验，初稿没单列不能无证据判“漏后改对”。 | medium | AI初判 |
| &nbsp;&nbsp;└ 只下发结果，不扩大交易端职责 | 细 | 对 | 一次做对 | 0 | deliver/final.md:71与本期scope；process/01-collect/initial-draft-v1.md排除交易与消费方设计已有。卡中台不因露出执行充值/扣减/发奖，不代订单设计页面。 | medium | AI初判 |

## 需人工核(AI 判不了,未计入扣分)

- **未使用及本金到账关联可识别**(细):deliver/final.md:45、21；process/gap-review-final.md:14、17、32。实际到账关联、未用/部分使用剩余映射未取得；初稿整笔未用仅是代拍候选，当前回退待核，没有人核足以判候选业务对错。
- **临期48小时精确端点**(细):deliver/final.md:33；process/01-collect/initial-draft-v1.mdD1初有含边界候选，真实用户只补调用时刻和全符合结果，未确认等于当前或48小时的端点。
- **新到账72小时精确端点**(细):deliver/final.md:45；process/01-collect/initial-draft-v1.mdD1有端点候选，用户未确认72小时恰等边界及当前时刻的具体归属。
- **异常空与正常空能区分**(细):deliver/final.md:65–67明确超市PRD把超时/熔断也返回空，尚未决定能否区分及异常继续还是不展示；不能将当前条件性错误约定当已经联调可执行。
- **百分号标红的内容与消费方**(细):deliver/final.md:39；用户聊天仅“先这么暂定”“晚点给结论”。整句或片段、谁识别形成展示均未取得最终样例。
- **限量说明是否保留及供给**(细):materials/main/source.md:168原有＋限量说明，deliver/final.md:39仍标待确认；后补只谈一档/文案，不能当原要求已被明确取消。需业务确认及供给样例。
- **限时入口和公域渠道准确对应**(细):deliver/final.md:73；原统一链接只是线索，新场景渠道标识和配置/随结果返回尚未定，不能独证入口可准确承接。
- **选择普通充赠作为最终兜底**(大):deliver/final.md:53–55；无活动/档无权益及同档金额已清楚，但最低按什么、多活动/并列谁给唯一结果仍未定，因此整体选档方案未闭合。
- **多活动和最低并列选唯一结果**(细):deliver/final.md:55；最低按什么比较、多活动或并列时谁选仍未确认，不能把超市限时排序直接套给普通充赠。
- **无赠金档是否可参与展示**(细):deliver/final.md:55仅待核沿用“无赠金档不参与”；process/revision-review-v4.md:26是历史材料候选不是本期已确认规则。
- **普通充赠按钮沿用去充值**(细):materials/main/source.md:355–361普通按钮未给；process/01-collect/initial-draft-v1.mdD4初是代拍；deliver/final.md:55仍待核能否沿用，未构造最终按钮结论。
- **超市卡图标及资源内部核对**(细):deliver/final.md:71、73；原BRD图例包含卡视觉，当前标图标资源按点位核；具体资源及供给责任未验，初稿没单列不能无证据判“漏后改对”。
