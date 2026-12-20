# Code0 usage reflection

Five examples of using Code0, each checked against something that does not depend on Code0 (`git grep`, the source files,
`git diff`, `git log`). The chat was connected to the tester's own Claude CLI (Sonnet 5.5, `asks first` mode) and about 25
questions were asked on the FastAPI template. The Session Usage panel showed 91k tokens for the day, which also includes
the unrequested feature-naming run in OBS-05.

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
- **Takeaway:** the safety promise holds in both directions. This is the behaviour I would most want to keep in a regression suite.

## 4. Numbers and labels in generated views: the weak spot

- **Tested:** the Graph tab and the REST API feature in the Functions tab.
- **Expected:** modules, edges and counts that exist in the source.
- **Independently verified:** `git grep` of imports confirmed six graph edges and that every node is a real folder. The
  trace named the five route modules and its AI-written feature names matched the code. But it said `18 routes` where
  `git grep` finds 23 route decorators (BUG-007), and called a FastAPI and React project `EXPRESS/FASTIFY` (BUG-008).
  Chat, asked about the same code, did not make these mistakes. Chat had three small slips of its own (OBS-07): a
  misspelled helper name, and `11` instead of `12` calls in a broad question that it answered correctly 3 of 3 times when asked directly.
- **Takeaway:** structure is trustworthy, but counts and labels in the generated views need an independent check.
  Asking the same count directly three times (FUP-02) was a cheap and effective way to catch drift.

## 5. Sign-in flow

- **Tested:** starting, retrying, cancelling, restarting and abandoning sign-in, and finally completing it.
- **Expected:** a standard browser sign-in that survives a slow first-time user, with a screen that tells the truth.
- **Independently verified:** the browser URL uses PKCE and a state value with a loopback return address. The screen was
  not taken at its word: `lsof` showed whether a listener was really waiting, and the time limit was measured.
- **Takeaway:** the protocol choice is sound. The screen can claim nothing is pending while the listener is still open
  (BUG-002), and a real first-time user, setting up an account, was told the editor "stopped waiting". My first reading,
  that sign-in gave up too quickly, was wrong: it waits a reasonable 20 minutes, so that defect was withdrawn.

## Other checks that shaped the findings

- **Git Tree and Files view** matched `git log --all --date-order` and `git ls-tree` (GIT-01, REP-02), and showed an uncommitted change (GIT-03).
- **`Show Repository in Graph` crashes** with a `TypeError` signed out and signed in, while the Graph tab shows the same repository (BUG-001).
- **Unreachable backend** gave a clear error, kept the session, and recovered after the setting was restored (ERR-08).
- **Stop and continue** worked: nothing more was generated after Stop and the next question was answered normally (ERR-07).
- **Reload** kept all history but reopened the oldest conversation (IMP-10).

## What I would test next

Larger repositories and monorepo cases, the plan and Tasks flow with an approved plan, the other agent CLIs, and a repeat of
the broad `where else is it used` question on several symbols to see how often counts drift.
