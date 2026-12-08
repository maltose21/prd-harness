// PRD-2026-023 C端「异业权益兑换命中风控」原型真实渲染（路径A/B：真实 build-web bundle + mock 接口）
// 产物：docs/prototypes/PRD-2026-023/  每张 png 存同名 html（脚本已剥离，为静态真伪复核凭据）
const { chromium } = require('/Users/cuizhaoming1/.npm-global/lib/node_modules/playwright');
const fs = require('fs');
const OUT = '/Users/cuizhaoming1/Documents/trae_projects/sepknowledge/docs/prototypes/PRD-2026-023';
fs.mkdirSync(OUT, { recursive: true });

const RISK_MSG = '请求次数过多，请稍后再试';

// mock：type-29 PLUS 异业权益（虚拟类，当页二次确认提单）。示例数据，非真实活动。
const detailData = {
  exchangeWareType: 29, businessType: 120804, businessGroup: 7007,
  activityId: 88880001, wareBusinessId: 100012345678, activityWareId: 999001,
  wareShowName: 'PLUS 生活服务权益包·视频会员季卡',   // 示例商品名
  wareMainImg: '//img13.360buyimg.com/imagetools/jfs/t1/79606/35/15229/7050/5dca20caE584fba3b/501a1a8a954e0bd4.png',
  wareImgList: ['//img13.360buyimg.com/imagetools/jfs/t1/79606/35/15229/7050/5dca20caE584fba3b/501a1a8a954e0bd4.png'],
  exchangeScore: 2999, payType: 1, userScoreName: '京豆',   // 示例价格
  needCheckUserScore: true, exchangeQty: 500, scopeCanExchange: true,
  memLevelCanExchange: true, exchangeAllowed: true, inExchangeTime: true,
  promotionStatus: 1, exchangeStatus: 1, status: 1, activityStatus: 1,
  startTime: Date.now() - 86400000, endTime: Date.now() + 7 * 86400000, currentDate: Date.now(),
  ruleDesc: '1. 本权益为 PLUS 会员专享；2. 每人限兑 1 次；3. 兑换后不支持退换。',
  wareDesc: '', deliveryMode: 3, activityType: 1, linePriceType: 0,
};

function respFor(fn) {
  switch (fn) {
    case 'SEP_USER_SCORE_NAME_QUERY': return { success: true, errorCode: 1000, data: { scoreName: '京豆', score: 100000, isPlus: true } };
    case 'SEP_PAGE_RATIO': return { success: true, errorCode: 1000, data: { Settlement: false } };
    case 'SEP_ACTIVITY_WARE_DETAIL': return { success: true, errorCode: 1000, wetherLogin: true, businessInfo: { outerBusinessType: '7007', businessGroup: 7007, userType: 2 }, data: detailData };
    case 'SEP_EXCHANGE_LIMIT': return { success: true, errorCode: 1000, data: { exchangeAllowed: true } };
    case 'SEP_EXCHANGE_MORE_URL': return { success: true, errorCode: 1000, data: { exchangeMoreUrl: '' } };
    case 'SEP_GET_BUSINESS_INFO': return { success: true, errorCode: 1000, data: { outerBusinessType: '7007', businessGroup: 7007, userType: 2 } };
    // 风控命中拦截：后端返回新增独立错误码 + 目标文案（示例码 60050，正文不写码）
    case 'SEP_EXCHANGE_SUBMIT': return { success: false, errorCode: 60050, errorMsg: RISK_MSG, errorTitle: '', data: { hasConsumeScore: false, exchangeId: null, payReturnUrl: null } };
    default: return { success: true, errorCode: 1000, data: {} };
  }
}
function parseFn(pd) { if (!pd) return null; try { const p = new URLSearchParams(pd); if (p.get('functionId')) return p.get('functionId'); } catch (e) {} const m = /functionId=([^&]+)/.exec(pd); return m ? decodeURIComponent(m[1]) : null; }

async function saveSnapshot(page, name, caption) {
  // 1. 清掉上一帧遗留的溯源横幅，保证 PNG 纯净（PNG = 交付给 deliver §3A 的原型图，不带任何叠加）
  await page.evaluate(() => document.querySelectorAll('[data-proto-note]').forEach(e => e.remove()));
  await page.screenshot({ path: `${OUT}/${name}.png` });
  // 2. HTML 凭据：剥离脚本（冻结为静态真实 DOM，打开即所见即所得、不再重跑/重拉接口）+ 底部溯源横幅
  const staticHtml = await page.evaluate((cap) => {
    document.querySelectorAll('script').forEach(s => s.remove());
    const banner = document.createElement('div');
    banner.setAttribute('data-proto-note', '1');
    banner.style.cssText = 'position:fixed;left:0;right:0;bottom:0;z-index:2147483647;background:#111;color:#9fe;font:11px/1.5 -apple-system,PingFangSC,sans-serif;padding:4px 8px;opacity:.92';
    banner.textContent = cap;
    document.body.appendChild(banner);
    const html = '<!-- ' + cap + ' -->\n<!doctype html>\n' + document.documentElement.outerHTML;
    banner.remove(); // 不让横幅残留到下一帧
    return html;
  }, caption);
  fs.writeFileSync(`${OUT}/${name}.html`, staticHtml);
  console.log('saved', name);
}

(async () => {
  const browser = await chromium.launch();
  const ctx = await browser.newContext({
    viewport: { width: 375, height: 812 }, deviceScaleFactor: 3,
    userAgent: 'Mozilla/5.0 (iPhone; CPU iPhone OS 15_0 like Mac OS X) AppleWebKit/605.1.15 jdapp/12.0',
  });
  await ctx.route('**/*', route => {
    const req = route.request(); const url = req.url();
    if (/sgm-static|gias\.jd|wl\.jd\.com|res\.wx\.qq|jd-jssdk|risk\/handler|sep-c\/js\/monitor|m-tk\.js|unify\.min/.test(url)) return route.abort().catch(() => {});
    if (/duiou\.com\.cn\/api|api\.m\.jd\.com\/api/.test(url)) {
      const origin = req.headers()['origin'] || 'http://localhost:8300';
      const h = { 'access-control-allow-origin': origin, 'access-control-allow-credentials': 'true', 'access-control-allow-methods': 'POST, GET, OPTIONS', 'access-control-allow-headers': 'Content-Type, x-api-eid-token, x-referer-page' };
      if (req.method() === 'OPTIONS') return route.fulfill({ status: 204, headers: h, body: '' });
      return route.fulfill({ status: 200, contentType: 'application/json', headers: h, body: JSON.stringify(respFor(parseFn(req.postData()))) });
    }
    return route.continue();
  });
  const page = await ctx.newPage();
  page.on('pageerror', () => {});
  const target = 'http://localhost:8300/index.html?route=ProductDetail&businessType=120804&skuId=100012345678&activityId=88880001&businessGroup=7007&shopId=7007';
  await page.goto(target, { waitUntil: 'domcontentloaded', timeout: 45000 });
  await page.waitForTimeout(5500);

  // 帧1：入口上下文（异业权益兑换商详页，用户从这里点"立即兑换"发起）
  await saveSnapshot(page, '01-兑换入口', '真实渲染 · jdreact-jsbundle-JDReactSEP build-web bundle · ProductDetail(type-29 PLUS异业) · mock接口 · 示例数据');

  // 点"立即兑换" → 当页二次确认框（虚拟类 type-29 走 SubmitExchange）
  await page.getByText('立即兑换', { exact: true }).first().click({ timeout: 4000 });
  await page.waitForTimeout(1200);
  await saveSnapshot(page, '02-兑换二次确认', '真实渲染 · 虚拟类当页二次确认提单弹窗(SubmitExchange) · 点"确定"后提交兑换');

  // 点"确定" → 提交 → 命中风控 → 结果弹窗（type-29 真实失败展示位 = JDDialog 结果弹窗）
  await page.getByText('确定', { exact: true }).first().click({ timeout: 3000 });
  await page.waitForTimeout(1800);
  await saveSnapshot(page, '03-风控命中拦截', '真实渲染 · 命中风控后兑换失败结果弹窗(JDDialog) · 文案"请求次数过多，请稍后再试" · type-29真实失败展示位');

  // 补充帧：JDToast 变体（PM 口径"toast"；同文案经真实 JDToast 组件渲染，作形态对照）
  // 重新加载到干净入口页，只触发 JDToast（不带结果弹窗），得到纯粹的"轻提示toast"形态
  await page.goto(target, { waitUntil: 'domcontentloaded', timeout: 45000 });
  await page.waitForTimeout(5000);
  const probe = await page.evaluate((msg) => {
    const root = document.querySelector('#m_common_content'); if (!root) return { ok: false };
    const host = root.firstElementChild || root;
    const key = Object.keys(host).find(k => k.startsWith('__reactFiber$') || k.startsWith('__reactInternalInstance$'));
    if (!key) return { ok: false };
    let top = host[key]; while (top.return) top = top.return;
    const stack = [top]; let n = 0;
    while (stack.length && n < 20000) { const f = stack.pop(); n++; const sn = f.stateNode;
      if (sn && sn.state && Object.prototype.hasOwnProperty.call(sn.state, 'toastShow') && typeof sn.setState === 'function') { sn.setState({ showConfirm: false, showSubmitResult: false, toastShow: true, toast: msg }); return { ok: true }; }
      if (f.child) stack.push(f.child); if (f.sibling) stack.push(f.sibling); }
    return { ok: false };
  }, RISK_MSG);
  await page.waitForTimeout(600);
  await saveSnapshot(page, '04-toast变体', '真实渲染 · 同文案经真实 JDToast 组件渲染(PM口径"toast") · 供文案位形态对照 · fiber probe=' + JSON.stringify(probe));

  await browser.close();
  console.log('DONE');
})().catch(e => { console.error('FATAL', e.message); process.exit(1); });
