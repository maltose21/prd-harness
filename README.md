# PRD Harness Snapshot

`realprd`、`sepknowledge`、`jdknowledge` 三套 PRD harness 的整合快照，快照日期为 2026-12-08。

## 内容

- `realprd/`：卡中台 harness、知识库、命令、 hooks、Skills、测试与项目记忆。
- `sepknowledge/`：积分商城 harness、公共及领域知识库、命令、hooks、Skills、测试与项目记忆。
- `jdknowledge/`：京豆 harness、知识库、能力地图、命令、hooks、Skills、测试与项目记忆。
- `shared-harness/skills/`：三个项目共同依赖的 `prd-eval`、`prd-process-analyzer`、`prd-changepoint-scorer`。
- `shared-harness/memory/`：相关的 Zero 与 Claude 全局记忆。

快照按当前工作树复制，包含源仓库尚未提交的修改以及历史 PRD、过程材料、交付稿、原型、评测和训练材料，不包含原 Git 历史。符号链接按当前工作树保留；指向本机其他目录的绝对链接在新环境需要重新建立。

## 明确排除

- `.git`、运行缓存、日志、原始 JSONL 会话/运行记录、数据库、依赖目录、`repos/`/`.repos/` 外部源码克隆和会话级 source-snapshots。
- `sepknowledge/.training/`（项目说明标记其中含网关 Token）。
- 本地配置、环境文件、私钥及常见凭证文件。

测试夹具属于 harness 回归能力，按需保留。部分脚本可能仍引用原机器上的绝对路径，在新环境运行前需要调整路径并自行配置认证；本快照不提供任何真实凭证。

> 本仓库为 Public，包含业务知识与工作材料；仅同步已明确授权公开的内容。凭证和本地敏感配置仍不得提交。
