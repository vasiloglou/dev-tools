# Stable Codex capture hooks for new projects

Status · Draft for delegated plan gate, 2026-12-17. Independent plan review pending.

A developer who opts into capture in a new Codex project should be able to update
dev-tools and delete the old plugin cache without editing or approving the two
project commands again. The first result is a disposable project that records
one synthetic turn before an upgrade and one after it. Both events use the same
command bytes throughout. A failed verification leaves the prior pair usable.

dvt-mvp {"version":1,"outcome":"Capture another turn after removing the original Codex plugin cache","core":["phase-1"],"requirement":"O1","command":"python -m pytest -q tests/test_codex_hooks.py","expected":"Both plugin installations capture before and after replacement with unchanged project hook bytes","checkpoint":"first focused installed fixture run"}
dvt-plan-review {"driver":"codex"}

## 0. Binding design rules

Exercise the user action through both built plugins. Ship the same source and
refusals in both. Keep ordinary setup separate from signed milestone grants,
Claude Code, synced installs, attestation and controller authority. A successful
setup cannot prove that Codex fired the hooks.

## 1. Scope, sources and authority

Base `568a2fa4`, dvtm and dvtp 0.2.76. A user reported that removal of an old
version directory broke both events. A private launcher recovered on cache
removal, but no installation delivered it. The owner selected the evidence lane
and delegated this milestone's plan, spec and close gates. See [intake](auto-intake.md).
The reported local trial is motivation. Only the committed product and the new
fixtures establish the shared result.

## 2. Contract proposal and product behavior

Make the stable route the standard proposal for new, ordinary Codex capture
from the dvt Git marketplace. Show the real settings path, interpreter, provider,
commands, journal, trace root and continuing trust in updates from that source.
Explicit approval of this scope selects installation. Skip leaves it absent.
Preview writes nothing. Apply revalidates the proposal, initially installs a
private verified pair, and merges UserPromptSubmit and Stop once, preserving
unrelated routing and settings. Reapplying an identical proposal is safe.
Never overwrite a conflicting or partial pair. Require a clean effective-source
inspection with the owner. Refuse ambiguous inheritance and preserve legacy
pairs for separate repair. Do not edit Codex trust or enablement.

A stable launcher outside the project and plugin cache follows only its chosen
provider and approved Git source. On first use after a change, compare installed
bytes to the locally resolved marketplace commit. Validate the manifest, both
scripts and supported hook interface before an atomic switch under a lock.
Forward stdin and arguments once. On incomplete updates retain the last verified
pair and signal the pending update privately. A missing verified pair refuses.
No network fetch, cache ordering, project-supplied code or interpolated shell
expressions select an update. Never retry delivery on a script failure.

## 3. Dependencies and artifact homes

Use the shared coders skill and its scripts for installer, launcher and runtime.
Use `commits.install` for passive classification and `routing.setup` for the
existing adoption handoff. Keep machine paths, interpreter choice, journals,
release snapshots and approval data out of tracked templates. Preview and apply
operate on a developer's checkout. Keep these local changes out of commits.

## 4. Phases, deliverables and obligations

### Phase 1

One phase suffices. A launcher without setup cannot demonstrate a new adoption,
and a setup tied to one release cannot demonstrate the upgrade.

| ID | Source and observed starting point | Required result and first consumer |
| --- | --- | --- |
| O1 | Owner report and coders.capture in usage_capture.py, hook | Fresh opt-in, two releases, actual paired delivery and unchanged commands in the installed fixture |
| O2 | coders.usage and coders.capture, script imports | Verified pair, serialized publication, source mismatch, tamper, missing files and recovery cases |
| O3 | commits.install, capture_setup and routing.setup, hook_setup.py | Existing handlers preserved, conflicts and duplicate producers refused, passive recognition without claiming execution |
| O4 | ask-phase-capture-hooks close, milestone-permissions and coders native setup | Explicit one-time selection of continuing update scope, skip, initial client trust, fresh entry and stop, signed and other routes unchanged |
| O5 | CONTRIBUTING, Every feature ships in both plugins | Documentation, component and inventory updates, paired packaging and refusal evidence, release bump |

dvt-obligation {"id":"O1","producer":"phase-1","consumer":"phase-1"}
dvt-obligation {"id":"O2","producer":"phase-1","consumer":"phase-1"}
dvt-obligation {"id":"O3","producer":"phase-1","consumer":"phase-1"}
dvt-obligation {"id":"O4","producer":"phase-1","consumer":"phase-1"}
dvt-obligation {"id":"O5","producer":"phase-1","consumer":"phase-1"}

## 5. Documentation, skills and compatibility

Cover the new default proposal in coders, the adoption instructions and relevant
site pages. Explain first review, the update boundary, inspection, recovery and
removal. Preserve the existing opt-in promise and direct setup for unsupported
sources. Rebuild generated copies and review changed parity expectations.

## 6. Risks and controls

A stale checkout can select another provider. Bind the source and provider
outside project control. A broken update can mix versions. Store immutable
snapshots and switch the active reference only after verification. A second
observer can double count. Inspect all sources and refuse an uncertain pair.
Keep the controller and native capture separate. Use synthetic events only
in fixtures. Preserve private evidence boundaries in every review.

## 7. Out of scope

No automatic consent, trust database writes, new background service, retroactive
migration, changes to signed dispatch, journal schema, or assertions of live
client delivery. No publishing or release tagging.

## 8. Execution, approval and review protocol

Use the procedural milestone protocol with the existing Legacy adoption default.
Obtain independent plan review, record the delegated ruling, then prepare and
approve the spec. Use the measured driver for implementation, run focused gates
on beast-3, review the diff and refactoring, record the phase and review closure.
Allocate the first 30 minutes of implementation to the smallest end-to-end
fixture. Stop additions on a missed example. Reserve time for failures and
review within the intake limits. Do not repeat a charged attempt without capacity.

## 9. Verification and close

The O1 command must exit 0 on both provider fixtures, with observed counts from
each synthetic turn and a byte comparison across replacement. Include parallel
refresh, unchanged unrelated handlers, refused conflicting input, broken updates
and no duplicate delivery. Require focused passive diagnosis and package parity
probes, the generated-plugin check against origin/main, the strict component
index and applicable reach and commit checks. Record exact selectors in the spec.
Close needs measured implementation evidence, findings dispositions and a sweep
of every question. No full suite.

## 10. Decisions and open questions

The delegated scope makes verified refresh part of new Codex capture setup only.
Can a malformed or interrupted replacement ever displace the usable copy?
Does the new-project path preserve the initial trust decision and prevent a
second producer? Resolve both with phase evidence at close. Client-specific
delivery on an individual machine remains subject to its own fresh checks.
