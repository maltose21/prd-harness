# C端 · 活动规则 / 商城规则（RuleInfo）页面信息架构

> 2026-07-15 建立 · 来源三角验证：
> ① 真实渲染截图 `docs/prototypes/real-client/09-活动规则.png`（证页面存在；截图渲染出白色卡片但内容为"[object Object]"，见下方说明）
> ② 组件源码 `~/jd-repos/jdreact-jsbundle-JDReactSEP/jsbundles/JDReactSEP/pages/RuleInfo/index.js`（证字段/区块/交互）
> ③ functionId（证接口调用，见文末关联表）
> 用业务语言描述"用户看到什么、能点什么、跳哪"，不写 RN 组件名（延续核心原则 #2）。
> 归属：C端（用户侧）= jd-sep web-client（BFF），页面为 jdreact-JDReactSEP（React Native/JDReact）[arch:jd-sep]
> 成功契约：`res.success === true`（本页仅按 success 取 data，未显式校验 errorCode）

---

## 页面定位

用户查看**当前积分商城/积分体系规则说明**的纯展示页（标题"商城规则"）。内容为运营在后台配置的富文本规则（积分获取/消耗/过期/兑换等说明），前端只负责渲染，不含任何用户可编辑输入。

入口：从「积分明细」页右上角"{积分名称}规则"进入（见 score-list.md），进入时带 scorePrivateId（积分体系私有 ID）+ businessType。

---

## 移动端信息架构（375 宽）

### 主体 — 规则内容区（灰底 + 白色圆角卡片）

单一内容区，两种状态：

| 状态 | 触发条件 | 展示 |
|------|---------|------|
| 有规则 | 接口返回 success 且 data 有内容 | 白色圆角卡片，内部渲染规则富文本（web 端按 HTML 富文本渲染，原生端按纯文本）|
| 空规则 | 无 scorePrivateId / 接口无内容 | 居中空列表图 + 灰字"商城尚未公布规则~" |

> **进页面前置判断**：若未传 scorePrivateId（或为字符串 'null'），直接不请求接口，停留空态。[from:前端代码 componentDidMount 早退]

### 关于截图 09 显示"[object Object]"

截图卡片内显示 `[object Object]` 而非规则文本——这是**渲染快照时 data 为对象、被强转为字符串**的表现，说明：
- 页面结构（灰底 + 白色圆角卡片）真实存在且渲染正常 [已确认]。
- 规则正文内容为后端动态富文本，随租户/积分体系不同，不是本页写死文案 [已确认]。
- ⚠️ 该截图未拿到真实规则文本样例，规则正文的具体字段结构标 ⚠️[待补]（需真实 scorePrivateId 场景截图或接口样例补齐）。

---

## 后端能力关联表（用户操作 × 后端能力 × functionId × 落点）

> C端接口经 web-client BFF 网关（京兑版 `api.m.jd.com/api`、兑鸥版 `api-sep.duiou.com.cn/api`），按 body 内 functionId 区分。落点为 jd-sep web-soa 侧对应 provider。[from:前端代码 service/index.js]

| 用户操作 / 场景 | 后端能力 | functionId | 前端方法 | 落点 |
|----------------|---------|-----------|---------|------|
| 进页面拉规则正文（带 scorePrivateId + businessType）| 积分/商城规则查询 | `SEP_SCORE_RULE` | getScoreRule | web-client BFF → web-soa 规则配置（运营后台配置的规则内容）|

> 本页为纯展示页，无写操作、无跳转、无用户输入。唯一副作用是页面埋点上报（PAGE_ID.ruleInfo）。
> ⚠️ 注意与「新版规则」区分：积分明细页规则入口有切量开关（`SEP_PAGE_RATIO` 返回 RuleInfo 开关），命中新版时不进本页而是跳新版 H5 链接（`newVersionUrl/RuleInfo`）；未命中才进本 RuleInfo 页。[from:前端代码 ScoreList/index.js viewRule]
⚠️[待补] `SEP_SCORE_RULE` 在 web-soa 侧对应 JSF provider 方法名，可用 codegraph 在 jd-sep 仓核实。
