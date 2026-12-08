# PRD-2026-036 · 快递场域支持快递免首重兑换 — 调用方级兑换来源配置

> 当前阶段：**Phase 1 /extract 已产出，scope-filter 已完成并处置；extract-reviewer 未完成（2 次网关中断）**。
> 核心能力定义（PM 2026-11-25 当场确认的原话）：**按不同调用方配置不同的「积分扣减时的文案」和「扩展信息填写」**。

## 文件导航

| 文件 | 作用 | 阶段 |
|---|---|---|
| `extract/original-input.md` | 需求输入原话存档 + 范围边界判定 | Phase 1 |
| `extract/v1.md` | **需求提取全量快照**：架构定位 / 6 需求点 8 维 / 8 改动点 / gap 三档 / 三方问题清单 | Phase 1 |
| `extract/scope-filter-v1.md` | **scope-filter 职责边界独立判定**：3 项出界 + 4 项反向越界 + 1 条误引拦截，含处置状态 | Phase 1 |
| `extract/clist-review-v1.md` | ❌ **未生成**——extract-reviewer 两次网关中断，详见下方 | Phase 1 |
| `process/gap-evidence-v1.md` | **代码取证证据链**（五仓 commit，含类名行号；PRD 正文不得含这些） | Phase 1 |
| `process/decision-gate-log.md` | **自决闸台账**：17 条待确认逐条处置 + 伊藤必查 + 唯一问题问答实况与留痕 | Phase 1 |
| `process/events.jsonl` / `metrics.json` / `metrics.md` | 流程指标台账（`flow.py` 生成，事件是唯一来源） | 全程 |
| `deliver/final.md` | ⚠️ **v2 旧稿，不合规**，见下方说明 | — |
| `process/grounding-and-traceability.md` | v1/v2 旧稿的材料取证与会议对账（材料原文部分仍有效） | — |
| `process/validation-report.md` | v1→v2 的独立评审 21 条发现处置 + 工作区编号冲突留痕 | — |

## 范围

只覆盖 BRD §2.4-1）「快递场域支持快递免首重兑换」+ 本轮细化的「调用方级兑换来源配置」。BRD 其余方向（穿越验证→`PRD-2026-032`、券包后管、体验优化、洗衣 TOP5→`PRD-2026-033`、同城急送→`PRD-2026-034`、客服后台积分查询→`PRD-2026-035-kefu-point-query`、页面提效）均不在本稿。

## ⚠️ `deliver/final.md`（v2）为何不合规、不要直接拿去评审

v2 是**跳过 extract/draft 直接写的交付版**，违反两条项目硬规则：

1. **列了 17 条「待确认」却从没真弹过问题**。项目规则把「往产出物写待确认清单」定义为「沉默的问」，要逐条过自决闸，全流程只准留 1 个真问。
2. **交付版混入了「待复核线索 / 未经代码复核」标签**。`/deliver` 明令禁止这类残留，必须先坐实或回退。

现已按 `/extract` 重做，17 条压成：**7 条自决（代拍决策+依据+不对就改）+ 6 条被代码取证消灭 + 6 条转非阻塞（[研发]/🏗️/[业务]）+ 1 条真弹问**。

## 代码取证推翻了 v2 的四处判断（这是重做的最大价值）

| v2 写的 | 实时取证（五仓 commit 可复核） |
|---|---|
| 「变动原因」落点未知，可能要改京豆中台、构成跨团队依赖 | **字段全链路已存在、商城侧已在传**，账本流水「备注」列真实落库。被写死的只是值。**无需京豆中台改动** |
| 兑换资格要新建接口、归属待定 | **老架构已有现成对外预校验接口**（无副作用、入参匹配、返回带不可兑原因码）；会上「有没有现成接口」的前置条件答＝有 |
| 权益可用状态「由谁持有未知」 | 快递侧持有，**查询接口已在已引入依赖包里**，老架构连出入参对象都建好并引用了、只是没声明方法 |
| 30 天有效「只有 UI 文案一个来源」 | **真实机制**：30 天是全局硬编码常量；自动退回由快递侧发过期消息、本方消费后只退积分 |

**gap 三档结果：复用现有 ×3、配置/字段级可解 ×3、要改底层 ×0。** 主体改动集中在新架构单仓（两处取值 + 一份配置 + 三个字段透传）。

## 必须带去评审的三条硬信息

1. **RD-1（资损级）**：「权益到期未使用自动退回」只对**在 PLUS 店铺白名单内的店铺**生效，不在名单内直接跳过。快递场域若走新店铺标识未加白，到期自动退积分**静默失效**——积分扣了、权益过期、不退。
2. **配置的文案会直达 C 端**：该文案同时写入「备注」和「用户可见信息」，**直接出现在用户积分明细里**。必须是面向用户的业务语言，禁止渠道编码/系统名。
3. **方案约束**：文案落库只能用已验证落库的「备注」列，**不得依赖「扩展值」字段持久化**（该字段只在传输层，流水表无对应列，依赖它才会真的变成跨团队依赖）。

## 下一步（接手指引）

```
Phase 1  ✅ extract/v1.md 已产出（含 scope-filter 处置后的修订）
         ✅ scope-filter 职责过滤已完成
         ❌ extract-reviewer 五维审核未完成 ← 新会话第一件事就跑它
Phase 2  ⬜ /draft：sep-prd-writer 写 draft/v1.md + v1.reasoning.md
              → sep-prd-reviewer 独立判 L0/L1/L2（context:fork），收敛至 >= L1
Phase 3  ⬜ /deliver：裁剪出零不确定性残留的 final.md（覆盖 v2 旧稿）
              → sep-language-compliance + sep-completeness-checker 两维验证
              → pandoc 导出 final.docx 并校验嵌图数
```

接手时先读 `extract/v1.md` + `process/decision-gate-log.md`，即可无损继续。
**唯一问题名额已用掉**，draft/deliver 阶段的 `[产品]` 一律转「代拍 + 列出」，不得再弹问。

## ⚠️ extract-reviewer 未完成（新会话第一件事）

两次尝试都因网关错误终止（已记两条 `review-failed` 到 `process/events.jsonl`，3 轮上限还剩 1 轮）。阶段1 独立判定据 agent 回报已做完但**未落盘**，所以：

- **不得声称「清单审核通过」**，也不得用主流程自检或用户接受冒充独立审核（skill 明令）
- 新会话重跑时必须派 **context:fork 独立 agent**，不能主流程自己审自己

重跑要点（省得重新摸索）：
1. 技能定义：`domains/finance/skills/sep-extract-reviewer/SKILL.md`，三阶段隔离是命根子——阶段1 只读 `extract/v1.md` 并**先落盘**独立判定，阶段2 才读 `process/` 下的依据做对照
2. 报告必须带防伪造元数据块，否则 `flow.py` 判无效：
   ```
   <!-- sep-review: {"covered":["D1","D2","D3","D4","D5"],"target_sha256":"<extract/v1.md 的 sha256>","status":"complete","context":"independent","reviewer_call_id":"<唯一串>","level":"<L0|L1|L2>"} -->
   ```
   当前值（2026-11-25 处置后）：`b0600f171f923fcf2812f72904970eebb1a4d92b6bdc596edb840232418c12eb`。若又改过文件，用 `shasum -a 256 extract/v1.md` 重算
3. 正文必须出现五个字面小节：`阶段1`、`阶段2`、`阶段3`、`Findings`、`Summary`
4. 重点让它独立判两件事：① scope-filter 发现的「过期退积分无承接方」是否成立（主流程已复核成立并补了 CH-9）② `extract/v1.md` 里**还有没有同类问题**——即「识别出风险但只放观察位、无交付动作承接」的条目。这类比单纯漏需求更危险，因为看起来已经写到了

## 已被拦截的一条错误（留给后续参考）

scope-filter 提出「京东寄件在商品类型表标『需支付=是』」，主流程复核发现是**跨表误引**：第 210 行那张 5 列表只含实物/券/自营，寄件在第 77 行另一张没有「需支付」列的 4 列表里。该条未采纳，详见 `extract/scope-filter-v1.md` §八。

> 结论：独立审核 agent 的发现同样要复核。本次 scope-filter 7 条实质发现中 6 条成立且价值很高，1 条误引已拦截。


## 本机运行提示

```bash
# node skill（JoySpace / 慧记）必须加这个，否则 TLS 校验失败
export NODE_OPTIONS="--use-bundled-ca"
```
工具链已验证可用：`codegraph`、`pandoc 3.9`、`flow.py`、`query-cards.sh`、`validate-prd-write.sh`。
`mmdc` 已装但缺 puppeteer 无法出图；流程图改用 mermaid 解析器验语法（带变异测试）。
