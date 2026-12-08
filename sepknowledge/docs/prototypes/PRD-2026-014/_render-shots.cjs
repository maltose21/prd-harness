const path = require('path');
const { pathToFileURL } = require('url');
const { chromium } = require(require('os').homedir() + '/.npm-global/lib/node_modules/playwright');

const OUT = '/Users/cuizhaoming1/Documents/trae_projects/sepknowledge/docs/prototypes/PRD-2026-014';
const html = path.join(OUT, 'batch-stock-task.html');
const shots = [
  ['#frame-entry', '01-页面级批量入口.png'],
  ['#frame-create', '02-批量创建填写.png'],
  ['#frame-preview', '03-预览校验与异常态.png'],
  ['#frame-result', '04-创建结果反馈.png'],
  ['#frame-manage', '05-批次管理与执行结果.png'],
  ['#frame-cancel', '06-撤销二次确认.png'],
];

(async () => {
  const browser = await chromium.launch();
  const page = await browser.newPage({ viewport: { width: 1440, height: 1000 }, deviceScaleFactor: 2 });
  await page.goto(pathToFileURL(html).href, { waitUntil: 'load' });
  await page.evaluate(() => document.fonts && document.fonts.ready);
  for (const [selector, filename] of shots) {
    const locator = page.locator(selector);
    await locator.scrollIntoViewIfNeeded();
    await locator.screenshot({ path: path.join(OUT, filename) });
    console.log(filename);
  }
  await browser.close();
})().catch(error => {
  console.error(error);
  process.exit(1);
});
