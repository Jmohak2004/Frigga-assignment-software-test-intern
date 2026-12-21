# Test driver

Scripts used to drive an isolated VS Code over the Chrome DevTools Protocol (macOS).
Needs Node 20+ and `npm i playwright-core@1`.

| Script | Purpose |
| --- | --- |
| `launch.sh` | Start VS Code with its own profile, HOME and debug port |
| `drv.js` | Screenshot, click, type, run a palette command, read visible text |
| `web.js` | Evaluate an expression inside CodeZero's webviews (`node --experimental-websocket`) |
| `timeit.js` | Time a pending sign-in while counting any input to the window |
| `record-input.js` | Record every click and key press, to rule out input from a person at the screen |

`drv.js cmd` runs a command only if the palette is open and contains that exact title, so a stray keystroke
cannot press a button in the extension and create a false finding.
