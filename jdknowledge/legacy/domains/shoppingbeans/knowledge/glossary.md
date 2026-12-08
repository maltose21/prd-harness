# 京豆shoppingbeans域术语表

> 基于 admin.shoppingbeans.jd.local（购物返豆，三应用同仓）代码分析提取，收录本域代码级黑话/魔法值/编码术语，供 PRD 内部验证与消歧。业务定义用中文说人话，但保留代码字段名/枚举值——这正是黑话表的价值。技术信息仅供内部验证，不出现在 PRD 正文。

| 业务术语（含代码字段名） | 业务定义 | 易混淆点/来源 |
|--------------------------|---------|---------------|
| sendPay 第1023位（`sendPayMap.get("1023")=="1"`） | 订单 sendPay 是一长串 0/1 位图，按"位号:值"读取。第 **1023 位=1** 表示该订单存在售后服务单（退款单），状态可能进行中或已完成；返豆计算校验订单是否退款时用它判定，不满足则不处理。 | **1024 不是 sendPay 位**，是租户号 tenantId（见下条）。BR-018 用到 1023 [代码验证 `OrderTaskWorkServiceImpl.checkOrderRefund`] |
| tenantId=1024 / buId=301 | 购物返豆固定**租户号 tenantId=1024**、**业务线 buId/site=301**（主站/中国区，`BU.getBU(301).locale=zh_CN`）。退款查询、京享值查询、发豆消息里的站点标识都用这两个常量。 | 301 既做京享值查询服务号又做退款查询 BU_ID；与 sendPay 位图无关 [代码验证 `RefundQueryServiceImpl`(TENANT_ID=1024/BU_ID=301)、`JoyvScoreServiceImpl`] |
| 京享值服务号 301（`getScore(pin,buId)`/`getDays(pin,buId)` 的 buId） | 查询用户京享值（getScore）/手动领取天数（getDays）时必传的业务线枚举魔法参数，固定传 301，内部 `BU.getBU(301)` 映射到主站 BU。京享值默认值 200（XmlConfig）。 | 手动领取切量按京享值查天数决定发豆 [代码验证 `JoyvScoreService`、`OrderTaskWorkServiceImpl:756`] |
| CORNUCOPIA_REPETITION=99（`EMqStatus`） | 退货京豆处理状态枚举值 **99「聚宝盆已处理」**：表示该退款已被聚宝盆（退款中台/逆向）处理过，购物返豆侧**不再走逆向扣豆流程**，任务置此状态并跳过。 | 同枚举 99 排在 1/2 之前、**非按数值递增**：-1=不处理、0=未处理、99=聚宝盆已处理、1=已处理、2=处理中。聚宝盆=退款中台黑话 [代码验证 `EMqStatus`、`RefundTaskWorkServiceImpl:344`] |
| `RETURN__REPEAT_ORDER_ID_<订单号>`（JIMDB key） | **人工止扣标记键**。退款 worker 处理每单前先用 `jimdbService.get("RETURN__REPEAT_ORDER_ID_"+orderId)` 查此 key，命中（值==订单号）则把任务置 CORNUCOPIA_REPETITION(99) 跳过，屏蔽重复扣豆的订单。属人工干预：排查几天无问题后删除重复订单。 | 手工运维止血手段，非常规状态机 [代码验证 `RefundTaskWorkServiceImpl.handleTask:342`] |
| `userMark`/`flagInfo`.substring(16,19) 身份码 | 用户身份标识串（plusUserFlag/flagInfo，一长串数字）第 **17-19 位**（0 基下标 16-18）：**201=PLUS 正式会员**。手动领取切量路径下 **101 也判定为 PLUS**（`"201".equals || "101".equals`）。校园身份另看第 43 位(1或3)/第 58 位(1或2)。 | 种子"201自动到账/101手动切量"的**自动/手动到账语义无法从代码坐实**[待确认:业务]；代码确凿只有：201=PLUS正式会员为准，101 仅在手动领取分支同判为 PLUS [代码验证 `UserFlagUtils.isPlus`、`OrderTaskWorkServiceImpl:743`] |
| `autoCollectToken == Math.abs(date.hashCode())` | **自动领取任务的人工总开关（按天）**。定时任务每天算当天日期串（"yyyy-MM-dd"）的 hash，配置项 autoCollectToken 必须等于当天 hash 才放行整个任务，否则直接 SUCCESS 跳过。相当于运维每天手填当日 hash 才启用。 | 用日期 hash 当"密码"做人工启停，非业务开关 [代码验证 `ManualNotCollectAutoCollectTaskServiceImpl:61-67`、`XmlConfig.autoCollectToken`] |
| `EJbeansType` 数值编码（非连续） | 大盘返京豆送豆类型枚举：NORMAL=0(普通,含PLUS)、CAMPUS=1(校园)、MERGE=2(合并)、BASE=3(大盘基础)、PLUS=4、SUPPLEMENT=5(补发)、ADDI=6(大盘额外)、GREEN=8(青绿)、INVOICE_CONSUME=9(普票改增-扣豆)、MULTIPLE_REBATE=18(京豆多倍返)。跳过 7、10-17。 | 与 ESendBeanType **并存且 value 须一一对应**，代码注释明确"以后都用 ESendBeanType，别再用 EJbeansType"；18 之所以用 18 由 ESendBeanType 决定 [代码验证 `EJbeansType`] |
| `ESendBeanType.NON_SPECIFIC=-1` | 送豆形式枚举的"非特定"值，用于**退款扣豆/大盘退款等非定向送豆**场景，写入 `acf_order_sku_account.send_bean_type` 字段。 | ESendBeanType 是 EJbeansType 的超集：另含青绿细分(拍拍11/3C换新12/商标13/美妆19)、茅台10、酒水14、减碳15、plus积分16、黔货出山17。-1 专表无特定送豆类型 [代码验证 `ESendBeanType`、`RefundTaskWorkServiceImpl:514`] |
| 大盘返豆构成（`base_num`/`addi_num`/`ext_num`） | 一笔订单返豆按大盘拆：基础返豆（BASE=3）+ 额外返豆（ADDI=6），合计写 ext_num；多倍返（MULTIPLE_REBATE=18）单独走 PLUS 逻辑插独立任务。 | "大盘"=平台侧统一返豆盘子（区别于活动/商家返豆）[代码验证 `OrderTaskWorkServiceImpl`、send_account_detail] |

<!-- 新增术语追加在表格末尾 -->
