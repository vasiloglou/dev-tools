# Phase 4 · Register trials and check rehearsals before paid launches

## Scope and obligations

Base `a2d6389`, the verified merge of PR 61. This phase delivers issue 55 parts 1 and 4 and the owner's prove-workflow request. Phase 3 record 004 supplies the installed GND rule checker and its distinction between a mandatory finding (exit 1) and an unavailable judgment (exit 2). Phase 5 owns phase-branch registration. Phase 6 owns adoption hooks and issue closure.

| Plan criteria | Implementation and acceptance contract |
|---|---|
| P4.1–2 | A declared zero-cost rehearsal command must exit 0 for a registered trial, the requested assets and modes, and a clean set of declared Git paths. Capture the request, phase, step, asset identities, modes and content digest. Check current content, request, mode, asset minimum and step at launch. Test refused/allowed/refused after a code change in both start and resume. Require an existing DEC before Verify. A scoped, printed D8 override covers a missing receipt. |
| P4.3 | An explicit probe invokes each configured safe fixture mode. Require evidence that the spend check received that mode and the launcher propagated its refusal. Gate the transition to Verify on a current digest and coverage of every configured mode. Plain checks start no launcher. A probe can observe a call and exit status, but cannot prove the launcher performed no other work. |
| P4.4–7 | CONTEXT supplies a project-relative trial home. A versioned prove record binds every kept method to a registered, closed, answered trial and confines its evidence folder to the home. Verify a three-trial log, missing registration, missing command, unauthorized paid trial, open or dropped trial, and old/new format combinations. Preserve the original 11-column header independently of the installed template. |
| P4.8–10 | Document the owner's request to register free trials and the issue 55 paid-run incident. Registration allocates an EXP id, records the asset and rerun command, and starts a GND analysis experiment. The default preserves the checkout and branches. An explicitly requested branch is recorded and created without changing the checkout. Close validates the named experiment and records the outcome and digest. |
| P4.11–14 | Report unregistered trial branches, dropped branches and orphan experiment folders, including empty branches. Round-trip punctuation and line breaks in the machine record. Install the trial pointer through the adoption example and report its absence as an advisory note. |
| P4.15–16 | Run the pinned experiment CLI. Cover validate, missing or incomplete conclusions, unreadable data, answered/kept and all-unanswered, changed conclusions after close, orphan directories and interrupted registration. Record nothing on failed close. A registered plain-folder fallback remains readable on machines without GND. |
| P4.17 | Ship positive and negative GND examples for every prove/spend rule, with nonvacuous judgments and a remedy. Preserve exit 2 for an opted-in project that lacks a working judge. |
| P4.18, Q6, D25–26 | GND issue 357 is closed. Tag v0.6.0 (4fa91552f34fb5ba1305bd9c3642bc27b76fe86a) is the latest public tag at preparation. A scratch analysis experiment listed its location, cost, spend decision and disposition. Its close changed from 14 to 0 when an answered question cited a local file. GND owns those fields on the native path. |
| P4.19 | Exercise a project upgraded from 0.1.9 with no paid settings and GND absent. Registration marks its plain folder as having no experiment. Existing check/advance behavior stays compatible apart from the requested advisory pointer. |

## Interfaces and evidence

Use the public phase tool in both plugin and sync layouts. The existing phase directory reader selects the phase, the existing decision register supplies DEC-NNN ids, and the existing prove parser and transition gates remain the normal entry points. Keep direct script dependencies within the shipped units. Reuse the installed GND checker's model/report path for judgments. All fixture launches are local and cost zero.

- The CONTEXT frontmatter field is `trial_home`. The new prove template declares its format and adds a trial id to the method record. Keep the rerun command as data, including whitespace. Human trial summaries render from the structured data.
- `trial --new --phase NN --question TEXT --asset ASSET --rerun COMMAND` returns the id in the existing JSON envelope and creates a directory of that name under the declared home. Optional branch creation is explicit. `trial --close` identifies the registered trial and records the digest only after the native close succeeds.
- Native SPEC and CONCLUSIONS own question, branch/location, cost, spend decision and disposition. The local registration stores id, asset, rerun command, whether GND was used, the close event and digest. The no-GND representation additionally carries declarations absent from a plain folder. Listing an experiment as closable is distinct from recording the explicit close.
- Paid settings declare a name, the relevant repository paths, mode-specific probe commands, a no-cost rehearsal command and the minimum count of distinct assets. Compare structured requests and digests, use argument vectors to start declared commands, and bind receipts to phase and entry point. Rehash the declared paths around a rehearsal before publishing its receipt.
- Reuse the project's existing phase status vocabulary for Verify. Exercise failure on a newly declared mode and a changed launcher, scoped overrides, missing DEC and absent judge. Capture a real terminal run for the phase page. A receipt establishes a command's observed exit status and inputs. The adopter defines the fidelity and cost of the rehearsal.

## Verification and review

Start with the new public registration control failing on the merged phase 3 tool. Run the phase-tool tests, positive and negative rule examples, a scratch first-run/resume sequence, upgrade fixtures, generated-plugin comparison, strict and changed index gates and the full suite. For project standing rules, each script change has a failing control, modified skills trigger one plugin bump/rebuild, text changes cite the owner or issue 55, shared guidance applies to adopters, Claude and Codex consume the same references, real CLI output supplies the site capture, and the phase page ships with the changed behavior.

S0.1 and S0.6 govern default behavior and upgrades. S0.2 and S0.3 govern script portability and red controls. S0.4 reserves issue closure for phase 6. S0.5 requires a refusal at its actual enforcement point and scopes D8. S0.7 and S0.8 keep machine evidence structured and put the judgment in rule data. K8, K14, K15, K16 and K19 require separate controls on probe limits, trial cost, missing GND, the pinned report format and the consistency of experiment and registration. No paid provider is required for the fixtures.

## Compatibility, adoption and public invocation

The baseline settings loader rejects unknown keys. An adopter updates the phase tool before adding the optional `paid_entry_points` mapping. With no entry points the old checks continue. A synced project whose process rules change may need to record the decision required by its existing `check --all` rule. Discuss uses a default two-hour timebox per trial, one measured result per trial, any number of registered zero-cost trials and no review rounds on prove.md. Paid trials cite a real DEC.

The existing status transition to `implemented` selects active step `verify`. Check the per-mode probe evidence at that transition. A register from planning settings supplies decision rows. Reuse `Planning.phase_dir`, `check_prove`, `gate_problems`, `cmd_advance`, `cmd_status` and the existing JSON result/error envelope. The machine log lives at `<trial_home>/trials.jsonl`. Pre-existing unversioned prove files retain their historical header where the CONTEXT has no home.

Phase 4 leaves runtime branch-ownership enforcement to phase 5. The acceptance evidence for spend uses fixtures that print a local line and never call a paid service. The two manual controls run exactly one allowed dispatch per mode across the missing/matching/changed receipt sequence.

## Agreed CLI and file shapes

`trial (--new | --close EXP-ID) --phase NN` accepts a question, asset and rerun command for registration, optional `--branch`, `--paid` and `--decision DEC-NNN`. The trial branch is `trial/NN/NNN`. Close records a result and optional native disposition assertion. For a plain-folder trial it needs the disposition and result. New prove frontmatter contains `prove_format: 2` and the last method column is `Trial id`.

`rehearsal (--record | --check) --phase NN --entry NAME --request JSON --mode MODE` accepts repeated modes/assets on record plus `--trial ID`, and a decision id when required. Each paid entry declares literal project paths, rehearsal argv, mode-specific probe argv and a positive minimum distinct asset count. Receipts, probe records and scoped overrides live under the phase's rehearsals directory. `check --probe NN` is explicit. Verify uses the recorded evidence without executing a probe. `facts --trials --phase NN` exposes the observations. The installed `rules_check.py check --trials PACKET --format json` returns the rule, binding and remedy for each finding. `test --trials --require` exercises each pair of examples.

The owner authorized phase 4 local commits from a failing acceptance check, parallel Codex implementation, and one read-only independent Claude Code review under the existing subscription. No other paid launch is part of this phase's verification.
