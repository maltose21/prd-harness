const fs = require('node:fs');
const path = require('node:path');
const { createSsaAuth } = require(path.join(process.env.ZEROCODE_SKILLS_ROOT, 'read-joyspace/scripts/lib/skill-runtime-client.js'));
const root = process.argv[2];
const auth = createSsaAuth({ skillName: 'read-joyspace' });
(async () => {
  await auth.ensureAuth();
  const manifest = [];
  for (const doc of ['BPRD', '旧BRD', '旧PRD']) {
    const source = JSON.parse(fs.readFileSync(path.join(root, doc, 'response.json'), 'utf8')).result.data;
    const urls = [...new Set([...source.content.content.matchAll(/!\[[^\]]*\]\((https:\/\/apijoyspace\.jd\.com\/[^)]+)\)/g)].map(x => x[1]))];
    for (const url of urls) {
      const id = url.match(/files\/([^/]+)/)[1];
      const dir = path.join(root, doc, '图示', id);
      fs.mkdirSync(dir, { recursive: true });
      const response = await fetch(url, { headers: auth.buildHeaders(), redirect: 'manual' });
      if (auth.isAuthFailureResponse(response)) await auth.throwAuthRequired('图示读取需要登录');
      let imageResponse = response;
      if ([301, 302, 303, 307, 308].includes(response.status)) {
        const location = new URL(response.headers.get('location'), url);
        if (!['http:', 'https:'].includes(location.protocol)) throw new Error('非网页附件地址');
        imageResponse = await fetch(location, { redirect: 'follow' });
      }
      if (!imageResponse.ok) throw new Error(`图示请求失败 ${imageResponse.status}`);
      const type = imageResponse.headers.get('content-type') || '';
      if (!type.startsWith('image/')) throw new Error(`非图像响应 ${type}`);
      const bytes = Buffer.from(await imageResponse.arrayBuffer());
      const extension = type.includes('jpeg') ? 'jpg' : type.includes('webp') ? 'webp' : 'png';
      const target = path.join(dir, `原图.${extension}`);
      fs.writeFileSync(target, bytes);
      manifest.push({ doc, id, source: url, file: path.relative(root, target), bytes: bytes.length, type });
      fs.writeFileSync(path.join(root, '图示清单.json'), JSON.stringify(manifest, null, 2));
      console.log(JSON.stringify({ doc, id, bytes: bytes.length }));
    }
  }
})().catch(e => { console.error(JSON.stringify({ error: e.message, code: e.code })); process.exitCode = 1; });
