# Phase 1 · Prevent further divergence

## 1. Status

Delegated approval (auto=true), 2026-12-12. Phase 1 is admitted. The [plan gate](../001-plan.md) retains its original owner ruling. The [phase ruling](phase-1-ruling.md) binds the approved spec and fixture digests. Implementation requires a measured driver turn.

## 2. Provenance

Owner's December 12 requirement. [Plan](plugin-feature-parity-plan.md) §§0–10, initial digest `968a60881b4b65a2e3016c63b445b0362b7a6d17ea73a6c72e9ba7686bd5b201`. [Inventory](comparison.md) from main at 34a21502 and plugins-v0.1.96. The first plan review covers the initial plan and comparison only. This draft incorporates the revised plan at SHA-256 `186b1ba8e92b6c3d070d33b157d814490c788d3bd30f5ec44ee0aeec2a63a88a` (r1 F3–F5). No review opinion applies to this spec. No earlier phase of this milestone exists.

The phase-01 admission exited 0 with ID `95052a92e6bd20e03e7eff27c0dd6d1f6c0bcc186020734b2b234af937412877`. The phase starts at 34a215028cf9b008d1c143000f123f1d19031f8d. Its integration target origin/main advanced to 166725738f8ccb14381760555aeb06475b8f4da9, tagged plugins-v0.2.0. The only changes are devtools/PLUGIN_VERSION and the two plugin manifest versions. Both trees have the same paths and executable modes. The answer file pins those two manifest replacements separately. Do not overwrite the approved plan or reset the original reachability anchor when integrating the release.

## 3. Obligations

| Source | Obligation | Discharge |
|---|---|---|
| Plan §§0, 1 and 4, criteria 1A–C | Preserve the union, guard additions, attach the refusal to build and release | §§4–8, A–F |
| §9 row 1 | “B and T test_plugins.py test_release_plugins.py. Both exit 0 on the frozen inventory. Invalid inventory makes the builder exit 1 and the release wrapper exit 2 before writes or tagging. A matching deletion in the proposed inventory and packages fails the merge-base check (r1 F4–F5).” | §8, A–F. Exit 1 is the builder. The release wrapper translates an underlying build refusal to exit 2. |
| §§2–3, 5 | Keep defaults, invocation controls, generated outputs and marketplace stable. Document the rule and future retirement. | §§4, 6 and 9 |
| §6 R1–R7 | Fail closed on incomplete baselines, collisions, masked dependencies, unrelated edits and expanding exceptions | §8 branch cases and boundaries |
| §§7–8, 10 | Keep manual approval and verification scope. D2, D4 and D6 need phase rulings. | §§7–11 |
| Prior routing close and held-by-checks O55.3 | No live claims. Preserve staged evidence and branch rules. | §8 selection and §9 |

## 4. Standing rules

| Rule | Binding |
|---|---|
| Every feature ships twice from one source | Protect all current paths. An added export requires both plugin destinations and shared source ownership, cases B–D. |
| Preserve both contracts | Pin each current phase source, identity and invocation metadata independently, A and C. |
| Verify an installation in isolation | Reuse the installed fixture for paths and executable access and the temporary repository for CLI tests, A and F. |
| Preserve authority | Use temporary repositories without a remote for release tests. No owner project tag, paid trial or hook installation. |
| A script change comes with a test | Exercise build, validation and release preflight through tests/test_plugins.py and tests/test_release_plugins.py. |
| The plugins are rebuilt, and released under a new version | Phase 1 does not change skill, agent or delivered content. Run B, expect no payload edits. A distribution change requires an updated spec and bump. |
| A wording change says what prompted it | Cite the two equal skill counts and four refused previews when explaining the enduring policy. |
| Shared skills stay general | Keep the dev-tools contribution rule in the project and contributor documentation. No skill edits. |
| Both agents read the same file | Preserve both clients' invocation controls, helper paths and modes in each current package. |
| Captures on the site are real output | No new capture planned. Do not publish negative fixtures as production output. |
| The page that describes it is updated too | Update contributor guidance and README development section. Check docs/adopt.html for promises about the build. Public workflow changes belong to phase 2 onward. |

## 5. Goal

On a clean current baseline the generated check exits 0. A lost required export, an expanded one-sided set or an unregistered entry exits 1 with the package, path and reason before any output write. Invalid candidate builds cannot reach a tag or push. Both isolated installations still provide exactly their existing contracts.

## 6. Design

| Capability | Component searches and source evidence | Decision |
|---|---|---|
| Inventory and pairing | `plugin build`, `check plugins stale`, `parity`. No dedicated parity match in the index or git grep across devtools and test_plugins.py. `plugins.build` owns PLUGINS, build_plugin, build and stale. | Adapt in place. No second renderer. Receipts `148e00046b25440a8f6d54e3fa667481`, `e23c2a690bad41e1ab993435bac27ac5`, `a9e196e6c5194920848f9726153547e4`. Decision `ca9dc73596fb4f9998256641c3310e81`. |
| Release preflight and merge-base comparison | `marketplace release`, `release plugins`. `plugins.release` uses build() in cmd_tag. cmd_bump writes VERSION_FILE before invoking the build. | Reuse tag validation and preflight bump before version mutation. Receipts `4849e921c79441cbb2b95604425ec925`, `92d77e6fefa14de1880df62b0a89f03e`. Decision `21118ab2bb264244b6d3ac19c4a0f8f9`. |
| Installation evidence | `workflow routing`, `sync copies`. `routing.setup`, `sync.copies` and tests/test_plugins.py installed fixture. | Reuse fixture isolation and existing release repo. Receipts `95f619fc8b434c96ac2ec27fe6502cac`, `c3ab02b6d293498aa6829b85c70e90ec`. Decision `0142ec1265d1407aab5b111b22ad9491`. |
| Trusted comparison | `commit range` and `pull request checks`. The phase job already selects commits.check from a merge base. | Adapt its choice of trusted revision. Receipts `5f9f1f3268994d5d8faa36ad2dd1e8b8`, `7d7bbb5942dd4a48be1e52abd5c50bb3`. Decision `5f0fa552e0d3423a9e59e4886c35dbf1`. |

The project index covered all 33 modules and listed no external entries. The parity query and git grep on HEAD and origin/main found no dedicated comparator. The builder has no internal import dependencies and is loaded by the release tool. No new Python module is proposed. Keep these receipts and decisions together under .devtools/components/.

### Contract and order

1. Freeze the public inventory independently of PLUGINS using a reviewed file at `devtools/plugin_inventory.json` (estimated 130–190 lines). An abbreviated structural example follows. Each path is literal, relative to one plugin, with no glob or traversal. Missing mandatory groups, repeated JSON keys, duplicate paths, invalid types, invalid digests and unrecognized fields refuse.

```json
{
  "version": 1,
  "shared": ["bin/dvt-python"],
  "transitional": {
    "dvtp": {"skills/process-phase/SKILL.md": "aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa"},
    "dvtm": {"skills/process-phase/SKILL.md": "bbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbb"}
  }
}
```

The [file inventory](file-inventory.csv) records the two Git trees, file modes and raw SHA-256 values for each relative path. It is observational evidence, separate from the proposed fixture and outside the review packet. The example illustrates shape only. The approved fixture supplies actual SHA-256 values. At 34a21502 the shared set has 60 paths including 11 skill headers with injected banners. Freeze the two distinct phase documents plus 49 P-only and six M-only files by exact side, path and digest. Handle both manifests separately. The required union has 117 relative paths including the manifest. Count 105 regular non-executable and six executable files for dvtp, 62 non-executable and six executable files for dvtm. Freeze membership independently in the approved fixture. No exception can be added by a build flag or learned from the output being checked.

2. In `devtools/build_plugins.py` (about 110–160 lines), propose `parity_errors(wanted: dict[Path, bytes], *, inventory: Path) -> list[str]`. Call from `build() -> dict[Path, bytes]` after rendering the marketplace and before returning. Check both names, marketplace source mapping, manifest identifiers, version and repository. Reject duplicate destinations before dictionary insertion in build_plugin. Validate each expected path, effective file mode and shared source, admitting only the declared transition set. Compare bytes after removing exactly one expected `note(plugin)` at its generated position in each shared SKILL.md. Never erase other namespace mentions. Compare scripts and other common files literally. Validate modes against the source when copied and against the fixture for generated files. Per-build source identities must be captured during rendering, before bytes and names are discarded. Compare structured manifest and marketplace fields against their declared metadata using parsed JSON. Ignore non-plugin toolchain outputs for parity only. Existing stale() still checks disk and symlinks.

3. Reject unclassified skill roots or agents even when omitted from both maps. The checked source inventory distinguishes the two current repository-only skills by exact origin. Enumerate the existing SKILL.md source roots and top-level agent files. Account for explicitly mapped extras such as the pytest selector and shared review references. Generated inventory changes require corresponding independent fixture updates. Freeze temporary source ownership and modes in the approved cases. Remove the transition mechanism in phase 2. No alternate rendering path for release commands.

4. Sort diagnostics by plugin, relative path and reason. Use `SystemExit` with a nonempty diagnostic string for invalid builds. In `devtools/release_plugins.py` (about 3–8 lines) preflight via `build_plugins.build()` in `cmd_bump(args) -> int` before changing VERSION_FILE. Existing `main(argv=None) -> int` converts a nonnumeric SystemExit to exit 2. Keep status semantics and tag preconditions. Tests for release refusal must satisfy other preconditions so that the parity check is the reason for refusal.

5. **Trusted minimum (r1 F5).** Add an explicit CLI form `uv run --no-project --python 3.11 python devtools/build_plugins.py --check --parity-base REV`. In the existing phase job of `.github/workflows/gates.yml`, compute the merge base from the workflow-supplied SHAs. For the bootstrap PR verify the trusted original tree directly. For later PRs load the comparator from the merge-base revision in a separate temporary checkout and evaluate the candidate as data. Use `parity_base_errors(*, base: str, candidate: Path) -> list[str]` in the builder. Resolve the base to a commit and read its tracked paths and modes with Git. Do not import candidate Python into the base checker. When executed from the baseline checkout, resolve candidate paths from the invocation working directory. Run ordinary head freshness separately. The base-only comparison checks presence, minimum inventory, frozen side-specific digests and undeclared additions on one side. A new paired addition requires reviewed inventory entries and cases. Neither revision may silently reset the minimum. Missing or invalid base exits 1. The release preflight uses the same minimum against the most recent release when available, or the independently reviewed bootstrap fixture in a tagless release test. Leave the historical tag's different paths and older file hashes out of the phase 1 transition digest checks. Apply those checks against the current main inventory only.

**Transition test.** The base comparator must admit phase 2 without an escape switch. Accept a legacy-only path becoming shared only when the original side still exposes the feature and the other side receives the same payload with only declared namespace substitutions. For the phase collision, preserve the original protocol bodies as separate resources in both packages, checking those bodies against the frozen origins before permitting the aliases. In phase 2 keep this compatibility evidence available to the base comparator. Validate canonical names, alias metadata and permission restrictions separately. Include this complete migration as a positive G case and a lost protocol disguised as a migration as a refusal. No unilateral path may grow or silently change.

6. The permanent contribution rule belongs in CONTRIBUTING.md. Cross-reference it in .devtools/project.md and README. Require a shared implementation, paired installed evidence, documented compatibility and immediate review of any change to the independent inventory. The inventory is the normative exported path list. The checked-in fixture is an independent regression control. A name check cannot prove behavioral equivalence.

## 7. Decisions

| ID | Question and cost | Ruling |
|---|---|---|
| D2 | Exact temporary bounds keep existing builds usable. Immediate strict equality would fail the starting tree. The proposed guard freezes one-sided files until shared delivery in phase 2. | Previously open. Delegated approval (auto=true), 2026-12-12. Freeze the measured differences through phase 1. Permit the defined migration only with complete paired proof. |
| D4 | Corpus-first requires approval of the positive and mutated fixtures before implementation. Prose alone risks two independent sets being generated from the same incomplete list. | Previously open. Delegated approval (auto=true), 2026-12-12. Use the separate case narratives and answer key. Establish red cases before implementation. |
| D6 | Keep builder exit 1 and existing release exit 2 for invalid builds. Forcing both to 1 would conflate release refusal with “release due”. | Previously open. Delegated approval (auto=true), 2026-12-12. Keep builder refusal at exit 1 and release refusal at exit 2. |

## 8. Tests and verification selection

Use real rendered packages and subprocesses in isolated fixture copies. The following proposed cases extend existing test modules. Each test must exit 0 after implementation. Exercise both sides independently. Each negative expects the indicated underlying refusal, the relevant path or identity and unchanged governed outputs.

| ID | File and proposed test | Observation and obligation |
|---|---|---|
| A | test_plugins.py · test_parity_baseline | Independently enumerate 111 and 68 files, 14 names each, mode and path union, distinct phase digests, five helper files, legitimate banner variation and both isolated launchers. B exits 0. 1A, R2–R3. |
| B | test_plugins.py · test_parity_membership | Add to one, delete from one, delete from both, omit a new source from both, replace equal-count paths and redirect one source. Each fails with exit 1. Registered paired addition succeeds in a temporary updated fixture. 1A–B, R1 and R6. |
| C | test_plugins.py · test_parity_payload | Alter a protected phase, swap protocols, lose an invocation policy, change a script mode, touch prose outside the banner or corrupt agent prefix. Require exit 1. 1A–B, R2 and R7. |
| D | test_plugins.py · test_parity_invalid_inventory | Missing or malformed inventory, unknown schema or key, invalid path, digest, duplicate key, destination collision, wrong manifest, version or source each refuses before writes. Mutating both maps and the inventory must still fail the independent fixture. 1B, R1 and R6. |
| E | test_plugins.py · test_parity_no_writes | Normal build and --check both exit 1 for invalid candidates. Compare pre/post file lists, bytes and modes. Keep disk-only stale and symlink detection distinct. 1C, R4. |
| F | test_release_plugins.py · test_parity_release_refusal | Reuse temporary repo with clean history. Test a valid dry run and invalid build under bump and tag --dry-run. Expect 0 and 2 respectively. No changed version, generated files or refs on refusal. 1C, R4–R5. |

| Obligation | Disposition and command | Inputs, justification and invalidation |
|---|---|---|
| 1A–C and direct consumers | Run `uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_plugins.py tests/test_release_plugins.py`, exit 0 | Builder, inventory, release helper, fixtures, manifests, toolchain and installed paths. Rerun on any affected change. |
| PR freshness | Run `uv run --no-project --python 3.11 python devtools/build_plugins.py --check`, exit 0 | Authored inputs, render settings, copies, modes and marketplace. Regeneration invalidates prior result. |
| Component coverage | Run `uv run --no-project --python 3.11 python plugins/dvtm/skills/components/scripts/components_index.py --check --strict`, exit 0 | Regenerate on changed module lines, settings or index. |
| Reach and stage evidence | Run project reach begin before edits and phase check after staging at the phase-specific target. Run `uv run --no-project --python 3.11 python skills/commit-checks/scripts/check.py --staged`, exit 0 | See the bound commands below. Re-evaluate on a target change. Changed staged bytes or missing search evidence invalidate results. |
| Broader history and platforms | Cadence, repository close CI | No inherited result. Select focused downstream successors if new behavior crosses a boundary. No paid, broad or historical claim from focused tests. |

### Additional coverage after review (r1 F3–F5)

G · Extend tests/test_plugins.py with `test_parity_merge_base`. In a disposable full-history clone compare an unchanged candidate and paired addition to a trusted base (exit 0). Delete both copies and edit the proposed inventory and tests to agree (exit 1 from the base checker). Reject one-sided growth, missing base and missing runner after bootstrap. Add `test_parity_job` in tests/test_ci_local.py to exercise the invocation, base selection and failure propagation with synthetic PR metadata. Confirm the existing CI cadence for a workflow edit. Extend F for the tagless bootstrap and prior-release paths. This covers 1B–C and R1/R6.

Run `uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_ci_local.py`, exit 0, for workflow and command changes. Rerun when the comparator, job, base selection or release policy changes. The initial merge base is 34a215028cf9b008d1c143000f123f1d19031f8d. Recompute the merge base on integration and refuse missing history. Add an estimated 60–95 source and workflow lines and 60–90 test lines to §10. CI owns the triggered platform suite after merge.

### Bound commands and baseline

The installed release root for this phase entry was `P=$HOME/.codex/plugins/cache/dvt/dvtm/0.1.96`. Use `DVT_PYTHON` pointing to Python 3.13 for that launcher. From the repository root set `N=.planning/milestones/plugin-feature-parity/notes`. The first command exited 0. The next two are proposed gates with expected exit 0 once the checker exists and the proposed changes are staged.

```sh
"$P/bin/dvt-python" "$P/skills/commit-checks/scripts/reach_gate.py" begin --target origin/main --state "$N/phase-1/reach-start.json"
uv run --no-project --python 3.11 python devtools/build_plugins.py --check --parity-base 34a215028cf9b008d1c143000f123f1d19031f8d
"$P/bin/dvt-python" "$P/skills/commit-checks/scripts/reach_gate.py" phase --target origin/main --state "$N/phase-1/reach-start.json"
```

The [start state](phase-1/reach-start.json) matches the blob retained at `refs/devtools/reach-start/e12451ee306c9ecffb607cded1746a4a9c4a7f87056893f944394b362039580f`. There is no enabled Python safety policy at the phase base.

The [observations](phase-1/observations.json) cover nine pre-implementation scenarios. These are baseline measurements of existing commands in disposable Git archives. They supply no evidence of the proposed checker.

| Cases | Existing result | Consequence |
|---|---|---|
| A01, A02 | Clean checks each exited 0 | Both baseline trees are reproducible. |
| B02, B03, B04, B06, C01 | Check exited 1, build exited 0, recheck exited 0 | Regeneration conceals lost, added or altered files, including an equal-count rename. |
| B05 | All three exited 0 | A new skill outside both maps is invisible to the builder. |
| B01 | All three exited 1 because the removed verifier supplied the only example for a mandatory rewrite | The refusal has another cause. Use B06 for an independent lost-agent check and isolate B01 as specified in the corpus. |

For source changes the new parity diagnostic must precede a generic stale verdict. Keep existing mandatory rewrite validation effective. D and E distinguish an invalid candidate from stale disk output. F and G isolate the preflight and trusted caller. Do not credit an unrelated refusal. Arm and verify private usage capture only on the measured implementation path, with any setup subject to consent.

## 9. Out of scope

No workflow rewrite, product feature move, new release, live provider test, client setting change or actual tag. The proposed first phase protects inventory. Routing and proof of reachability are phase 3 and phase 9 obligations.

## 10. Size

Estimated 115–170 Python source lines, 130–190 inventory lines, 190–290 test lines plus corpus, and 25–45 guidance lines. Measure actual changes separately at record time.

## 11. Approval instrument

Proposed instrument for D4 is the [20 narrated cases](phase-1-corpus/README.md) and [separate answer key](phase-1-answers.json), SHA-256 `58f286dcfce20bdaba5ffc047fab051ba778fa7eac6d90f0e22cc22ede80eb76`. The key binds the case text, path inventory, baseline results and start evidence. They remain local and uncommitted. The owner decides D2, D4, D6 and whether to commission an optional independent spec review. The plan review authorization covered the plan only. Commit authority remains separate. After approval turn the cases into executable checks and preserve the first failing results before checker implementation.


### Delegated phase decision · December 12, 2026

The owner's milestone-wide auto instruction supersedes the manual procedure in the original proposal. The draft at 6b03bdc0574efa3ad829eb0f9fcc9d6f6ee1bfbf78bf600632e9b47364641322 had open decisions and a pending status. The selected instrument is the 20-case corpus and separate answers. No optional spec review is selected. The mandatory independent diff review remains a separate gate. No expected answer changed.

The [readiness inspector](phase-1/readiness-initial.json) exited 0 against origin/main. Its managed hook is active. Both configured index and reachability checks are available. No phase exception is needed. Verify each negative fixture reaches its intended check and assert the exact refusal. The original check for B01 alone cannot establish protection of the inventory. G03 and G04 must exercise the parent comparator with isolated Git histories. Hold implementation if the observed worktree, command inputs or reachability anchor differ.

## Implementation findings

The original approved bytes are in 10decd40. These observations do not change the approved answers.

- On December 12, 2026, the measured test turn ended with 61 observed usage rows. At the final test bytes in 83bf388f the coordinator ran `uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_plugins.py tests/test_release_plugins.py tests/test_ci_local.py -k parity --tb=short` against the unmodified product. It exited 1 with `82 failed, 9 passed, 43 deselected in 77.34s (0:01:17)`. The driver reported ten successful controls across its checks. Use the coordinator's count for this exact command. Each of the three file digests matched before and after execution.
- Broken assertions comprised one missing inventory, 16 membership and registration checks, 16 payload checks, 21 schema and metadata checks, 15 comparison checks, eight release refusals and five PR checks. The underlying release attempts used disposable repositories. These are distinct test outcomes, not a count of missing features. The full diagnostic log contains private working paths and stays outside history. Its SHA-256 is `068df3e1620b4e75414c28898868a9e22a247b0df382224c296d4d759d3da6cf`. Only holders of the original log can verify that digest.

### Runtime input amendment · delegated approval (auto=true), December 12, 2026

The owner delegated in-scope amendments in this milestone. The policy at 16672573 lists the version, skills, agents and generated trees as runtime inputs. Its verifier also copies Python sources. It cannot copy the new JSON inventory into its sandbox. On an isolated export of 16672573 with the updated builder, `python3.13 devtools/build_plugins.py --check` exited 1 without the inventory and 0 with the inventory. The first reachability diagnosis identified three removed arms in build after extracting render. The obligations are tied to the exact source blobs and must be enumerated again after the final edit.

Add devtools/plugin_inventory.json to .devtools/reachability.json for future snapshots. The existing trusted verifier still uses the original input set. Preserve that boundary. Require a stable missing-inventory diagnostic and verify it on the original-policy replay, alongside successful checks with the inventory on disk. Keep all existing roots, thresholds, checks and test expectations. This adds one project runtime input and its replay evidence, without changing any product export, cost authorization or release scope.

### Findings after the runtime input amendment

The measured builder run exposed an existing symbolic link and explicit mapping for the same review helper. The renderer keeps the declared mapping and skips that link only if it targets the shared source. A subsequent local mutation adding a one-sided helper to the transitional list exposed a second gap. The renderer now checks the exact approved transitional fingerprint before allowing exceptions. The implementation exceeds the estimate because it includes a Git comparator, migration replay, output validation and release preflight. The measured follow-up verified the stable missing-inventory refusal before and after the repair. The [component decisions](phase-1/component-review.md) and [combined branch reproduction](phase-1/migration-replay.md) record additional checks. The latter integration finding remains open for the phase review. The original amendment is the prefix ending before this heading and its preceding blank line.

### Phase 1 review findings · December 12, 2026

The one authorized review of 1eab0828 requested changes. The [findings ledger](reviews/phase-1-r1/FINDINGS.md) preserves the reproductions. The remaining work within the existing criteria covers F1 and F2 under G, F3 under D and G, F4 under B, E and G, F6 and F8 under C, and F7 under F. Keep the original fixture answers, the permission limits and the trusted input boundary. The reviewer correctly limits the inventory claim. F5 goes to the paired execution and refusal gates in phase 9. Equal path sets can conceal two empty or unreachable implementations.

The [review controls](phase-1/review-red.md) reproduced failures at 1eab0828. Commit 538e435a repairs F1–F4, F6 and F8 and adds the F7 historical control. The combined migration now requires a reachable, verified intermediate tree before accepting changes to the original content. The approved budget provides one review for this phase. Changes after 1eab0828 have no independent review opinion.
