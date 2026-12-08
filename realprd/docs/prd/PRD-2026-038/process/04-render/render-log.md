# 渲染与验证记录 — 2026-11-06

## 脚本

所有Python用-I，通过runpy只加入当前可信技能目录和其父目录，避免本地依赖加载失败或分析材料中的模块被执行。

1. `prd-process-analyzer/scripts/render_html.py process-report.md`生成离线HTML。
2. 首次`prd-eval/scripts/check_process_report.py <PRD目录>`因耗时主值缺“活跃”标签拒绝。
   数值本来即1.04小时；补明确标签后重新渲染并通过。没有改数字或绕过闸门。
3. `prd-changepoint-scorer/scripts/score.py changepoints.json`成功，产物侧净85、AI初判。
4. 固定合并源从两侧搬数据、证据、建议，唯一合并计算85−14=71。
5. `prd-eval/scripts/render_html.py eval-report.md`成功；没有手拼HTML或修改技能脚本。

## 本地程序自检

- 两份报告HTML均无缺指标、无失效本地链接、无裸加粗星号、无脚本/远程资源，含打印CSS。
- 合并二级章节同序，最长物理行192字节，8指标卡、8折叠块、6建议卡及局部滚动容器存在。
- 过程版同样8指标卡、6建议卡，导航锚点都存在。
- 采纳率与v2一致，参考账与两侧JSON一致；最新PRD与V0.3恢复版本完全相同。
- 具体机器记录：content-check.json、merge-check.json。

## 浏览器检查未完成

浏览器status返回已连接、Chrome正常。navigate本地eval-report.html的file URL返回blocked。
没有原样重试，没有用本地HTTP、其他浏览器或上传来绕过限制。
因此没有截图，也没有实际完成桌面、窄屏、打印视觉验收；只验证HTML结构和CSS存在。

## 发布

未获得外部发布授权，未执行report_to_joyspace.py、未安装登录组件、未上传或创建文档。
这是权限边界下未执行，不是网络或认证失败；不伪造joyspace-upload.json成功记录。
