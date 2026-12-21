# Environment and setup report

**Tester:** Mohak Jaiswal. **Test dates:** 20 and 21 December 2026 (IST).

## Environment

| Item | Value |
| --- | --- |
| Operating system | macOS 26.6.2 (25G83), arm64 |
| Hardware | Apple M4, 16 GB RAM |
| VS Code | 1.151.1 (5333c1dd) |
| Code0 extension | `frigga.code0` 2.3.5, build 53 (944a9ce), installed from the Marketplace; still the latest release on 21 December |
| Comparison version | `frigga.code0` 2.3.4 in a separate clean profile, for the signed-out defects only |
| Tools on `PATH` | git and Python 3.13; `ruff` and `mypy` not installed |
| Default browser | Safari |
| Authentication | Signed out for the first part of the run, then signed in with a Frigga account in an organisation (browser step done by the tester) |
| Chat provider | The tester's own Claude CLI, selected by default in Code0 (Sonnet 5.5, medium effort; `Auto` and `Planned` modes), used with the tester's permission. About 25 questions and six plans |

Code0 link: <https://marketplace.visualstudio.com/items?itemName=frigga.code0>

## Repositories

| Use | Repository |
| --- | --- |
| Selected public repository, for the signed-in cases | <https://github.com/fastapi/full-stack-fastapi-template> at `19245037d83a87900fa78a23940a315cc98c8cc4` (253 tracked files) |
| Scratch fixtures, for the signed-out cases | A two-file Python Git repository and a plain non-Git folder |

The selected repository was chosen because it has Python and TypeScript, HTTP routes, database models and
frontend-to-backend calls, which gives Code0's cross-file and dependency features something real to be right
or wrong about. It was added to the organisation's graph and indexed at that commit (220 files, 591 symbols).

## Setup steps performed

1. `code --install-extension frigga.code0`, then confirmed the version with `--list-extensions --show-versions`
   ([log](../evidence/logs/ins07-uninstall-reinstall.log) of a repeat install).
2. Started VS Code with a dedicated user-data directory, extensions directory and HOME, so existing settings and
   extensions could not affect results.
3. Opened the CodeZero view and ran the signed-out test cases.
4. Started sign-in. The browser opens `https://ai.frigga.cloud/` using an authorisation-code flow with PKCE, and
   returns to a listener on `127.0.0.1`. The first attempts timed out while the account was being created; a later one succeeded.
5. Reopened VS Code on the FastAPI template, added it to the graph and ran the signed-in cases.

## Settings changed from default

| Setting | Why |
| --- | --- |
| `chat.disableAIFeatures: true` | Hide VS Code's own Copilot prompts so they are not mistaken for Code0 |
| `window.dialogStyle: custom` | Make dialogs visible in screenshots |
| `code0.repoScanExclude` | Keep the tester's personal repositories out of the test. Code0 searches the real home folder even when `HOME` is redirected |
| `window.title` | Mark the automated test windows so nobody clicks in them by mistake |

Individual cases change one further setting where their steps say so (`code0.accountsUrl`, `code0.backendUrl`,
`code0.repoScanRoots`, `code0.repoScanDepth`); each was restored afterwards.

Opening the template made VS Code offer the workspace's recommended extensions, and they were installed in the isolated
profile (Python, Ruff, Biome, Tailwind CSS, Playwright, GitHub Actions and others). They are unrelated to Code0. BUG-001
was reproduced both before and after they were installed.

The template's own `.claude` and `.agents` folders are part of the repository and were left untouched.

The clone's push URL was set to a dummy value, so nothing Code0 committed or offered to push could leave the machine.
The plan and Git Tree tests created `code0/*` branches in the clone; `master` was reset to `1924503` afterwards.

## How the UI was driven

VS Code was started with a remote-debugging port, and a small script
([tools/driver](../tools/driver)) ran palette commands, typed input and took the screenshots. Where the driver
itself could affect a result, the run was discarded and repeated. A person at the screen also clicked in the window
during a few runs; a click and key recorder was used to tell those apart ([retest notes](04-retest-and-regression.md)).
