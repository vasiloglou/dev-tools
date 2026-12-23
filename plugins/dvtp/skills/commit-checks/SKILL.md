---
name: commit-checks
description: Install and inspect a project's Git commit checks, or run them against the staged tree or a pull request's commits. Use on a project upgrade to inspect missing Python reachability checks, select entry points and run the adoption trial, or after cloning a project that takes the hook or when a commit reports a finding.
---

> **Installed from the `dvtp` plugin.** This copy is shared by every project, so the project's own files live in the project: its rules for these skills in `.devtools/project.md`, and each script's settings in `.devtools/<script>.settings.json` (the same keys a synced copy keeps beside the script; a missing file means the defaults). The scripts are under `${CLAUDE_PLUGIN_ROOT}/skills/` and are run from the project root. `${CLAUDE_PLUGIN_ROOT}` is the plugin's folder, two levels above this file (`<plugin>/skills/<skill>/SKILL.md`): Claude Code fills it in, Codex leaves it empty, so under Codex write that folder's path in its place. The planning folder is `.planning`.

# Commit checks

The hook checks the staged tree for code added without a component and runs the project's configured checks before Git creates the commit. The pull-request job checks each commit against its parent.

Run these commands from a project that synced the example configuration.

```sh
${CLAUDE_PLUGIN_ROOT}/bin/dvt-python .devtools/commit-checks/scripts/install.py
${CLAUDE_PLUGIN_ROOT}/bin/dvt-python .devtools/commit-checks/scripts/check.py --staged
${CLAUDE_PLUGIN_ROOT}/bin/dvt-python .devtools/commit-checks/scripts/check.py --range BASE..TIP
```

The examples run the installer during the first sync. A fresh clone needs the install command again because Git keeps the hooks path in the clone's local configuration. `handoff.py doctor` reports that condition. If the project already uses hooks, the installer leaves them in place and prints the command to call from its existing pre-commit hook. Propagate the command's exit status.

With an installed plugin, run its `skills/commit-checks/scripts/install.py --root PROJECT`. Commit the delivered `.devtools/commit-checks` directory, including its `plugin` folder. This gives fresh clones and the pull-request job the component and phase tools used for the commit. If the project already has hooks, follow the printed `--prepare-manual` command to deliver the tools and add the printed invocation to the executable pre-commit hook. Doctor reports when that exact line is present.

The installer reports GND readiness when a project requirement needs it. An unavailable required check refuses the commit until its equipment is ready.

## Python regex review

An inventory test can succeed when a change adds both a pattern and the
signature that the test expects. With this optional check, the owner reviews
new Python `re` calls separately. Component rules and GND selection are
independent. Installing or syncing the tools never enrolls a project.

### Prepare the trusted inputs

Install the capable hook and protect the range job before proposing a policy.
Use a trusted release outside the checkout. Fetch the owner's chosen integration
ref and bind it in **each worktree**, including the one proposing activation.
Run from the project root. These examples assume a local integration branch
`refs/heads/main` and a separate topic branch. Substitute the actual direct
`refs/heads/…` or `refs/remotes/…` ref throughout. Reject aliases such as
`HEAD`, symbolic refs, revision expressions and the current branch.

Claude Code uses the selected plugin root.

```sh
"${CLAUDE_PLUGIN_ROOT}/bin/dvt-python" -I -B "${CLAUDE_PLUGIN_ROOT}/skills/commit-checks/scripts/install.py" --root . --bind-regex-target refs/heads/main
"${CLAUDE_PLUGIN_ROOT}/bin/dvt-python" -I -B "${CLAUDE_PLUGIN_ROOT}/skills/commit-checks/scripts/install.py" --root . --phase-readiness --target refs/heads/main
"${CLAUDE_PLUGIN_ROOT}/bin/dvt-python" -I -B "${CLAUDE_PLUGIN_ROOT}/skills/commit-checks/scripts/check.py" --staged
"${CLAUDE_PLUGIN_ROOT}/bin/dvt-python" -I -B "${CLAUDE_PLUGIN_ROOT}/skills/commit-checks/scripts/check.py" --range refs/heads/main..HEAD
```

In Codex replace RELEASE with the absolute path to the selected installation.

```sh
"RELEASE/bin/dvt-python" -I -B "RELEASE/skills/commit-checks/scripts/install.py" --root . --bind-regex-target refs/heads/main
"RELEASE/bin/dvt-python" -I -B "RELEASE/skills/commit-checks/scripts/install.py" --root . --phase-readiness --target refs/heads/main
"RELEASE/bin/dvt-python" -I -B "RELEASE/skills/commit-checks/scripts/check.py" --staged
"RELEASE/bin/dvt-python" -I -B "RELEASE/skills/commit-checks/scripts/check.py" --range refs/heads/main..HEAD
```

For sync use a trusted source's launcher and scripts with the same arguments.
Binding saves the repository, project prefix, exact ref and commit outside the
checkout. Under `devtools/regex-review/<sha256-of-UTF-8-prefix>/`, the common
Git directory holds `selection.json` and the worktree Git directory holds
`binding.json`. The root prefix is `.`. Refresh after the target advances.
A missing, mismatched or stale record requires repair even if the target has
no policy. To switch refs the owner must remove the old enrollment and rebind.
Someone able to replace both records controls local selection.

Without either record, a policy entry in HEAD or the selected index requires
binding. With neither sign the result is locally unselected. A fresh clone
can miss remote protection. Require an independent trusted check of the
intended target and actual hook delivery before protected use. A missing hook
cannot report its absence. Supply the required [range workflow](references/components-check.yml)
independently of the proposal with full history and trusted base and tip IDs.
Keep the checker's and adjacent `regex_review.py`'s SHA-256 pins together in
that trusted job. A component scope approval reaches it only through the
repository variable `DEVTOOLS_COMPONENT_SCOPE_APPROVAL`, never from the checkout. Verify the pair even when another policy chooses the runner.
An old bundle can silently skip review.

### Check the hook in a linked worktree

Run the external readiness command above before relying on the hook. A current
plugin can coexist with an old checker. Read `inspector` for the inspecting
source or provider and release, `hook` for Git's path, dispatch and launcher,
and `checker` for the checker and reader paths, SHA-256 digests and runtime
comparison. Under `checks`, `regex_review` shows the supplied ref, commit, policy path, selection
and binding. `project_rules` enables component rules, which do not review
Python patterns. A configured rule or installed script says nothing about
a previous run. Results stay `unknown` until you inspect actual run output.

For protected or pending review, require an independent inspector and matching
enrollment and binding. Even another branch at the same commit is a mismatch.
Set `DVT_PYTHON` to a trusted external Python 3.11+ executable or ensure
`python3` resolves to one. Inspection checks the path without testing the
interpreter or running the proposed scripts. The managed hook must select
this project. For manual wiring, use an executable
file containing exactly `#!/bin/sh` followed by the line from the trusted
installer's `--prepare-manual`, each ending in a newline. Keep `|| exit $?`.
Preserve custom hooks for separate review. A line after an early exit can
satisfy the legacy unselected check while leaving dispatch unknown.

Readiness exits 0 for usable setup, 1 for a local gap with a repair in
`hook.fix`, or 2 for inspection errors. Fetch missing history, repair invalid
target policy or restore unreadable files before retrying. With no enrollment
or policy, older hook recognition still applies. An ordinary doctor or feature
inventory cannot establish protected readiness.

Try this control only in a disposable linked worktree with the policy below
already on main, the listed inventory tracked, and `src/parser.py` initially
returning its argument. Start with the reviewed 0.2.45 checker and
a current external inspector. Bind the target. Replace the parser with

```python
import re
def parse(s):
    return re.compile(r"token")
```

Stage it with `git add src/parser.py`. Observe the old hook separately with
`git hook run pre-commit`. It can exit 0 while readiness exits 1. Never run
an unknown hook to identify it. For this disposable plugin example, preserve
the old `.devtools/commit-checks` directory outside the worktree, then run
the current external `install.py --root .`. For a synced unit, review and
apply the sync update instead. Preserve local edits and recheck the ref.
Require readiness 0, then run the hook again. Expect exit 1 naming
`src/parser.py:3:12`, `parse` and `compile`. Restore the original function,
stage it and repeat for exit 0. Keep the independent range check in CI.

### Policy and decisions

Start with a tracked UTF-8 `.devtools/regex-review.json` like this.

```json
{"version":1,"roots":["src"],"inventory":["tests/test_patterns.py"],"decisions":[]}
```

Use exactly these keys and types. Reject duplicate keys, entries and decision
identities. Both path lists must be nonempty. Use literal, case-sensitive
project-relative POSIX paths without empty, dot or parent segments, backslashes
or NUL. A root of `.` selects the whole project. Roots select directory
prefixes, may overlap or be absent, and include every tracked `.py` once.
Require regular inventory files at both ends, even outside the roots. Do not
follow links or cross submodules. Treat inventory under a selected root like
any other Python source.

For a legitimate flat token, land a separate owner decision in `decisions`
on the protected target. Reconcile the branch and rerun. For example, one
`re.compile(r"\bexample\b")` in `parse` could use this decision.

```json
{"path":"src/parser.py","symbol":"parse","operation":"compile","pattern":{"str":"\\bexample\\b"},"flags":{"int":0},"max_count":1,"owner":"Example Maintainer","rationale":"Recognizes one fixed word in a flat token stream.","review":"EX-17"}
```

All fields are required. Use an in-scope Python path, qualified symbol,
supported operation, decoded string or bytes as lowercase even-length hex
(`{"bytes":"78"}`), nonnegative integer flags and a positive integer ceiling.
Empty patterns are valid. Supply nonblank owner, rationale and review text.
The project authenticates the review and judges the grammar. Candidate edits
and inventory changes grant no approval.

### What the checker compares

The staged hook freezes Git's selected index, including an alternate index,
and uses HEAD plus pending merge parents for ancestry. A range uses the
supplied base as the target and compares the tip once before the usual
per-commit checks. It needs no local binding. With protection, require one
best merge base and identical policy bytes there and at the target. Fetch
history and reconcile drift before retrying. With policy absent from both,
a candidate policy is pending and otherwise the check is unselected.

The reader parses source bytes without running the code or compiling patterns.
It follows `import re` and absolute `from re import …`, including aliases and
lexical shadowing. Use a Python version that can parse the project and build
its symbol tables. Failure at either stage names the file and exits 2.
The reader compares counts by path, dotted class or function
scope (`<module>`, `<lambda>` and `<comp>` for unnamed scopes), operation,
pattern, flags and binding certainty. Repeated names aggregate. The pattern is argument one or
`pattern=`. Use `flags=` or positional slot 2 for compile, 3 for match,
fullmatch, search, findall and finditer, 4 for split, 5 for sub and subn.
Omitted flags mean zero. Standard flag constants and known bitwise unions
compare by value. Input text, replacements and substitution counts normally
do not affect identity.

A line move is neutral. Each occurrence above the larger of the baseline
count and the approved total needs review. The checker lists excess calls
from the end in source order with one-based line and character column.
Covered increases cite the review. A ceiling of one cannot clear a second copy.

The reader indexes imports and writes by lexical scope, then visits each call.
In a straight line, an import establishes a binding and a replacement hides it
after the right-hand side. A branch, loop, handler or context manager can
leave a name uncertain until a fresh definite write. Delayed bodies can see
later writes. The reader checks even unreachable calls, so mutually exclusive
handlers can produce a finding. Each possible operation appears once per site.

A new uncertain occurrence exits 1 even with an approved literal. Follow the
reported reason and use a dedicated import alias. Changing certainty in either
direction changes the identity. A definite call can then use a matching
protected decision. Independently, dynamic arguments are unresolved and
compare by syntax, with ambiguous arguments compared together. Use literals
to make them reviewable. Unchanged syntax can hide changed
runtime values. Wildcard imports, wrappers, reflection and monkey patches
can escape detection. Two other possible misses are a helper that installs
a global import conditionally or after the caller definition, and a later
loop iteration that updates a closure cell captured by an earlier iteration.
Prefer a direct, unambiguous import in the consuming scope outside the loop.

Inventory notices show net mode or content changes and earlier edits outside
target ancestry, even after a revert. Merges compare to their shared baseline
with the target, so clean inheritance is neutral. For multiple earlier bases
use an agreed entry or the agreed latest changes by ancestry. Report conflicting
bases as uncertain without assigning authorship. Reverted calls leave no net
obligation.

Read the regex result before project commands. Exit 0 covers clean, approved,
pending or unselected comparisons. Exit 1 means calls need review. Exit 2
means evaluation is unavailable, including invalid trusted policy, unreadable
history, source or inventory, or missing required tools. Repair the named
input and rerun. Keep each raw command result. A scoped override can clear
only its own command's 1. Other nonzero command exits count as 2. The highest
effective result wins. Git reports hook rejection separately.

## Diagnose one checkout

An empty list from `install.py --doctor` can mean the project never selected
the hook. Even a successful `--phase-readiness` can leave rules and reachability
unconfigured. For a setup inventory, use a trusted release with Python 3.11+
and a local target ref. The report always inspects one worktree and one client.
Use the command for the actual delivery. In Codex replace `RELEASE` with the
resolved absolute installation directory two levels above this skill's file.

```sh
# Claude Code
"${CLAUDE_PLUGIN_ROOT}/bin/dvt-python" -I -B "${CLAUDE_PLUGIN_ROOT}/skills/commit-checks/scripts/install.py" --doctor --features --root . --target HEAD --harness claude
# Codex
RELEASE/bin/dvt-python -I -B RELEASE/skills/commit-checks/scripts/install.py --doctor --features --root . --target HEAD --harness codex --json
# Trusted sync with the example destinations
SYNC=.devtools
"$SYNC/bin/dvt-python" -I -B "$SYNC/commit-checks/scripts/install.py" --doctor --features --root . --target HEAD --harness codex
```

The default reads public selections and local Git evidence. Expect exit 1
when local choices are unread. Only with the owner's permission for this
checkout add `--inspect-local` to inspect the selected client's project
settings, lifecycle handlers and local trial declarations. For a plugin also
pass `--delivery-root DIR` with the selected provider's canonical absolute
installation directory. Use a path with no symbolic links, including its
parents. The inspector alone establishes no project selection. A sync uses
its receipt and mapping. If the inspector lacks the resolver, rerun from a
complete release. Use `--target origin/main` to inspect protected merge-base
policy when that ref exists locally. A matching unborn branch has no commit IDs.

### Reading the feature report

Text and `--json` use the same ordered observations. JSON version 1 gives
`version`, UTC date `as_of`, `harness`, `workflow`, `delivery`, `provider`,
`inspector_version`, `delivery_version`, local commit IDs `head` and `target`,
`action` and `features`. Keep IDs local. Versions and unknown IDs can be null.
A report action of `select_workflow` calls for resolving delivery or workflow
selection first. Other reports have a null top-level action.

| feature | Observed setup | Action for a gap |
|---|---|---|
| index | Tool, catalog and module pages for the package and extra source directories | `inspect_index` checks scope and generation |
| graph | Graph page in the same docs directory | `inspect_graph` checks graph generation |
| ownership | Policy tracked at HEAD, including UTC grace expiry | `review_policy` checks mode and renewal |
| hook | Locally bound executable managed dispatch or exact manual invocation | `install_hook` installs a missing hook or reviews existing wiring |
| project_rules | Explicit setting and installed reader | `review_rules` checks the project choice |
| reachability | Protected base, then checkout, then applicable decline | `inspect_reach` runs the inspection described below |
| capture | Matching submit and stop declarations and observer | `review_capture` checks effective sources and trust |
| attribution | Coder command and counted scope | `inspect_coders` checks the selected delivery and settings |
| comparison | Local phase trials with a pool, or a matching trial in the active milestone phase | `review_trials` checks selection, limits and consent |

Each row separates `feature`, `intent` (selected, declined or undecided),
`setup`, `verification`, one `evidence` reason and one `action` or null.
Exit 0 means configured setup or applicable choices. Disabled ownership and
applicable reach declines count as declined. A disabled client has nine
inapplicable rows for that client alone. Exit 1 identifies missing, broken or
unknown setup or a route conflict. A unit exclusion or false rules setting
does not waive a gap. Exit 2 means invalid arguments, malformed input or an
unsafe path. It emits a diagnostic on stderr and no report.

The doctor checks local module links in the catalog and the pages for the
generator's source groups without running the generator. A catalog with no
Python groups or module links needs no pages. An unreadable group leaves the
index `unknown`. The doctor never scans client directories for source files.
It can follow a public skill tree or individual skill link within the checkout.
The authorized plugin delivery still requires a path free of symbolic links.

A missing local hook binding and an empty default location give `missing`.
If a hook exists there without an explicit local binding, its use is
`unknown`. Check the effective `core.hooksPath` before changing any hook.
Confirm the intended local binding, including a custom directory under
this checkout's Git metadata. Global and system Git settings are outside
the inspection.

For phase trials, explicit `roles.coders` takes precedence, including an
empty list. Otherwise the doctor uses `roles.implementer` or the pool's
default of `codex`.

### Capture limits

Every verification is `unverified`. This passive command never installs,
reads private journals or transcripts, arms capture, runs a hook or starts a
trial. Verify actual turns with the coders skill. Check freshness, attribution
history and PR enforcement separately. No result grants authority to proceed.

With permission, the doctor counts Claude Code declarations in both
`.claude/settings.json` and `.claude/settings.local.json`. A submit and stop
pair may span the two files. Duplicate producers are broken. The last
visible boolean `disableAllHooks` applies to both files, with local settings
taking precedence. Preserve a disabled pair. Codex uses
`.codex/hooks.json`. A trusted effective view takes precedence over the
project files. Global client settings are never read.

In linked Codex worktrees, inherited handlers may be invisible. A trusted
caller with local inspection permission can pass `--effective-hooks-stdin`
after checking freshness and binding the active session. Supply a private
JSON object with `version` 1, canonical `checkout`, `harness`, nonempty `session`
and `hooks`. Under `hooks`, give flat `UserPromptSubmit` and `Stop` lists of
command handlers with literal `command` and boolean `enabled`. A caller can
instead supply absolute `observer`, `journal` and `trace_root` values with
`enabled` for each resolved handler. Include every effective producer.
Missing evidence leaves inherited setup unknown.

For a selected plugin under the inspector's home, the doctor recognizes a
double-quoted `"$HOME/..."` path for the observer, journal or trace root.
It compares path components without running the command or opening the old
location. Single quotes, escapes and other variables supply no such evidence.
Literal Python commands can use `-u` and `--flag=value` arguments. Unsupported
command structures such as shell wrappers, redirections and unresolved
journal or trace expressions leave capture unknown. Check effective
declarations before taking any action.

For new installed Codex capture, the doctor also recognizes the exact stable
pair written by `codex_hooks.py` for the selected provider. This checks
declarations only. Inspect the private active revision and verify a fresh
turn with the coders skill before relying on capture.

For `stale_reference`, replace both old version paths with the selected
observer and review trust. For `observer_missing`, inspect or repair that
delivery. For `handlers_disabled`, preserve the user's choice to keep capture
off. Reconcile partial or duplicate declarations before changing any producer.
Never add a second producer as a remedy.

## Audit selected checkouts

A configured feature can have a stale graph or a missing hook in another
checkout. Use a trusted full plugin outside the selected trees to compare
setup and scoped checks. For a synced project, run the same external plugin.
Do not run a script found by searching the consumer. In Claude Code use
the plugin root. In Codex substitute the resolved installation path for
`RELEASE`. Run with Python 3.11 or newer and Git.

```sh
"${CLAUDE_PLUGIN_ROOT}/bin/dvt-python" -I -B "${CLAUDE_PLUGIN_ROOT}/skills/commit-checks/scripts/audit.py" --root . --harness claude --target HEAD
RELEASE/bin/dvt-python -I -B RELEASE/skills/commit-checks/scripts/audit.py --root . --harness codex --target origin/main --public
RELEASE/bin/dvt-python -I -B RELEASE/skills/commit-checks/scripts/audit.py --roster /private/roster.json --target HEAD --inspector /trusted/package --public
```

Choose a local commit, branch or remote-tracking ref for `--target`. HEAD
gives an empty attribution range. The default inspector is the running
plugin. An explicit package must have matching reader bytes and regular
files. The runner uses no client settings, raw history, network or local
authorization. It never installs tools. Use clean disposable checkouts.
Keep the private roster, inputs and default JSON stdout outside Git.

A version 1 roster names only approved repositories. Use stable private
keys, canonical absolute worktree roots and one nonempty list of distinct
clients per checkout. Group linked worktrees under the same key. Each
excluded entry needs a reason and has no checkouts. Git's reciprocal
worktree pointers may be absolute or relative, including those backed by
a bare repository. Redirected metadata and mismatched pointers are refused.

```json
{"version":1,"repositories":[
  {"key":"library","checkouts":[{"root":"/work/library","clients":["codex","claude"]}]},
  {"key":"service","excluded":"No inspection permission"}
]}
```

Only with separate permission, an admitted repository may include
`recovery` with `manifest` and `receipts`. The manifest contains boolean
`consent`, `window`, `inputs` and optional boolean `confirmed_empty`. Each
independently enumerated input has `source`, `interval` and lowercase
`sha256`. Windows and intervals are pairs of UTC seconds in
`YYYY-MM-DDTHH:MM:SSZ` form with an exclusive end. Every source must cover
the window exactly once. Each receipt repeats those three input fields
and supplies `complete` and `counters` with nonnegative integers for
`fresh_input`, `cache_read`, `cache_write`, `output` and `reasoning_output`.
Reasoning tokens are part of `output`. If `reasoning_output` exceeds
`output`, the receipt is incomplete. The runner checks source labels,
windows, intervals and 64-character lowercase hexadecimal digests even
when inputs are empty or consent is false or omitted. Malformed fields
exit 2 before the runner classifies the evidence.
Use only bounded evidence. Never put a transcript or journal in the roster.
Without consent the status is `unassessed`. Confirmed absence is
`unavailable`. Complete matches are `replayed` and gaps, duplicate or
incomplete evidence yield `partial`. Total history stays unknown.

Exit 0 means the audit completed, including any gaps. Invalid requests,
duplicate identities, unsafe targets and unsupported Git metadata exit 2
with a fixed diagnostic. A doctor refusal remains a row with
`doctor_exit` 2 and empty `features`. An internal planning link can still
allow an independent index check. Never follow an escaping or private link.

Private JSON contains `version`, UTC `as_of`, `inspector` (`provider`,
`version`, `install_sha256`), `totals` (`repositories`, `checkouts`, `pairs`,
`excluded`), `excluded` entries with `key` and `reason`, and `rows`. Each
row records `key`, `root`, `harness`, resolved `head` and `target`, `delivery`,
`delivery_version`, `doctor_exit`, passive `features`, `probes`, `reread_leads`,
`pr` (`wiring`, `bypass_possible`), `action` and `recovery` (`status`,
`window`, `gaps`, `history`). A null lead count means unavailable.

Probe outcomes are `working`, `failed`, `untested` or `inapplicable`.
Freshness compares generated bytes and strict coverage. A root package
can include public code across the checkout. Git metadata stays outside
the inventory and private directories can prevent a complete check.
For packages named `sessions` or `transcripts`, only tracked Python modules
under `src/` or `tests/` and their package directories qualify. Links
cannot authorize private data. Ownership checks
the tracked declaration and expiry. Attribution checks counted commits
after the target. Merge ranges and ranges over 1,000 commits stay untested.
The static PR check looks for a committed GitHub Actions workflow with a
`pull_request` trigger and a Python invocation of `commit-checks/scripts/check.py`
with `--range` in the same run step. It recognizes event lists and mappings,
unconditional jobs and steps, explicit PR event equality and the shipped
`runner` assignment. A trigger alone is insufficient. Dynamic shell logic,
reusable workflows and arbitrary conditions can escape this limited check.
`present` describes a declaration. It cannot establish execution, branch
protection or a required check. Bypass remains possible. No probe establishes
live capture, effective client trust or a successful comparison run.

`--public` emits only `version`, `totals` and `rows`. Rows use one-based
`repository` and per-repository `checkout` aliases in admission order,
`harness`, `delivery`, `doctor_exit`, a feature-to-`setup` map, `probes`,
`reread_leads`, `pr`, `action` and the `recovery` status. Review this
projection before sharing it. Exclusions contribute only to totals.

## Check the GND pin in copied CI workflows

Doctor compares the installed local GND with the revision tested by the selected dev-tools release.
Open the PR workflow's actual GND install step and compare its commit with the tested revision.
Follow any reusable workflow to the install step. For a tag or expression, use the resolved commit
from the release configuration or Actions run before claiming a match.

For a workflow still managed by sync, run ordinary sync against that release and inspect its diff.
If sync refuses because the workflow has local edits, or you maintain the file manually, change
the GND reference in the existing install step to the tested commit. Preserve the project steps,
checkout and base-runner selection. Review the workflow diff and rerun the PR check.

## Reconcile feature choices

A sync can keep every managed file and still omit `skills/commit-checks`
and `skills/coders`. The receipt lists what shipped, including units never
installed. Check the selected workflow, actual destinations and release
inventory before treating an upgrade as reconciled.

Use a trusted complete plugin or dev-tools source outside the project. Set
`RELEASE` to the absolute plugin directory. For sync, pass the trusted
dev-tools checkout as `--release-root` while running the same external
inspector. Use the saved workflow and inspect each enabled client separately.
Pass canonical paths for the project, release and proposal. A symlink in
any ancestor is refused. For example, on macOS use the physical path under
`/private/tmp` when `/tmp` is a link. Within the checkout the configured
planning directory may be a single link to a public directory. A link
from `docs/planning` to `../plans` can use the verified parent. A link
that crosses the project boundary, even temporarily, is refused.

Use an explicit integration target. `HEAD` diagnoses a local checkout only.
Reachability with source `target` comes from that revision or a merge base.
A policy present only on the current branch has the project file as its source.
Removing either policy locally leaves reconciliation pending.

```bash
"${CLAUDE_PLUGIN_ROOT}/bin/dvt-python" -I -B "${CLAUDE_PLUGIN_ROOT}/skills/commit-checks/scripts/feature_choices.py" preview --project . --workflow phase --client claude --target origin/main --release-root "${CLAUDE_PLUGIN_ROOT}"
RELEASE/bin/dvt-python -I -B RELEASE/skills/commit-checks/scripts/feature_choices.py preview --project . --workflow milestone --client codex --target origin/main --release-root RELEASE --proposal proposal.json
RELEASE/bin/dvt-python -I -B RELEASE/skills/commit-checks/scripts/feature_choices.py apply --project . --workflow milestone --client codex --target origin/main --release-root RELEASE --proposal proposal.json --approve REVIEWED_SHA256
```

For an upgrade, inspect both clients in one read-only invocation. Each root
is its installed package or the trusted source of its sync. Omit a client
flag to inspect just the other delivery. Without these client options,
`inspect` retains the Python reachability report.

```bash
RELEASE/bin/dvt-python -I -B RELEASE/skills/commit-checks/scripts/reach_upgrade.py inspect --project . --workflow milestone --target origin/main --codex-root RELEASE --claude-root SOURCE --json
```

The inventory in `references/feature-inventory.json` maps nine stable IDs to
workflow applicability, required units and a positive requirement revision.
A missing, expired, conflicting or incompatible decision needs attention.
A disabled client is inapplicable. Review `features`, `units`, `action`,
`eligible` and `acknowledged`. Exit 0 means resolved or a complete proposal
ready for approval, 1 means unresolved, and 2 means invalid or unsafe input.
`live` stays `unverified`. An acknowledgement proves no installation trust,
hook execution, token capture, trial result or authority to spend.

Use a public JSON proposal with one choice per named feature in this scope.
For example, an owner may decline comparison trials.

```json
{"version":1,"choices":[{"workflow":"milestone","client":"codex","feature":"comparison","decision":"decline","owner":"Project owner","date":"2026-12-14","reason":"No trial this quarter","requirement":1,"expires":"2027-03-31"}]}
```

Use `enable` or `decline`, an ISO calendar date, an owner and a reason.
An optional `expires` day is inclusive in UTC. Name only the rows being
changed. A complete proposal can reuse current choices. Use
`{"version":1,"choices":[]}` to review just a release change. Never supply
acknowledgements in a proposal. After the owner approves the exact proposal
and preview, substitute its `preview_sha256` for `REVIEWED_SHA256`. A changed
input requires a new preview. Apply atomically updates only
`.devtools/feature-choices.json`. Repeating the reconciliation preserves the
bytes. The following example shows the file shape for partial adoption.

```json
{"version":1,"choices":[{"workflow":"phase","client":"claude","feature":"index","decision":"enable","owner":"Project owner","date":"2026-12-14","reason":"Maintain the component map","requirement":1}],"acknowledgements":[]}
```

Only complete reconciliation adds a row such as
`{"workflow":"phase","client":"claude","delivery":"plugin","provider":"dvtp","release":"0.2.21","inventory":1}`.
For sync, `delivery` is `sync` and `provider` is null. A provider switch,
new requirement, changed release or re-enabled feature needs reconciliation.
Downgrades and unresolved delivery gaps block acknowledgement. A saved sync
binding identifies required units even for a custom skill destination.
Check the workflow entry and `skills/workflow-routing` alongside the inventory
units. A source comparison with `check --strict` exits 5 for omissions on a
keep-only sync. Use the integration ref in the suggested inspection command.

A legacy rules or reachability preference covers requirement 1. If that
feature's requirement changes, review the new terms and propose the dated
choice at the new revision. An empty proposal cannot renew it. A change to
the inventory version alone preserves a compatible decision.

Preserve the original ownership policy, project rules and reachability
preferences. Compare the ownership file byte for byte with its committed
copy before approval. Restore or commit a reviewed change and preview again
if they differ. A missing working copy cannot remove target obligations. A sync
omission or declined agents bundle grants no feature exception. Milestone
implementation still requires capture. For a roadmap hook exception, supply
`--phase 01 --allow-missing-hook DEC-002` only for the exact approved phase
and decision. The exception leaves a current `enable` choice in place for
other phases. Preview again if the decision file changes. A blanket hook
decline is invalid. Native milestone exceptions
remain subject to the milestone ruling and receipt checks. This command
neither grants exceptions nor changes policy, routing, settings or journals.

## Reachability evidence

For an owner-authorized upgrade of a pinned verifier that rejects a Python
property and its setter as duplicate definitions, set `DVT_REACH_PROPERTY_FIX=1`
only on the affected gate command. The migration checks the old and replacement
file digests. It leaves the original policy, comparison commits and anchors intact.

For an owner-authorized upgrade of the pinned CLI probe, set
`DVT_REACH_SELECTIVE_TRACE=1` on the upgraded gate from initial evidence discovery
through phase close and PR verification. Evidence IDs bind the probe digest.
Keep the original verifier for existing evidence or regenerate affected rows
with the upgraded gate. Only recognized pins change. Each case still runs in a fresh process.
For a named CLI function supply `argv` as a list of strings without `args` or
`kwargs`. Supply `expect` for the return value or exit code and optionally
`stdout` for exact output matching.

The range checker also judges cumulative reachability obligations when the merge base has `.devtools/reachability.json`. Projects can set a positive growth threshold, configure logical roots and choose a repository-relative evidence file. The default threshold is 30 added code lines per existing Python function. Deletions require base-revision investigation. The checker reports missing or stale rows and returns nonzero while preserving the existing per-commit checks. GND dead-code reports remain advisory. The first enabling PR runs the proposed policy as an adoption trial.

### Complete a plugin update for each project

After updating `dvtm` or `dvtp` in the harness, run `python3 <release>/skills/commit-checks/scripts/reach_upgrade.py post-upgrade --project .` from each project using the updated plugin. For a Python project running `enable` below, that command includes the same gate before it writes the upgrade.

The gate skips projects without the Git-local `devtools.usageBackfill` setting. When the owner opts in, require a closed UTC window, a private snapshot and digest receipt, and verified replay before reporting the project upgrade complete. Changed evidence gets a new version under the same configured path. Report missing sources, unsupported or unavailable rows, unknown counters and unassigned phases from the replay. A verified snapshot may still have incomplete coverage. [Opt-in settings and coverage](https://vasiloglou.github.io/dev-tools/token-accounting.html#post-upgrade).

### Upgrade an existing Python project

After updating the plugin, run its trusted `skills/commit-checks/scripts/reach_upgrade.py` from the project. In a sync installation use the script in the updated dev-tools checkout. A successful sync reports missing wiring even on a no-op. A shared plugin update takes effect for each repository when its project upgrade is invoked.

Before an upgrade, inspect the existing installation and retain a trusted copy
of its plugin root outside the project. Run an approved `enable` from the
selected provider. A switch from the bundled checker's provider requires
`--previous-release PATH` pointing to that exact old installation, including
its manifest. For ownership, `dvt-phase` means `dvtp` and `dvt-milestone`
means `dvtm`.

With the same provider, known release files can update without that option.
If a file differs, compare it with the trusted original. For an unrecognized
release, supply the original with `--previous-release PATH`. Preserve and
reconcile local edits separately. Never use the project's own bundle as the
reference. Inspect the committed result again. Keep the workflow's existing
reach gates and the project's capture choices.

A project can hold its own copy of the component index reader, such as a
`components_index.py` in the project's `scripts` folder that `script_path`
names in `.devtools/components_index.settings.json`. If no delivery lists that copy
and the project has a workflow, the reader stops there with `missing_reader`,
and so does the commit hook. `enable` refuses that project and names the
copy. Delete the copy and the `script_path` setting, commit and retry. Then
run the delivered reader wherever the project's notes call the copy:
`.devtools/commit-checks/plugin/skills/components/scripts/components_index.py`.

1. Run `${CLAUDE_PLUGIN_ROOT}/bin/dvt-python <release>/skills/commit-checks/scripts/reach_upgrade.py inspect --project . --target origin/main`. Substitute the actual PR target or a full offline commit. Show the maintainer each selectable command, source directory, scope and both endpoint bindings.
2. Ask which roots to enable and whether to run the trial in this project's test environment. Run `${CLAUDE_PLUGIN_ROOT}/bin/dvt-python <release>/skills/commit-checks/scripts/reach_upgrade.py enable --project . --target origin/main --root COMMAND` after that choice. Repeat `--root` for additional commands. For manual selection use `--root logical=path.py:callable` or a trailing colon for a script. Omit roots for an existing policy. Use `--include-path PATH` for each additional uncommitted source or evidence file to include.
3. Report the proposed SHA, changed paths, obligation count and evidence status. Review and commit the reported project files through the usual workflow. A first adoption with missing receipts is advisory. On an enabled base, missing evidence exits 1. For an explicit deferral run `decline --project .`; use `reconsider --project .` to resume prompts. Preserve custom workflow and hook decisions.

Invoke enable with the project's test Python (for example, .venv/bin/python) and the pinned GND executable on PATH. The enable invocation authorizes the replay in that environment. For automation, inspect returns next_actions. Enable with no existing policy and no selection exits 3 and lists selectable commands. Malformed configuration exits 2.


## Standalone Python safety contracts

Run `python_contracts.py compare --repo PROJECT --target TARGET --head HEAD --python TEST_PYTHON` beside the delivered commit-checks scripts. A version 1 `.devtools/python-safety.json` lists contracts, each with its stable ID, owner, promise, pytest node, watched source paths, accepted input paths and required flag. Only protected-base policy is enforced. On first adoption the comparison reports a trial. Use `--inspect` to compute selection without executing target code. A prior JSON result is a hint; run the selected case for current evidence.

When the protected base has enabled Python safety policy, the range command runs the same verifier against committed PR bytes. Use `--safety-python` for the project's test interpreter. Preserve the workflow's protected base runner selection. A hostile product can impersonate test output in an unrestricted process, so the project's execution isolation defines that authority boundary.

## Governed completion

A missed stop and submit once let the next prompt borrow the preceding run.
A handwritten record could also reach Git without the native writer. To opt in,
first install the same current release for every selected client, reconcile
and commit the feature choices and ownership decision, restore the hook and
configure the component index. Keep the PR workflow and verifier under trusted
target control. Land the reader on the target before proposing adoption. Trial `{"version": 1}` in `.devtools/governed-completion.json`
on its own commit. Earlier records remain on their original protocol. Keep
the policy, choices, approval and evidence. You can advance an acknowledgement
to a later release in the same scope and renew decision dates and existing
expiries. Keep the same rows, order, owners and decisions. Dates and release
numbers cannot move backwards. A relaxation needs separate
migration authority. Never enable this on someone else's checkout.

Use an absolute **trusted full release** outside the project. For sync, point
`DVT_GOVERNANCE_RELEASE` at the matching full dev-tools source release.
For a plugin, use the installed package. Keep one command scope throughout.

```sh
gate="$RELEASE/skills/commit-checks/scripts/governed.py"
python3 -I -B "$gate" enter --target origin/main --milestone NAME --phase phase-N --harness codex --usage-stdin
python3 -I -B "$gate" attest --target origin/main --milestone NAME --phase phase-N --harness codex --usage-stdin --record .planning/milestones/NAME/002-phase-N.md
python3 -I -B "$gate" verify --range HEAD^..HEAD
python3 -I -B "$gate" pr --range origin/main..HEAD
```

Use the actual target, harness, planning directory and record number. For a
roadmap omit `--milestone` and `--record`, use `--phase NN` and, only for a
committed phase-scoped hook exception, `--exception DEC-NNN`. Native milestone
exceptions come from the approved receipt and ruling. A disabled or missing
client, unresolved decision, unacknowledged release or broken required hook
blocks entry. A working global setup alone cannot replace a project decision.
For both managed and manual hooks keep the installed checker and its
governed reader identical to the approved release. Reconcile the protected
base before continuing on an older branch.

Run enter before implementation and on every resumed turn, including takeover.
The authorized launcher must independently set `DVT_CURRENT_TURN` to the same
fresh value supplied as `turn_id` at submit and stop. For either Codex or
Claude without this binding, stop and arrange an authorized launcher before
mandatory capture. Never derive this value from the journal. Use private stdin
JSON with only `journal` (absolute path outside worktrees) and `session` for
entry. Retain the returned ID privately and add it as `completed` for attest
after measured stop. Omit private input and its flag for unselected roadmap
capture. Keep all raw identifiers, prompts, traces and shell output out of the
companion. Never send private input to a proposed checker.

An administrative prompt can confirm or attest the completed run. Entering
another implementation turn for this activation replaces that admission,
including on takeover in a different session. If the new run fails, enter a
fresh turn and reverify the work before completion.

Keep native approvals, checks and attestations. For a procedural sync, commit
an owner approval at `milestones/NAME/notes/phase-N-approval.json` or
`NN-DVT-VERIFICATION.json` under the planning directory. Use exactly these
fields, substituting the actual values. For roadmaps use a null milestone
and phase NN. Hash the approved phase spec or NN-CONTEXT.md as raw bytes.

```json
{"format":"procedural-phase/1","decision":"owner approved","milestone":"NAME","phase":"phase-N","base":"FULL_PHASE_BASE","driver":"codex","spec_sha256":"SPEC_DIGEST","requirements":{"REQ-1":"git status --short"}}
```

Commit `verification.json` in `milestones/NAME/evidence/phase-N` or the
phase folder's `NN-EVIDENCE`. Supply the tested commit as `head`, the approval
bytes' `approval_sha256` and a `gates` array with one `command`, integer
`exit` 0 and nonempty public `output` per distinct approved command. Review
that revision. Keep the compared inputs clean, including the component
catalog. Leave only the completion outputs pending. For roadmap STATE.md
use scalar frontmatter from the first line and a comma-separated
`completed_phases` value. Use 01.1 for phase 1.1 in approval and proof paths.
Prepare the numbered record with matching milestone, station and scope in
its header, or the completed STATE.md transition. Run attest before committing.
Include its `completion.json` or `NN-DVT-COMPLETION.json` with the record,
any required native attestation and the ordinary roadmap updates. The
`governed-completion/1` companion binds the reviewed parent, scope, approval,
policy, effective choices, phase-base comparison, evidence and measured
coverage to the record bytes. Its public consistency digest cannot authenticate
the reporter or establish that an observation happened.

Check the staged bytes, then each introduced commit including counted commit
trailers. Retain the ruling or scoped exception row with the evidence.
Other decisions can be appended. Merges preserve evidence from every parent
and need attribution for counted changes introduced by the merge itself.
The delivered PR example runs the protected reader first. Require
an observed required PR job refusing an invalid change before claiming
repository-wide enforcement. If an invalid intermediate commit landed on a
topic, preserve it and propose a new branch from the last valid parent.
