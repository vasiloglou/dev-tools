# Pin generated folders by their file list, and refresh pins by command

**Status:** Draft, amended 2026-12-21, at the plan gate. The first draft (SHA-256 `14d92bbc9efd8c754a100ee39151aaac4d6c7b1e87e3bfe02c03502349cc0d22`, commit 13144224) had one review, by agy (gemini-4-neon-high), in round [plan-r1](reviews/plan-r1/): CHANGES_REQUESTED, six findings, classified in [its ledger](reviews/plan-r1/FINDINGS.md) at 2a091bd5. Amendment 1 repairs F1–F6. Because of F6, dev-tools' own rows move to a third phase. **The amended bytes are not reviewed.** No plan ruling. Driver: Claude Code (claude-opus-5-5). Evidence lane, at the owner's choice (2026-12-21, relayed from the session working on #246). Source: [#247](https://github.com/vasiloglou/dev-tools/issues/247). Branch `milestone/247-generated-scope-pins` from `main` at 016de540.

**Goal:** a change to a script under `skills/`, and a plugin version bump, no longer change `.devtools/components/scope.json`. So they need no new owner approval in `devtools.componentScopeApproval` or `DEVTOOLS_COMPONENT_SCOPE_APPROVAL`. Adding, removing or renaming a generated script still changes the scope and still needs one. No pin is ever recomputed by hand again. Every other exclusion keeps its content pin unless the owner rules otherwise for it (Q2).

**Completion:** O1–O5 and O7 met in their phases, plus O6 if Q2 is ruled (b). Then the independent close review, a question sweep, a separate owner ruling and a verified, numbered close record.

dvt-mvp {"version":1,"outcome":"An exclusion row pinned by its file list stays valid when a member's bytes change and is refused when a member is added, removed or renamed, while a content-pinned row is still refused on any byte change","core":["phase-1"],"requirement":"O1","command":"uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_commit_checks.py -k scope_pin","expected":"With an approval naming the scope digest: workflow-check exits 0 after a byte change to a member of a paths-pinned folder, leaves the scope.json digest unchanged and keeps the committed workflow proof valid; it exits 2 with ambiguous_scope after a member of that folder is added, removed or renamed, after a byte change to a member of a content-pinned folder, for a pin value other than the string paths (including null), for a row with pin whose ruling lacks it, for a ruling with pin whose row lacks it, and for a row and ruling whose pins differ; the staged hook accepts a commit that changes only a paths-pinned member's bytes with the clone approval unchanged","checkpoint":"First focused run or 90 minutes of phase-1 implementation, whichever comes first"}

dvt-close {"phases":["phase-1","phase-2","phase-3"],"questions":["Which member changes did the paths-pinned and content-pinned rows accept and refuse, and did the scope.json digest stay fixed for a skill script change and a version bump in dev-tools' own tree (phase-3 evidence)?","Which rows did the refresh command rewrite, and which did it refuse without writing?"],"requirements":{"pins":"uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_commit_checks.py -k scope_pin","refresh":"uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_commit_checks.py -k scope_refresh","approval":"uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_commit_checks.py -k scope_approval","index":"uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_tools.py -k \"workflow_index_verification or workflow_directory_alias_guard or scope_check\"","plugins":"uv run --no-project --python 3.11 python devtools/build_plugins.py --check","parity":"bash devtools/ci_local.sh parity"},"slow":{"command":"uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_commit_checks.py -k fresh_clone_ci_job","trigger":"At milestone close on beast-3 with focused tests only","reason":"Runs the commits job's own shell steps from gates.yml in a fresh clone with only the environment approval, over a fixture that holds a six-key row"}}

dvt-plan-review {"driver":"claude"}

dvt-prerequisites {"version":1,"outcome":"O1","input":{"revision":"016de5403ee3e253566dd875c29954d06d77e665","path":"examples/python-safety","sha256":"6dac80c41257297538000c66bb63cd6baf40a9ac2fed5859b1c98e8b147c19aa"},"command":"uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_commit_checks.py -k scope_pin","edges":[],"adoption":{"mode":"incremental","decisions":["scope-pin-mode","scope-pin-refresh"],"consumer":"components_index.authorized_exclusions","application":"first"}}

The prerequisite input is `examples/python-safety`, a content-pinned exclusion this milestone must leave content-pinned. It is the control for every refusal on the content side.

## 0. Binding design rules

- **D3 of `required-component-index` stands.** The approval is held by the owner outside the checkout. No command this milestone adds writes `devtools.componentScopeApproval`, the repository variable, or an approval anywhere in the tree. The refresh command prints the new digest; the owner approves it.
- **The gate never runs code from the checkout it judges.** The index reader checks that a row is pinned. It does not run `build_plugins.py` or any other repository program to vouch for an exclusion (see Q1).
- **A pin says what it covers, and the ruling repeats it.** A row pinned by file list carries that in both the row and the ruling file. So the owner's ruling, not the reader's default, says which kind of pin applies. A row without the field keeps today's content pin, byte for byte.
- **A paths pin needs a check that proves the bytes.** It is for a folder whose bytes another committed check already proves to be what a generator writes. A hand-authored file keeps its content pin (plan-r1 F2).
- **Fail closed.** An unknown pin value, a row and ruling that disagree on any field or on the presence of `pin`, or a member set that differs from the pin stays `ambiguous_scope` (exit 2).
- **Shared skills stay general.** The pin mode is a property of any exclusion in any project. Nothing in `skills/` names `plugins/`, `build_plugins.py` or dev-tools. Saying that dev-tools' generated folders use it is data in this repository's own `scope.json` and rulings.
- Apply the [standing design rules](../../../../.devtools/project.md#standing-design-rules) by name at each spec gate, including paired plugin coverage (`devtools/plugin_inventory.json`, `tests/fixtures/plugin-parity/cells.json`).

## 1. Scope, sources and authority

Observed at 016de540 with a script in the session scratchpad that recomputes each pin from `git ls-tree` and `git cat-file`. It reproduced both pinned digests, `8c2ae993…` for `plugins/dvtm` and `ba38bc66…` for `plugins/dvtp`, with 58 counted files each.

| ID | Source and observed constraint | Obligation and proof |
|---|---|---|
| O1 | [#247](https://github.com/vasiloglou/dev-tools/issues/247) "What goes wrong" steps 1–4. In `authorized_exclusions` (`skills/components/scripts/components_index.py` lines 3313–3371), `inventory_sha256` is `index_digest` over `[[path, sha256(bytes)]]` of every member. Of the 39 commits that changed `scope.json` since 2026-12-14, 36 changed a plugin row. 2 of those added the rows, and in 33 of the other 34 the plugin folders' file list was unchanged; only the bytes changed. | Phase 1: a row may say `"pin": "paths"`, and then `inventory_sha256` is `index_digest` over the sorted member paths only. |
| O2 | `skills/components/references/build.md` "Scope exclusions and their approval" (lines 52–88) describes only the content pin, and says that adding *or editing* a member renews the approval. | Phase 1 documents both pins, when each renews the approval, and when a paths pin is allowed. Phase 2 adds the refresh command. |
| O3 | dev-tools' own `plugins/dvtm` and `plugins/dvtp` rows use the content pin. `build_plugins.py --check` and `tests/test_plugins.py` already fail unless `plugins/` is exactly what a build writes from `skills/` (#247 "Why the content pin adds nothing here"). `CONTRIBUTING.md` "A release changes the component scope" and `docs/components.html#scope-approval` describe today's release steps. | Phase 3 moves those two rows and their rulings to `"pin": "paths"`, and rewrites the release section and the site paragraph to match. |
| O4 | #247 "Proposed", last paragraph: "add a command that refreshes the pins of a changed exclusion". Today pins are recomputed by hand (#247; confirmed by the session that hit #246). | Phase 2: a `components_index.py` subcommand recomputes the pins of named or stale rows, under §2. |
| O5 | The reader is shipped in both plugins (`skills/components/scripts/components_index.py` → `plugins/dvtm`, `plugins/dvtp`). | Phase 1 ships the pin mode in both plugins: `release_plugins.py bump`, the `build_plugins.py --check` gate, the parity cells. |
| O6 *(only if Q2 is ruled (b))* | `devtools/ci_local.sh` is a one-file exclusion, "outside the Python reader's language coverage", with a content pin. Its pin changed in 23 of the 37 `scope.json` commits after the 2 that added the rows. Under O1 alone, those 23 would still have needed an approval (one of them also renamed plugin files); only the other 14 would not. | Phase 3 also moves that row to `"pin": "paths"` (data only). This would be an owner exception to the rule in §0 that a paths pin needs a check that proves the bytes. |
| O7 | As O5, for the refresh command. | Phase 2 ships `scope-refresh` in both plugins, with the same gates. |

Authority: the owner asked for this as milestone work (evidence lane) on 2026-12-21. Scope as #247 states it: generated folders only, other exclusions keep content pins. O6 departs from that, and only an owner ruling on Q2 adds it.

## 2. Proposed behavior

- **Row and ruling.** Today's five-key row is unchanged in meaning. A six-key row adds `"pin": "paths"`, and its ruling then has the key too: `{"version":1,"decision":"exclude","owner":…,"root":…,"reason":…,"pin":"paths","inventory_sha256":…}`. Only the string `"paths"` is valid. `"pin": "content"`, `null` and non-strings are refused. The key must be present in both the row and the ruling, or in neither, and is compared by presence, not with `get`, so a `null` and an absent key are not equal (F3). That keeps one spelling per meaning, so the digest of an existing content row never changes because of this milestone.
- **Paths inventory.** `inventory_sha256 = sha256(wire(sorted(member paths)))`, with the same member census as today (counted `.py` and unsupported-suffix files under the root, after `counted_source`). A byte change to a member leaves it unchanged. An addition, removal or rename changes it, so the row, the ruling and the approval are renewed as today.
- **Index proof.** The workflow proof folds in the `scope.json` and ruling digests (`index_inventory`'s authority rows). With paths pins, a member's byte change no longer changes those, so the committed proof should stay valid. Phase 1 tests this; it is not assumed.
- **Refresh command (phase 2)**, `components_index.py scope-refresh [--root ROOT ...]`:
  - **Validate first.** It runs the reader's full scope validation on every row (schema, ordering, roots, aliases and overlaps, the ruling's bytes against `ruling_sha256`, and row/ruling agreement on every field and on the presence of `pin`). The only failure it repairs is an inventory mismatch. Any other refusal exits 2 and writes nothing, so a ruling edited without its digest is refused, not re-signed (F1).
  - **Select.** With `--root`, the named rows; an unknown root exits 2. Without it, every row whose inventory no longer matches. A selected row whose pin already matches is reported "unchanged" and not rewritten. If nothing changes, it prints "nothing to refresh", exits 0 and writes nothing.
  - **Census.** The same working-tree census the reader's `workflow-check` uses. A selected row with no members exits 2.
  - **Rewrite.** For each changed row, only `inventory_sha256` in the ruling, then `ruling_sha256` and `inventory_sha256` in the row. Every other field, key order, two-space indentation and the trailing newline are preserved. `scope.json` keeps its existing layout.
  - **Write all or nothing.** It writes every new file to a temporary file beside its target. It renames the rulings first and `scope.json` last. If a rename fails, it puts back the bytes it already replaced. A partial state is still refused by the reader, because `scope.json`'s `ruling_sha256` would no longer match. A test injects a failure at the `scope.json` rename and checks every file's bytes afterwards.
  - **Output.** Each changed root with old and new inventory, then the new `scope.json` SHA-256 and the instruction to add it beside the digests already approved (the multi-digest form from `build.md`). It prints no `git config --replace-all` line and writes no approval.
- **Release in dev-tools after phase 3.** A skill edit or version bump leaves `scope.json` unchanged. A release that adds, removes or renames a generated script runs `scope-refresh --root plugins/dvtm --root plugins/dvtp`, and the owner adds the printed digest beside the old one, as today.

## 3. Dependencies and artifact homes

The component search for this milestone (2026-12-21, `search --workflow milestone --target generated-scope-pins`) found the owner to extend, `components.index` (`authorized_exclusions`, `index_digest`, `wire`, `counted_source`, the census in `workflow_scope`). It found no existing refresh command. Also involved:

- `commits.check` (`skills/commit-checks/scripts/check.py`). Unchanged: its `snapshot` already runs the reader from each judged commit's own isolated checkout (§6).
- The tests: `tests/test_commit_checks.py`, whose `ruled`/`exclude`/`scoped` fixtures build rulings and whose `fresh_clone_ci_job` simulates the commits job; and `tests/test_tools.py`.
- dev-tools' own data and docs: `.devtools/components/scope.json`, `scope-rulings/generated-dvt{m,p}.json`, `CONTRIBUTING.md` and `docs/components.html` (phase 3); `skills/components/references/build.md` (phases 1–2).
- The generated copies under `plugins/`.

Public observations go under `evidence/phase-N`. Phase 2 depends on phase 1's pin field. Phase 3 depends on phase 1 and on the installed release (§6).

## 4. Phases, criteria and inherited residuals

### Phase 1: Pin an exclusion by its file list

dvt-obligation {"id":"O1","producer":"phase-1","consumer":"phase-1"}

dvt-obligation {"id":"O2","producer":"phase-1","consumer":"phase-1"}

dvt-obligation {"id":"O5","producer":"phase-1","consumer":"phase-1"}

What it delivers:

- The reader accepts and checks `"pin": "paths"` as §2 says (O1).
- `build.md` describes both pins, including the rule that a paths pin needs a check that proves the bytes (O2).
- Both plugins ship it (O5).

Criteria:

- Every case in the `dvt-mvp` line, under `-k scope_pin`. That includes a hand edit to a paths-pinned member being accepted, as §6 states, and the committed workflow proof staying valid across a member byte change.
- A six-key row added to the fixture of `fresh_clone_ci_job`.
- Existing `scope_approval` and index tests still hold.
- dev-tools' own `scope.json` is not changed in this phase.

### Phase 2: Refresh a changed exclusion's pins by command

dvt-obligation {"id":"O4","producer":"phase-2","consumer":"phase-2"}

dvt-obligation {"id":"O7","producer":"phase-2","consumer":"phase-2"}

What it delivers: the `scope-refresh` subcommand as §2 describes, shipped in both plugins (O7). `build.md`'s steps name it.

Criteria (proposed selector `-k scope_refresh`):

- **Refreshes:** a paths row after an added member, and a content row after an edited member. The reader then accepts each under an approval naming the printed digest.
- **Leaves alone:** matching rows, byte for byte. "Nothing to refresh" exits 0 and writes nothing.
- **Refuses with exit 2, leaving every file byte for byte as it was:**
  - an unknown root, and a memberless row;
  - a ruling whose bytes differ from its `ruling_sha256`;
  - a row and ruling that differ in `reason`, `owner` or `pin`, or in whether `pin` is present;
  - an alias or overlap the reader refuses;
  - a malformed unselected row while `--root` names another.
- **Rolls back** an injected failure at the `scope.json` rename.
- No approval is written in any case.

### Phase 3: Move dev-tools' generated rows to paths pins

dvt-obligation {"id":"O3","producer":"phase-3","consumer":"phase-3"}

dvt-obligation {"id":"O6","defer":"phase-3, only if the owner rules Q2 (b)"}

**When it starts:** once the owner has tagged a release that carries phase 1, and the installed dvtm on each machine that runs dev-tools' workflow (this Mac, beast-3) is at that release or later (§6).

What it delivers:

- dev-tools' `plugins/dvtm` and `plugins/dvtp` rows and rulings get `"pin": "paths"`. Their pins are computed once by phase 1's test helper and checked by `workflow-check`.
- `CONTRIBUTING.md` "A release changes the component scope" and `docs/components.html#scope-approval` are rewritten (O3).
- O6 only on a Q2 ruling of (b).

Criteria:

- Committed evidence, `evidence/phase-3/scope-digest.md`, taken in a disposable worktree of the phase head. It holds the `scope.json` SHA-256 and the exit of `workflow-check --verify-stdin` at three points: the phase head; after a throwaway content edit to `skills/workflow-routing/scripts/prompt.py` plus `build_plugins.py`; and after `release_plugins.py bump`. The three digests are equal and every exit is 0.
- The `dvt-close` slow check passes.

Inherited residual from `ci-scope-approval` (its §6): the first hosted run of the manual checks after merge.

## 5. Documentation, skills and compatibility surfaces

- `skills/components/references/build.md` "Scope exclusions and their approval": both pins, the ruling's `pin`, when an approval is renewed for each, the rule for choosing a paths pin (phase 1), then the refresh command (phase 2). `skills/components/SKILL.md` gets one line linking it, if its `ambiguous_scope` guidance names the format.
- `CONTRIBUTING.md` and `docs/components.html#scope-approval` change in phase 3, in the same pull request as the rows they describe.
- **Compatibility.** Existing five-key rows and their digests are unchanged, so adopting projects need do nothing. A six-key row is refused as `ambiguous_scope` by a reader older than phase 1's release. So a project, or a clone running an older installed plugin, that adopts paths pins must run that release or later. `build.md` says so. Wording changes cite #247 as what prompted them.

## 6. Risks and required controls

- **Unindexed code hidden by editing a paths-pinned member.** A paths pin no longer catches a hand edit inside the folder. Control: the rule in §0 restricts it to folders whose bytes another committed check proves. In dev-tools that is `build_plugins.py --check` in the automatic Phase checks job and `tests/test_plugins.py`. The owner's ruling, which repeats `pin`, is the authority. A phase-1 test shows that a hand edit to a paths-pinned member passes the reader, and `build.md` says this plainly.
- **A forged pin.** Every presence and value mismatch listed in §2 is refused, in the `dvt-mvp` line.
- **Which reader judges a six-key row (Q4, settled 2026-12-21 by reading the code; plan-r1 F6).** In `.github/workflows/gates.yml` the `commits` job may run the merge base's `check.py`. But `check.py`'s `snapshot` (about lines 997–1040, with the reader path resolved from `script_path` at lines 318–378) runs the reader found inside each judged commit's own isolated checkout. The `phase` job also runs the pull request's `plugins/dvtm` reader. So CI accepts a commit that carries the new reader together with six-key rows. The hazard is local: milestone admission and component search in dev-tools run the **installed** plugin's reader (0.2.103 today), which refuses six-key rows. So dev-tools' rows move only in phase 3, after the release is installed. Phases 1 and 2 leave dev-tools' `scope.json` rows in today's format.
- **Approvals during the milestone.** Phases 1 and 2 change `components_index.py`, so each changes the content-pinned plugin bytes and needs one more approval, exactly as today. Delivering both in one pull request needs one (Q6). Phase 3 needs one, for the six-key rows. After phase 3 merges, a skill edit or version bump needs none.
- **Refresh overwriting an owner-authored ruling.** It validates every row first and refuses a ruling edited without its digest. It rewrites only inventory fields. It writes all or nothing and rolls back. The phase-2 tests cover each.

## 7. Out of scope

- Binding an exclusion to a builder or any command run by the reader (Q1, option B).
- Growing evidence folders (#235 Impact 1, the `ci-scope-approval` carryover candidate). A paths pin still renews on every added file, so it does not solve append-only folders. That stays for a later milestone.
- Adding or removing rows by command, re-pinning a row by command, or changing which roots are excluded.
- The #246 fix and its branch. This milestone does not unblock it (Q5).
- Any change to how the approval is read (D3, `ci-scope-approval`).

## 8. Execution, approval and review protocol

Plan review: one independent round, plan-r1, with agy (Gemini), the owner's standing choice. The owner rules on the amended bytes, or asks for a second round. Each phase runs under `process-milestone-phase` with its spec at an owner gate, `auto=false`. Coding-job sampling follows `.devtools/project.md` before each spec gate. Focused checks run only over SSH on beast-3. Commits, pushes, the pull request, release tagging and every GitHub post happen only on the owner's word. Time budget: one working day per phase. First-result checkpoint as in the `dvt-mvp` line.

## 9. Per-phase verification story, expected results and affected consumers

- **Phase 1**, on beast-3:
  - `pytest tests/test_commit_checks.py -k scope_pin`, exit 0, covering every case in the `dvt-mvp` line and the proof-stability case.
  - `-k scope_approval`, `-k fresh_clone_ci_job` with the six-key fixture, and the `tests/test_tools.py` index selection, all exit 0.
  - `build_plugins.py --check` and `bash devtools/ci_local.sh parity`, exit 0.
  - Affected consumers: the staged hook, `check.py --range`, `workflow-check`, ontology admission and every search.
- **Phase 2**, on beast-3: `pytest tests/test_commit_checks.py -k scope_refresh`, exit 0, covering every refusal and the rollback, plus the phase-1 gates again. Real consumer: in a disposable worktree, `scope-refresh` on dev-tools' tree after a throwaway added script under `skills/` and a rebuild. It prints the new digest, and the reader accepts it under a clone approval naming that digest. Nothing from that worktree is committed.
- **Phase 3:** the evidence file described in phase 3, and every `dvt-close` requirement.
- **Close:** the `dvt-close` requirements, the slow fresh-clone check on beast-3, and the phase-3 evidence answering the first close question.

## 10. Owner decisions and open questions

- **Q1, design (pending; recommendation: A).** (A) Pin the file list, as §2 describes. (B) Bind the exclusion to the builder. B needs the reader either to run `build_plugins.py --check` from the checkout under judgment, which a pull request could rewrite to pass, or to trust that another job ran it, which the reader cannot see. It also names a dev-tools program in a shared skill and adds a full plugin render to every search and hook run. A keeps the reader self-contained and general.
- **Q2, `devtools/ci_local.sh` (pending; recommendation: (a), changed from (b) after plan-r1 F2).** Its content pin changed in 23 of the 37 later `scope.json` changes. Only 14 changed the plugin rows alone. So O1–O3 remove only part of the friction #247 describes.
  - (a) Keep its content pin, as #247 says, and accept that edits to it still need approval.
  - (b) Pin it by paths too (O6). That would be an explicit exception to the rule in §0, because no committed check proves its bytes. A hand edit to an executable script would no longer be an owner gate.
  - Removing that friction safely would need a different design: index the script, or have a check prove its bytes. That is a later milestone if wanted.
- **Q3, names (pending; proposed):** the field `pin` with the one value `paths`, and the subcommand `scope-refresh`.
- **Q4, settled by reading the code** (§6): CI accepts the format change in one commit. The installed plugin decides phase 3's start.
- **Q5, #246 (pending; recommendation: approve #246's digest now).** #246 is a separate fix and should not wait on a milestone. Once phase 3 lands, rebasing a fix like it leaves `scope.json` untouched.
- **Q6, delivery (pending; recommendation: phases 1 and 2 in one pull request).** That costs one approval instead of two (§6). Phase 3 follows in its own pull request after the release is installed.
