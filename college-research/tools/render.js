// Render a URL in headless Chromium and write either the PDF/binary bytes or the visible page text.
// usage: node render.js <url> <outfile>   -> prints one JSON line {status,type,final,error}
const { chromium } = require('playwright');
const fs = require('fs');
(async () => {
  const [url, out] = process.argv.slice(2);
  let browser;
  try {
    browser = await chromium.launch();
    const ctx = await browser.newContext({ userAgent: 'Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/126.0 Safari/537.36', acceptDownloads: true });
    // Binary first: if the URL serves a PDF/Excel file, save the bytes.
    try {
      const r = await ctx.request.get(url, { timeout: 60000 });
      const type = (r.headers()['content-type'] || '').toLowerCase();
      if (/pdf|spreadsheet|excel|officedocument|octet-stream/.test(type)) {
        fs.writeFileSync(out, await r.body());
        console.log(JSON.stringify({ status: r.status(), type, final: r.url() }));
        await browser.close(); return;
      }
    } catch (e) { /* fall through to page render */ }
    const page = await ctx.newPage();
    const resp = await page.goto(url, { waitUntil: 'domcontentloaded', timeout: 60000 });
    try { await page.waitForLoadState('networkidle', { timeout: 15000 }); } catch (e) {}
    await page.waitForTimeout(2500);
    // Open collapsed accordions so their text is present.
    try { await page.$$eval('details', ds => ds.forEach(d => d.open = true)); } catch (e) {}
    const text = await page.evaluate(() => document.body ? document.body.innerText : '');
    const links = await page.$$eval('a[href]', as => as.map(a => [(a.innerText || '').trim().slice(0, 100), a.href]));
    fs.writeFileSync(out, 'BROWSER_TEXT\n' + text + '\n@@LINKS@@\n' + JSON.stringify(links));
    console.log(JSON.stringify({ status: resp ? resp.status() : 0, type: 'text/html', final: page.url() }));
  } catch (e) {
    console.log(JSON.stringify({ status: 0, type: '', final: url, error: String(e).slice(0, 300) }));
  } finally { if (browser) await browser.close(); }
})();
