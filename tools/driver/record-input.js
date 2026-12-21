// node record-input.js install|dump  -- record every click and key press in the window and its webviews,
// with whether it was trusted input, to tell the driver's actions from a person's.
const { chromium } = require('playwright-core');
(async () => {
  const b = await chromium.connectOverCDP('http://127.0.0.1:' + (process.env.PORT || 9333));
  const p = b.contexts().flatMap(c => c.pages()).find(p => p.url().includes('workbench'));
  let n = 0; const all = [];
  for (const f of p.frames()) {
    const r = await f.evaluate(mode => {
      if (mode === 'install' && !window.__ev) {
        window.__ev = [];
        for (const t of ['mousedown', 'keydown']) window.addEventListener(t, e => window.__ev.push(
          [new Date().toTimeString().slice(0, 8), t, e.key || (e.clientX + ',' + e.clientY), (e.target.innerText || e.target.tagName || '').slice(0, 30), e.isTrusted]), true);
      }
      return window.__ev || null;
    }, process.argv[2]).catch(() => null);
    if (r) { n++; all.push(...r); }
  }
  console.log('frames watched: ' + n);
  if (process.argv[2] === 'dump') all.sort().forEach(e => console.log(e.join(' | ')));
  await b.close();
})();
