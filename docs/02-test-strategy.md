# Test strategy

## Objective
Evaluate the functionality, accuracy, reliability and usability of the Code0 VS Code extension.

## Scope
**In:** installation, onboarding, authentication, repository indexing, Files view, chat, function tracing,
code graph, plans and tasks (approval, checks, commits), Git Tree and its branch actions, settings, commands, error handling and recovery.

**Out:** QA of the fixture repository; reverse engineering of the extension (its licence forbids it, so
all testing is black-box, using the UI, the public manifest and README, and observable logs and files);
load testing or security probing of Frigga's hosted services.

## Approach
- **Black-box**, against the published README and manifest as the specification.
- **Test types:** smoke, functional, negative, reliability (repeat runs), usability, and one security check (token storage).
- **Two rounds:** designed cases first, then exploratory testing of everything that writes (edits, commits, branches),
  since mistakes there cost the most.
- **Accuracy oracle:** every factual claim in a Code0 answer is checked against the source with tools
  that do not depend on Code0 (`git`, `grep`, reading the file). Code0 is never used to verify itself.
- **Non-determinism:** AI questions used for consistency checks are asked three times in fresh chats.
  Wording may differ; facts (files, symbols, call relationships) must not.
- **Isolation:** a dedicated VS Code profile, extensions directory and HOME, so earlier settings and
  local repositories cannot influence results.

## Result values
`Pass` - matched the expected result. `Fail` - did not. `Blocked` - could not be executed; the reason is stated.

## Defect confirmation rule
A finding is reported as a defect only if it (1) contradicts documented behaviour, loses or corrupts data,
misleads the user, or breaks a workflow, **and** (2) reproduces at least twice, the second time from a
restarted VS Code. Anything else is logged as an observation, a usability improvement or a feature request.

## Severity (impact on the user)
| Level | Meaning |
| --- | --- |
| S1 Critical | Data loss, security or privacy breach, or the product is unusable with no workaround |
| S2 Major | A core workflow fails or gives materially wrong information |
| S3 Moderate | A feature misbehaves but a reasonable workaround exists |
| S4 Minor | Cosmetic, wording or small inconsistency |

## Priority (urgency of the fix)
P1 before next release, P2 next release, P3 scheduled, P4 backlog.

## Entry and exit criteria
**Entry:** extension installed and activated; fixture repository cloned. Authenticated cases additionally need
a Frigga account in an organisation and a chat provider.
**Exit:** all cases executed or marked Blocked with a reason; every Fail traced to a bug report or
improvement entry; evidence links valid.

## Risks
| Risk | Mitigation |
| --- | --- |
| Sign-in or organisation access unavailable | Execute all signed-out cases first |
| Non-deterministic AI answers | Repeat runs, judge facts not wording |
| 72-hour time box | Core workflows and high-severity areas first |
| Testing features that write to the repository | A disposable clone with pushing disabled; dummy values only for keys and private files |
