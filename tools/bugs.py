"""Defects, usability improvements, feature requests and unconfirmed observations."""

ENVIRONMENT = ("Code0 (CodeZero AI IDE) 2.3.5 build 53 (944a9ce); VS Code 1.151.1 arm64; macOS 26.6.2 (25G83), "
               "Apple M4; default browser Safari; isolated profile and HOME; signed out unless stated")

BUGS = [
    dict(
        id="BUG-001", severity="S3 Moderate", priority="P2", cases=["REP-05", "ERR-05"],
        title="`CodeZero: Show Repository in Graph` throws a TypeError from the Command Palette",
        description="A command documented in the README fails with a raw JavaScript error instead of showing the "
                    "repository or explaining what is missing.",
        steps=["Install Code0 2.3.5 and open any folder that is a Git repository (also happens with no folder)",
               "Open the Command Palette (Cmd+Shift+P)", "Run `CodeZero: Show Repository in Graph`"],
        expected="The graph opens on the current repository, or a message says what is needed, for example to sign in.",
        actual="Modal error: `Command 'CodeZero: Show Repository in Graph' resulted in an error - Cannot read "
               "properties of undefined (reading 'toLowerCase')`. The extension-host log records a TypeError in the "
               "`code0.openRepoGraph` handler.",
        reproducibility="Every attempt: 5 of 5 (3 signed out, 2 signed in with the repository indexed), across 4 VS Code sessions.",
        workaround="Open the Graph tab or run `CodeZero: Open Repository Graph`, which show the repository without error.",
        notes="Signed in with the repository indexed, the error is identical. The Graph tab loads the same repository fine, so "
              "the impact is one palette entry and the severity stays S3. VS Code's own log shows the command receiving an "
              "extension-identifier object (`{\"value\":\"frigga.code0\"}`) as its argument.",
        evidence=["graph/show-repository-in-graph-folder-open.png", "graph/bug-show-in-graph-no-folder.png",
                  "logs/show-repository-in-graph-stacktrace.txt", "graph/open-repository-graph-folder-open.png",
                  "graph/bug-show-repository-in-graph-signed-in.png", "logs/show-repository-in-graph-signed-in-stacktrace.txt"],
    ),
    dict(
        id="BUG-002", severity="S3 Moderate", priority="P2", cases=["ONB-09"],
        title="A pending sign-in is reset to `Sign in with Frigga` while the attempt is still live",
        description="While CodeZero waits for the browser, running its authentication check again repaints the tab as "
                    "if nothing had been started. The callback listener stays open, so the screen no longer matches "
                    "what the extension is doing. A user who then presses the button again replaces that listener, and "
                    "the browser page they were filling in points at a port nothing is listening on. New users, who "
                    "spend a few minutes verifying an email address and choosing an organisation, are the most exposed.",
        steps=["Signed out, run `CodeZero: Sign In` and let VS Code open the site",
               "Leave the browser page unfinished; the tab shows `Waiting for you to finish signing in in your browser`",
               "In VS Code, run `CodeZero: Refresh Files`", "Read the CodeZero tab",
               "Press `Sign in with Frigga`, comparing the port from `lsof -nP -iTCP -sTCP:LISTEN` before and after"],
        expected="The waiting screen, with Try again and Cancel, stays until sign-in completes, is cancelled or times out.",
        actual="The tab goes back to `Sign in with Frigga`. The callback listener is still open on the same port. "
               "Pressing the button closes it and opens a listener on a new port (60545, then 60558). The same reset "
               "happened once with no input at all, 59 seconds into an attempt, in the same second that the output "
               "channel logged `auth: checking`.",
        reproducibility="2 of 2 controlled runs with Refresh Files, each in a freshly started VS Code; also captured once "
                        "with no user input.",
        workaround="Press `Sign in with Frigga` again and finish in the newly opened browser tab, not the old one.",
        notes="Not verified: whether finishing the original browser page after the reset (without pressing the button) "
              "still signs in. No sign-in was completed in this test run.",
        evidence=["onboarding/refresh-run1-before.png", "onboarding/refresh-run1-after.png",
                  "onboarding/refresh-run2-before.png", "onboarding/refresh-run2-after.png",
                  "onboarding/refresh-second-attempt.png", "onboarding/signin-reverted-unprompted.png",
                  "logs/signin-screen-reverts.log", "logs/signin-reverts-unprompted.log",
                  "logs/output-channel-after-failures.txt"],
    ),
    dict(
        id="BUG-003", severity="S3 Moderate", priority="P3", cases=["ERR-09"],
        title="Sign-in failures are not written to the CodeZero output channel",
        description="The README troubleshooting table tells users to check the CodeZero output channel for "
                    "authentication errors, and to include that output when contacting support. Nothing is there.",
        steps=["Set `code0.accountsUrl` to `not a url` and restart VS Code", "Run `CodeZero: Sign In` and note the error",
               "Open View > Output and choose CodeZero"],
        expected="A line recording that sign-in failed, and why.",
        actual="The channel shows `auth: checking` and `auth: signedOut` only. Neither `Invalid URL` nor, in two other "
               "sessions, `Login timed out` is recorded.",
        reproducibility="3 of 3 failures (`Login timed out` twice, `Invalid URL` once), in separate VS Code sessions.",
        workaround="Screenshot the notification before it closes.",
        notes="",
        evidence=["errors/err02-malformed-accounts-url.png", "onboarding/signin-timed-out-after-20-minutes.png",
                  "onboarding/signin-timeout-users-own-attempt.png", "logs/output-channel-after-failures.txt"],
    ),
    dict(
        id="BUG-004", severity="S4 Minor", priority="P3", cases=["ERR-04"],
        title="Truncated OpenRouter key is rejected with a message about its prefix, which is correct",
        description="The format check also requires at least 22 characters, but the message only mentions the prefix. "
                    "Someone who pasted a truncated key is sent to look for the wrong problem.",
        steps=["Run `CodeZero: Paste an OpenRouter Key`", "Enter `sk-or-invalid-qa-000` (dummy value, 20 characters)",
               "Read the message under the box"],
        expected="A message that matches the actual problem, for example that the key looks incomplete.",
        actual="`That does not look like an OpenRouter key (it starts with sk-or-).` Boundary check: 21 characters "
               "with the correct prefix are rejected, 22 are accepted.",
        reproducibility="Every attempt, including after a restart.",
        workaround="Copy the full key again.",
        notes="Only dummy strings were used.",
        evidence=["errors/err04-misleading-format-message.png", "errors/retest-key-message-after-restart.png"],
    ),
    dict(
        id="BUG-005", severity="S4 Minor", priority="P3", cases=["ONB-10"],
        title="Sign Out while signed out asks for confirmation and reports \"Signed out of CodeZero.\"",
        description="The command does not check the current state, so it describes a session that never existed.",
        steps=["With no account signed in, run `CodeZero: Sign Out`", "Choose `Sign out` in the dialog"],
        expected="A message that no account is signed in.",
        actual="Dialog `Sign out of CodeZero? You will need to sign in with Frigga again to use CodeZero.`, then the "
               "notification `Signed out of CodeZero.`",
        reproducibility="2 of 2, the second after a restart.",
        workaround="None needed; no data is affected.",
        notes="",
        evidence=["onboarding/onb10-signout-when-signed-out.png", "onboarding/onb10-after-confirming-signout.png",
                  "onboarding/retest-signout-after-restart.png"],
    ),
    dict(
        id="BUG-006", severity="S4 Minor", priority="P4", cases=["USE-01"],
        title="Commands and messages mix `Code Zero` and `CodeZero`",
        description="Five repository commands and some notifications use `Code Zero`; the Marketplace, side bar and "
                    "other commands use `CodeZero`.",
        steps=["Open the Command Palette", "Type `Code Zero`, then type `CodeZero`", "Compare the prefixes"],
        expected="One product name and one command category.",
        actual="`Code Zero` lists only Add, Re-index, Remove, Share and Show Indexing Status. The signed-out "
               "notification also says `Sign in to Code Zero`.",
        reproducibility="Always (static text).",
        workaround="Search `CodeZero`, which matches both.",
        notes="",
        evidence=["usability/ins04-search-code-space-zero.png", "usability/ins04-search-codezero.png",
                  "errors/onb08-indexing-status.png"],
    ),
    dict(
        id="BUG-007", severity="S3 Moderate", priority="P3", cases=["FIL-05"],
        title="The REST API feature reports 18 routes; its entry files contain 23",
        description="The README says the index catalogues HTTP routes, and the Functions tab shows a route count next to each "
                    "feature. The number is lower than the routes in the source, so the catalogue looks complete when it is not. "
                    "Signed in, with the FastAPI template indexed at 19245037d83a.",
        steps=["Signed in, open the FastAPI template and run `CodeZero: Functions`",
               "Read the route count on the `REST API Endpoints` feature (5 entry files: login, items, utils, users, private)",
               "In a terminal, run `git grep -hE '@router\\.(get|post|put|patch|delete)' -- backend/app/api/routes | wc -l`"],
        expected="A count equal to the routes in the entry files shown, or a note on what is excluded.",
        actual="The feature shows `18 routes`. git reports 5 + 5 + 1 + 10 + 2 = 23 route decorators. Excluding the one route "
               "mounted only when the environment is local gives 22. No rule I tried yields 18.",
        reproducibility="2 of 2, the second after a restart.",
        workaround="Count routes with `git grep`.",
        notes="The feature names and entry files are correct, so the gap is in the number. Which 5 routes are missing was not determined.",
        evidence=["functions/fil04-functions-rest-api-trace.png"],
    ),
    dict(
        id="BUG-008", severity="S4 Minor", priority="P3", cases=["FIL-06"],
        title="The Functions header names the stack as `EXPRESS/FASTIFY` for a FastAPI and React repository",
        description="The label above the feature list names a framework family that the repository does not use. A reader would "
                    "conclude Code0 misread the project.",
        steps=["Signed in, open the FastAPI template and run `CodeZero: Functions`",
               "Read the header above the feature list",
               "Run `git grep -iE '\\b(express|fastify)\\b'` outside lock files and release notes"],
        expected="A label that names FastAPI and React, or no label.",
        actual="`23 FEATURES - EXPRESS/FASTIFY`. The backend imports `fastapi`; no tracked source or dependency file mentions Express or Fastify.",
        reproducibility="2 of 2, the second after a restart.",
        workaround="None needed; the features themselves are listed correctly.",
        notes="The route extraction itself worked for this FastAPI code, so this looks like a labelling error.",
        evidence=["functions/fil04-functions-feature-list-framework-label.png"],
    ),
]

IMPROVEMENTS = [
    ("IMP-01", "Give signed-out notifications a `Sign In` button, and word the indexing-status message about status, not sharing", "ONB-08"),
    ("IMP-02", "`Toggle Inline Blame` should say why nothing happened in a non-Git folder or with no folder", "ERR-05, ERR-06"),
    ("IMP-03", "`CodeZero: Git Tree` toggles the tab closed when already active. Make palette commands always show, and keep toggling to tab icons", "GIT-04"),
    ("IMP-04", "Show the address being opened on the waiting screen, so a wrong self-hosted URL is visible", "ERR-01"),
    ("IMP-05", "Let the local Git Tree work without an account (inline blame already does), or say in the README that it needs one", "GIT-01"),
    ("IMP-06", "Surface `search stopped early` next to the repository list, not only in the output channel (confirmed signed in: the Files view shows no warning)", "USE-02"),
    ("IMP-07", "Name the offending setting in `sign-in failed: Invalid URL`", "ERR-02"),
    ("IMP-08", "State the 20-minute limit on the sign-in waiting screen, which currently says `You can take your time`", "ONB-11"),
    ("IMP-09", "Say that a repository's remote has no commits yet, and that a first push is needed, instead of `Will retry: the remote did not say which branch is its default`", "ERR-10"),
    ("IMP-10", "After `Developer: Reload Window`, reopen the conversation that was active, not the first one in the list", "FUP-04"),
]

FEATURE_REQUESTS = [
    ("FR-01", "A `Copy sign-in link` action on the waiting screen, for users whose default browser is not the one they are signed in to"),
    ("FR-02", "A `Copy diagnostics` command (version, VS Code version, last errors) to attach to support requests"),
]

OBSERVATIONS = [
    ("OBS-01", "A sign-in was sometimes found pending, with a browser tab opened, on launches where the tester had given no input. "
               "Two controlled first launches did not do it and manual input could not be excluded on the others. Not reported as a defect."),
    ("OBS-02", "Uninstalling leaves `~/.code0` (agents, plans, scratch) on disk. The README does not say so."),
    ("OBS-03", "While signed out the output channel logs telemetry send retries reporting `0 turn(s) held`."),
    ("OBS-04", "`Chat` and `Open Chat` are two palette entries for what looks like the same action; "
               "`Re-index a Repository` is missing from the README command table."),
    ("OBS-05", "Opening a feature in the Functions tab runs the user's own coding agent to name it, which spends their subscription; "
               "the only warning is the small text `Runs on your own coding agent` above the list."),
    ("OBS-06", "The REST API trace lists `__init__.py` but no `crud.py`, although `login.py` and `users.py` call `crud.*` after `from app import crud`. "
               "A `from package import module` may be resolved to the package. Not confirmed, because the trace's resolution rules are undocumented. "
               "Chat does not have this gap: it named `crud.authenticate` in the login flow (XFM-01)."),
    ("OBS-07", "Of 18 chat answers checked line by line, 15 had no error and cited correct lines. Three had small slips: a helper name misspelled "
               "(`generate_password_reset_email` for `generate_reset_password_email`, FIL-03), a count of 11 for 12 calls in a broad `where else is it used` answer "
               "(2 of 2 runs; the same count asked directly was right 3 of 3, FUP-02), and one self-contradiction about a handler. "
               "None changed the conclusion. Not reported as defects because the README makes no accuracy guarantee and the effect is small."),
]
