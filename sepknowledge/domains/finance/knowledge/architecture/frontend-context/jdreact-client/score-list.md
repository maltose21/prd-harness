# C端 · 积分明细（我的积分 / ScoreList）页面信息架构

> 2026-07-15 建立 · 来源三角验证：
> ① 真实渲染截图 `docs/prototypes/real-client/06-积分明细.png`（证页面存在）
> ② 组件源码 `~/jd-repos/jdreact-jsbundle-JDReactSEP/jsbundles/JDReactSEP/pages/ScoreList/`（index.js + components/ScoreComp.js）（证字段/区块/交互）
> ③ functionId（证接口调用，见文末关联表）
> 用业务语言描述"用户看到什么、能点什么、跳哪"，不写 RN 组件名（延续核心原则 #2）。
> 归属：C端（用户侧）= jd-sep web-client（BFF），页面为 jdreact-JDReactSEP（React Native/JDReact）[arch:jd-sep]
> 成功契约：`res.success === true && res.errorCode === 1000`

---

## 页面定位

用户在京东 APP 内查看自己**积分账户余额和收支明细**的页面。入口标题为"我的{积分名称}"（积分名称按租户动态取，如"京豆""汪贝"等，缺省"积分"）。核心回答用户两个问题：我还有多少可用、最近怎么进出的。

多租户适配点（代码事实）：
- 积分名称、余额、7天内过期数均按当前租户（businessType 或 businessGroup+outerBusinessType，华冠场景带 cardNo 卡号）查询，非写死"积分"。
- 伊藤租户（businessGroup=2025）特殊处理：只保留"可用明细"单 Tab，隐藏"7天内过期"能力，另在明细区顶部提示"年底过期"文案。[from:前端代码 specialHandleTabs / getExpireScoreList]

---

## 移动端信息架构（375 宽，自上而下）

### 顶部 — 积分概览区（红色渐变头图）

| 元素 | 内容 | 数据来源 | 交互 |
|------|------|---------|------|
| 页面标题 | "我的{积分名称}" 居中 | 积分名称查询 | — |
| 规则入口 | 右上角"{积分名称}规则"（图标+文字）| 静态 | 点击 → 跳「活动规则/商城规则」页（见 rule-info.md），按切量开关走新版链接或旧版路由 |
| 当前可用 | 大号数字 + "当前可用" | 积分名称/余额查询 | — |
| 分隔线 + 7天内过期 | 大号数字 + "7天内过期" | 7天内过期明细查询（totalScore）| 伊藤租户隐藏此列与分隔线 |

> 截图 06 中两个数字均为 0（当前可用 0 / 7天内过期 0），头图为京东红渐变，右上角显示"积分规则"入口——与源码一致。

### Tab 切换区（白色圆角卡片）

| Tab | type | 说明 |
|-----|------|------|
| 可用明细 | 1 | 默认选中，收支流水 |
| 7天内过期明细 | 3 | 即将过期积分列表；伊藤租户无此 Tab |

> 冻结明细（type=2）已在代码中下线（注释保留），当前不展示。[from:前端代码 scoreTabs 注释]

### 主体 — 明细列表区（白色卡片）

**「可用明细」Tab：**
- 顶部筛选：全部 / 获取 / 消耗 三个筛选项（对应查询入参 detailType = 0/1/2），单选切换即重新拉列表。
- 列表项（每条流水）：
  - 左侧：摘要说明（remark）+ 发生时间（operateTime）
  - 右侧：变动积分数——获取为正数（"+"、红色），消耗为负数（灰色）
- 分页：下拉触底加载更多；用返回条数是否等于每页 20 条判断是否还有下一页（适配部分租户不返回总数）。底部提示"加载中"/"这是我们的底线"。

**「7天内过期明细」Tab：**
- 列表项：左侧"{到期时间} 到期"，右侧过期积分数（expirePoints）。
- 底部固定提示"仅展示近7天明细数据"，不分页。

**空态：** 京东狗礼盒图 + "暂无记录"（截图 06 即此态，用户无任何流水）。

### 伊藤专属提示

单 Tab 场景下、且有年底过期积分时，明细区顶部横条提示："您将有 {X}{积分名称} 在年底过期"。[from:前端代码 ScoreComp showExpire]

---

## 后端能力关联表（用户操作 × 后端能力 × functionId × 落点）

> C端接口经 web-client BFF 网关（京兑版 `api.m.jd.com/api`、兑鸥版 `api-sep.duiou.com.cn/api`），按 body 内 functionId 区分。落点均为 jd-sep web-soa 侧对应 provider。[from:前端代码 service/index.js getApiUrl]

| 用户操作 / 场景 | 后端能力 | functionId | 前端方法 | 落点 |
|----------------|---------|-----------|---------|------|
| 进页面取积分名称+当前可用余额 | 积分账户查询 | `SEP_USER_SCORE_NAME_QUERY` | getScoreInfo（querySocreInfo）| web-client BFF → web-soa；余额真相在积分中台（京豆租户→京豆账本，非京豆租户→各会员积分系统，见 cross-calls §1/§7）|
| 进页面取"7天内过期"汇总+明细 | 过期积分明细查询 | `SEP_USER_EXPIRE_SCORE_DETAIL_QUERY` | queryExpireScoreList | web-client BFF → web-soa |
| 「可用明细」列表 + 全部/获取/消耗筛选 + 分页 | 积分收支明细查询 | `SEP_USER_SCORE_DETAIL_QUERY` | queryScoreList（ScoreComp）| web-client BFF → web-soa |
| 进页面判规则入口新老版切量 | 页面切量开关 | `SEP_PAGE_RATIO` | queryPageRatio | web-client BFF → web-soa |
| 判是否伊藤租户（决定 Tab 精简）| 业务信息查询 | `SEP_GET_BUSINESS_INFO` | getBusinessType | web-client BFF → web-soa |
| 点"{积分名称}规则" | 跳转「活动规则」页 | — （前端路由/切量链接）| viewRule | 见 rule-info.md（该页用 `SEP_SCORE_RULE`）|

⚠️[待补] 各 functionId 在 web-soa 侧对应 JSF provider 方法名，可用 codegraph 在 jd-sep 仓核实（非本档案必需）。
⚠️ 冻结明细 `SEP_USER_QUERY_FROZEN_SCORE_DETAIL` 已随冻结积分下线，代码中注释停用，不再调用。
