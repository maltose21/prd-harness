---
name: sepknowledge-skill-observer-sep-prefix
description: skill-observer 采集客户端接入 + 25 skill 全加 sep- 前缀对齐团队库；采集只认团队库 frontmatter name，撞名即不记
metadata: 
  node_type: memory
  type: reference
  originSessionId: 24d75351-8767-4367-bed5-085009ac6853
  modified: 2026-08-13T08:29:12.500Z
---

2026-08-12 接入部门 **skill-observer** 采集客户端（京东内部），统计 Claude Code/Codex/OpenCode 里用了 `ai-native-assets` 团队库哪些 skill，上报登录名供 Grafana 看板（"AI Native 推进分析"）统计团队使用情况。

**采集机制（读过客户端 pyz 源码，非黑盒）：**
- 客户端装在 `~/.local/bin/skill-observer`，hook 挂在 Claude 的 `Skill`/`Read` 工具上（`~/.claude/settings.json`）。
- 采集根 = 团队库 `~/jd-repos/ai-native-assets`。**只认这个目录下真实存在的 SKILL.md 的 frontmatter `name` 和目录名**——Claude 调 skill 时传名字，客户端拿名字去团队库找唯一匹配才记录。
- **撞名即不记**：团队库有 ≥2 个同名 skill 时，只传名字的调用会被主动放弃（怕归错人）。
- skill 内容新旧、本地 plugin 里 skill 放哪，都不影响采集——只看名字能否在团队库唯一匹配。
- 上报的 skill_id 是团队库相对路径，不含用户名/绝对路径；不传 prompt/命令/产物正文。
- 关弹窗：`~/.local/share/ai-skill-observer/config.json` 的 `feedback_prompt_enabled: false`。

**为什么 sepknowledge 25 个 skill 全加 sep- 前缀：**
- 病根：本地 skill 叫 `prd-reviewer` 等裸名，团队库那份叫 `sep-prd-reviewer`（带前缀），名字对不上→采集不到。且 `prd-reviewer`/`prd-writer` 与团队库其他业务线（price-protection 等）撞名。
- 解法：本地 25 个 skill 目录名+frontmatter name 全加 `sep-`，与团队库对齐。功能引用（pack.yaml/node-contracts/SKILL 互调/commands/tests/CLAUDE/AGENTS/README/knowledge）全部同步，9 套 tests 通过。
- 团队库分类：`02-sub-prd/sep/`=PRD 生产流水线 skill；`00-knowledge/sep/`=知识运营类（复盘/学规则/健康检查）。sep-prd-metrics 属事后度量→放 00-knowledge。团队库改动已 push（分支 feat/sep-assets-on-master，commit f3bdf1a）。

**How to apply:** 本地 sepknowledge 是纯本地仓库无远端，不 push。新增 skill 要被采集，必须①加 sep- 前缀②在团队库 ai-native-assets 建同名 SKILL.md③名字不撞团队库现有。改本地 skill 名后需重启 Claude Code 才按新名加载。相关：[[sepknowledge-project]] [[sepknowledge-five-layer-architecture]]。

---

**⚠️ 采集要真正生效的三步（2026-08-13 三项目实测总结，比上文更完整）：**

上文说的"加前缀+进团队库"只是必要条件，还漏了一步。实测发现：sepknowledge/realprd/jdknowledge 的 skill 平时**根本没被 Claude Code 当 plugin 加载**（`Skill(名)` 报 Unknown），所以调不了、更采集不到。手改 `installed_plugins.json` 注册 plugin **无效**（intake@local 就是死配置的活证据）。真正能让 skill 可调 + 可采集的三步：

1. **加项目前缀**（防撞名）：sep- / card- / jdbean-，目录名 + frontmatter name + 全部功能引用同步改。
2. **复制进团队库** `~/jd-repos/ai-native-assets`（采集只认这里的 name）+ 删 `~/.local/share/ai-skill-observer/asset-skill-scope.json` 刷客户端缓存（否则 governed_skills 不更新、新 skill 匹配不上）。
3. **symlink 到 `~/.claude/skills/`**：`ln -s <项目>/.../<前缀-skill目录> ~/.claude/skills/<前缀-skill>`。这才是让 Claude Code 扫描到、Skill 工具能调的关键——`~/.claude/skills/` 是它自动扫描的目录。symlink 后本会话即识别（不必重启）。

验证：真调一个 skill → 查 `~/.local/share/ai-skill-observer/hook-state/*.json` 的 completed 里有该 skill 团队库路径 = 采集成功。Claude Code 的 Skill 工具传**裸名**（`{"skill":"sep-xxx"}` 无 plugin 前缀），所以裸名能匹配团队库。

**三项目已全部打通**（sep-/card-/jdbean-，团队库 push 分支 feat/sep-assets-on-master）：realprd 见 [[realprd-skill-observer-card-prefix]]，jdknowledge 见 [[jdknowledge-skill-observer-jdbean-prefix]]。每个项目的采集细节写在各自项目的 memory 里（memory 按工作目录隔离）。
