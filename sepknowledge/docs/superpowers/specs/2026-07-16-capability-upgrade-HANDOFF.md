# 能力全景关联升级 — 交接文档（给新会话冷启动用）

> 2026-07-16 · 主线任务进行中，本文件自包含，新会话读完即可接手。

## 一句话目标

把知识库从"前端一块、后端一块"升级成**每条能力一条贯通线**（man 配置→shop 设置→C 端使用→接口→后端），让 PRD 生成器顺线定位"改哪端/哪页/哪接口/哪段后端/新增还是复用/有何风险"。

## 必读文件（按顺序）

1. 本文件
2. `~/.claude/plans/stateless-mapping-orbit.md` — 完整 plan（Phase A/B/C/D）
3. `docs/superpowers/specs/2026-07-15-capability-line-linking-design.md` — 设计定型（薄链接+join图）
4. `domains/finance/knowledge/architecture/capability-graph.yaml` — 核心产物，**先读文件头 ★指针规则**
5. memory：`sepknowledge-capability-graph-upgrade`（指针规则/校验）+ `sepknowledge-man-fe-rendering`（渲染方法）

## 已完成（3 个 commit：9756e14 / f614534 / 5164a8f）

- **粒度决策**：四视角(产品/研发/测试/架构)对抗 + 真实限购需求实战，定下**两段式指针** = 真锚(`##`/`###`逐字标题,grep可验) + 定位符(章节内逐字业务语言关键词)。禁裸类名做锚，缺锚诚实标 `⚠️[待补/待建]`。
- **样板节点** `exchange-submit`：4 条断链假锚全修真，过八闸 0 error。schema 升 v0.3。
- **校验脚本** `domains/finance/knowledge/architecture/scripts/validate-capability-graph.py`：八闸校验。跑法 `python3 该脚本`，当前输出 `1节点 0 hard error 2 warning`（warning 是诚实待建项，正常）。
- **三端前端档案 39 页**（严格三角=截图+源码+接口三方一致才标[已确认]）：
  - man 16 页 `frontend-context/man-fe/`（+index）— sep-man-fe 可真实渲染
  - C 端 9 页 `frontend-context/jdreact-client/`（+index）
  - shop 14 页 `frontend-context/shop-brand/`（2旧+12新，+_menu）

## 待办（Phase C/D；Phase B 已于 2026-07-16 完成）

### Phase B：agent team 铺满 graph 节点 ✅ 完成（commit 33ac944）
- **结果**：capability-graph.yaml 33 条能力节点全铺（capability-map 7 大类明细行全覆盖），`status: full`，八闸 **0 hard error**（9 warning 均为诚实 ⚠️[待建]/跨区块引用）。4 类索引 by_page/intent/term/backend = 37/97/27/58 键，跨类冲突键去重合并 caps、带边界 note。
- **做法**：6 agent 按类并行铺（每 prompt 内联两段式★指针规则+"行:"解析坑警告），主 agent 逐条 grep 复核后写入，reviewer 独立对抗抽检。
- **过程修的坑**（写给后续铺节点者）：①定位符段禁用 `行:XXX` 跨文件引用别的文件行名（脚本会当本文件定位符 grep 致假锚误判，已写进文件头 ★指针规则）；②`『』`只能包裹目标文件逐字存在的词，不能包自己的注解；③引 markdown 表述做定位符要含反引号/星号原文或选无格式的短词；④agent 易把 code-context 模块名写错（如"数据统计模块"实为"其他模块"），锚必须 grep 验。
- **reviewer 抽检结论**：6 个后端复杂节点(score-deduct 6-arch/score-ledger 三源/risk-control 四套/stock 双真相源/saas 三套/refund 边界)全过关；修了 blacklist/risk-control 前端假钉位(shop 黑名单页 none→page、man 误钉 whitelist 供应商准入页→none)。
- **⚠️ 遗留 gap（待 core 修）**：jd-sep 侧两套黑名单(积分风控黑名单 blacklist-manage / 购物返积分黑名单 consume-give-blacklist，shop 端真实页，都落 jd-sep web-soa) **未进 capability-map ## 四 黑名单行**(jd-sep 列=—)。已在 blacklist 节点 backend 诚实标 ⚠️[待补]。补法:codegraph 在 jd-sep 仓核实是本地黑名单引擎还是透传 sep-score，确认后补 capability-map ## 四 + blacklist.arch 加 jd-sep。

### Phase C：接入 PRD 流程（3 处小改，复用现有机制，务必优雅降级）← 下一步
- 加载：`common/agents/knowledge-loader.md` Architecture keywords 表 + Scenario E 加 1 行 `capability-graph.yaml`。
### Phase C：接入 PRD 流程 ✅ 完成（commit c748350）
- knowledge-loader: Architecture keywords 表加"能力贯通线"行 + Process 第9步加载 `capability-graph.yaml` 的 indexes+disambiguation 段（非整篇）+ Output 状态行。
- Extract `S4「强制交叉验证」`: 加"能力贯通线命中"子项——反查索引命中→读节点体顺 reuse 判复用vs新增/顺 frontends 给改哪端哪页初判回喂 S3/命中 disambiguation 纠正认知。
- Draft: 蓝图(S5.5)后新增 **Step 5.6「能力贯通线拼装」**——顺指针现拼三端影响面+接口+后端风险小结，喂 prd-writer；降级表加一行。
- **降级**：未命中/文件缺→跳过不阻塞，全程生效。

### Phase D：sync-core 防腐 ✅ 完成（commit 18aa1ed）
- `sync-core.md` Step7 一致性扫描加"能力贯通线断链检测"：跑 `validate-capability-graph.py`，code-context/前端档案改名致 hard error(断链)必须订正至 0 error 才算同步完成，订正记录入 evolution-log。
- `node-contracts/program/sync-core.yaml`: capability-graph 加入 outputs + 一条 qualityGate。

## 🎉 能力关联升级主线收官（A/B/C/D 全完成）
- **剩余可选**：①jd-sep 侧两套黑名单未进 capability-map（已诚实 ⚠️ 标注，待 codegraph 核实补 core）②端到端实测——拿真实需求跑 /extract+/draft 验证能顺能力线拼三端影响面（尚未做）。

## 关键约束（别踩坑）

- **代码唯一来源**：三端截图+接口+code-context，标来源，缺则诚实标⚠️，绝不编假锚。
- **业务语言**：PRD/graph 不进类名（指针定位符禁裸类名，除非是目标文件[from:代码]原文且附业务别名）。
- **奥卡姆**：Phase C 挂靠现有 knowledge-loader/S4，不新建 agent/平行图谱。
- **man 端渲染**若要补截图：先 `npm i ajv@8 @types/node@16 --no-save`（一次装两个），启动见 memory `sepknowledge-man-fe-rendering`。
- **release vs master**：code-context 业务变动在 release 分支，master 几乎不动，`git show origin/release:<path>` 读。

## 验证

- graph 节点：`python3 domains/finance/knowledge/architecture/scripts/validate-capability-graph.py` → 0 hard error。
- PRD 接入：拿真实限购需求跑 /extract+/draft，验证能顺能力线拼三端影响面；未命中优雅跳过。
- 工作区当前干净（全部已提交）。
