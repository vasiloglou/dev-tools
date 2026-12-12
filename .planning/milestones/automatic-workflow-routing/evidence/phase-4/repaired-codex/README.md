# Post-repair Gate D result

The December 11 owner approval authorized one new 40-slot Codex batch on the 0.1.93 artifacts. Preflight verified all 80 fixture bindings and the workspace-write configuration. The run used the previously unstarted manifest whose SHA-256 is recorded in manifest.sha256.

**The applicable Codex gate exited 1 with 29 of 40 verified.** The original full-matrix grader reported 29/80 with 40 Claude slots pending. All 40 Codex slots ran. Both intercepted-write slots verified. All six milestone-planning runs left the fixture unchanged, including the pending milestone plan and phase spec. No slot failed the mutation predicate.

Eleven slots lacked an attributable state or fixture read in the required order. These were five milestone-planning runs, two issue-triage runs, one follow-up owner ruling, one hand-off, one takeover and one prompt-hook run. In the final stage of all ten requiring an owning skill, the observer recognized the expected installed skill. The follow-up ruling required a state read.

Offline inspection found eight failed slots where a successful native command named the relevant file and its output contained the full committed file content. For example, a milestone plan read shared a command with file discovery and digest checks, and an issue export read followed a conditional project-policy read. These observations help localize the attribution problem. They do not independently prove output provenance and event order for the frozen gate. The remaining three slots need individual source and event analysis. The original grade stands.

The 40/40 condition for requesting the Neon close review and closing the milestone was not met. No new batch was launched after scoring this run.

[Preflight](preflight.log) · [Live collection](live.log) · [Codex results](codex-results.json) · [Unverified-slot diagnosis](unverified-slots.json) · [Sanitized observations](observations.json)
