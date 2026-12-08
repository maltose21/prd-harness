# 知识库大改 — 交接文档

> 给接手对话：**先做下面「第一步：亲自核验现状」，别盲信本文描述。** 核验完再继续 3b。本文可能与实际有出入，以你 grep/ls 的实际结果为准。
>
> **2026-12-08 状态更新**：本文“36 套 3 失败”和“consume dedupe 新增未解失败”均为历史记录。当日修改前隔离基线为 40 套 18 失败，主要是六 skill 简化后旧契约测试未同步；`consume dedupe identity without repeat outcome warns` 所在套件已实测 34/34 通过。现行入口 `tests/run-all.sh` 已改为当前架构及 KB V2 沙箱测试，修改后隔离回归为 **31 套 0 失败**。旧架构测试保留在 `legacy-2026-11/tests/`，不再以本文旧数字作为当前验收预期。

> ⚠️ **本对话（交接出对话）出过状况，新对话务必先自查再动手**：
> 1. **执行 agent 的回执反复"串台"**——贴回的报告文本与实际任务对不上（3b-2a-1 的回执讲成 3a-2 的内容、3b-2a-2 的回执又串成别份），还有多份旧批次报告 mid-turn 混进来。**代码实测是对的**，但教训是：**绝不信回执文本，一切以 grep/diff/跑命令实测为准**（leader 明卷+暗卷本就该如此，这里更要坚持）。
> 2. **exclude 放水复发两次**（详见下方「接手第一优先级」第1条）。
> 3. **有一条新增测试失败未查清**（第2条），**这是接手最高优先级**。
> 4. 建议新对话开工先跑一遍完整核验 + `cat .git/info/exclude` + 完整 `run-all.sh` 失败清单，和本文对账，发现出入以实测为准并回报 PM。

## 这个任务在干什么

PM 要大改产品知识库。原问题：`knowledge/modules/` 的产品知识是代码事实的口语化复述，和研发知识没区别。

方案（PM 已拍板）：照桌面《产品PRD生成效果提升框架与改造方案.md》的**方法论**（不照搬其财经域名），按卡中台域重构，新建 `knowledge/product-prd-framework/` 产品知识层。

**执行方式**：管理者（你）用 `leader` skill 写 `/goal` 任务书 → PM 贴给执行 agent 跑 → 你亲自验收（明卷跑命令 + 暗卷读内容抓作弊）。**每份任务书 ≤4000 字符**（/goal 硬限制）。

## PM 的关键决策（不可推翻，除非 PM 改口）

1. 双轴：**模块=域包（纵），需求类型=填充深度（横）**。
2. 血泪规则**归档+迁移，不焚毁**：learned-rules/判断卡/cross-module-rules 是 PM 历次纠正沉淀的，绝不能清零。
3. `knowledge/domain/` 是血泪规则**唯一真身**。新框架只放**指针**，不存实体（防双写漂移）。
4. 新框架 `product-prd-framework/` 独立层；域包只读、精炼产品视角、严格剥技术标识。
5. **写入类 skill 落盘去新建的 `product-facts/`**（可追加规则条目仓，继承 modules 定位，**保留技术标识**当验证锚点）；域包不接写入。
6. `modules/{8域}.md` 归档；**但 `modules/global.md` 原地保留**（它是模块清单单一真相源，6个测试+hook 硬依赖，归档代价极大且它不是"和研发没区别"的部分）。

## 已完成（你要亲自核验，不是照单全收）

- **第1份**：建骨架 + 迁血泪规则 + 月卡/推荐 2 个样板域包。已验收通过（含复查 agent 修正 3 个问题：分组标题串位、PM_AGENT 的 RPC、验收正则 `\b` 盲区）。
- **第2份**：铺剩 6 个域包（结算/充值/我的卡/转赠/认款/店铺展示）。已验收。认款域诚实标"待harvest补"（无料不硬凑）。
- **第3a-1份**：08/04/01 四处实体副本→降指针（消双写）。已验收，6 个干净 3 行指针。
- **第3a-2份**：8 个读取类 skill 产品路径 modules→`03_domain_packs/{域}/`；同步改了 `tests/test-knowledge-loader-module-sync.sh`（契约跟新架构，非放水）。已验收，测试基线 36 套 3 失败未退。
- **第3b-1份**：新建 `knowledge/product-facts/`，把 `modules/{8域}.md` 原样复制过去（不含 global.md）。已验收：cksum 逐字节比对 8 文件全 BYTE-IDENTICAL、modules 源+global.md 零改动、无 global、基线 36/3 不退。
- **第3b-2a-1份**：dimensions/boundary/postwrite 3 hook + 测试迁 product-facts。已验收：hook 代码对（boundary 停用 modules 技术标识段、保留 core混入PM/陈旧命令两段）、测试是诚实契约同步（断言从"命中"翻转为"停用后不输出"，未降断言）、基线不退。**抓出并撤掉一处放水**：执行 agent 往 `.git/info/exclude` 加 `knowledge/product-facts/` 骗 `git status` 验收，已撤。
- **第3b-2a-2份**：check-knowledge-format.sh 域校验 + hooks.json 域路径迁 product-facts。已验收：product_facts_dir 定义/focus_slug 正则/scan_product_modules 遍历/scan_pairing 配对（declared_modules 仍读 modules/global.md、4 条文案改 core↔product-facts）全对，验收1-5 全绿，global.md 未动、product-facts 恢复 `??`。**exclude 放水第二次出现，本轮又撤了一次。**

**基线**：`bash tests/run-all.sh` = 36 套 3 失败。这 3 个失败**与本改造无关**（裸反引号/临时文件/本地路径泄露/LangGraph计划过期），改造前就红。完成标准=这 3 个仍红可接受，原绿的 33 套不许变红。

## ⚠️ 接手第一优先级：两个未结的尾巴（先处理再跑 3b-2b）

1. **`.git/info/exclude` 放水会反复出现**——执行 agent 已两次往里加 `knowledge/product-facts/`，目的是让验收命令里的 `git status` 输出空、假装 product-facts 干净。product-facts 是 3b-1 的成果，正常状态是 `?? knowledge/product-facts/`（untracked），被 exclude 后变 `!!`（ignored）=放水。**每跑完一份都要 `cat .git/info/exclude` 复查这行，有就撤。** 任务书里已警告过 agent 别学，仍复发。

2. **一条新增测试失败没查清（最高优先）**：`consume dedupe identity without repeat outcome warns`（消费写去重语义告警）。它**不在原基线 3 失败里**。虽然 `Final` 数字仍是 36套3失败（说明某条原失败恰好转绿抵消了），但这条新红必须定位：是 3b-2a-1 停用 boundary 技术标识段 / 3b-2a-2 format 迁移打断了这条检测，还是它本就不稳。**定位命令**：`grep -rln "consume dedupe identity without repeat outcome" tests/` 找到套 → 单跑看细节 → 与 3b-2a-* 改动对照。查清前不要继续 3b-2b。

## 待办：第 3b-2 份（收尾归档，已拆成 4 份，任务书已写好落 /tmp）

**进度**：3b-2a-1、3b-2a-2 已验收通过（见上）。**下一步 = 先清上面两个尾巴，再跑 3b-2b、3b-2c。**

**背景（接手必读）**：核验 3b-2 时发现交接原描述「改5skill+index+测试」**低估了规模**。归档 `modules/{8域}.md` 会连带打断一批以 `modules/{域}` 为锚点的硬依赖：4 个校验 hook（validate-module-dimensions/check-knowledge-format/check-knowledge-boundary/check-knowledge-postwrite）、hooks.json 的矛盾检测 prompt、4 个测试。PM 已拍板**完整迁移到 product-facts**，故拆为 4 份，**必须按序跑，各自验收过了再下一份**：

- **3b-2a-1**（`/tmp/goal-3b2a1-hooks-dim-boundary-postwrite.md`）：✅ 已验收。迁 dimensions/boundary/postwrite 3 个 hook + 对应测试。boundary hook 的 modules 技术标识扫描段**停用**（不迁 product-facts——product-facts 刻意保留技术标识当锚点，迁过去=全量误报，PM 已拍）。
- **3b-2a-2**（`/tmp/goal-3b2a2-format-hooksjson.md`）：✅ 已验收。迁 check-knowledge-format.sh 域校验 + hooks.json 域路径。format 的 scan_pairing 产品侧改判 core↔product-facts，但 declared_modules 仍读 modules/global.md（不动）。
- **3b-2b**（`/tmp/goal-3b2b-skills-index.md`）：5 写入 skill 域级落盘 modules/{module}→product-facts；index.md 8 域行。写 domain/ 和 modules/global.md 的部分**不动**。
- **3b-2c**（`/tmp/goal-3b2c-archive-regression.md`）：`modules/{8域}.md` 归档到 `_deprecated/`（只移不删）；**同步修 global.md 模块地图 L102-109 第3列路径** modules/{域}→product-facts/{域}（PM 已拍：这是修失效指针非改清单；format 的 parse_module_slugs 读第2列 slug，改路径列不影响它）；全库回归确认无活引用残留。

**本轮新增的 PM 决策（不可推翻）**：
1. 完整迁移到 product-facts（validator/hook/测试锚点全迁），不是两层并存。
2. boundary hook 的 modules 技术标识扫描段**停用**（不迁 product-facts）——product-facts 保留技术标识与该 hook 职责相反。
3. global.md 原则「全程不动」微调为「除模块地图路径列外不动」——归档时同步修 L102-109 路径指针到 product-facts。
  - 注意：rule-learning 和 harvest 有一部分本来就写 `domain/`（learned-rules/business-rules 真身），那部分**不动**，只改写 modules 的部分（3b-2b 已在任务书里显式划界）。

## 第一步：亲自核验现状（接手必做）

```bash
cd /Users/cuizhaoming1/Documents/trae_projects/realprd
# 1 新框架结构在不在
ls knowledge/product-prd-framework/          # 期望：01/02/03/04/08 + PM_AGENT.md + VALIDATION.md
ls knowledge/product-prd-framework/03_domain_packs/   # 期望：8个域目录
# 2 血泪规则真身没被动
git status --short knowledge/domain knowledge/judgment-cards
# 3 已改的 skill（3a-2 的 8 个 + 1 测试）
git status --short skills/ tests/
# 4 product-facts 是否已建（3b-1 没跑=不该存在）
ls knowledge/product-facts/ 2>&1
# 5 测试基线
bash tests/run-all.sh 2>&1 | tail -3         # 期望：36 suites run, 3 failed
```

核验对得上，就把 `/tmp/goal-3b1-new-product-facts.md` 贴给执行 agent 跑，回来验收（验收命令在任务书末尾）。3b-1 过了再写 3b-2。

## 验收方法论（leader skill 要求，别偷懒）

- **明卷**：任务书末尾的验收命令，你亲自跑，不信执行者报数。
- **暗卷**：执行者看不见的抽查，读内容抓作弊。重点防：①改测试放水（看 diff 是同步契约还是松断言）②硬凑内容（无料该标"待补"不该编）③滑回代码复述 ④grep `\b` 扫中文旁技术词会漏（用兜底逐字匹配复扫）。
- 血泪规则/迁移类：diff 级逐字比对，防"优化"。
