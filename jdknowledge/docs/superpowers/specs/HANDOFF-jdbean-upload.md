# 任务交接:京豆资产上传到 ai-native-assets 团队共享库

> 交接时间:2026-07-28
> 状态:**本地全部就绪,只差最后一步 push + 开 MR**

## 一句话任务

把京豆(JD-Bean)知识库/skill/模板/24应用事实,作为独立的 `jdbean/` 顶层文件夹,
上传到团队共享库 `ai-native-assets`,**零污染团队现有目录**,开 MR 不合并。

## 当前状态(关键)

- **工作目录**:`/tmp/ai-native-assets-jdbean`(干净克隆,不要用被搅乱的 `/tmp/ai-native-assets`)
- **分支**:`feature/jdbean-import`(全新分支,不覆盖任何现有分支)
- **本地 commit**:`87c7d36` — 作者已改为合规的 `cuizhaoming1 <cuizhaoming1@jd.com>`
- **内容**:279 文件全在 `jdbean/` 下,团队目录零改动(已验证:git status 全是 A,无非 jdbean/ 改动)
- **远端**:该分支**还没 push 成功**(之前因作者不合规被拒,已修正;后续 push 因工具调用格式问题一直没执行)

## 剩余步骤(接着做)

### 1. push 分支
```bash
cd /tmp/ai-native-assets-jdbean && git push -u origin feature/jdbean-import
```
- 若报作者不合规:确认 `git log -1 --format='%an <%ae>'` 是 `cuizhaoming1 <cuizhaoming1@jd.com>`,不是就 `git commit --amend --reset-author --no-edit`(本仓已设 user.name=cuizhaoming1 / user.email=cuizhaoming1@jd.com)
- push 成功后 remote 会返回创建 MR 的链接,形如:
  `https://coding.jd.com/finance_ai/ai-native-assets/compare/master...feature%2Fjdbean-import`

### 2. 给用户 MR 链接
- 命令行开不了 MR(coding.jd.com 是京东自建平台,gh/glab 都不适用),把上面链接给用户,或 `open` 它
- **不要合并**,交团队 review

## 背景与已确认决策(供理解,勿推翻)

- 目标仓 `git@coding.jd.com:finance_ai/ai-native-assets.git`,主分支 master,README 强制走 PR
- 目标仓是团队级通用财经资产库(全产研测流程),京豆是京豆专属、只到 PRD 段
- **落位方式几经调整,最终定为**:京豆整体放进根目录 `jdbean/` 文件夹,保持京豆原有 5 层结构原样平移(common/domains/applications/node-contracts/pipeline-templates/asset-index.yaml),团队目录一字不碰
- **范围**:不含 Claude Code plugin 适配层(commands/hooks/rules),不含 docs/training 训练证据
- 内部交叉引用保持京豆原相对结构,自洽,无需重写

## 重要教训(避免重蹈)

1. **`/tmp/ai-native-assets`(旧克隆)已被并发进程搅乱**——有别的会话/进程在切分支、覆盖分支。不要用它,用 `/tmp/ai-native-assets-jdbean`。
2. **作者必须是 cuizhaoming1@jd.com**:京豆源项目 git 配置作者是 maltose21,克隆的仓会继承,push 会被拒。已在 jdbean 仓修好局部配置。
3. **团队仓非常活跃**,master 频繁更新。push 前不用 rebase(新分支加独立目录,不会冲突)。

## 验证过的事实

- jdbean/ 279 文件 = 京豆 common(35)+domains(38)+applications(193)+node-contracts(11)+pipeline(1)+asset-index(1)
- git status:279 全是新增(A),无一落在 jdbean/ 之外 → 团队目录零污染
- 源项目设计文档:`docs/superpowers/specs/2026-07-28-jingbean-to-ai-native-assets-upload-design.md`(注:该文档写的是"并入 finance 业务线"的旧方案,最终改为 jdbean/ 独立目录,以本交接文档为准)
