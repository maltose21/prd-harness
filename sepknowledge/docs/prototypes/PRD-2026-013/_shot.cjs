// PRD-2026-013 shop 真实渲染截图脚本（自建，路径A）
// 目标：真实渲染「活动商品列表(活动库存列齿轮)」入口页 + 「设置库存任务」单条现状弹窗
const { chromium } = require(require('os').homedir() + '/.npm-global/lib/node_modules/playwright');
const fs = require('fs');

const OUT = '/Users/cuizhaoming1/Documents/trae_projects/sepknowledge/docs/prototypes/PRD-2026-013';
const BASE = 'http://localhost:8099/sep';

// ---- mock 数据 ----
const businessTypesMap = { 99: '京东健康' };
const metadata = {
  activityType: { 1: '普通兑换活动', 2: '积分加价购' },
  allExchangeWareType: { 1: '京东商品', 6: '自定义商品', 17: '伊藤商品' },
  wareStatus: { 1: '上架', 0: '下架' },
  returnStatus: { 0: '-', 1: '已退' },
  deliveryMode: { 1: '京东物流' },
  linePrice: { 1: '元' },
};
const activityWares = [
  { id: 5001, wareBusinessId: '100012043002', wareShowName: '京东健康 维生素C 60片', activityId: 88001, activityName: '健康818大促', exchangeScore: 1200, payAmount: 0, alreadyExchangeQty: 320, stock: 480, preStock: 0, exchangeStatus: 1, exchangeWareType: 1, wareStatus: 1, weight: 10, spuId: 700001 },
  { id: 5002, wareBusinessId: '100012043118', wareShowName: '京东健康 钙片 90粒', activityId: 88001, activityName: '健康818大促', exchangeScore: 1500, payAmount: 0, alreadyExchangeQty: 210, stock: 260, preStock: 0, exchangeStatus: 1, exchangeWareType: 1, wareStatus: 1, weight: 8, spuId: 700002 },
  { id: 5003, wareBusinessId: '100012043225', wareShowName: '京东健康 益生菌 30袋', activityId: 88001, activityName: '健康818大促', exchangeScore: 900, payAmount: 0, alreadyExchangeQty: 90, stock: 130, preStock: 0, exchangeStatus: 1, exchangeWareType: 1, wareStatus: 1, weight: 6, spuId: 700003 },
];
// 单条现状弹窗：设置库存任务列表（真实字段：补充时间/补充数量/删除）
const inventoryJobList = {
  totalCount: 2, isStock: 480,
  inventoryJobResults: [
    { id: 9001, businessType: 99, activityId: 88001, wareBusinessId: '5001', wareId: 5001, supplementDate: '2026-08-18 10:00:00', stock: 200, spuId: 700001 },
    { id: 9002, businessType: 99, activityId: 88001, wareBusinessId: '5001', wareId: 5001, supplementDate: '2026-08-18 14:00:00', stock: 150, spuId: 700001 },
  ],
};

const activityObj = { id: 88001, activityName: '健康818大促', activityType: 1, status: 1, businessType: 99,
  startTime: '2026-08-01 00:00:00', endTime: '2026-08-31 23:59:59', showStartTime: '2026-07-25 00:00:00' };
function mockFor(url) {
  if (url.includes('allBusTypesByUser')) return { businessTypesMap };
  if (/[lL]oadMetadata|metadata|metaData/.test(url)) return metadata;
  if (url.includes('businessInfoAndConfig') || url.includes('InfoAndConfig')) return { business: { businessGroup: 7001 }, businessOrderConfigDtoList: [] };
  if (url.includes('getBusinessDetail') || url.includes('businessDetail')) return { business: { businessGroup: 7001, businessType: 99, orderType: 0 }, memberLevelInfoMap: {} };
  if (url.includes('erchantInfo') || url.includes('BusinessCounterList') || url.includes('ounterList')) return [];
  if (url.includes('getActivityWareList') || url.includes('activityWare/list') || url.includes('ware/list')) return { totalCount: activityWares.length, activityWares };
  if (url.includes('getActivityDetail') || url.includes('activityDetail')) return { activity: activityObj, childrenActivityList: null };
  if (url.includes('getActivity') || url.includes('activity/detail')) return { activity: activityObj };
  if (url.includes('inventory/job/list')) return inventoryJobList;
  return {};
}

(async () => {
  const browser = await chromium.launch();
  const ctx = await browser.newContext({ viewport: { width: 1440, height: 900 }, deviceScaleFactor: 2 });
  const page = await ctx.newPage();

  await page.route('**/*', route => {
    const req = route.request();
    const url = req.url();
    const rt = req.resourceType();
    if (['document','script','stylesheet','image','font','media'].includes(rt) || url.includes('localhost:8099')) {
      if (rt !== 'xhr' && rt !== 'fetch') return route.continue();
    }
    // XHR/fetch → mock
    const data = mockFor(url);
    return route.fulfill({ status: 200, contentType: 'application/json',
      body: JSON.stringify({ errCode: 0, code: 0, success: true, data }) });
  });

  page.on('pageerror', e => console.log('PAGEERR:', e.message));
  page.on('requestfailed', r => { if (r.url().includes('localhost')) console.log('REQFAIL:', r.url()); });

  // set cookies so app doesn't try login redirect
  await ctx.addCookies([
    { name: 'tenantCode', value: '99', domain: 'localhost', path: '/' },
  ]);

  // ---- 截图1：真实入口页——活动商品列表（活动库存列齿轮）----
  const detailUrl = `${BASE}/#/event/detail?id=88001&businessType=99`;
  console.log('goto', detailUrl);
  await page.goto(detailUrl, { waitUntil: 'networkidle', timeout: 45000 });
  await page.waitForTimeout(3500);
  const appLen = await page.evaluate(() => (document.querySelector('#app')?.innerHTML || '').length);
  console.log('#app innerHTML len =', appLen);
  await page.screenshot({ path: `${OUT}/00-真实入口-活动商品列表.png`, fullPage: true });
  console.log('shot 00 done');

  await browser.close();
})().catch(e => { console.error('FATAL', e); process.exit(1); });
