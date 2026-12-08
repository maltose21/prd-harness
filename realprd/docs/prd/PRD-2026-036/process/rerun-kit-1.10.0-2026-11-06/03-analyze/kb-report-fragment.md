历史Read有278次、76个文件：48个知识/规则/模板文件，28个代码上下文文件；另有7个仅自报检索的代码文件，单列不混算。知识帮助定位旧链路、既有原则及新旧口径缺口，但没有补齐新系统契约或完整独立审核。

文件路径以realprd项目根目录解析。下面各选7项明确结果，不把14项小结当完整文件量；全部83项查询记录保留在文末折叠证据及阶段分表。

### 知识、规则与模板查询

| 要回答什么问题 | 怎么找到/证据机制 | 检索词 | 文件全名 | 文件内定位 | 查到什么 | 采用/作用 | 缺口 |
|---|---|---|---|---|---|---|---|
| 哪些已有原则无需再问PM | 实际Read调用留痕；导航过程以历史归档为补充 | 未留痕 | knowledge/product-prd-framework/PM_AGENT.md | 历史自报：1–26；恢复归档自报全文件通读（已有产品原则） | 归档引用完整返回与切换不保留旧逻辑原则 | 草稿§8显式引用原则1、5、9，阅读稿承接返回和迁移边界 | 不是本轮真人确认或独立审核通过 |
| 异常和透传是否已有确认原则 | 实际Read调用留痕；导航过程以历史归档为补充 | 未留痕 | knowledge/domain/learned-rules.md | 历史自报：1–152；恢复归档自报全文件通读（已有确认规则） | 归档引用LR-001/002并留旧失败转空差异 | 草稿§6、§8和阅读稿保留说明；未做业务测试 | 已有规则引用不是本轮确认；差异未证明已修复 |
| 从哪里找到月卡现状及判断卡 | 实际Read调用留痕；导航过程以历史归档为补充 | 月卡\|meal-card\|recommendation\|settlement | knowledge/_index/cards.json | 历史自报：初次自报1–291；恢复批次Read 1–100并全文关键词检索，不等于全文Read | 自报索引命中月卡判断卡及Core | 导航后继续下钻；恢复批次片段Read加全文件检索 | 全文检索不等于全文Read |
| 已有月卡判断卡是否覆盖本次信息 | 实际Read调用留痕；导航过程以历史归档为补充 | 未留痕 | knowledge/judgment-cards/monthly-card-multi-unit.md | 历史自报：1–56；恢复归档自报全文件通读（判断卡范围核对） | 归档明确不覆盖这次迁移与四项信息 | 未直接用作能力答案，继续查现状和代码 | 该卡不覆盖不等于全部知识库无答案 |
| 旧月卡查询与四项新增信息有哪些现状证据 | 实际Read调用留痕；导航过程以历史归档为补充 | 未留痕 | knowledge/core/meal-card.md | 历史自报：9–95、186–440 | 归档保留旧身份、有效期、预计省与新口径未证同义缺口 | 草稿§3.1、§8显式引用饭卡域 | 未验证旧扩展全量或新系统按原入参供数能力 |
| 购物车推荐现状与本次查询如何关联 | 实际Read调用留痕；导航过程以历史归档为补充 | 未留痕 | knowledge/core/recommendation.md | 历史自报：初次6–19、175–186、224–246；恢复6–34、77–86、175–246 | 历史自报读取推荐域场景和查询片段 | 与月卡策略及入口共同用于定位；单节采用未绑定 | 普通和分组入口不能仅凭购物车场景直接混同 |
| 结算月卡查询有哪些已有边界 | 实际Read调用留痕；导航过程以历史归档为补充 | 未留痕 | knowledge/core/settlement.md | 历史自报：9–87、266–283 | 历史读取结算域片段 | 用于场景与本期范围核查；单节采用未绑定 | 没有生产配置或调用日志核验 |

### 本地代码核查

| 要回答什么问题 | 怎么找到/证据机制 | 检索词 | 文件全名 | 文件内定位 | 查到什么 | 采用/作用 | 缺口 |
|---|---|---|---|---|---|---|---|
| 月卡策略接哪一层 | 实际Read调用留痕；导航过程以历史归档为补充 | 未留痕 | knowledge/code-context/virtual-card-sdk/virtual-card-sdk-service/src/main/java/com/jd/trade/card/integrate/service/strategy/shopcard/QueryMonthlyCardRechargeInfoStrategy.java | 历史自报：1–201 | 归档记录策略到服务封装及失败/无数据转空 | 草稿§8显式引用旧片段，差异在§6留作对接 | 本地快照不是生产行为，本轮不重读源码 |
| 月卡规则桥接接口叫什么 | 实际Read调用留痕；导航过程以历史归档为补充 | 未留痕 | knowledge/code-context/virtual-card-sdk/virtual-card-sdk-rpc/src/main/java/com/jd/trade/card/rpc/service/IMealCardSoaService.java | 历史自报：1–34 | 归档记录月卡规则查询桥接声明 | 作为历史来源链路定位依据 | 新系统服务与契约未验证 |
| 旧来源调用与异常结果如何封装 | 实际Read调用留痕；导航过程以历史归档为补充 | 未留痕 | knowledge/code-context/virtual-card-sdk/virtual-card-sdk-rpc/src/main/java/com/jd/trade/card/rpc/service/impl/MealCardServiceRpcImpl.java | 历史自报：1–114 | 归档记录旧饭卡服务调用、请求补充与成功空结果可能性 | 草稿§8引用错误转空片段；后续接口核对承接 | 没有线上或新系统验证 |
| 旧字段怎样转换返回 | 实际Read调用留痕；导航过程以历史归档为补充 | 未留痕 | knowledge/code-context/virtual-card-sdk/virtual-card-sdk-rpc/src/main/java/com/jd/trade/card/rpc/convert/CardConvertUtil.java | 历史自报：109–188 | 归档对照转换片段并保留新旧口径缺口 | 与规则和金额结构共同用于旧结果对照 | 局部转换不证明扩展全量内容或新系统能力 |
| 普通推荐入口如何选择策略 | 实际Read调用留痕；导航过程以历史归档为补充 | 未留痕 | knowledge/code-context/virtual-card-sdk/virtual-card-sdk-service/src/main/java/com/jd/trade/card/integrate/service/api/RecommendRechargeInfoService.java | 历史自报：1–116 | 归档列推荐入口和场景枚举 | 用于初次现状与后续接口定位 | 不证明所有购物车现网路由 |
| 场景码怎样关联推荐入口 | 实际Read调用留痕；导航过程以历史归档为补充 | 未留痕 | knowledge/code-context/virtual-card-sdk/virtual-card-sdk-export/src/main/java/com/jd/trade/card/export/integrate/enums/ExportRecommendRechargeBizSceneEnum.java | 历史自报：19–51 | 归档读取枚举，后续区分普通和分组入口 | 用于历史场景与入口定位 | 无DUCC或生产调用日志 |
| 对外查询服务有哪些相关方法 | 实际Read调用留痕；导航过程以历史归档为补充 | 未留痕 | knowledge/code-context/virtual-card-sdk/virtual-card-sdk-export/src/main/java/com/jd/trade/card/export/integrate/service/VirtualCardQueryService.java | Read请求：起点1/最多180行、起点1/最多2000行；未据此认定实返全文 | 历史后续说明列普通与分组推荐方法 | 影响后续接口说明，未回写正式终稿 | 本轮按历史说明重建，不重查代码 |

索引和判断卡确实帮助导航，已有原则被草稿引用；新系统契约、生产调用及正式独审仍有缺口。

检索词未留痕涉及79个分表行；不回溯编造。源码快照和自报都不能替代生产验证。
