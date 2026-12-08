// 渲染 batch-stock-task.html（路径B：用 fed.shop-brand 真实 Vue+ElementUI dist），逐帧截图
const { chromium } = require(require('os').homedir() + '/.npm-global/lib/node_modules/playwright');
const fs = require('fs');
const path = require('path');

const OUT = '/Users/cuizhaoming1/Documents/trae_projects/sepknowledge/docs/prototypes/PRD-2026-013';
const SHOP = require('os').homedir() + '/jd-repos/fed.shop-brand/node_modules';
const htmlPath = OUT + '/batch-stock-task.html';

// 读真实 dist，注入为 data/file url
const vueJs = 'file://' + SHOP + '/vue/dist/vue.min.js';
const elJs  = 'file://' + SHOP + '/element-ui/lib/index.js';
const elCss = 'file://' + SHOP + '/element-ui/lib/theme-chalk/index.css';

let html = fs.readFileSync(htmlPath, 'utf8')
  .replace('VUE_JS', vueJs).replace('ELEMENT_JS', elJs).replace('ELEMENT_CSS', elCss);

// 临时写一个已解析路径的副本用于渲染（保留原 html 带占位符作存证 + 真组件可 grep）
const rendered = OUT + '/_batch-rendered.html';
fs.writeFileSync(rendered, html);

(async () => {
  const browser = await chromium.launch();
  const ctx = await browser.newContext({ viewport:{width:1440,height:900}, deviceScaleFactor:2 });
  const page = await ctx.newPage();
  page.on('pageerror', e=>console.log('PAGEERR:',e.message));
  await page.goto('file://' + rendered, { waitUntil:'networkidle', timeout:30000 });
  await page.waitForTimeout(1500);

  const bodyLen = await page.evaluate(()=> document.querySelector('#app').innerHTML.length);
  const elCount = await page.evaluate(()=> document.querySelectorAll('[class*="el-"]').length);
  console.log('#app len =', bodyLen, ' el-* nodes =', elCount);

  // 逐帧截图：每个 .frame 一张
  const frames = await page.$$('.frame');
  const names = ['01-帧1-入口发起','02-帧2-批量填写向导','03-帧3-异常态','04-帧4-提交结果反馈','05-帧5-批次管理与执行结果','06-帧67-二次确认与确认后结果'];
  for (let i=0;i<frames.length;i++){
    await frames[i].screenshot({ path:`${OUT}/${names[i]}.png` });
    console.log('shot', names[i]);
  }

  // 弹窗帧：单条现状弹窗（点齿轮）
  const gear = await page.$('.el-icon-setting');
  if (gear){ await gear.click(); await page.waitForTimeout(600);
    const dlg = await page.$('.el-dialog__wrapper:not([style*="display: none"]) .el-dialog');
    if (dlg){ await dlg.screenshot({ path:`${OUT}/07-单条现状弹窗.png` }); console.log('shot 07 单条弹窗'); }
    // 关闭单条弹窗，避免遮挡后续点击
    const closeBtn = await page.$('.el-dialog__wrapper:not([style*="display: none"]) .el-dialog__footer .el-button');
    if (closeBtn){ await closeBtn.click(); await page.waitForTimeout(500); }
  }

  // 帧7 确认后结果：先点「演示：确认后结果（列表刷新）」让刷新态显示，再截该帧整块
  await page.evaluate(()=>{
    const app = document.querySelector('#app').__vue__;
    if (app){ app.showRevoked = true; }
  });
  await page.waitForTimeout(500);
  // 重新取第6个 frame（含确认后结果刷新态）整块截
  const framesNow = await page.$$('.frame');
  if (framesNow[5]){ await framesNow[5].screenshot({ path:`${OUT}/06-帧67-二次确认与确认后结果.png` }); console.log('re-shot 06 含确认后结果'); }

  // 二次确认弹窗单独截（点 danger 演示按钮）
  const revokeBtn = await page.$('.frame:last-child button.el-button--danger');
  if (revokeBtn){ await revokeBtn.click(); await page.waitForTimeout(600);
    const dlgs = await page.$$('.el-dialog');
    for (const d of dlgs){ const vis = await d.isVisible().catch(()=>false); const txt = await d.innerText().catch(()=> ''); if (vis && txt.includes('确认整批撤销')){ await d.screenshot({ path:`${OUT}/08-二次确认弹窗.png` }); console.log('shot 08 二次确认'); break; } }
  }

  await browser.close();
})().catch(e=>{ console.error('FATAL',e); process.exit(1); });
