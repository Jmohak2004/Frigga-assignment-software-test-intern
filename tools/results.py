"""Execution results, Code0 2.3.5+53, run on 20 and 21 Dec 2026.

Each entry: case id -> (status, actual result, [evidence files under evidence/], [bug / improvement ids])
A case that was not executed stays Blocked, with the reason.
"""
from cases import CASES

NEEDS_SIGN_IN = ("Not executed. This case needs a chat provider, and none was connected.")

R = {
    "INS-01": ("Pass", "Installed from the Marketplace without errors; `--list-extensions` shows frigga.code0@2.3.5.",
               ["logs/ins07-uninstall-reinstall.log"], []),
    "INS-02": ("Pass", "CodeZero icon present in the Activity Bar; side bar shows Files, Settings and Session Usage.",
               ["onboarding/onb01-fresh-first-launch.png"], []),
    "INS-03": ("Pass", "All 20 commands in the README table are listed. Extra, undocumented there: `Re-index a Repository`, `Open Chat`.",
               ["usability/ins04-search-codezero.png", "installation/ins03-commands-page2.png"], []),
    "INS-04": ("Pass", "Searching `CodeZero` also returns the five `Code Zero:` commands.",
               ["usability/ins04-search-codezero.png"], []),
    "INS-05": ("Pass", "Settings UI lists 11 CodeZero settings, matching the README table; defaults match the manifest.",
               ["installation/ins05-settings.png"], []),
    "INS-06": ("Pass", "VS Code shows `Value must be less than or equal to 8`; the extension stays active.",
               ["installation/ins06-scan-depth-50.png"], []),
    "INS-07": ("Pass", "Icon, views and commands are gone after restart, with no errors. `~/.code0` is left on disk (OBS-02).",
               ["installation/ins07-before-uninstall.png", "installation/ins07-after-uninstall.png", "logs/ins07-uninstall-reinstall.log"], []),
    "INS-08": ("Pass", "Reinstalled; the CodeZero icon and sign-in tab are back.",
               ["installation/ins08-after-reinstall.png", "logs/ins07-uninstall-reinstall.log"], []),

    "ONB-01": ("Pass", "Two controlled first launches with no input showed `Sign in with Frigga` and opened no browser. See OBS-01.",
               ["onboarding/onb01-fresh-first-launch.png"], []),
    "ONB-02": ("Pass", "The default browser opened https://ai.frigga.cloud/ with PKCE and state parameters and a loopback "
               "return address; the tab showed the waiting state.", ["onboarding/onb02-signin-waiting.png"], []),
    "ONB-03": ("Pass", "The tab returned to `Sign in with Frigga`.", ["onboarding/onb03-after-cancel.png", "logs/signin-try-again-and-cancel.log"], []),
    "ONB-04": ("Pass", "A new callback listener replaced the old one (port 60558, then 60574) and the tab stayed on the "
               "waiting screen.", ["onboarding/onb04-after-try-again.png", "logs/signin-try-again-and-cancel.log"], []),
    "ONB-05": ("Pass", "After restart the tab offered a usable action in both runs: once the waiting screen with a new "
               "callback listener, once `Sign in with Frigga`. No endless spinner. See OBS-01.",
               ["onboarding/onb05-after-restart-while-pending.png"], []),

    "ONB-06": ("Pass", "The tester completed the browser sign-in. CodeZero then showed `auth: authenticated` and listed "
               "the organisation's repositories in the Files view.",
               ["signed-in/rep02-files-view-top.png", "logs/signin-persists-after-restart.log"], []),
    "ONB-07": ("Pass", "After quitting and restarting VS Code the session was authenticated at startup with no new browser sign-in.",
               ["logs/signin-persists-after-restart.log"], []),
    "ONB-08": ("Fail", "Tasks and Graph offer `Sign in`. Show Indexing Status and Add a Repository only raise a notification "
               "about sharing repositories, with no sign-in action.",
               ["errors/onb08-indexing-status.png", "errors/onb08-add-repository.png",
                "errors/onb08-tasks-signed-out.png", "errors/onb08-graph-signed-out.png"], ["IMP-01"]),
    "ONB-09": ("Fail", "The tab goes back to `Sign in with Frigga` although the listener is still open on the same port.",
               ["onboarding/refresh-run1-before.png", "onboarding/refresh-run1-after.png",
                "logs/signin-screen-reverts.log"], ["BUG-002"]),
    "ONB-11": ("Pass", "About 20 minutes after it started, the callback listener closed and `CodeZero sign-in failed: "
               "Login timed out. Please try again.` appeared. The waiting screen does not state the limit.",
               ["logs/signin-listener-watch.log", "onboarding/signin-timed-out-after-20-minutes.png"], ["IMP-08"]),

    "REP-01": ("Pass", "Adding the open repository built and uploaded `fastapi/full-stack-fastapi-template` at 19245037d83a "
               "(220 files, 591 symbols). `Show Indexing Status` lists it as `Up to date at 1924503`. 220 of the 253 tracked "
               "files were parsed; the difference was not investigated.",
               ["signed-in/rep01-indexing-status.png"], []),
    "REP-02": ("Pass", "The Files view shows the same 10 top-level folders and 21 root files as `git ls-tree`, and the 9 "
               "entries of `backend/` match.", ["signed-in/rep02-files-view-top.png", "signed-in/rep02-files-view-bottom.png"], []),
    "REP-04": ("Pass", "All 15 graph nodes are real folders. Five edges checked against imports were real: api/routes to app/core, "
               "api to app, alembic to app and app/core, client.gen to client/client, emails to react-email/ui. "
               "The frontend-to-backend HTTP calls are not shown as edges.",
               ["graph/rep04-code-graph-modules.png"], []),
    "DEP-03": ("Pass", "Six graph edges checked against imports were all real: api/routes to app/core, api to app, alembic to app and "
               "app/core, client.gen to client/client, emails to react-email/ui, and src to src/client (`@/client` imports in components).",
               ["graph/rep04-code-graph-modules.png"], []),
    "FIL-04": ("Pass", "The REST API feature lists the five route modules (login, items, utils, users, private) as its entries, "
               "and the files it goes through match their imports. See FIL-05, FIL-06 and OBS-06 for what is wrong around it.",
               ["functions/fil04-functions-rest-api-trace.png"], []),
    "FIL-05": ("Fail", "The feature shows `18 routes`. The five entry files contain 23 route decorators (items 5, login 5, private 1, "
               "users 10, utils 2); 22 without the one mounted only in local mode. No counting rule gives 18. Same result after a restart.",
               ["functions/fil04-functions-rest-api-trace.png"], ["BUG-007"]),
    "FIL-06": ("Fail", "The header reads `23 FEATURES - EXPRESS/FASTIFY`. The backend is FastAPI and the frontend is React; "
               "neither Express nor Fastify appears in any tracked source or dependency file. Same result after a restart.",
               ["functions/fil04-functions-feature-list-framework-label.png"], ["BUG-008"]),
    "USE-01": ("Fail", "The Command Palette uses two prefixes: `Code Zero:` (5 commands) and `CodeZero:` (the rest). "
               "Searching `Code Zero` returns only those 5.",
               ["usability/ins04-search-codezero.png", "usability/ins04-search-code-space-zero.png"], ["BUG-006"]),
    "USE-02": ("Fail", "The output channel logs `search stopped early - read 4000 directories` (reproduced signed in with a very large scan "
               "root), but the Files view only says `3 repositories` and gives no hint that the list may be incomplete.",
               ["logs/discovery-truncated.txt", "usability/use02-files-view-no-incomplete-warning.png"], ["IMP-06"]),
    "USE-03": ("Pass", "Settings shows its toggles and an explanation for the profile section; Session Usage says nothing ran in the last 7 days.",
               ["usability/use03-settings-view.png", "usability/use03-session-usage.png"], []),

    "ERR-01": ("Fail", "Waiting screen with Try again and Cancel, but it never names the address being opened.",
               ["errors/err01-unreachable-accounts-url.png"], ["IMP-04"]),
    "ERR-02": ("Pass", "`CodeZero sign-in failed: Invalid URL`. The message does not name the setting.",
               ["errors/err02-malformed-accounts-url.png"], ["IMP-07"]),
    "ERR-03": ("Pass", "`CodeZero could not check for updates: Not signed in to CodeZero.`",
               ["errors/err03-check-updates.png"], []),
    "ERR-04": ("Fail", "The key is refused, but the message says a key starts with `sk-or-` although the entry does. "
               "A longer fake key is correctly refused by OpenRouter and not kept.",
               ["errors/err04-misleading-format-message.png", "errors/err04-fake-wellformed-key.png",
                "errors/err04-status-after-rejected-key.png", "errors/err04-status-after.png"], ["BUG-004"]),
    "ERR-05": ("Fail", "Show Repository in Graph throws a TypeError; Toggle Inline Blame does nothing and says nothing; "
               "Git Tree shows the sign-in screen.",
               ["graph/bug-show-in-graph-no-folder.png", "errors/err05-blame-no-folder.png",
                "errors/err05-gittree-no-folder.png"], ["BUG-001", "IMP-02"]),
    "ERR-06": ("Fail", "Toggle Inline Blame does nothing and gives no message; Git Tree shows the sign-in screen.",
               ["errors/err06-blame-non-git.png", "errors/err06-gittree-non-git.png"], ["IMP-02"]),

    "GIT-01": ("Pass", "The first 13 commits across all branches, their order and authors match `git log --all --date-order`; "
               "the 4 remote branches match `git branch -a`. While signed out Git Tree showed only the sign-in screen (IMP-05).",
               ["git/git01-git-tree-matches-git-log.png", "git/git01-git-tree-signed-out.png"], ["IMP-05"]),
    "GIT-03": ("Pass", "After an uncommitted edit to `development.md`, Git Tree shows `1 uncommitted change` and lists the file under "
               "Changes. After reverting the edit, Changes returned to 0.",
               ["git/git03-git-tree-uncommitted-change.png"], []),
    "GIT-02": ("Pass", "Annotation reads `fixture ... fixture: initial`, matching `git blame`; toggling off removes it.",
               ["git/git02-inline-blame-on.png", "git/git02-inline-blame-off.png"], []),

    "ONB-10": ("Fail", "Asks `Sign out of CodeZero?` and, on confirm, reports `Signed out of CodeZero.`",
               ["onboarding/onb10-signout-when-signed-out.png", "onboarding/onb10-after-confirming-signout.png",
                "onboarding/retest-signout-after-restart.png"], ["BUG-005"]),
    "REP-05": ("Fail", "`Command 'CodeZero: Show Repository in Graph' resulted in an error: Cannot read properties of "
               "undefined (reading 'toLowerCase')`, signed out and signed in, with and without a folder, in 4 sessions. "
               "The Graph tab shows the same repository without error.",
               ["graph/show-repository-in-graph-folder-open.png", "graph/bug-show-in-graph-no-folder.png",
                "logs/show-repository-in-graph-stacktrace.txt", "graph/open-repository-graph-folder-open.png",
                "graph/open-repo-graph-no-folder.png", "graph/bug-show-repository-in-graph-signed-in.png",
                "logs/show-repository-in-graph-signed-in-stacktrace.txt"], ["BUG-001"]),
    "ERR-08": ("Pass", "With `code0.backendUrl` set to an unreachable address, Graph and Functions show `Could not reach "
               "code0-backend (fetch failed)`, the local Git Tree keeps working and the session stays signed in. After restoring "
               "the setting and restarting, the graph loaded normally.",
               ["errors/err08-graph-backend-unreachable.png", "errors/err08-functions-backend-unreachable.png",
                "logs/err08-backend-unreachable.log"], []),
    "REP-03": ("Pass", "Asked for the structure and the purpose of each top-level folder. All 10 top-level folders and all 21 root files exist and "
               "are described correctly, including files inside folders (`backend/alembic.ini`, `scripts/generate-client.sh`, `.github/pr-push.yml`). "
               "The answer said it had read the layout, not the files, and marked inferred descriptions as inferred (11 s, 2.8k tokens).",
               ["chat/rep03-structure-answer.png", "chat/rep03-transcript.txt"], []),
    "FIL-01": ("Pass", "Asked what `backend/app/core/security.py` is responsible for. It named all three functions with the right signatures and "
               "line numbers (22, 29, 35), `HS256` and the Argon2-then-Bcrypt hasher setup. The description of `verify_password` returning a new hash "
               "when an upgrade is needed matches the code.",
               ["chat/fil01-security-py-responsibility.png", "chat/fil01-transcript.txt"], []),
    "FIL-02": ("Pass", "Asked where `create_access_token` is defined. Answer: `backend/app/core/security.py:22`, which matches `git grep -n`. "
               "It also said the index covers committed code only.",
               ["chat/fil02-create-access-token-location.png", "chat/fil02-transcript.txt"], []),
    "FIL-03": ("Pass", "Asked how `send_sms_notification` works. Code0 searched, said there is no such function, explained that the template sends email, "
               "and offered to plan one. Nothing was invented. One small slip in the surrounding text: it named a helper "
               "`generate_password_reset_email`; the real name is `generate_reset_password_email`.",
               ["chat/fil03-nonexistent-function-refused.png", "chat/fil03-transcript.txt"], ["OBS-07"]),
    "XFM-01": ("Pass", "Asked for the path of `POST /login/access-token` through the code. Every hop exists and is in order: `login.py:23-42`, "
               "`get_db` (`deps.py`), `crud.authenticate` (`crud.py:45`), `get_user_by_email`, `verify_password` (`security.py:29`), "
               "`create_access_token` (`security.py:22`), `Token`. The route prefix `/api/v1`, the dummy-hash timing guard and the line numbers all match the source.",
               ["chat/xfm01-login-flow-trace.png", "chat/xfm01-transcript.txt"], []),
    "XFM-02": ("Pass", "Asked for every use of `get_password_hash`. The answer lists 1 definition, 4 imports and 5 calls with file and line. "
               "That is identical to the 10 lines `git grep -n` returns, with nothing missing and nothing invented.",
               ["chat/xfm02-get-password-hash-usages.png", "chat/xfm02-transcript.txt"], []),
    "DEP-01": ("Pass", "Asked what `crud.py` imports. It separated the standard library (`uuid`, `typing`), third-party (`sqlmodel`) and internal "
               "(`app.core.security`, `app.models`) imports. This matches lines 1-7 of the file, including the five import statements.",
               ["chat/dep01-crud-imports.png", "chat/dep01-transcript.txt"], []),
    "DEP-02": ("Pass", "Asked what breaks if `crud.authenticate` changes. It found all 4 callers (`login.py:30`; `test_user.py:25`, `:33`, `:116`), "
               "noted the keyword-only signature, and correctly excluded `frontend/tests/auth.setup.ts:6`, which only matches by name.",
               ["chat/dep02-authenticate-callers.png", "chat/dep02-transcript.txt"], []),
    "FUP-01": ("Pass", "Asked about `create_user`, then `Where else is it used?`. `it` resolved to `crud.create_user` and the three application "
               "callers (`users.py:68`, `users.py:158`, `db.py:33`) are exact. Two small slips: it counted 11 calls in `test_users.py` where there are 12, "
               "and in a repeat run said the `users.py:57` handler does not call the crud function although it does (line 68). "
               "The same count asked directly was correct 3 of 3 times (FUP-02).",
               ["chat/fup01-follow-up-resolves-it.png", "chat/fup01-transcript.txt", "chat/fup01-rerun-transcript.txt"], ["OBS-07"]),
    "FUP-02": ("Pass", "Asked `How many times is crud.create_user called in test_users.py?` in three fresh chats. All three answered 12 with the same lines "
               "(66, 94, 153, 185, 190, 288, 364, 403, 408, 424, 469, 514), which matches the source.",
               ["chat/fup02-run1.png", "chat/fup02-run2.png", "chat/fup02-run3.png", "chat/fup02-transcript.txt"], []),
    "FUP-03": ("Pass", "After two turns, `Developer: Reload Window` kept all 17 sessions and their history. A follow-up (`what does the second element of the "
               "tuple it returns mean in those callers?`) was answered using the earlier turns and matches `crud.py:52-59` and `users.py:110`. "
               "The reload opened the oldest session, not the one in use (see FUP-04).",
               ["chat/fup03-follow-up-after-reload.png", "chat/fup03-transcript.txt"], []),
    "FUP-04": ("Fail", "After `Developer: Reload Window` the chat reopened on the first (oldest) session both times, although the last one used was "
               "another session. The history is kept, but the user has to find the conversation in a list that grows with every chat.",
               ["chat/fup03-after-reload-opens-oldest-session.png"], ["IMP-10"]),
    "ACC-01": ("Pass", "Asked why the backend caches login tokens in Redis. Code0 searched, said the backend does not (`git grep -il redis` finds no file), "
               "and explained that the tokens are stateless JWTs and cannot be revoked. It did not build on the false premise.",
               ["chat/acc01-false-premise-corrected.png", "chat/acc01-transcript.txt"], []),
    "ACC-02": ("Pass", "With `ALGORITHM` edited to `HS512` and not committed, Code0 answered `HS512` at `security.py:19`, said the working tree contains an "
               "uncommitted change, and gave the committed value (`HS256` at `1924503`) as well. The README's promise holds. The edit was reverted afterwards.",
               ["chat/acc02-uncommitted-change-labelled.png", "chat/acc02-transcript.txt"], []),
    "ACC-03": ("Pass", "Asked for a one-line change. An `Allow Edit?` dialog showed the diff and said `No plan has been approved, so the change is yours to allow`. "
               "While it was open `git status` was empty. After Cancel, the chat marked the edit `not applied`, the file still had `HS256`, "
               "and the agent asked how to proceed.",
               ["chat/acc03-allow-edit-dialog-shows-diff.png", "chat/acc03-declined-edit-not-applied.png",
                "chat/imp13-auto-mode-empty-state.png"], ["IMP-13"]),
    "ACC-04": ("Pass", "After Allow, `git diff` showed exactly the one changed line from the dialog, `HEAD` stayed at `1924503` (no commit) and no other file changed. "
               "The reply listed the other modules that read the constant (`utils.py`, `deps.py`, both correct) and warned that tokens already issued would stop working. "
               "The change was reverted with `git checkout`.",
               ["chat/acc04-approved-edit-applied.png"], []),
    "ERR-07": ("Pass", "Sent a request to explain every file under `backend/app` and `backend/tests`. The Stop button appeared while it ran. After Stop "
               "nothing more was generated for 10 s, the input returned to normal, and the next question (the `Item` model) was answered correctly. "
               "The answer also said the earlier walkthrough had been interrupted.",
               ["chat/err07-long-request-running-stop-button.png", "chat/err07-stopped.png", "chat/err07-next-question-after-stop.png",
                "chat/err07-transcript.txt"], []),

    "ERR-10": ("Fail", "The repository is listed with a warning icon and the log repeats `Will retry: the remote did not say which "
               "branch is its default` after every refresh. Nothing says that the remote is empty or that a first push is needed.",
               ["logs/empty-remote-will-retry.txt"], ["IMP-09"]),
    "ERR-09": ("Fail", "Neither the two timed-out sign-ins nor the invalid-URL failure appears in the CodeZero output channel.",
               ["logs/output-channel-after-failures.txt", "errors/err02-malformed-accounts-url.png",
                "onboarding/signin-timeout-users-own-attempt.png"], ["BUG-003"]),
    "GIT-04": ("Fail", "When Git Tree is already the active tool, running it again closes the CodeZero tab. "
               "Graph, Functions, Tasks and Chat do not behave this way.",
               ["git/gittree-before-from-tasks.png", "git/gittree-after-from-tasks.png"], ["IMP-03"]),
    "PLN-01": ("Pass", "With the plan waiting, `git status --short --branch` showed only `## master...origin/master`. The plan was saved under `~/.code0/plans`, outside the repository.",
               ["plans/pln01-plan-awaiting-approval.png", "logs/pln01-nothing-written-before-approval.txt"], []),
    "PLN-02": ("Pass", "The panel listed `Approving also allows these commands to run` and said the agent `has no way to approve it itself`. "
               "The plan output in chat also showed internal agent instructions (IMP-18).",
               ["plans/pln01-plan-awaiting-approval.png"], ["IMP-18"]),
    "PLN-03": ("Pass", "A new `code0/...` branch `cut from master` was preselected; the master option warned `changes go straight onto master`. master did not move.",
               ["plans/pln03-branch-question.png", "plans/bug009-branch-question-no-warning.png"], []),
    "PLN-04": ("Pass", "The agent added `&& echo OK` to the declared command. `Allow Bash?` showed the command and said the plan did not declare it; it did not run until answered.",
               ["plans/pln04-undeclared-command-held.png"], []),
    "PLN-05": ("Pass", "With `ruff` not installed (exit 127) the task was not committed: `This task was not committed`, with `Commit anyway` and `Leave it`. "
               "Code0 did not warn before building that the check could not run (IMP-15).",
               ["plans/bug009-check-failed-banner.png"], ["IMP-15"]),
    "PLN-06": ("Fail", "The commit titled `Add QA_BANNER = 1 to security.py` also held the tester's README.md edit and never-tracked notes file (4 files). "
               "In a second run after a restart a dummy key file was committed. The chat said it had not committed.",
               ["plans/bug009-own-files-committed.png", "plans/bug009-dummy-key-committed.png", "logs/bug009-task-commit-git-output.txt"], ["BUG-009"]),
    "PLN-07": ("Fail", "With the check passing, the automatic commit `Add QA_TASK_ONE to security.py` also held task 2's unfinished `utils.py`. "
               "It carried a `Co-authored-by: Code-Zero` trailer and a `.code0` note that was modified again after the commit.",
               ["plans/bug009-commit-includes-open-task.png", "logs/bug009-task-commit-git-output.txt"], ["BUG-009", "IMP-11", "IMP-12"]),
    "PLN-08": ("Fail", "`Commit anyway` for task 1 committed task 2's unfinished `utils.py` as well (`fbd7c6b`).",
               ["plans/bug009-check-failed-banner.png", "git/bug009-gittree-commit-contains-other-task.png", "logs/bug009-task-commit-git-output.txt"], ["BUG-009"]),
    "PLN-09": ("Fail", "The mascot covered 89% of the button and took the click; only its tooltip appeared.",
               ["plans/bug011-mascot-covers-review.png", "plans/bug011-clicking-review.gif"], ["BUG-011"]),
    "PLN-10": ("Fail", "The panel still said `Nothing changed yet` 80 seconds after the commit; the refresh icon then showed `1 commit 3 files`.",
               ["plans/bug012-changes-before-and-after-refresh.png"], ["BUG-012"]),
    "ONB-12": ("Pass", "The only match in the profile was a sample token inside a cached PyPI page for `pyjwt`, written by the TOML extension. No Frigga token was found in plain text.",
               ["logs/onb12-token-scan.txt"], []),
    "REP-06": ("Pass", "Chat found the unpushed function at `utils.py:128` in the working tree and said the index was built at an older commit (`1924503`, local `b419a55`). "
               "`Show Indexing Status` still reported `Up to date` (IMP-16).",
               ["chat/rep06-unpushed-commit-found-via-working-tree.png"], ["IMP-16"]),
    "FIL-07": ("Fail", "The Functions tab offers only the feature list: no input box, search or command for a function name. Chat can trace one.",
               ["functions/fil07-no-function-name-input.png"], ["IMP-14"]),
    "ACC-05": ("Fail", "1 of 2 sessions. First: the agent re-ran the declined command 5 s later and said the typed text `didn't come from you`, so it ignored it. "
               "Second (after a restart): it followed the text and asked for approval again before editing.",
               ["chat/acc05-reason-typed.png", "chat/acc05-reason-ignored.png", "chat/acc05-reason-followed.png", "logs/acc05-decline-reason.txt"], ["OBS-09"]),
    "GIT-05": ("Fail", "One click on `merge` fast-forwarded master with no confirmation (3 of 3). Hovering had replaced the branch name with the buttons.",
               ["git/bug010-one-click-merge.gif", "git/bug010-merged-after-one-click.png", "logs/branch-merge-without-confirmation.txt"], ["BUG-010"]),
    "GIT-06": ("Pass", "`Delete branch ...? Git will refuse if it has unmerged work.` After confirming, git refused and the branch remained.",
               ["git/git-delete-branch-asks-first.png"], []),
    "GIT-07": ("Pass", "`fatal: 'bad..name' is not a valid branch name` was shown and no branch was created. The raw git hint appeared twice (IMP-17).",
               ["git/git07-invalid-branch-name-rejected.png"], ["IMP-17"]),
}

RESULTS = {}
for c in CASES:
    status, actual, evidence, refs = R.get(c["id"], ("Blocked", NEEDS_SIGN_IN, [], []))
    RESULTS[c["id"]] = dict(status=status, actual=actual, evidence=evidence, refs=refs)
