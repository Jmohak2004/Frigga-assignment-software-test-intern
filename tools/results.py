"""Execution results, Code0 2.3.5+53, run on 20 Dec 2026.

Each entry: case id -> (status, actual result, [evidence files under evidence/], [bug / improvement ids])
Cases that need a signed-in account are Blocked until sign-in succeeds.
"""
from cases import CASES

NEEDS_SIGN_IN = ("Not executed. This case needs a signed-in account, and sign-in was not completed "
                 "during this test run.")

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

    "USE-01": ("Fail", "The Command Palette uses two prefixes: `Code Zero:` (5 commands) and `CodeZero:` (the rest). "
               "Searching `Code Zero` returns only those 5.",
               ["usability/ins04-search-codezero.png", "usability/ins04-search-code-space-zero.png"], ["BUG-006"]),
    "USE-02": ("Blocked", "The output channel logs `search stopped early - read 4000 directories`, but the repository "
               "list where a warning should appear cannot be opened while signed out.",
               ["logs/discovery-truncated.txt"], ["IMP-06"]),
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

    "GIT-01": ("Blocked", "Git Tree shows only the sign-in screen while signed out.",
               ["git/git01-git-tree-signed-out.png"], ["IMP-05"]),
    "GIT-03": ("Blocked", "Not executed. Git Tree shows only the sign-in screen while signed out.",
               ["git/git01-git-tree-signed-out.png"], ["IMP-05"]),
    "GIT-02": ("Pass", "Annotation reads `fixture ... fixture: initial`, matching `git blame`; toggling off removes it.",
               ["git/git02-inline-blame-on.png", "git/git02-inline-blame-off.png"], []),

    "ONB-10": ("Fail", "Asks `Sign out of CodeZero?` and, on confirm, reports `Signed out of CodeZero.`",
               ["onboarding/onb10-signout-when-signed-out.png", "onboarding/onb10-after-confirming-signout.png",
                "onboarding/retest-signout-after-restart.png"], ["BUG-005"]),
    "REP-05": ("Fail", "`Command 'CodeZero: Show Repository in Graph' resulted in an error: Cannot read properties of "
               "undefined (reading 'toLowerCase')`, with and without a folder.",
               ["graph/show-repository-in-graph-folder-open.png", "graph/bug-show-in-graph-no-folder.png",
                "logs/show-repository-in-graph-stacktrace.txt", "graph/open-repository-graph-folder-open.png",
                "graph/open-repo-graph-no-folder.png"], ["BUG-001"]),
    "ERR-09": ("Fail", "Neither the two timed-out sign-ins nor the invalid-URL failure appears in the CodeZero output channel.",
               ["logs/output-channel-after-failures.txt", "errors/err02-malformed-accounts-url.png",
                "onboarding/signin-timeout-users-own-attempt.png"], ["BUG-003"]),
    "GIT-04": ("Fail", "When Git Tree is already the active tool, running it again closes the CodeZero tab. "
               "Graph, Functions, Tasks and Chat do not behave this way.",
               ["git/gittree-before-from-tasks.png", "git/gittree-after-from-tasks.png"], ["IMP-03"]),
}

RESULTS = {}
for c in CASES:
    status, actual, evidence, refs = R.get(c["id"], ("Blocked", NEEDS_SIGN_IN, [], []))
    RESULTS[c["id"]] = dict(status=status, actual=actual, evidence=evidence, refs=refs)
