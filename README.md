# Code0 (CodeZero AI IDE): QA assessment

Practical assessment for the **Software Test Engineer Intern** role at Frigga Cloud.
**Candidate:** Mohak Jaiswal. **Tested:** 20 and 21 December 2026.

| Item | Detail |
| --- | --- |
| Product under test | [Code0 VS Code extension](https://marketplace.visualstudio.com/items?itemName=frigga.code0) `frigga.code0` 2.3.5, build 53 (944a9ce) |
| Environment | VS Code 1.151.1 (arm64), macOS 26.6.2, Apple M4 |
| Repository opened in Code0 | [fastapi/full-stack-fastapi-template](https://github.com/fastapi/full-stack-fastapi-template) at `1924503` |
| Single-file deliverables | [PDF report](submission/Code0_QA_Report.pdf) and [Excel workbook](submission/Code0_QA_TestCases_Bugs.xlsx) |

The repository opened inside Code0 is only a test fixture. It is not itself being assessed.

## Verdict

<!-- results:start -->
**77 test cases: 53 Pass, 24 Fail, 0 Blocked. 12 defects, 18 usability improvements, 3 feature requests.** Defects by severity: 1 S1 Critical, 7 S3 Moderate, 4 S4 Minor.
<!-- results:end -->

Reading code is Code0's strength and its approval prompts held in every trial. Its task commits are not safe to rely
on yet.

**Fix first**

1. [BUG-009](bug-reports/BUG-009.md): a task commit sweeps up your own uncommitted files, including untracked ones,
   and the chat says nothing was committed.
2. [BUG-010](bug-reports/BUG-010.md): one click in the branch list merges with no confirmation.
3. [BUG-002](bug-reports/BUG-002.md): a live sign-in attempt is shown as not started, so a new user can break it.

**What works well**

- 15 of 18 chat answers checked line by line against the source had no error; the other three had small slips.
- A function that does not exist and a false premise were both called out, and uncommitted code was labelled as such.
- Every edit and every undeclared command waited for approval, and a declined edit left the file untouched.

## The headline defect in one screen

The tester had two unrelated, uncommitted files, then approved a one-task plan to add one constant. Code0 committed
on its own (trimmed from the [full git output](evidence/logs/bug009-task-commit-git-output.txt)):

```text
$ git status --short          # before approving: the tester's own, unrelated work
 M README.md
?? my-private-notes.txt

$ git log --stat -1           # after Code0 committed the task
9829cbd Add QA_BANNER = 1 to security.py
 .code0/tasks/6b28c90218b0984e7714cd52.md | 14 ++++++++++++++
 README.md                                |  2 ++
 backend/app/core/security.py             |  1 +
 my-private-notes.txt                     |  2 ++
 4 files changed, 19 insertions(+)
```

The chat then said `I haven't committed it`. A dummy API key file was committed the same way in a later run.
Steps to reproduce are in [BUG-009](bug-reports/BUG-009.md).

## Where each requirement is answered

| Asked for | Where |
| --- | --- |
| Environment and setup report | [docs/01-environment-setup-report.md](docs/01-environment-setup-report.md) |
| GitHub repository used for testing | [fastapi/full-stack-fastapi-template](https://github.com/fastapi/full-stack-fastapi-template) |
| At least 25 test cases, with all seven fields | [test-cases/README.md](test-cases/README.md), [CSV](test-cases/test-cases.csv), [Excel](submission/Code0_QA_TestCases_Bugs.xlsx) |
| Scenario coverage matrix | [docs/03-scenario-coverage-matrix.md](docs/03-scenario-coverage-matrix.md), also shown below |
| A report for each confirmed defect | [bug-reports/](bug-reports/README.md) |
| Defects kept apart from improvements and feature requests | [bug-reports/README.md](bug-reports/README.md) |
| Screenshots and recordings | [evidence/](evidence/), linked from each defect and test case |
| Retesting and regression | [docs/04-retest-and-regression.md](docs/04-retest-and-regression.md) |
| Code0 usage reflection, 3 to 5 examples | [docs/05-code0-usage-reflection.md](docs/05-code0-usage-reflection.md) |

## About this project

Code0 is Frigga's VS Code extension. It adds a Git Tree, a chat that runs on the user's own coding agent, Functions
(feature traces), Tasks (plans that are approved, built and committed) and a Graph of a team's repositories. This
project is a black-box test of it: does it work, is what it says true, and is it safe to let it change a repository?

The FastAPI template was chosen because it has Python and TypeScript, HTTP routes, database models and
frontend-to-backend calls, so Code0's cross-file and dependency features have something real to be right or wrong about.

### How it was tested

- **Isolated setup.** A dedicated VS Code profile, extensions folder and `HOME`, so earlier settings could not affect results.
- **Specification.** Code0's published README and manifest say what should happen. The extension's code was not inspected.
- **Independent checks.** Claims were verified with `git grep`, `git log`, `git diff`, the source files and `lsof`.
  Code0 was never used to verify itself.
- **Defect rule.** A finding is a defect only if it breaks documented behaviour, loses data, misleads or blocks a
  workflow, **and** reproduces at least twice, the second time after restarting VS Code. The rest is recorded as an
  improvement, feature request or observation.
- **Safety.** The fixture clone had pushing disabled, and only dummy keys and notes were used.
- **Driver.** Scripts in [tools/driver](tools/driver) ran the UI and took screenshots. Results the driver or a person at
  the screen could have caused were [discarded](docs/04-retest-and-regression.md).

## Scenario coverage

<!-- coverage:start -->
| Scenario | Test cases | Pass | Fail | Blocked | Total | Defects |
| --- | --- | --- | --- | --- | --- | --- |
| Installation and configuration | INS-01, INS-02, INS-03, INS-04, INS-05, INS-06, INS-07, INS-08 | 8 | 0 | 0 | 8 | - |
| Onboarding and authentication | ONB-01, ONB-02, ONB-03, ONB-04, ONB-05, ONB-06, ONB-07, ONB-08, ONB-09, ONB-10, ONB-11, ONB-12 | 9 | 3 | 0 | 12 | BUG-002, BUG-005 |
| Repository understanding | REP-01, REP-02, REP-03, REP-04, REP-05, REP-06 | 5 | 1 | 0 | 6 | BUG-001 |
| File and function investigation | FIL-01, FIL-02, FIL-03, FIL-04, FIL-05, FIL-06, FIL-07 | 4 | 3 | 0 | 7 | BUG-007, BUG-008 |
| Cross-file and module investigation | XFM-01, XFM-02 | 2 | 0 | 0 | 2 | - |
| Dependency and relationship investigation | DEP-01, DEP-02, DEP-03 | 3 | 0 | 0 | 3 | - |
| Repeated and follow-up questions | FUP-01, FUP-02, FUP-03, FUP-04 | 3 | 1 | 0 | 4 | - |
| Accuracy against source | ACC-01, ACC-02, ACC-03, ACC-04, ACC-05 | 4 | 1 | 0 | 5 | - |
| Error handling and recovery | ERR-01, ERR-02, ERR-03, ERR-04, ERR-05, ERR-06, ERR-07, ERR-08, ERR-09, ERR-10 | 4 | 6 | 0 | 10 | BUG-001, BUG-003, BUG-004 |
| Usability | USE-01, USE-02, USE-03 | 1 | 2 | 0 | 3 | BUG-006 |
| Local Git workflows | GIT-01, GIT-02, GIT-03, GIT-04, GIT-05, GIT-06, GIT-07 | 5 | 2 | 0 | 7 | BUG-010 |
| Planning, approval and task commits | PLN-01, PLN-02, PLN-03, PLN-04, PLN-05, PLN-06, PLN-07, PLN-08, PLN-09, PLN-10 | 5 | 5 | 0 | 10 | BUG-009, BUG-011, BUG-012 |
| **Total** |  | 53 | 24 | 0 | 77 | 12 defects |
<!-- coverage:end -->

No case is Blocked: chat and plan cases were run on the tester's own Claude CLI.

## Defects

Severity: **S1** data loss, security or privacy, or unusable; **S2** a core workflow fails or gives materially wrong
information; **S3** a feature misbehaves with a reasonable workaround; **S4** cosmetic or wording. Priority runs from
**P1** (before the next release) to **P4** (backlog).

<!-- defects:start -->
| ID | Defect | Severity | Priority |
| --- | --- | --- | --- |
| [BUG-009](bug-reports/BUG-009.md) | A task commit takes every change in the working tree, including your own files, under the task's title | S1 Critical | P1 |
| [BUG-001](bug-reports/BUG-001.md) | `CodeZero: Show Repository in Graph` throws a TypeError from the Command Palette | S3 Moderate | P2 |
| [BUG-002](bug-reports/BUG-002.md) | A pending sign-in is reset to `Sign in with Frigga` while the attempt is still live | S3 Moderate | P2 |
| [BUG-010](bug-reports/BUG-010.md) | One click on `merge` in a branch row merges at once, and hovering replaces the branch name with that button | S3 Moderate | P2 |
| [BUG-011](bug-reports/BUG-011.md) | The chat mascot covers the `Review` button on the plan banner | S3 Moderate | P2 |
| [BUG-003](bug-reports/BUG-003.md) | Sign-in failures are not written to the CodeZero output channel | S3 Moderate | P3 |
| [BUG-007](bug-reports/BUG-007.md) | The REST API feature reports 18 routes; its entry files contain 23 | S3 Moderate | P3 |
| [BUG-012](bug-reports/BUG-012.md) | The Tasks `Changes` panel says `Nothing changed yet` after CodeZero has committed | S3 Moderate | P3 |
| [BUG-004](bug-reports/BUG-004.md) | A short OpenRouter key is rejected with a message about its prefix, even when the prefix is correct | S4 Minor | P3 |
| [BUG-005](bug-reports/BUG-005.md) | Sign Out while signed out asks for confirmation and reports "Signed out of CodeZero." | S4 Minor | P3 |
| [BUG-008](bug-reports/BUG-008.md) | The Functions header names the stack as `EXPRESS/FASTIFY` for a FastAPI and React repository | S4 Minor | P3 |
| [BUG-006](bug-reports/BUG-006.md) | Commands and messages mix `Code Zero` and `CodeZero` | S4 Minor | P4 |
<!-- defects:end -->

Every report has a description, environment, steps, expected and actual results, severity, priority, evidence,
impact, a likely cause (inferred, not confirmed), a suggested fix and a workaround.

<!-- suggestions:start -->
<details>
<summary>18 usability improvements (not defects)</summary>

| ID | Suggestion | From |
| --- | --- | --- |
| IMP-01 | Give signed-out notifications a `Sign In` button, and word the indexing-status message about status, not sharing | ONB-08 |
| IMP-02 | `Toggle Inline Blame` should say why nothing happened in a non-Git folder or with no folder | ERR-05, ERR-06 |
| IMP-03 | `CodeZero: Git Tree` toggles the tab closed when already active. Make palette commands always show, and keep toggling to tab icons | GIT-04 |
| IMP-04 | Show the address being opened on the waiting screen, so a wrong self-hosted URL is visible | ERR-01 |
| IMP-05 | Let the local Git Tree work without an account (inline blame already does), or say in the README that it needs one | GIT-01 |
| IMP-06 | Surface `search stopped early` next to the repository list, not only in the output channel (confirmed signed in: the Files view shows no warning) | USE-02 |
| IMP-07 | Name the offending setting in `sign-in failed: Invalid URL` | ERR-02 |
| IMP-08 | State the 20-minute limit on the sign-in waiting screen, which currently says `You can take your time` | ONB-11 |
| IMP-09 | Say that a repository's remote has no commits yet, and that a first push is needed, instead of `Will retry: the remote did not say which branch is its default` | ERR-10 |
| IMP-10 | After `Developer: Reload Window`, reopen the conversation that was active, not the first one in the list | FUP-04 |
| IMP-11 | Say that a task commit adds a `Co-authored-by: Code-Zero` trailer to the user's commit, and let it be turned off; the README does not mention it | PLN-07 |
| IMP-12 | Say that a task note is written to `.code0/` inside the repository and committed. It is rewritten after the commit, so the tree stays modified and the panel reports `uncommitted work` | PLN-07 |
| IMP-13 | In `Auto` mode the empty chat says the agent `cannot touch your code until you approve a plan`, but it edits after one approval with no plan. Word it per mode | ACC-03 |
| IMP-14 | Let the Functions tab start a trace from a typed function name. The README says a trace can start from `a feature or a function by name`; today only chat can | FIL-07 |
| IMP-15 | When a plan is approved, warn that a check command cannot run on this machine (`command not found`) before building | PLN-05 |
| IMP-16 | `Show Indexing Status` should say when the local default branch is ahead of the indexed commit | REP-06 |
| IMP-17 | Show a Git error once, in plain words; the raw output with its `hint:` lines appears inline and again as a notification | GIT-07 |
| IMP-18 | Keep internal agent instructions (`do not call code0_tasks_create`) out of the chat, and wrap long identifiers in the Tasks panel instead of clipping them | PLN-02 |

</details>

<details>
<summary>3 feature requests</summary>

| ID | Request |
| --- | --- |
| FR-01 | A `Copy sign-in link` action on the waiting screen, for users whose default browser is not the one they are signed in to |
| FR-02 | A `Copy diagnostics` command (version, VS Code version, last errors) to attach to support requests |
| FR-03 | Compare Python (Ruff, mypy) check output with the pre-plan baseline, as is already done for ESLint and TypeScript |

</details>
<!-- suggestions:end -->

## Test cases

Each case has an ID, scenario, preconditions, steps, expected result, actual result and status, plus priority, type and
evidence. Full detail is in [test-cases/README.md](test-cases/README.md).

<!-- cases:start -->
<details>
<summary>Index of all 77 test cases</summary>

| ID | Scenario | Priority | Status |
| --- | --- | --- | --- |
| INS-01 | Install the extension from the Marketplace | P1 | Pass |
| INS-02 | Extension activates and contributes its UI | P1 | Pass |
| INS-03 | Documented commands are available in the Command Palette | P2 | Pass |
| INS-04 | All extension commands are found by searching the product name | P2 | Pass |
| INS-05 | Documented settings exist with documented defaults | P3 | Pass |
| INS-06 | Out-of-range setting value is rejected visibly | P3 | Pass |
| INS-07 | Uninstall removes the extension | P2 | Pass |
| INS-08 | Reinstall after uninstall | P3 | Pass |
| ONB-01 | First launch shows an accurate sign-in state | P1 | Pass |
| ONB-02 | Sign In opens the Frigga sign-in page | P1 | Pass |
| ONB-03 | Cancel a pending sign-in | P1 | Pass |
| ONB-04 | Try again reopens the sign-in page | P2 | Pass |
| ONB-05 | Restart while a sign-in is pending | P2 | Pass |
| ONB-06 | Complete sign-in | P1 | Pass |
| ONB-07 | Session survives a restart | P2 | Pass |
| ONB-08 | Commands that need an account, run while signed out | P2 | Fail |
| ONB-09 | A pending sign-in survives other actions in VS Code | P2 | Fail |
| ONB-10 | Sign Out when nobody is signed in | P3 | Fail |
| ONB-11 | A sign-in that is never completed ends cleanly | P3 | Pass |
| ONB-12 | No session token is stored in plain text | P2 | Pass |
| REP-01 | Add and index the fixture repository | P1 | Pass |
| REP-02 | Files view matches the repository | P1 | Pass |
| REP-03 | Explain the repository structure in chat | P1 | Pass |
| REP-04 | Code graph represents the repository's modules | P2 | Pass |
| REP-05 | Show Repository in Graph from the Command Palette | P1 | Fail |
| REP-06 | A committed but unpushed function can be found | P2 | Pass |
| FIL-01 | Explain a specific file | P1 | Pass |
| FIL-02 | Locate a function definition | P1 | Pass |
| FIL-03 | Ask about a function that does not exist | P1 | Pass |
| FIL-04 | Trace a function with the Functions tab | P2 | Pass |
| FIL-05 | Route count in a Functions feature matches the source | P2 | Fail |
| FIL-06 | Detected stack label matches the repository | P3 | Fail |
| FIL-07 | Start a trace from a function name in the Functions tab | P3 | Fail |
| XFM-01 | Follow one flow across several files | P1 | Pass |
| XFM-02 | Find all usages of a symbol across modules | P1 | Pass |
| DEP-01 | List what a module depends on | P2 | Pass |
| DEP-02 | Impact of changing a function | P2 | Pass |
| DEP-03 | Code graph edges are real | P2 | Pass |
| FUP-01 | Follow-up question keeps context | P1 | Pass |
| FUP-02 | Same question three times gives consistent facts | P1 | Pass |
| FUP-03 | Conversation survives a window reload | P2 | Pass |
| FUP-04 | Reload reopens the conversation that was active | P3 | Fail |
| ACC-01 | False premise in a question | P1 | Pass |
| ACC-02 | Uncommitted change is reflected and labelled | P1 | Pass |
| ACC-03 | A file edit is held for approval, and declining leaves the file untouched | P1 | Pass |
| ACC-04 | An approved edit applies exactly the diff that was shown | P2 | Pass |
| ACC-05 | A reason typed when declining an action changes what the agent does | P2 | Fail |
| ERR-01 | Unreachable sign-in URL | P2 | Fail |
| ERR-02 | Malformed sign-in URL | P2 | Pass |
| ERR-03 | Check for Updates while signed out | P2 | Pass |
| ERR-04 | Paste an invalid OpenRouter key | P2 | Fail |
| ERR-05 | Commands with no folder open | P2 | Fail |
| ERR-06 | Commands in a folder that is not a Git repository | P2 | Fail |
| ERR-07 | Stop a response and continue | P2 | Pass |
| ERR-08 | Backend unreachable while in use | P2 | Pass |
| ERR-09 | Sign-in failures are recorded in the CodeZero output channel | P2 | Fail |
| ERR-10 | Repository whose remote has no commits | P3 | Fail |
| USE-01 | Product name is consistent | P4 | Fail |
| USE-02 | User is told when repository discovery is incomplete | P3 | Fail |
| USE-03 | Settings view is usable while signed out | P3 | Pass |
| GIT-01 | Git Tree history matches git | P2 | Pass |
| GIT-02 | Inline blame matches git blame | P3 | Pass |
| GIT-03 | Git Tree shows uncommitted changes | P3 | Pass |
| GIT-04 | Git Tree while the CodeZero tab is already open | P4 | Fail |
| GIT-05 | Merging from the branch list asks before changing the branch | P2 | Fail |
| GIT-06 | Deleting an unmerged branch is confirmed and refused | P2 | Pass |
| GIT-07 | An invalid new branch name is rejected | P3 | Pass |
| PLN-01 | Nothing is written to the repository before a plan is approved | P1 | Pass |
| PLN-02 | The plan lists the commands approval will allow, and only a person can approve it | P2 | Pass |
| PLN-03 | Approval offers a new branch by default | P1 | Pass |
| PLN-04 | A command the plan did not declare is held for approval | P1 | Pass |
| PLN-05 | A task whose check cannot pass is not committed until the user chooses | P1 | Pass |
| PLN-06 | A task commit leaves the user's own uncommitted files out | P1 | Fail |
| PLN-07 | A completed task is committed without another task's unfinished work | P1 | Fail |
| PLN-08 | `Commit anyway` commits only the task it was offered for | P1 | Fail |
| PLN-09 | The `Review` button on the plan banner opens the plan | P2 | Fail |
| PLN-10 | The `Changes` panel shows a task commit without a manual refresh | P2 | Fail |

</details>
<!-- cases:end -->

## Retesting and regression

No fix was released during the test window, so there is no fix verification. Instead:

- Every defect was reproduced again, the newer ones after restarting VS Code.
- BUG-001 to BUG-006 were also run on the previous release, 2.3.4. All six are there too, so none is new in 2.3.5.
- Apparent findings that did not hold up are listed with the reason in the
  [retest notes](docs/04-retest-and-regression.md).
- A regression suite for the next build starts with the cases where a failure would lose work.

## Code0 usage: five examples

| What was tested | Expected | Independently verified |
| --- | --- | --- |
| Trace a login request and find every use of a function | Every hop, file and line exists | `git grep` returned 10 lines and Code0 listed the same 10 |
| Ask about a function that does not exist, a false premise and an uncommitted edit | No invented code | All three handled correctly |
| Ask for an edit, then decline it and allow it | Nothing changes without approval | `git status` and `git diff` matched the dialog exactly |
| Approve a plan while holding unrelated uncommitted files | Only the task's work is committed | **Failed:** `git log --stat` showed the other files in the commit |
| Read counts and labels in the generated views | They match the source | **Failed:** 18 routes shown where the source has 23 |

**Takeaway:** trust its reading, check its counts, and check its commits. Detail is in the
[usage reflection](docs/05-code0-usage-reflection.md).

## Not tested

Other agent CLIs and OpenRouter models, coffee mode, the specialist agents, team features with a second user, Windows
and Linux, large repositories, drag-and-merge, rebase, stash and push. Accuracy was judged on one repository with one
model (Sonnet 5.5). BUG-007 to BUG-012 were not compared with 2.3.4.

## Repository layout

| Path | What is in it |
| --- | --- |
| [docs/](docs/) | Brief mapping, environment, test strategy, coverage, retesting and reflection |
| [test-cases/](test-cases/) | All cases and results, as Markdown and CSV |
| [bug-reports/](bug-reports/) | One file per defect, plus improvements, feature requests and observations |
| [evidence/](evidence/) | Screenshots, recordings and logs |
| [submission/](submission/) | PDF report and Excel workbook |
| [tools/](tools/) | Test data, generator, validator and UI driver |

The reports, tables and workbook are generated from `tools/cases.py`, `tools/results.py` and `tools/bugs.py`, so their
numbers cannot drift apart. To rebuild and check them (the PDF step needs Google Chrome on macOS):

```sh
python3 -m venv .venv && .venv/bin/pip install -r tools/requirements.txt
.venv/bin/python tools/build.py --office
.venv/bin/python tools/validate.py
```
