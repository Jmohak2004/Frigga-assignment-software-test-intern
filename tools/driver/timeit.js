// Time a pending sign-in in the normal flow and prove no one touched the window.
const { chromium } = require('playwright-core');
const E = require('path').resolve(__dirname, '../../evidence');
(async () => {
  const b = await chromium.connectOverCDP('http://127.0.0.1:9222');
  const page = b.contexts()[0].pages()[0];
  const stamp = () => new Date().toTimeString().slice(0, 8);
  const frameWith = async (s) => { for (const f of page.frames()) { const t = await f.evaluate(() => document.body ? document.body.innerText : '').catch(() => ''); if (t.includes(s)) return f; } return null; };
  await page.keyboard.press('Meta+Shift+P');
  const box = page.locator('.quick-input-widget input'); await box.waitFor({ state: 'visible' });
  await box.fill('>CodeZero: Sign In'); await page.waitForTimeout(900);
  await page.locator('.quick-input-list .monaco-list-row', { hasText: 'CodeZero: Sign In' }).first().click();
  const start = Date.now(); console.log(stamp(), 'sign-in started');
  const open = page.getByRole('button', { name: 'Open', exact: true });
  if (await open.waitFor({ timeout: 5000 }).then(() => true, () => false)) { await open.click(); console.log(stamp(), 'VS Code asked to open the site; chose Open'); }
  else console.log(stamp(), 'no VS Code prompt');
  await page.waitForTimeout(1500);
  // count input from here on, in the workbench and in every webview frame
  for (const f of page.frames()) await f.evaluate(() => { window.__input = 0; for (const ev of ['mousedown', 'keydown']) window.addEventListener(ev, () => window.__input++, true); }).catch(() => {});
  if (!(await frameWith('Waiting for you to finish'))) { console.log('waiting screen not shown'); return b.close(); }
  console.log(stamp(), 'waiting screen shown');
  while (Date.now() - start < 20 * 60000) { await page.waitForTimeout(3000); if (!(await frameWith('Waiting for you to finish'))) break; }
  const secs = Math.round((Date.now() - start) / 1000);
  const toasts = (await page.locator('.notification-list-item-message').allInnerTexts()).join(' || ');
  let input = 0; for (const f of page.frames()) input += await f.evaluate(() => window.__input || 0).catch(() => 0);
  console.log(stamp(), `waiting screen ended after ${secs}s`);
  console.log('mouse/key events received by the window while waiting:', input);
  console.log('notifications:', toasts || '(none)');
  await page.screenshot({ path: E + '/onboarding/signin-timeout-measured.png' });
  await b.close();
})();
