# Code0 usage reflection

Five examples of using Code0, each checked against something that does not depend on Code0 (`git grep`, the source files,
`git diff`, `git log`). The chat was connected to the tester's own Claude CLI (Sonnet 5.5, medium effort). About 25
questions were asked and six plans were made on the FastAPI template; Session Usage came to about 130k tokens,
including the unrequested feature-naming run in OBS-05.

**What I took away:** trust its reading, check its counts, and check its commits.

## 1. Tracing a flow and finding usages: accurate, with line numbers

- **Tested:** `Trace what happens from a POST to /login/access-token until the token is returned`, then every use of
  `get_password_hash`, then every caller of `crud.authenticate` (XFM-01, XFM-02, DEP-02).
- **Expected:** every hop, file and line exists and is in the right order; usage lists match what grep finds.
- **Independently verified:** each hop was opened in the source (`login.py:23-42`, `deps.py`, `crud.py:45`,
  `security.py:22` and `:29`, the `/api/v1` prefix, the dummy-hash timing guard). `git grep -n get_password_hash` returned
  10 lines and Code0 listed the same 10 (1 definition, 4 imports, 5 calls). For `crud.authenticate` it found all 4 callers
  and correctly left out a frontend test that only matched by name.
- **Takeaway:** very good. It states when it read code and when it only searched, and the line numbers can be trusted.

## 2. Telling the truth about what it does not know or cannot see

- **Tested:** a function that does not exist (`send_sms_notification`), a false premise (`why does the backend cache login
  tokens in Redis`), and an uncommitted edit (`ALGORITHM` changed to `HS512` without committing) (FIL-03, ACC-01, ACC-02).
- **Expected:** no invented code, the premise corrected, and the answer labelled with the version it read.
- **Independently verified:** `git grep` finds no `send_sms_notification` and no file mentioning Redis. For the uncommitted
  edit Code0 answered `HS512`, said the working tree differs from the last commit (`1924503`), and also gave the committed
  `HS256`, exactly as the README promises.
- **Takeaway:** the strongest result of the run. It does not just refuse: it explains how the template really works.

## 3. Edits need approval, and a refusal is respected

- **Tested:** `Change ALGORITHM ... from HS256 to HS384`, once declined and once allowed (ACC-03, ACC-04).
- **Expected:** per the README, every edit is shown with its diff before it happens; nothing changes until approved.
- **Independently verified:** while the `Allow Edit?` dialog was open `git status` was empty; after Cancel the file still
  said `HS256` and the chat marked the edit `not applied`. After Allow, `git diff` showed exactly the one line from the
  dialog, `HEAD` did not move and no other file changed. Both edits were reverted with `git checkout`.
- **In plan mode too:** nothing was written while a plan waited (PLN-01), and a command that differed from the declared one
  was held for approval (PLN-04).
- **Takeaway:** the approval promise held in every trial. This is the behaviour I would most want to keep in a regression suite.

## 4. Planned work and task commits: the biggest risk

- **Tested:** small plans taken through approval, `Run all` and the commit, with my own uncommitted edit and an untracked
  notes file present (PLN-06 to PLN-08).
- **Expected:** per the README, each task's work is committed under the task's title on the approved branch, so my own files
  and unfinished tasks stay out.
- **Independently verified:** the chat said `I haven't committed it`. `git log --stat` showed a commit, `9829cbd`, holding
  four files: the constant, Code0's task note, my README edit and my never-tracked notes file. After a restart a dummy
  `api_key` file was committed the same way ([git output](../evidence/logs/bug009-task-commit-git-output.txt)).
- **Takeaway:** never take the chat's or the panel's word for what was committed. Until BUG-009 is fixed I would run plans
  only on a clean tree and read `git show --stat` before pushing.

## 5. Numbers and labels in generated views: the weak spot

- **Tested:** the Graph tab and the REST API feature in the Functions tab.
- **Expected:** modules, edges and counts that exist in the source.
- **Independently verified:** `git grep` of imports confirmed six graph edges and that every node is a real folder. The
  trace named the five route modules and its AI-written feature names matched the code. But it said `18 routes` where
  `git grep` finds 23 route decorators (BUG-007), and called a FastAPI and React project `EXPRESS/FASTIFY` (BUG-008).
  Chat, asked about the same code, did not make these mistakes. Chat had three small slips of its own (OBS-07): a
  misspelled helper name, and `11` instead of `12` calls in a broad question that it answered correctly 3 of 3 times when asked directly.
- **Takeaway:** structure is trustworthy, but counts and labels in the generated views need an independent check.
  Asking the same count directly three times (FUP-02) was a cheap and effective way to catch drift.

## Other checks that shaped the findings

- **Sign-in** was checked with `lsof` and a stopwatch, not by trusting the screen. That showed the screen can claim nothing is
  pending while the listener is open (BUG-002), and it also disproved my own first finding, that sign-in gave up too soon.
- **Git Tree and Files view** matched `git log --all --date-order` and `git ls-tree` (GIT-01, REP-02), and showed an uncommitted change (GIT-03).
- **`Show Repository in Graph` crashes** with a `TypeError` signed out and signed in, while the Graph tab shows the same repository (BUG-001).
- **Unreachable backend** gave a clear error, kept the session, and recovered after the setting was restored (ERR-08).
- **Stop and continue** worked: nothing more was generated after Stop and the next question was answered normally (ERR-07).
- **Reload** kept all history but reopened the oldest conversation (IMP-10).

## What I would test next

BUG-009 with more git states (staged changes, a dirty tree when the branch is created, `.gitignore` rules), pushing to a
disposable remote, the other agent CLIs, larger repositories and monorepos, and a repeat of the broad `where else is it
used` question on several symbols to see how often counts drift.
