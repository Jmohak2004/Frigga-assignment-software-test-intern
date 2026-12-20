// Raw CDP access to VS Code webviews.  node --experimental-websocket web.js [js-expression]
// The expression runs with `d` bound to the webview's inner document.
(async () => {
  const targets = await (await fetch('http://127.0.0.1:' + (process.env.PORT || 9222) + '/json/list')).json();
  const expr = process.argv[2] || 'd.body.innerText';
  for (const [i, t] of targets.filter(t => t.type === 'iframe').entries()) {
    const ws = new WebSocket(t.webSocketDebuggerUrl);
    await new Promise((ok, no) => { ws.onopen = ok; ws.onerror = no; });
    const res = await new Promise(ok => {
      ws.onmessage = m => { const j = JSON.parse(m.data); if (j.id === 1) ok(j.result); };
      ws.send(JSON.stringify({ id: 1, method: 'Runtime.evaluate', params: { returnByValue: true, awaitPromise: true,
        expression: `(async()=>{const f=document.querySelector('iframe'); const d=f?f.contentDocument:document; return ${expr}})()` } }));
    });
    console.log(`== webview ${i} ${t.url.match(/extensionId=([^&]+)/)?.[1]} ${t.url.match(/purpose=([^&]+)/)?.[1] || ''}`);
    console.log(res.exceptionDetails ? res.exceptionDetails.exception.description : res.result.value);
    ws.close();
  }
})();
