// Minimal CDP driver for the sandboxed VS Code.  node drv.js <action> [args]
const { chromium } = require('playwright-core');
(async () => {
  const b = await chromium.connectOverCDP('http://127.0.0.1:' + (process.env.PORT || 9222));
  const pages = b.contexts().flatMap(c => c.pages());
  const page = pages.find(p => p.url().includes('workbench')) || pages[0];
  const [act, ...a] = process.argv.slice(2);
  const sleep = ms => page.waitForTimeout(ms);
  const actions = {
    async shot() { await page.screenshot({ path: a[0], scale: 'css' }); },
    async hires() { await page.screenshot({ path: a[0] }); },
    async click() { await page.mouse.click(+a[0], +a[1]); await sleep(1200); },
    async key() { for (const k of a) { await page.keyboard.press(k); await sleep(500); } },
    async type() { await page.keyboard.type(a[0], { delay: 25 }); await sleep(800); },
    async cmd() { // run a command palette entry; refuses to press Enter unless the palette is open on it
      await page.locator('.monaco-workbench .part.statusbar').click({ position: { x: 600, y: 10 } });
      await page.keyboard.press('Meta+Shift+P');
      const box = page.locator('.quick-input-widget input');
      await box.waitFor({ state: 'visible', timeout: 4000 });
      await box.fill('>' + a[0]); await sleep(900);
      const rows = page.locator('.quick-input-list .monaco-list-row');
      const norm = s => s.replace(/\s+/g, ' ').trim().toLowerCase().replace(/ (recently used|other commands|similar commands)$/, '');
      const names = (await rows.allInnerTexts()).map(norm);
      const i = names.indexOf(norm(a[0]));
      if (i < 0) { await page.keyboard.press('Escape'); throw new Error('no exact entry; saw: ' + names.slice(0, 5).join(' / ')); }
      console.log('ran: ' + names[i]);
      await rows.nth(i).click(); await sleep(+(a[1] || 2000));
    },
    async text() { // visible text of workbench and every webview frame
      for (const f of page.frames()) {
        const t = await f.evaluate(() => document.body ? document.body.innerText : '').catch(() => '');
        if (t.trim()) console.log(`--- frame ${f.url().slice(0, 60)}\n${t.slice(0, +(a[0] || 3000))}`);
      }
    },
    async tabs() { console.log((await page.locator('.tabs-container .tab').allInnerTexts()).map(s => s.trim()).join(',') || '(no editor tabs)'); },
    async wait() { await sleep(+a[0]); },
  };
  // chain actions with "--"
  await actions[act]();
  await b.close();
})().catch(e => { console.error(e.message); process.exit(1); });
