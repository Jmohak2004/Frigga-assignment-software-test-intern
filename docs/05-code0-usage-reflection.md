# Code0 usage reflection

These four examples come from signed-out use. **Chat, indexing, the code graph and function tracing have not been
exercised**, because sign-in was not completed, so nothing here judges the quality of Code0's AI answers.

## 1. Inline blame, checked against git

- **Tested:** `CodeZero: Toggle Inline Blame` on a Python file.
- **Expected:** author and commit on the current line, matching git.
- **Independently verified:** `git blame calc.py` gave author `fixture`, the same commit Code0 annotated.
  Toggling again removed the annotation.
- **Takeaway:** correct, and it works without an account, which makes the gating of Git Tree more surprising.

## 2. A documented command that crashes

- **Tested:** `CodeZero: Show Repository in Graph`, listed in the README.
- **Expected:** the graph, or a request to sign in.
- **Independently verified:** the error dialog was matched to a `TypeError` in VS Code's own extension-host log
  and repeated across restarts, with and without a folder.
- **Takeaway:** BUG-001. The sibling command `Open Repository Graph` does not throw.

## 3. OpenRouter key handling

- **Tested:** pasting dummy keys.
- **Expected:** bad keys refused with an accurate reason, and not stored.
- **Independently verified:** boundary values located the real rule (at least 22 characters), and
  `OpenRouter Status` confirmed that a key refused by the server was not kept.
- **Takeaway:** the security behaviour is good; one message is misleading (BUG-004).

## 4. Sign-in flow

- **Tested:** starting, retrying, cancelling, restarting and abandoning sign-in.
- **Expected:** a standard browser sign-in that survives a slow first-time user, with a screen that tells the truth.
- **Independently verified:** the browser URL uses PKCE and a state value with a loopback return address. The screen was
  not taken at its word: `lsof` showed whether a listener was really waiting, and the time limit was measured.
- **Takeaway:** the protocol choice is sound. The screen can claim nothing is pending while the listener is still open
  (BUG-002), and failures leave no trace in the logs (BUG-003). My first reading, that sign-in gave up too quickly, was
  wrong: timing it showed a reasonable 20 minutes, so that defect was withdrawn.

## What I would test next

Accuracy of chat answers against `git grep` on the FastAPI template, consistency over three fresh chats, and
whether uncommitted changes are reflected and labelled as the README promises (cases REP, FIL, XFM, DEP, FUP
and ACC).
