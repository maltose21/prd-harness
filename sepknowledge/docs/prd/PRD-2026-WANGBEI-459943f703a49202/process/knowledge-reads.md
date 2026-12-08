# 本轮知识与源码读取台账

本轮不使用memory或历史生成产物。先前在同一任务已完成的loader结果复用，不重复读取相同版本/范围。知识版本以2026-10-28当前项目为准。

## 必读规则与方法

已完整读取当前项目CLAUDE.md；sep-knowledge-loader、architecture-mapper、extract/draft/deliver-pipeline、extract-reviewer、prd-writer、scope-filter、question-router、prd-metrics技能及flow-runtime；交付模板已读。独立loader已完成小型必读system-overview、learned-rules、product-scope、glossary、constitution、business-rules、requirement-type/analysis-spines、factor-index、gap-judgment、requirements-dimensions及最新prd-standard/流程/Writer/Reviewer清单。loader详细回报来自本轮独立调用ad872e32c81d2d563，不是历史结果。

## 来源与新鲜度

- 会议转写：read-joymeeting analysis_routing，ID 459943f703a49202，304行完整，标题/时间由详情补证；会议时间2026-09-23。
- 会议详情：同技能读取，含1个上游JoySpace PRD附件。
- 上游附件正文：read-joyspace读取pages/9MS8HP65Q4Q3OC4CDIfe，完整正文；3张截图链接下载均返回未知错误JSON，未识别图片，不以截图内容为证据。
- 过期代码/架构/模块KB仅作线索。当前模块为商品查询，不把标题“抵钱”套成京豆抵扣规则平台。
- 当前代码读/索引查询在本轮发生；未读取origin/release/commit，子任务git跨仓受worktree限制，不绕过，不宣称线上版本已验证。

## 主流程实际源码范围

基准目录：/Users/cuizhaoming1/jd-repos。均为本地工作区源码，ref/commit未取证。

| 路径（相对基准） | 已读范围 | 用途 |
|---|---|---|
| jd-sep/jd-sep-domain/src/main/java/com/jd/sep/domain/dto/activityWare/ExchangeRestrictionDTO.java | 1–32全文 | 现有全部5字段与长度/分隔/策略 |
| jd-sep/jd-sep-domain/src/main/java/com/jd/sep/domain/enums/ExchangeRestrictionTypeEnum.java | 1–36全文 | 完整类别枚举 |
| fin-point-mall/fin-pointmall-domain/src/main/java/com/jd/fin/pointmall/domain/exchange/param/ExchangeRestrictionDTO.java | 1–32全文 | 新架构同模型对照 |
| fin-point-mall/fin-pointmall-domain/src/main/java/com/jd/fin/pointmall/domain/exchange/checkhandler/submit/impl/UserCheckHandler.java | 100–151 | 现有开启、校验异常不放行、正反策略、文案拼装 |
| jd-sep/jd-sep-api/src/main/java/com/jd/sep/api/result/po/ActivityWare.java | 1–340；rg人群/扩展/开关关键词 | 当前返回字段声明全集，非配置已经下发 |
| jd-sep/jd-sep-api/src/main/java/com/jd/sep/api/result/QueryActivityWareResult.java | 1–40全文 | 列表返回承载 |
| jd-sep/jd-sep-web-soa/src/main/java/com/jd/sep/soa/api/SepShopActivityWareServiceImpl.java | 1–170 | 商家后台查询入口定位，非认定为商超真实调用 |
| jd-sep/jd-sep-web-soa/src/main/java/com/jd/sep/soa/api/handler/api/QueryActivityWareByActivityTimeHandler.java | 1–780全文 | 多分支、缓存/数据库分页、返回映射与商品不变项 |
| jd-sep/jd-sep-web-soa/src/main/java/com/jd/sep/soa/api/handler/api/QueryActivityWareByActivityIdHandler.java | 1–88全文 | 兄弟入口10条分页，不误承诺所有商品全取 |
| jd-sep/jd-sep-web-soa/src/main/java/com/jd/sep/soa/api/handler/shop/utilService/ShopHandlerUtilService.java | 2370–2454 | 现有兑换限制参数校验位置 |

## codegraph

已对两仓真实执行 `codegraph query ExchangeRestrictionDTO --path <repo> --limit 10 --json`，输出分别保留在codegraph-jd-sep.json与codegraph-fin-point-mall.json。只证明当前索引与源码线索，不等于release或线上路由已核验。

## 采集边界

真人消息没有可用稳定原始ID，未伪造真人计数；工具自动重试/Tool loaded/系统通知不计真人交互。原生usage缺失，不估算token或成本。用户未接受内容，未有产研评审通过证据。
