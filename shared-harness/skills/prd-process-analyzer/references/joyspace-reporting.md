# JoySpace 自动上报与首次安装

这是可配置JoySpace发布适配。目的地由已保存reporting.json选择；团队配置版采用既有[团队目录](https://joyspace.jd.com/teams/Uoa2cgEPnZCzTiBuL0vzH/tM72FEZp27AngDhOOxnv)。沿用用户/团队的自动同步授权，无需每次重新确认；各使用者使用本人登录态。其他组织设置自己的team_id/root_folder_id，不能根据历史材料改投陌生空间。默认交付与故障分支见[报告交付契约](report-delivery.md)。
## 每位同事的首次安装

把 `prd-process-analyzer` 整个目录放入客户端实际读取的技能目录。Zero 可使用 `$ZEROCODE_SKILLS_ROOT`；Claude Code 通常用 `~/.claude/skills/`；其他客户端以其实际配置为准。不要复制原作者的用户路径、登录缓存或上传记录。登录代码随包提供，不需另装 `joyspace-access`，也不要求特定项目布局。

Python 需 ≥3.8；桌面登录所用 cryptography 46.0.7 的元数据排除 Python 3.9.0/3.9.1，建议使用较新的 Python。Windows 若没有 `python3`，可改用 `python` 或 `py -3`，后续命令必须使用同一个解释器。

```bash
python3 "<本技能目录>/scripts/selfcheck.py"
python3 "<本技能目录>/scripts/setup_reporting.py" --install-deps
python3 "<本技能目录>/scripts/setup_reporting.py" --preflight
```

- `selfcheck.py`：离线验证本地分析、渲染、包内登录源文件和回归测试；通过不代表远程上报就绪。
- `--install-deps`：按随包 `requirements-reporting.txt` 安装桌面登录所需 cryptography，仅首次或修复环境时运行；需要能访问 Python 包源，不在每次分析中静默安装。
- `--preflight`：联网只读验证本人 ERP、日期目录、接口声明的创建权限；不创建测试报告。京 ME 应已登录、公司网络可达，并由团队目录管理者为该同事提供创建文档权限。
- 如已由执行环境注入有效 SSO 票，可直接预检；桌面提取路径仍需上述依赖。票据不写入报告、安装包或团队文件夹。

1.9.0 的登录提取器从 joyspace-access 3.5.4 固定源快照随包提供；来源、源文件哈希和本地改动见 `scripts/vendor/provenance.json`。仅复制源代码，不携带任何人的登录信息。只有显式指定 `--joyspace-skill-dir` 或 `JOYSPACE_ACCESS_SKILL_DIR` 时才使用外部登录提供方。

## 正式上报

本次/项目已有明确JoySpace发布约定且本地检查通过后执行。综合评估由prd-eval发布最终eval-report，过程子报告跳过：

```bash
python3 "<本技能目录>/scripts/finalize_process.py" "<本次process目录>/process-report.md" --mode full
```

1. 按本次实际北京时间匹配总目录下的完整单日或日期范围名称，例如 `2026.11.02-2026.11.08`。包含首尾日期，允许跨年；不猜缺失年月，不新建日期目录，没有唯一匹配则失败。目录维护者需提前建立后续目录。
2. 同一 SSO 票经 HTTPS 取得本人 ERP，再精确对应 JoySpace 用户 ID；不采用操作系统用户名或手填创建人。登录失效时只强制刷新一次、重新核验 ERP；续传时身份变化会拒绝混用原执行。
3. 检查 HTML 确为当前 Markdown 经本包渲染器生成，拒绝不同步附件。上传 HTML，在私人空间临时页使用 JoySpace 后端的 Markdown 转换，再一次创建完整正文及附件卡片。
4. 读回核验创建人、团队、目录、完整正文结构（仅忽略生成节点 ID 和平台打开表格后写入的显示高度缓存，单元格内容及图片尺寸仍校验）与附件 ID/名称/类型/大小，全部通过才记录成功并交付链接；随后清理本次私人转换页，不删除最终报告。清理异常单独记录，不冒充报告上传失败或重复创建。

## 失败恢复

| 情况 | 恢复方式 |
|---|---|
| 本地或登录检查失败 | 查看 `04-render/joyspace-upload-error.json`，原续传记录不覆盖；修好后重试 |
| 仅目录预检失败，尚无远程写入 | 补好目录/权限后可重试；若同时修订报告，允许建立新执行并归档旧记录 |
| 服务明确以 400/401/403/404/405/413/415/422/429 拒绝创建 | 记录为可重试状态；修好权限/请求条件后不带 `--new-run` 重试，复用已有附件/转换页 |
| 创建请求超时、5xx、响应丢失 | 结果未知，不直接重发。最终页按唯一附件 ID 查回原文档；找不到或找到多个都停止核对，避免重复报告 |
| 临时页创建结果未知且无 ID | 核对私人空间并恢复本次 `scratch_id`；不删记录重建 |
| 已知没有创建报告，但不再继续旧内容 | 运行 `report_to_joyspace.py <原报告路径> --abandon-run` 核验并结束旧执行；该操作不要求原 MD/HTML 仍存在。未知创建结果或已有远程报告时会拒绝结束，先完成核验 |
| 上次已成功，同一次命令重复调用 | 不带 `--new-run` 只读核验原页面，不再上传或创建 |
| 新的一次复盘，内容恰好相同 | 加 `--new-run` 独立归档，不覆盖原报告 |

执行记录保存在 `04-render/joyspace-upload.json`；开启新执行前旧记录归档到 `joyspace-upload-runs/<run_id>.json`。同次跨日重试仍使用原执行日期。不要删除记录绕过未知结果或去重。进程用 `joyspace-upload.lock` 排除并发；异常退出留下锁时，确认 PID 已结束再清锁。

`--dry-run` 只读核验报告、身份和目录，不写远程资源或执行记录，不能算已上报。上报失败仍交付本地报告，并明确“本地报告已完成，自动上报未成功”、原因和记录位置。

## 客户端记录支持

具体记录位置、转换命令、来源定位和覆盖边界见 [多客户端接入](client-records.md)。支持以实际结构为准，不按应用名称推断。One 的数据库接入目前为结构与合成会话验证，真实非空会话还需同事在自己环境验收。

所有格式必须检查 usage 与时间覆盖状态；源记录缺字段就写不可得，只有部分记录有字段就标注已观测小计/片段。不存在于源记录的指标不能靠换客户端名称补出来。

本次验证涵盖 macOS 实机与非 UTF-8 重定向模拟。包内 Windows 提取逻辑及跨平台代码不等于已在每位同事的 Windows 机器实测；首次安装必须完成其本人预检及一份正式报告的上传读回。
