# Retesting and regression

No fix was released during the test window (2.3.5 was still the latest version on 21 December), so there is
no fix verification. Instead, every defect was reproduced again, the older ones were compared with the previous
release, and the features around them were re-run.

## Second round on 21 December: current and previous release

Each signed-out defect was run again in new, empty profiles, 2.3.5 and 2.3.4 side by side.

| Defect | 2.3.5 (new profile) | 2.3.4 (new profile) | Evidence |
| --- | --- | --- | --- |
| BUG-001 | Reproduced | Reproduced | [screenshot](../evidence/retest/bug001-on-2.3.5-and-2.3.4.png) |
| BUG-002 | Reproduced | Reproduced | [screenshot](../evidence/retest/bug002-on-2.3.5-and-2.3.4.png) |
| BUG-003 | Reproduced | Reproduced | [screenshot](../evidence/retest/bug003-on-2.3.5-and-2.3.4.png), [log](../evidence/logs/retest-bug003-output-channel-both-versions.txt) |
| BUG-004 | Reproduced | Reproduced | [screenshot](../evidence/retest/bug004-on-2.3.5-and-2.3.4.png) |
| BUG-005 | Reproduced | Reproduced | [screenshot](../evidence/retest/bug005-on-2.3.5-and-2.3.4.png) |
| BUG-006 | Five `Code Zero:` titles | The same five | [manifests](../evidence/logs/retest-bug006-command-titles-both-versions.txt) |

None of BUG-001 to BUG-006 is new in 2.3.5. BUG-007 and BUG-008 need a signed-in profile and were not compared;
BUG-009 to BUG-012 were tested on 2.3.5 only.

## Defects found in the second round

| Defect | Runs | After a restart of VS Code | Result |
| --- | --- | --- | --- |
| BUG-009 | 5 plans: check failing and passing, the agent's files and the tester's own | Runs 3, 5 and 6 | Reproduced 5 of 5 |
| BUG-010 | 3 merges | Third merge | Reproduced 3 of 3 |
| BUG-011 | Measured and clicked after a window reload | Measured again | Reproduced 3 of 3 |
| BUG-012 | 4 commits | 3 of them | Reproduced 4 of 4 |

## First round: reproduction retests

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
| An edit was applied although its approval had just been declined | The input recorder showed a real mouse click on `Allow`, made by a person at the screen. The approval prompt had worked |
| The agent ignores the reason typed when declining (first seen as a defect) | It followed the reason in a second session, so it is recorded as [OBS-09](../bug-reports/README.md), not a defect |
| A new session shows another conversation's messages | Three attempts did not reproduce it, and a person's input could not be ruled out ([OBS-08](../bug-reports/README.md)) |
| A function cannot be traced by name (first drafted as a defect) | Chat does it; only the Functions tab has no way in. Kept as IMP-14 |
| Git Tree starts a sign-in by itself | Caused by the test driver's keystrokes |
| Searching `CodeZero` misses the `Code Zero:` commands | Wrong; the palette matches both. Only the reverse search is affected |
| An invalid OpenRouter key stays saved | Wrong; status reports not connected afterwards |
| First launch opens the browser by itself | Not reproduced in two controlled launches (kept as OBS-01) |
| Sign-in times out despite `You can take your time` (first drafted as a defect) | Withdrawn after timing it: the limit is about 20 minutes and ends with a clear message (ONB-11). Kept only as IMP-08 |
| Switching to another application resets the waiting screen | Not supported: the screen survived one focus test, and in the other it had reset before focus left ([log](../evidence/logs/signin-focus-test.log)) |

A person at the screen also pressed buttons during some of the first plan runs (`Run all` and the branch question).
This does not change what Code0 put in its commits, which was read from git. The test windows were then retitled
`AUTOMATED TEST - do not click`, and the recorder is in [tools/driver](../tools/driver).

## Regression suite for the next build

Start with the cases where a failure loses work, in a disposable clone with pushing disabled:
PLN-06, PLN-07, PLN-08, GIT-05, then PLN-01, PLN-03, PLN-04, ACC-03 and ACC-04.

Then, after any new version: INS-01, INS-02, INS-08, ONB-02, ONB-03, ONB-04, ONB-09, ONB-10, REP-05,
ERR-04, ERR-05, ERR-09, USE-01. Signed in, add ONB-06, ONB-07, REP-01, REP-04, FIL-05, FIL-06, GIT-01 and ERR-08. With a chat provider, add FIL-02, XFM-02, FUP-02, ACC-02, PLN-09 and PLN-10.
