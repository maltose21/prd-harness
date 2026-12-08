# 交接：卡中台资产导入 ai-native-assets（2026-07-28）

> 给接手的新对话：这份文档自包含，读完即可冷启动继续。不用回看历史会话。

## 任务一句话

把卡中台（realprd 项目）的**知识库 + skill + agents + commands + hooks + rules**，搬进共享仓库 `ai-native-assets` 的 `domains/finance/.../card/` 子目录下，走分支 + PR，**不影响别人系统、不和京豆混**。

## 现在到哪一步了（关键）

- **工作区**：临时目录下的 `ai-native-assets`（已 clone，remote=`git@coding.jd.com:finance_ai/ai-native-assets.git`）
- **分支**：`card-assets-import`（基于最新 master `b89e8fd`，干净）
- **磁盘状态**：105 个文件**已复制到位 + 路径引用已全部改好**，在 6 个目录下：
  - `domains/finance/knowledge/card/`（56，知识库，除 code-context）
  - `domains/finance/skills/card/`（23，10原生skill + 2工具skill[sub-prd-skill-generator/sub-prd-reviewer] + docs/）
  - `domains/finance/agents/card/`（11）
  - `domains/finance/commands/card/`（10）
  - `domains/finance/hooks/card/`（4）
  - `domains/finance/rules/card/`（1）
- **还没做**：`git add` + `commit` + `push` + 开 PR。（上一步 add 没执行成功，暂存区当前为 0）

## 用户最新指令：优先处理知识库和 skill

用户要加快进度，**先搞定 knowledge/card + skills/card**（这两块是内容+可加载逻辑，价值最高、最干净）。agents/commands/hooks/rules 可以随后或一起。

建议：既然路径都改好了、105 文件都在，直接一个 commit 全提交最省事；若要分批，先 `git add domains/finance/knowledge/card domains/finance/skills/card` 提一个 commit。

## 必须遵守的铁律（用户反复强调，踩过坑）

1. **只 `git add` card 相关的 6 个目录，精确指定路径**。绝不 `git add .` / `git add -A`。
2. **不碰京豆**：工作区别的分支有京豆资产（`domains/jingbean/`、`jdbean/`、几百个 applications 文件），那是**另一条线**，别混、别 add 进来。
3. **不动 pack.yaml**：留在 card 子目录不登记 asset-index/pack.yaml，就不会被财经流程扫到加载 → 零影响别人系统。这是刻意的。
4. **commit 作者必须指定**：coding.jd.com 有 push 作者校验，若全局 git config 与目标仓库登记身份不一致，需按团队登记的姓名和邮箱覆盖本次提交。用：
   `git -c user.name="<登记姓名>" -c user.email="<登记邮箱>" commit -m "..."`
   （只改本次，别动全局 config）
5. **push 后必须核实远程真有内容**（踩过：push 显示成功但远程没更新）。核实法：
   `git ls-remote --heads origin card-assets-import`（看 SHA）→ 该 SHA `git ls-tree -r --name-only <SHA> | grep -c card`（确认文件在）。**别只看 "push success"**。
6. **coding.jd.com 不是 GitHub，gh CLI 开不了 PR**。push 后用 remote 返回的 compare 链接让用户在网页手动开。
7. **这个工作区有其他会话/人在并发操作**：动手前先 `git log/status/branch` 看当前 HEAD 是不是预期的，别假设独占。

## 路径改写已完成（不用重做，但可抽验）

搬家后所有 `knowledge/xxx` → `domains/finance/knowledge/card/xxx`；`agents/xxx.md` → `domains/finance/agents/card/xxx.md`；hooks.json 里脚本路径 → `domains/finance/hooks/card/xxx.sh`；docs 里老 `deliverables/sub-prd-writer-framework/` → `../sub-prd-skill-generator/` 等。
抽验命令：`grep -rn "knowledge/" domains/finance/skills/card | grep -vE "knowledge/card/|domains/finance/knowledge"` 应接近 0（唯一合法残留：`domains/finance/knowledge/core` 财经通用规则引用）。

## 诚实提醒（用户已知悉并选择"全搬、死文件留档"）

- hooks（插件机制）和 commands（slash命令）搬到 ai-native-assets **不会作为插件运行**——它们是 realprd 插件专属机制。搬过去只是留档。knowledge/skills/agents 才是有意义的可用内容。
- code-context（virtual-card-sdk 源码镜像，918文件）**没搬**（用户定：只 knowledge 除 code-context + skills）。有 8 处引用它的地方路径已改成 `domains/finance/knowledge/card/code-context/`，指向"该在的位置"，目录暂不存在，属正常。

## 完成后

- 给用户 PR compare 链接：`https://coding.jd.com/finance_ai/ai-native-assets/compare/master...card-assets-import`
- PR 标题建议：`feat(card): 卡中台知识库与 skill 资产导入`
- 跑 neat-freak 收尾，更新 memory `project_finance_sub_prd_skill_task.md`（落点/分支/进展）。
