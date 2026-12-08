# Gap 证据 — 当前代码索引与本地源码

核验日期：2026-10-28。资料仅本次会议及其上游业务附件；不使用历史本地PRD或memory。

## 证据边界

子任务因 worktree 限制无法执行跨仓 git。未绕过该限制，未获取 origin/release 或提交号。主流程使用被允许的源码 Read/rg 与两仓 codegraph query 核验当前本地事实：`codegraph-jd-sep.json`、`codegraph-fin-point-mall.json` 已保留真实输出。以下不是现网发版承诺；调用方具体使用入口仍需联调确认。不以过期KB替代本次代码证据。

## GE-1 已有配置字段（完整清单）

- jd-sep: `/Users/cuizhaoming1/jd-repos/jd-sep/jd-sep-domain/src/main/java/com/jd/sep/domain/dto/activityWare/ExchangeRestrictionDTO.java:8-31`
- fin-point-mall: `/Users/cuizhaoming1/jd-repos/fin-point-mall/fin-pointmall-domain/src/main/java/com/jd/fin/pointmall/domain/exchange/param/ExchangeRestrictionDTO.java:8-31`
- 完整字段：exchangeRestrictionType、crowdPackageIds、crowdPolicyType、nonExchangeTitle、nonExchangeDesc。
- 包ID多个以英文逗号分隔；标题最长20、描述最长40。字段是现有配置，本次不新增配置模型。

## GE-2 完整限制类别与策略

- jd-sep: `/Users/cuizhaoming1/jd-repos/jd-sep/jd-sep-domain/src/main/java/com/jd/sep/domain/enums/ExchangeRestrictionTypeEnum.java:7-9`：CROWD_PACKAGE、BLACK_WHITE_LIST，后者标预留。
- GE-1注释给完整人群策略：ENABLE包内可兑、DISABLE包内不可兑。
- fin-point-mall当前资格执行：`/Users/cuizhaoming1/jd-repos/fin-point-mall/fin-pointmall-domain/src/main/java/com/jd/fin/pointmall/domain/exchange/checkhandler/submit/impl/UserCheckHandler.java:112-150`，开启标记/总开关、配置读取、split comma、人群校验失败不放行、双向策略及标题描述拼装。
- 不能把仅返回包ID或仅返回类别视为完整返回：前台还需要包内可兑/不可兑的方向。

## GE-3 当前公共查询模型缺人群配置字段

- `/Users/cuizhaoming1/jd-repos/jd-sep/jd-sep-api/src/main/java/com/jd/sep/api/result/po/ActivityWare.java:12-325`：完整字段声明段未含上述5字段/限制开启标记；`wareExtMap`仅是个性化商品扩展容器，不能据存在该容器就声称配置已下发。
- `/Users/cuizhaoming1/jd-repos/jd-sep/jd-sep-api/src/main/java/com/jd/sep/api/result/QueryActivityWareResult.java:11-39`：列表承载上述对象与总数。
- 相关列表入口：`/Users/cuizhaoming1/jd-repos/jd-sep/jd-sep-web-soa/src/main/java/com/jd/sep/soa/api/handler/api/QueryActivityWareByActivityTimeHandler.java:104-147`、`201-319`、`619-735`；公共模型缺字段，现有拷贝不会自动完成本次五字段返回。
- 按活动ID查询：`.../QueryActivityWareByActivityIdHandler.java:40-56`、`60-69`，有分页与10条限制；它不是据会议可认定的商超实际入口。

## GE-4 分页与缓存：不承诺全量

- 按时间查列表入口当前业务分支有PaaS查询与缓存/数据库两条路径；缓存取全体后仍按请求分页，见GE-3的104-147、201-319；数据库也分页。
- 改造需让实际使用查询分支同样补字段；保留原商品顺序、分页、数量与库存来源，不改为“一次返回所有商品”。
- 商超实际函数和线上路由未提供，列研发联调事项，不伪造接口名，不将一个候选入口等同当前调用。

## GE-5 本期性质与影响范围

- R1：配置/字段级改造。现有模型/策略已具备，只补本方查询输出；不新增人群判断服务、标签配置或数据模型，因此不走design。
- R2：现有开通能力的复用，以会议00:24:41–00:25:39为授权来源；目标店铺116901由上游PRD给出，开通状态待业务/研发确认，不宣称已开通。
- R3：复用现有兑换资格校验；本期不改扣减、库存、订单、积分、退款或伊藤外部库存链路。回归验收需确认开启的限制继续生效，不能前台展示成功就跳过兑换校验。

## 尚需独立核验

- gap对抗与清单Reviewer尚未返回，当前结论仅为主流程判定。
- 附件3张图片下载返回JSON错误，未取得有效图片；正文、转写已完整取得，不把图片当已读证据。
