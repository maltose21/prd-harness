# hooks / memory 效果盘点 — PRD-2026-027

## 原始信号(扫描器,生成段 L1-1047)

### hooks
- 生命周期 hook(常规校验,量大不重点):Edit 70、Read 38、Bash 24、Write 14、TodoWrite 12、Agent 7、Skill 3、AskUserQuestion 2、SendMessage 1。
- 有业务含义:UserPromptSubmit 13 次(每轮注入"说人话"硬规则)、Stop 22 次(收尾校验)、SessionStart 1 次。
- 真拦截:`hook_blocks = 0`(没有任何 block/deny)。
- 权限决策:`allow 45`,无 deny。
- 非阻断错误:`hook_nonblocking_errors = 16`(辅助脚本/环境问题,不是真拦截,扫描器未给逐条明细→标下限)。

### memory
- `memory_files = {}`、`memory_slugs = {}`:生成段内**没有显式点名**任何记忆文件/slug。
- `memory_signal_scope = visible_text_mentions_only`:只扫可见自然文本提及,白名单 77 条 slug。
- 结论:显式提及 = 0,是**下限**;记忆可能在背景里影响判断(如追问路由、边界必问),但没在正文点名,抓不到。

## 人话小结
- hooks 这次没真拦你/我一把(0 拦截、0 deny);唯一有业务感的是每轮"说人话"注入和收尾校验都正常跑了。16 次非阻断错误属环境噪音,不影响产出。
- memory 这次没在生成正文里点名任何一条旧规矩——不代表没受影响,只代表没留显式痕迹,按下限报。

## 证据/命令
- `python3 ~/.claude/skills/prd-process-analyzer/scripts/scan_transcript.py 3027425f-...jsonl --until-line 1047 --json`,取 `summary.hooks_fired / hook_blocks / hook_permission_decisions / hook_nonblocking_errors / memory_files / memory_slugs`。
