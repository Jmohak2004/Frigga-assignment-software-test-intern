# Code0 (CodeZero AI IDE) - QA assessment

Practical assessment for the Software Test Engineer Intern role at Frigga Cloud, by Mohak Jaiswal.
**Under test:** Code0 VS Code extension `frigga.code0` 2.3.5 on VS Code 1.151.1, macOS 26.6.2.

## Start here

| Read | For |
| --- | --- |
| [Defects and improvements](bug-reports/README.md) | What is wrong, how severe, and what is only a suggestion |
| [Test cases and results](test-cases/README.md) | Every case with steps, expected, actual, status and evidence |
| [Coverage matrix](docs/03-scenario-coverage-matrix.md) | Pass, fail and blocked by scenario |
| [PDF report](submission/Code0_QA_Report.pdf) and [spreadsheet](submission/Code0_QA_TestCases_Bugs.xlsx) | The same content as single files |

## Results

**77 test cases: 53 Pass, 24 Fail, 0 Blocked. 12 defects, 18 usability improvements, 3 feature requests.**

**Verdict:** reading code is Code0's strength and its approval prompts held in every trial. Its task commits are not
safe to rely on yet.

The defects to read first:

- [BUG-009](bug-reports/BUG-009.md) (S1): a task commit sweeps up your own uncommitted files, including untracked ones,
  and the chat says nothing was committed.
- [BUG-010](bug-reports/BUG-010.md): one click in the branch list merges with no confirmation.
- [BUG-002](bug-reports/BUG-002.md): a live sign-in attempt is shown as not started, inviting the user to break it.
- [BUG-001](bug-reports/BUG-001.md): a documented command fails with a raw JavaScript `TypeError`.
- [BUG-003](bug-reports/BUG-003.md): sign-in failures are missing from the log that the README tells users to check.

## Scope reached

Installation, onboarding, configuration, commands, error handling, repository indexing, the Files view, the code graph,
function tracing, chat, plans and task commits, and Git Tree with its branch actions, on the FastAPI template.
Chat answers were checked line by line against the source (18 answers, 15 with no error; three small slips are recorded as
[OBS-07](bug-reports/README.md)). The signed-out defects were also run against the previous release, 2.3.4. Only the
Claude CLI was used as provider. Other agent CLIs, pushing and other operating systems were not tested.

The repository opened inside Code0 is only a test fixture and is not itself being assessed.

## All documents

| Path | What is in it |
| --- | --- |
| [docs/00-assignment-brief.md](docs/00-assignment-brief.md) | Each requirement mapped to the deliverable that answers it |
| [docs/01-environment-setup-report.md](docs/01-environment-setup-report.md) | Environment, repositories, setup and settings |
| [docs/02-test-strategy.md](docs/02-test-strategy.md) | Scope, approach, severity scale, defect confirmation rule |
| [docs/04-retest-and-regression.md](docs/04-retest-and-regression.md) | What was re-run, and which apparent findings were rejected |
| [docs/05-code0-usage-reflection.md](docs/05-code0-usage-reflection.md) | Examples of using Code0 and how each was verified |
| `evidence/` | Screenshots and logs |
| `tools/` | Test data, generator, validator and the UI driver |

## Rebuild and check

```sh
python3 -m venv .venv && .venv/bin/pip install -r tools/requirements.txt
.venv/bin/python tools/build.py --office
.venv/bin/python tools/validate.py
```
