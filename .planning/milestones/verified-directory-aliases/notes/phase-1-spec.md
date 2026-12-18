# Phase 1 — Verify directory aliases

## 1. Status

owner-decided (2026-12-17) · delegated (o)

## 2. Provenance

[Plan](verified-directory-aliases-plan.md) §§0–10 approved in [001](../001-plan.md)
at 300233b6597fb96a6cd8310d49ae1ef8ccc5409e. The [plan ledger](reviews/plan-r1/FINDINGS.md)
tracks Gemini’s four findings on the original draft. This spec has had no independent
review. Baseline bb04b4484fe0cdc21d8331db59a428cbe5d932c0 incorporates
#208 from 90a36e720afd0cd8ec43ada0028e5bdb3d222f75. The CI pins and
inventory changed. The shared reader and frozen greeting inputs are unchanged.

## 3. Harvest

| Source | Obligation | Discharge |
|---|---|---|
| #193, plan §§1–4 and 9 | O1 find the greeting exactly once through each installed reader | §§5–6, T1 |
| Plan §§2, 6 and 9, plan-r1 F2/F4, required-component-index scope | O2 refuse unsafe paths, count all canonical source, preserve authorized exclusions | D1–D2, T2 |
| Plan §§2 and 9, plan-r1 F3/F4, #177 | O3 selected Git view, proof identity, refresh and refusal without publication | D3, T3 |
| Plan §§5–7 and 9, plan-r1 F1 | O4 both clients, both workflows, plugin and sync entry, pinned GND replay | D4, T4 |
| Plan §§0, 5, 8–10, contribution rule | O5 build, index, docs, paired parity, review, scope and close questions | §4, T5, §11 |

No earlier phase or open carryover belongs here. Keep both questions from §10
of the plan for close.

## 4. Standing rules

- **A script change comes with a test.** T1–T4 exercise the common reader and
  each delivery. T5 checks any regenerated parity pins.
- **The plugins are rebuilt, and released under a new version.** Run the
  release helper’s bump and the merge-base build check. Leave tagging to the owner.
- **A wording change says what prompted it.** #193 showed that the blanket
  refusal prevented discovery. Teach staging, diagnosis and separate delivery checks.
- **Shared skills stay general.** Accept an eligible alias at any discovery
  path. No client list or project exemption.
- **Both agents read the same file.** Check the shared Build reference and
  reader in dvtp and dvtm with Codex and Claude Code. Retain launcher and path conventions.
- **Captures on the site are real output.** No capture changes.
- **The page that describes it is updated too.** Update docs/components.html
  with the user procedure and verify local links.

Preserve source coverage and exclusion authority. Review the export inventory,
paired cases and both empty transitional maps. **GND-first** uses the plan’s
incremental adoption with no application migration. **MVP-first** runs T1 first
and reports within 60 implementation minutes. **Structured inputs** are Git
mode, object ID, stage, path and link bytes plus configured roots. **General repairs**
select one decision, directory-alias-admission in components.index. **Reuse first**
keeps workflow_scope as its sole consumer and owner of the census.
**Executable evidence** varies both input and repository state in T1–T4.
No new external authority, schema or solver. Documentation, generated packages,
parity pins and proof mirror this decision.

## 5. Goal

A staged relative discovery link to a real project directory permits verified
lookup with exit 0. Unsafe paths exit 2. Valid changes that invalidate proof
require verification with exit 3. A refusal preserves the last proof.

## 6. Design

| Capability | Searches and findings | Choice |
|---|---|---|
| Census and proof | `verify source scope`, `validate checkout skill links` found components.index and commits.check | Adapt workflow_scope and reuse index_inventory and workflow_index.recheck |
| Link validation and Git views | Same two searches, commits.check skill_target and check_view | Adapt the bounded relative path rule locally. Reuse isolated Git views without importing a hook into the reader |

In skills/components/scripts/components_index.py (about 100 lines), keep
`workflow_scope(root, routing=None)` and the version 1 result unchanged.
Use a private `directory_aliases(root, names, tracked, roots, docs, boundaries)`
to produce path bindings. Parse the existing NUL-delimited index. Track regular
members separately from mode 120000 links and 160000 boundaries. Require
a unique stage-zero blob matching readlink bytes for each directory alias.
Check parents from the checkout down without traversing redirects. Preserve
ordinary file behavior and reject missing or replaced indexed links.

Resolve leading parents within the checkout, reject other traversal, absolute
paths, loops, ancestors, nested repositories and redirects. Require real
directory components and at least one regular tracked member present through
real parents. Source roots can be targets. Neither a source root, its ancestor
nor a path inside it can act as an alias. Check both endpoints against the
catalog tree and explicit exclusions, including ancestors. Preserve ruling
validation in authorized_exclusions. Never open evidence or source via an alias.

Run these checks before delivery can mask another alias. Continue normal
census at real names. Bind each accepted name and SHA-256 of raw target
bytes into the existing inventory. Repeat through the existing prepublication
and read check. Build guidance owns the user contract. Staged and history
checks consume the isolated checkout’s index and files. Tests exercise that
boundary explicitly. Decisions depend only on the observed view and current
inputs. The pinned integration result is a test expectation.

## 7. Decisions

| ID | Choice and cost | Ruling |
|---|---|---|
| D1 | Require an existing tracked regular descendant. Directories with only ignored or untracked files exit 2. Markdown suffices. | Adopt (o) 2026-12-17 |
| D2 | Protect both endpoints. Any overlap with catalog or excluded roots exits 2 even if the inventory otherwise verifies. | Adopt (o) 2026-12-17 |
| D3 | Index agreement supports unborn branches. Unstaged aliases exit 2. Staged retargets change proof even with identical source. | Adopt (o) 2026-12-17 |
| D4 | Exercise the pinned GND base without modifying any GND checkout. A separate delivered-source mismatch still exits 2. | Adopt (o) 2026-12-17 |

## 8. Tests

All selectors run on beast-3 with the commands in plan §9. Each test command must exit 0.

- **T1 / O1** tests/test_tools.py::test_workflow_directory_alias checks link-free
  control, staged greeting, exact two module names, Ready, unique first positive,
  zero negative, repeated read-only searches and two aliases of a Markdown tree.
- **T2 / O2** workflow_directory_alias cases and workflow_index_verification in
  that file require named exit 2 for the complete §9 refusal matrix including
  protected paths, Git boundaries, dirty links and invalid membership. Keep the
  file control. Require ambiguous_scope for real uncounted Python under the
  target and beside the link. Check proof bytes on refusal.
- **T3 / O3** in the same selection exercise staged add, retarget and removal,
  before and after first commit. Change live paths during isolated staged and
  history replay. Check stale proof, canonical edits, retarget and parent
  replacement during verification. Expect write_conflict on a changed recheck.
- **T4 / O4** tests/test_workflow_routing_setup.py required_index_delivery and
  tests/test_sync.py required_index_relocated cover entry and resume including
  refusal. tests/test_tools.py::test_pinned_gnd_alias_replay requires the opt-in
  checkout and 73 individual bindings before the three expected companion holds.
- **T5 / O5** regenerate both plugins, verify documentation references, run
  build --check with parity base, offline parity, write, strict index, verify
  probes, staged and range checks. Where a scope refresh changes HEAD authority,
  check the exact candidate tree committed on beast-3 and replay contiguous
  ranges with the corresponding approved digest.

## 9. Out of scope

No change to GND, installer behavior, file-link permissions, planning authority,
exclusion policy, review tooling, #158 or publication. No external branch claim.

## 10. Size

dvt-estimate {"source":[65,175],"tests":[185,390],"fixtures":[0,25],"generated":[155,620]}

## 11. Approval instrument

Use this prose and the bound gate. Codex drives one phase. Run focused checks
after each material edit, then independent Gemini diff review, refactoring
review, phase record, final verification, question sweep and separate Gemini
close review. Reassess after three more implementation hours beyond T1.
