# Retesting and regression

No fix was released during the test window (2.3.5 is the version published on 18 December 2026), so there is
no fix verification. What was repeated, and why, is below.

## Reproduction retests

| Defect | First run | Retest | Result |
| --- | --- | --- | --- |
| BUG-001 | No folder open | Same window again, then after restart with a Git folder open | Reproduced 3 of 3 |
| BUG-002 | Screen reset on its own during a timed run | Two controlled runs using `Refresh Files`, each after a restart | Reproduced 2 of 2 |
| BUG-003 | `Invalid URL` failure | Two `Login timed out` failures, separate sessions | None is logged |
| BUG-001 | Three signed-out runs | Two more signed in, with the repository indexed, the second after a restart | Reproduced 5 of 5 |
| BUG-007 | First look at the Functions tab | After a restart | Same count (18) both times |
| BUG-008 | First look at the Functions tab | After a restart | Same label both times |
| BUG-004 | Profile t1 | After restart, new profile | Reproduced |
| BUG-005 | Profile t1 | After restart, new profile | Reproduced |

## Retests after a change to the test environment

| Change | Re-run | Result |
| --- | --- | --- |
| Added `code0.repoScanExclude` for personal folders | First launch, checked the discovery log | Repositories found fell from 85 to 4; first launch behaved as before |
| Uninstalled and reinstalled Code0 | Activity Bar icon and sign-in tab | Both return (INS-08) |
| Set `code0.backendUrl` to an unreachable address, then restored it and restarted | Graph, Functions, Git Tree, session state | Clear errors while unreachable, normal graph after restoring (ERR-08) |
| Fixed the test driver (it could press a focused button when the palette had not opened) | Git Tree and view commands | An apparent "Git Tree starts a sign-in" result did not reproduce and was discarded |

## Results discarded rather than reported

| Apparent finding | Why it was rejected |
| --- | --- |
| Git Tree starts a sign-in by itself | Caused by the test driver's keystrokes |
| Searching `CodeZero` misses the `Code Zero:` commands | Wrong; the palette matches both. Only the reverse search is affected |
| An invalid OpenRouter key stays saved | Wrong; status reports not connected afterwards |
| First launch opens the browser by itself | Not reproduced in two controlled launches (kept as OBS-01) |
| Sign-in times out despite `You can take your time` (first drafted as a defect) | Withdrawn after timing it: the limit is about 20 minutes and ends with a clear message (ONB-11). Kept only as IMP-08 |
| Switching to another application resets the waiting screen | Not supported: the screen survived one focus test, and in the other it had reset before focus left ([log](../evidence/logs/signin-focus-test.log)) |

## Regression suite for the next build

Run in this order after any new version: INS-01, INS-02, INS-08, ONB-02, ONB-03, ONB-04, ONB-09, ONB-10, REP-05,
ERR-04, ERR-05, ERR-09, USE-01. Signed in, add ONB-06, ONB-07, REP-01, REP-04, FIL-05, FIL-06, GIT-01 and ERR-08. With a chat provider, add FIL-02, XFM-02, FUP-02, ACC-02, ACC-03 and ACC-04.
