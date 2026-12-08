# PRD Harness Snapshot

`realprd`、`sepknowledge`、`jdknowledge` 三套 PRD harness 的私有整合快照，快照日期为 2026-12-08。

## 内容

- `realprd/`：卡中台 harness、知识库、命令、 hooks、Skills、测试与项目记忆。
- `sepknowledge/`：积分商城 harness、公共及领域知识库、命令、hooks、Skills、测试与项目记忆。
- `jdknowledge/`：京豆 harness、知识库、能力地图、命令、hooks、Skills、测试与项目记忆。
- `shared-harness/skills/`：三个项目共同依赖的 `prd-eval`、`prd-process-analyzer`、`prd-changepoint-scorer`。
- `shared-harness/memory/`：相关的 Zero 与 Claude 全局记忆。

快照按当前工作树复制，包含源仓库尚未提交的修改，但不包含原 Git 历史。项目内 Skills 的相对符号链接已保留并验证有效。

## 明确排除

- PRD 原稿、过程稿、交付稿、原型、评测结果、训练材料、知识更新结果和历史业务分析产物。
- `.git`、运行缓存、日志、数据库、依赖目录、外部源码克隆和会话快照。
- `sepknowledge/.training/`（项目说明标记其中含网关 Token）。
- 本地配置、环境文件、私钥及常见凭证文件。

测试夹具属于 harness 回归能力，按需保留。部分脚本可能仍引用原机器上的绝对路径，在新环境运行前需要调整路径并自行配置认证；本快照不提供任何真实凭证。

> 本仓库包含内部业务知识与工作记忆，仅用于授权的远端分析。请保持 Private，不要转为 Public 或再次外发。
