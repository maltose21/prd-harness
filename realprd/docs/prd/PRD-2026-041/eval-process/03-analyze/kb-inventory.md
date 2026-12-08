# 知识库查询明细（kb-inventory）

> 每列：查询词/读取入口 → 实际范围 → 返回状态 → 用途边界 → 命中文件 → 查到什么 → 影响 → 缺口

## 代码查证（knowledge/code-context/virtual-card-sdk/）

| 查询词/读取入口 | 返回状态 | 查到什么 | 影响 | 缺口 |
|---|---|---|---|---|
| 福粒链路（grep 福粒/fuli/FULI） | 命中 | 福粒统一走 MyHongBaoQueryService.getUsableHongBaoList，结果 key=fuli，brandType=7；分页 queryType 4/-4 | 确认福粒是卡中台已有资产档位，本次不是新建能力 | 无 |
| 福粒查询入参地址（AbstractGiftCardStrategy.buildHongBaoQueryParam/buildInformationParam） | 命中 | buildInformationParam 全部填默认值 MY_HONG_BAO_INFORMATION_DEFAULT_VALUE，无地址字段 | 确认福粒链路现状不下传地址，本次需新增 | 无 |
| 地址字段（BusinessEnvDTO.locateAddress / OrderProductInfoDTO.deliveryAddress/storeAddress） | 命中 | 卡中台入参已有定位地址、配送地址、店铺地址三处 | 确认地址下传通道已存在，福粒链路未用 | 无 |
| 锦礼链路（grep 锦礼/mid/selectedMemberIdsForActivity） | 命中 | selectedMemberIdsForActivity 映射锦礼场域活动，锦礼据 mid 查 OU 主体 | 确认锦礼福粒有既有查询链路 | 缺口：代码只证明「锦礼查询积分信息」的 mid 入参，不能证明该路径即「锦礼福粒」查询，也不能证明调用主体是卡中台还是礼品卡 |
| 锦礼领货码 BBC（CheckCardGCAServiceImpl/UserCardGCAServiceImpl） | 命中 | 锦礼领货码 BBC 场景需传授权 PIN 并调用礼品卡 | 佐证锦礼相关能力走礼品卡侧 | 无 |

## Core 知识（knowledge/core/）

| 读取入口 | 返回状态 | 查到什么 | 影响 | 缺口 |
|---|---|---|---|---|
| global.md 卡种表 | 命中 | 福粒系列 brandType=3/7/0/1/2 | 确认福粒是独立卡种档位 | 无 |
| shop-display.md QueryTypeEnum | 命中 | 福粒分页 queryType 4/-4，福粒结果映射独立计数/金额字段 | 确认福粒查询链路现状存在 | 无 |
| settlement.md | 命中 | 多卡扣减顺序由礼品卡系统决策，卡中台透传 | 佐证「卡中台只透传、不做决策」的一贯边界 | 无 |

## 产品口径（knowledge/product-facts/）

| 读取入口 | 返回状态 | 查到什么 | 影响 | 缺口 |
|---|---|---|---|---|
| settlement.md | 命中 | 「多卡扣减顺序由礼品卡系统决策，卡中台不做决策」[PM 口述] | 与本次「卡中台只透传地址给礼品卡」边界一致 | 无 |

## 检索缺口汇总

**关键缺口**：锦礼福粒的**调用归口**——是「卡中台直连锦礼」还是「礼品卡调锦礼、卡中台只透传礼品卡」。代码层查到的 `selectedMemberIdsForActivity` 只证明有 mid 入参，不能判定调用主体；**但 BRD 3.2 第 2 点原文已明确「礼品卡调锦礼传地址」**，属「输入有答案」，AI 初稿 v1 却写成「卡中台下传地址给锦礼」写反了。这是本次唯一的实质纠偏，被独立审核（review 第 1 轮）抓出，v2 修正。

**次要缺口**：支付决策/统一支付在本次链路中的位置（并行下传地址 or 上下游），BRD 未展开，已在终稿依赖表标「非阻塞澄清」，未阻塞交付。
