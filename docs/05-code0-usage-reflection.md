# Code0 usage reflection

Five examples of using Code0, each checked against something that does not depend on Code0. **Chat answers have not
been exercised yet** (no chat provider was connected), so nothing here judges the quality of Code0's AI answers.

## 1. Git Tree and the Files view, checked against git

- **Tested:** `Git Tree` and the Files view on the FastAPI template (253 tracked files, 1,574 commits across 5 branches).
- **Expected:** the same commits, authors, branches and files that git reports, and a working-tree change shown as a change.
- **Independently verified:** `git log --all --date-order` gave the same first 13 commits in the same order with the same
  authors; `git ls-tree` gave the same top-level folders and files; after an uncommitted edit, `git status` and Git Tree
  both showed one change, and both showed none after I reverted it.
- **Takeaway:** accurate. The same screen showed only a sign-in prompt while signed out, although inline blame works
  without an account (IMP-05).

## 2. Code graph and function trace, checked against imports and decorators

- **Tested:** the Graph tab, and the REST API feature in the Functions tab.
- **Expected:** modules, edges and counts that exist in the source.
- **Independently verified:** `git grep` of imports confirmed six graph edges and that every node is a real folder. The
  trace named the five route modules correctly, and its AI-written feature names (authentication, user management, items
  CRUD) matched the code. But the feature said `18 routes` where `git grep` finds 23 route decorators (BUG-007), and the
  header called a FastAPI and React project `EXPRESS/FASTIFY` (BUG-008). I also noticed that `crud.py` is missing from the
  trace although two route files call it, and recorded that as a suspicion (OBS-06), not a defect.
- **Takeaway:** structure is trustworthy, numbers and labels need checking. Counting independently is what found the gap.

## 3. A documented command that crashes

- **Tested:** `CodeZero: Show Repository in Graph`, listed in the README, signed out and signed in.
- **Expected:** the graph, or a request to sign in.
- **Independently verified:** the error dialog was matched to a `TypeError` in VS Code's own extension-host log, repeated
  in four sessions, and the Graph tab was shown to display the same repository without error.
- **Takeaway:** BUG-001. Re-running it signed in matters: the first reading was "needs an account", and it is not.

## 4. Behaviour when the backend is unreachable

- **Tested:** `code0.backendUrl` pointed at a closed port, then restored.
- **Expected:** a clear error, an intact session, and normal behaviour once restored.
- **Independently verified:** the output channel and the screens named the same failure; the session stayed signed in; the
  local Git Tree kept working; the graph loaded after the setting was removed and VS Code restarted.
- **Takeaway:** good. It makes the missing log lines for sign-in failures (BUG-003) look like an oversight, since
  backend failures are logged well.

## 5. Sign-in flow

- **Tested:** starting, retrying, cancelling, restarting and abandoning sign-in, and finally completing it.
- **Expected:** a standard browser sign-in that survives a slow first-time user, with a screen that tells the truth.
- **Independently verified:** the browser URL uses PKCE and a state value with a loopback return address. The screen was
  not taken at its word: `lsof` showed whether a listener was really waiting, and the time limit was measured.
- **Takeaway:** the protocol choice is sound. The screen can claim nothing is pending while the listener is still open
  (BUG-002), and a real first-time user, setting up an account, was told the editor "stopped waiting". My first reading,
  that sign-in gave up too quickly, was wrong: it waits a reasonable 20 minutes, so that defect was withdrawn.

## What I would test next

Accuracy of chat answers against `git grep` on the FastAPI template, consistency over three fresh chats, and whether
uncommitted changes are reflected and labelled as the README promises (cases REP-03, FIL, XFM, DEP, FUP and ACC).
