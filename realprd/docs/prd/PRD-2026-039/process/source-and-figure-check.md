# 来源与图示核对 — PRD-2026-039

## 1. 本次材料

| 材料 | 当前读取结果 | 使用边界 |
|---|---|---|
| [【激励】超市卡默认活动新增支持{科技红包}奖品](https://joyspace.jd.com/pages/cntsN3tsCZDpKf4E3i2Y) | 已取得全文；V1.0，作者苏佳雯，2026-11-12；正文快照 [source.md](<sources/brd/source.md>) | 本期需求唯一主输入；删除线内容不采用 |
| [超市卡奖品发放mq、回调接口](https://joyspace.jd.com/pages/pxQLDFI70Lb5vT1sCrA6) | 已读取全文，[快照](<sources/award/source.md>) | 线上既有资料，仅核对礼品卡与激励交互现状，不据此认定卡中台负责发奖；旧结果仅发放成功布尔值，不能虚构科技奖品编码和五态编码 |
| [超市卡—全都能充—接口文档（三期）](https://joyspace.jd.com/pages/hLS7macXqJFMRAU4oKNA) | 已读取全文，[快照](<sources/recharge-api/source.md>) | 核验旧充值奖品信息对象及调用承接；不把礼品卡接口等同于卡中台入口 |
| [充值结果查询接口文档](https://joyspace.jd.com/pages/oK3fvjFgdE1O8wDga9OG) | 返回 PERMISSION_DENIED，已停止读取 | 查询能力的业务要求仍可取自主 BRD；实际接口字段与枚举未核实，不能称联调契约已确认 |
| [【激励】时尚充值送券](https://joyspace.jd.com/pages/swOlHdOFLuBIsCfS50MD) | 已取得全文，[快照](<sources/reverse-reference/source.md>) | 仅用于核对本期 BRD 指明的既有新逆向接口来源。时尚卡的用券后禁止退款规则不能直接套到本期超市卡 |

网络首次读取因 Node 证书链未识别失败；确认临时 CA 文件存在、证书有效并定位 UNABLE_TO_GET_ISSUER_CERT_LOCALLY 后，仅为本次技能子进程设置额外 CA，未关闭 TLS、未更改全局环境。

## 2. 十二张原图

均通过技能公共 SSA 客户端获得初始鉴权，手动跟随图片重定向；不向不同来源转发凭证。最终响应为 image/png，文件尺寸已由 sips 校验，12 张均通过 Read 实际查看。原图完整保留在 assets/，不是仅保留远程图片链接。

| 图 | 原图与内容 | 与本期规则的关系 | 正文使用 |
|---|---|---|---|
| 1 | [O3UKlhDdm9Bu9mpwHTfU](<assets/O3UKlhDdm9Bu9mpwHTfU.png>)：科技加赠二期群内排期截图 | 1201 版本计划及上下游联调节奏；截图不是卡中台承诺，不把群截图当会议评审结论 | 背景只说明 BRD 的版本计划 |
| 2 | [XT9e5VId8pMQXte5vPqc](<assets/XT9e5VId8pMQXte5vPqc.png>)：账户页／全都能充→收银台→支付成功／订单详情 | 本期用户充值与多奖品展示场景；图中本金、赠金、银行卡和券数值仅示意，不反推为通用档位、支付准入或默认赠金 | 阅读稿保留场景原图；前台展示与点击不属于本方 |
| 3 | [jwoigTvofkkyFVRGKaNR](<assets/jwoigTvofkkyFVRGKaNR.png>)：激励配置科技赠金 | 激励后台字段，不是卡中台新增配置后台；图中必赠选项为配置示例，不推翻正文默认“否” | 过程保留，不展开本方功能 |
| 4 | [H0XK0BMxB8n06z4NIgVR](<assets/H0XK0BMxB8n06z4NIgVR.png>)：红包业务标签示意 | 超市卡赠金与科技赠金的标签区分，由红包／激励配置侧负责 | 过程保留 |
| 5 | [s1j7A4Z4zn9IcKYPI2nB](<assets/s1j7A4Z4zn9IcKYPI2nB.png>)：角标跟随科技赠金 | 激励角标配置、端侧展示；不建立本方角标功能 | 过程保留 |
| 6 | [JexCElVIYlaYDgs4zhLE](<assets/JexCElVIYlaYDgs4zhLE.png>)：额外优惠券非必赠配置 | 原文两处复用了同图。图实际重点为优惠券，不据同一图片名称认定主权益界面也已核实 | 过程保留；分别按正文主权益／券规则识别 |
| 7 | [7154JnWiw0ovRmsD19eV](<assets/7154JnWiw0ovRmsD19eV.png>)：超市卡／健康卡充值返玩法 | 优惠券单次到账限制涉及玩法；健康卡不自动扩为本期科技赠金卡范围 | 过程保留 |
| 8 | [sCydwereLigwTyu16BFO](<assets/sCydwereLigwTyu16BFO.png>)：优惠券单次到账1张 | 激励创建校验，不写成卡中台新增发券动作 | 过程保留 |
| 9 | [OpjI70g9UTaObfmIADep](<assets/OpjI70g9UTaObfmIADep.png>)：优惠券前台名称字段 | 奖品名称来自激励配置；卡中台仅在承接链路中保留上游信息 | 过程保留 |
| 10 | [CnH1yLf87aPz6uEjHiBy](<assets/CnH1yLf87aPz6uEjHiBy.png>)：档位回显科技赠金金额 | 激励后台回显，不新增卡中台活动管理能力 | 过程保留 |
| 11 | [Sg33gEPHliHvb7qemi13](<assets/Sg33gEPHliHvb7qemi13.png>)：发奖明细 | 激励运营明细；图中样例流水、领取用户和金额不进入本方规则 | 过程保留 |
| 12 | [NQKp8TB6Yuk03FFvJw0h](<assets/NQKp8TB6Yuk03FFvJw0h.png>)：科技消息不一致／10分钟超时，部分回滚科技赠金 | 激励内部处理；明确不能回滚其他奖品。不据此增设卡中台科技消息消费、10分钟计时或发奖动作 | 过程保留；需要本方承接的结果只作为依赖 |

## 3. 本次现状取证注意事项

- 本地 Core 的快照日期为 2026-11-02，知识文件同步于 2026-11-03；本次 BRD 于 2026-11-12 建立。代码事实仅代表当前本地快照，不代表本期计划已上线。
- 旧科技红包历史样本不是本次默认活动 BRD，不把历史 PRD 的“应当支持”当成线上已实现。
- 三期接口文档中的礼品卡下单奖品类型、发奖回调字段不自动等于卡中台的奖品分类；枚举、活动标识各自所属对象必须核清。
- 当前 Zero 环境的技能执行方式为完整 Read SKILL.md；项目要求的 Skill 工具调用埋点未发生，不伪称正式调用已被 observer 采集。
- 未读取京ME本地库、聊天日志或未获权限的文档；未写入知识库、未上传或发布 PRD。
