Recheck of PR #245 at `fc28c828` (read only; I ran `shasum`, `git`, read-only `gh`, and stock Python to hash files — no tests or project code). All six SHA-256 values in the brief match.

The repairs resolve the prior findings, and I found no regression in the changed bytes. One new style item: the PR description still says 0.2.100.

## 1. Findings

**F1 (style). The PR description names the wrong plugin version.** PR #245 body, "rebuilt both plugins at 0.2.100" (claim C4 in the brief).
- `devtools/PLUGIN_VERSION:1` and both `plugins/*/.claude-plugin/plugin.json:3` say 0.2.101 at head; 0.2.100 is main's #242 build.
- The body also omits the merge of main and the fixture repair.
- Consequence: if the body becomes the squash message, main's history credits this change to the version #242 shipped.
- Reproduce: `gh pr view 245 --json body` against `cat devtools/PLUGIN_VERSION`.

Status of the round 1 findings:

| r1 id | Ledger | What I found at head |
|---|---|---|
| F1 | fixed | Resolved. The repository variable now lists the scope digest of every commit in the range: `5dcd2523…` (`f0902fa6`), `04b4df38…` (`44209860`), `4fba8fae…` (merge and head), plus main's `0a7a48f3…`. |
| F2 | rejected | Accepted. `44209860`'s message now records "Procedural under Incremental", and the identity rule stays owned by `plan_set_id`. I cannot verify it was declared before coding. |
| F3 | fixed | Resolved. `tests/test_workflow_routing_guard.py:466-489` now takes `update_frontmatter`, `dedup_publish` and `dedup_bytes` from each installed plugin, so the pointer line and manifest bytes are the writer's. |
| F4 | fixed | Resolved. `docs/adopt.html:1081-1086` says the guard recomputes the ID from the file hashes and the manifest's digest, and does not reread `CONTEXT.md`. |
| F5 | fixed | Resolved. `.devtools/components/scope.json:97` is byte-identical to main's line. |

On F2, I challenged the Procedural claim with one input: a files-only manifest with `"version": true` was allowed at `3215b1d2` and is denied now. That is a tightened refusal, but it copies the existing rule at `phase_tool.py:965`, is stated in the PR body and is tested, so I do not count it as an undeclared policy.

## 2. Checked and found true

- **Merged inventory.** I recomputed the inventory digests independently: `plugins/dvtm` (58 `.py` files) gives `e94abcc6…`, `plugins/dvtp` gives `1e1ffde3…`, and `devtools/ci_local.sh` gives `ce507e13…`. All three equal `scope.json`. The `ruling_sha256` values at `scope.json:100`, `:142` and `:149` equal the ruling files' digests.
- **Merge content.** Outside `.planning`, head differs from main in exactly the PR's 18 files. Every #242 file equals main, and there are no conflict markers. `scope.json` differs from main only in the two generated-plugin rows.
- **Main's pins survive the bump.** The pins in `ci_local.sh:36-37`, `release_plugins.py:196-197` and `plugin_parity.py:92,95` equal the actual digests of `plugin_parity.py`, `cells.json` and `gates.yml`. The catalog hashes `plugin.json` without its version (`plugin_parity.py:241`) and does not pin `prompt.py` content.
- **Guard bytes unchanged.** All three `prompt.py` copies are still `40ffeb02…`, so the round 1 reading of C1, C2, C3 and C5 stands. The `reach_adopt.py` copies are byte-identical, and the `modules/skills.md` line numbers match.
- **Fixture is not vacuous.** The fixture's `STATE.md` has frontmatter, so `update_frontmatter` appends the pointer inside the block. The allowed cases are followed by denials in the same run, so a guard that abstained would fail the test.
- **CI.** The automatic "Phase checks" job succeeded at `fc28c828`.
- **Record.** The committed `pr-245-r1/review.md` matches what I returned.

Matchers tried this round, by reading: the guard's `frontmatter` reader on the `update_frontmatter` output `dedup_plan_sets: {"01": "<hex>"}` (appended, unquoted, with a space) parses; `json.loads` on `dedup_bytes` output (indent 2, trailing newline) gives an equal dict.

## 3. Could not check

- Any test or tool run. Inputs for beast-3 at `fc28c828`:
  - `uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_workflow_routing_guard.py -q -k test_guard_plan_set_identity` — expect six cases, exit 0.
  - `uv run --no-project --python 3.11 python devtools/build_plugins.py --check` — expect exit 0.
  - In a clean clone holding only the repository variable's approval: the admission command at `gates.yml:106` — expect exit 0.
  - The commit-range check over `9a98cf00..fc28c828`, including the merge commit `b2563f5e`.
- The merged `verification.json` hashes: only the CI index check supports them.
- beast-3's local approval. This Mac's clone lists the three PR digests but not main's.
- Who edited the repository variable. It grew from 5 to 22 digests between rounds; three belong to this PR and I cannot tie the others to revisions. `CONTRIBUTING.md:335-336` asks the owner to prune old ones after merge.
- The manual macOS PR checks: still skipped, and the PR's merge state is blocked.

VERDICT: APPROVE
