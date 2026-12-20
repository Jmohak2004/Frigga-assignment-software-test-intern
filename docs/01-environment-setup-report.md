# Environment and setup report

**Tester:** Mohak Jaiswal. **Test date:** 20 December 2026 (IST).

## Environment

| Item | Value |
| --- | --- |
| Operating system | macOS 26.6.2 (25G83), arm64 |
| Hardware | Apple M4, 16 GB RAM |
| VS Code | 1.151.1 (5333c1dd) |
| Code0 extension | `frigga.code0` 2.3.5, build 53 (944a9ce), installed from the Marketplace |
| Default browser | Safari |
| Authentication | Signed out for the first part of the run, then signed in with a Frigga account in an organisation (browser step done by the tester) |
| Chat provider | The tester's own Claude CLI, selected by default in Code0 (Sonnet 5.5, `asks first`), used with the tester's permission. About 25 questions were sent |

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

Individual cases change one further setting where their steps say so (`code0.accountsUrl`, `code0.backendUrl`,
`code0.repoScanRoots`, `code0.repoScanDepth`); each was restored afterwards.

Opening the template made VS Code offer the workspace's recommended extensions, and they were installed in the isolated
profile (Python, Ruff, Biome, Tailwind CSS, Playwright, GitHub Actions and others). They are unrelated to Code0. BUG-001
was reproduced both before and after they were installed.

The template's own `.claude` and `.agents` folders are part of the repository and were left untouched.

## How the UI was driven

VS Code was started with a remote-debugging port, and a small script
([tools/driver](../tools/driver)) ran palette commands, typed input and took the screenshots. Where the driver
itself could affect a result, the run was discarded and repeated.
