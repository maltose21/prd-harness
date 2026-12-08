# 渲染报告记录 — PRD-2026-036

执行日：2026-11-06。

## 输入与拼装

report-core.md取自主流程阶段3分析；知识与追加点取自已完成并经主流程核验的kb-inventory-completed、process-extras-completed终稿。
独立终稿从真实工作树以新文件名复制，保留其先前原始底账；278个唯一Read调用和29个候选证据全部对照新转换记录一致。
assemble-report.py只拼装这些记录，保留83项查询证据、29条候选原文、五条原始改进建议，搬运实扣59，不重算或新增业务判断。

## 实际命令

以下以本重跑工作区为RUN，指定包一致版本scripts目录为SCRIPTS；所有实际路径见01-collect/run-manifest.json。

```text
python3 -I "$RUN/04-render/assemble-report.py" "$RUN"
python3 "$SCRIPTS/render_html.py" "$RUN/process-report.md"
python3 -I "$RUN/04-render/check-report.py" "$RUN" "$SCRIPTS/render_html.py"
```

三步实际退出0。未手拼HTML、改模板CSS、放松内容断言或重新评业务PRD。

## 输出与静态结果

- 初次本地报告为93,294/116,809字节；补充发布状态后，本次上传MD为93,446字节、HTML为116,961字节。
- check-results.json：21项静态检查全部通过；MD全部非表格内容、13张表的全部单元格与HTML一致。
- 表数据行数：8/9/4/6/9/7/7/6/6/7/10/4/8；列数：3/3/4/8/6/8/8/2/3/4/5/3/3。
- 五张建议卡、两项采纳率独立、目录锚点有效且ID唯一；无模板占位符、加粗星号泄漏、远程脚本/字体/CSS资源。
- 原有61份文件指纹不变，原full-run仍blocked，未创建deliver/final.md。

## 差异

新旧活跃时长、跨度、对话三桶和过程实扣一致。新增的是重新提取的证据账、逐时序判定、83项查询与29条候选复核及五项观察，不是换出一个新的分数。
压缩包49个技能文件与当前安装内容一致，自检257项全绿；未重新安装或覆盖技能。

## 未执行和能力边界

未进行桌面/窄屏/打印实际视觉检查。HTML中的证据链接按官方渲染器保持Markdown文本；实际可点击的是目录锚点，MD的相对来源链接已核验。
原本地交付未运行上报。用户后续明确授权强制上传后，先执行--dry-run：身份cuizhaoming1、目标日期目录7WqARMTwC6dS2OjiaGiI、创建权限通过，远程写入0。
更新报告发布状态并用官方renderer重新渲染、再次通过21项静态检查，然后经publish-current-report.py运行指定包原main与--new-run。
安全包装仅限制授权目录、使用Zero注入SSO并禁用桌面凭证兜底，未修改安装技能、模板、模型或权限。
真实上报结果为success/verified；page_id=fDRkfYRuek3Fkq6Fiilu，HTML附件ID=g5koj5SOEHTD4cs6orky，大小116961、类型text/html。
创建人、团队、目录、完整正文结构及同页HTML附件均由原上报器读回校验，私人转换页已提交清理。
URL：https://joyspace.jd.com/pages/fDRkfYRuek3Fkq6Fiilu；原始状态和指纹见joyspace-upload.json。
本次没有恢复原PRD独审、更新旧综合评估、提交Git或写知识库；本地业务/旧评估61份保护文件仍不变。
