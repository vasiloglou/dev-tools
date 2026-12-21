# Pin generated folders by their file list, and refresh pins by command

**Status:** Draft, 2026-12-21, at the plan gate. **Not reviewed yet.** The owner allowed the commit on 2026-12-21. This draft goes to one agy round, [plan-r1](reviews/plan-r1/). No plan ruling. Driver: Claude Code (claude-opus-5-5). Evidence lane, at the owner's choice (2026-12-21, relayed from the session working on #246). Source: [#247](https://github.com/vasiloglou/dev-tools/issues/247). Branch `milestone/247-generated-scope-pins` from `main` at 016de540. 

**Goal:** a change to a script under `skills/`, and a plugin version bump, no longer change `.devtools/components/scope.json`. So they need no new owner approval in `devtools.componentScopeApproval` or `DEVTOOLS_COMPONENT_SCOPE_APPROVAL`. Adding, removing or renaming a generated script still changes the scope and still needs one. No pin is ever recomputed by hand again. Every other exclusion keeps its content pin unless the owner rules otherwise for it (Q2).

**Completion:** O1–O5 met in their phases, plus O6 if Q2 is ruled (b). Then the independent close review, a question sweep, a separate owner ruling and a verified, numbered close record.

dvt-mvp {"version":1,"outcome":"An exclusion row pinned by its file list stays valid when a member's bytes change and is refused when a member is added, removed or renamed, while a content-pinned row is still refused on any byte change","core":["phase-1"],"requirement":"O1","command":"uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_commit_checks.py -k scope_pin","expected":"With an approval naming the scope digest: workflow-check exits 0 after a byte change to a member of a paths-pinned generated folder and leaves the scope.json digest unchanged; it exits 2 with ambiguous_scope after a member of that folder is added, removed or renamed, after a byte change to a member of a content-pinned folder, for an unknown pin value, and for a paths row whose ruling omits or differs in its pin; the staged hook accepts a commit that changes only a paths-pinned member's bytes with the clone approval unchanged","checkpoint":"First focused run or 90 minutes of phase-1 implementation, whichever comes first"}

dvt-close {"phases":["phase-1","phase-2"],"questions":["Which member changes did the paths-pinned and content-pinned rows accept and refuse, and did the scope.json digest stay fixed for a skill script change and a version bump in dev-tools' own tree?","Which rows did the refresh command rewrite, and which did it refuse?"],"requirements":{"pins":"uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_commit_checks.py -k scope_pin","refresh":"uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_commit_checks.py -k scope_refresh","approval":"uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_commit_checks.py -k scope_approval","index":"uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_tools.py -k \"workflow_index_verification or workflow_directory_alias_guard or scope_check\"","plugins":"uv run --no-project --python 3.11 python devtools/build_plugins.py --check"},"slow":{"command":"uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_commit_checks.py -k fresh_clone_ci_job","trigger":"At milestone close on beast-3 with focused tests only","reason":"Runs the commits job's own shell steps from gates.yml in a fresh clone with only the environment approval, over a branch whose scope rows changed format"}}

dvt-plan-review {"driver":"claude"}

dvt-prerequisites {"version":1,"outcome":"O1","input":{"revision":"016de5403ee3e253566dd875c29954d06d77e665","path":"examples/python-safety","sha256":"6dac80c41257297538000c66bb63cd6baf40a9ac2fed5859b1c98e8b147c19aa"},"command":"uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_commit_checks.py -k scope_pin","edges":[],"adoption":{"mode":"incremental","decisions":["scope-pin-mode","scope-pin-refresh"],"consumer":"components_index.authorized_exclusions","application":"first"}}

The prerequisite input is `examples/python-safety`, a content-pinned exclusion this milestone must leave content-pinned. It is the control for every refusal on the content side.

## 0. Binding design rules

- **D3 of `required-component-index` stands.** The approval is held by the owner outside the checkout. No command this milestone adds writes `devtools.componentScopeApproval`, the repository variable, or an approval anywhere in the tree. The refresh command prints the new digest; the owner approves it.
- **The gate never runs code from the checkout it judges.** The index reader checks that a row is pinned. It does not run `build_plugins.py` or any other repository program to vouch for an exclusion (see Q1).
- **A pin says what it covers, and the ruling repeats it.** A row pinned by file list carries that in both the row and the ruling file. So the owner's ruling, not the reader's default, says which kind of pin applies. A row without the field keeps today's content pin, byte for byte.
- **Fail closed.** An unknown pin value, a row and ruling that disagree, or a member set that differs from the pin stays `ambiguous_scope` (exit 2).
- **Shared skills stay general.** The pin mode is a property of any exclusion in any project. Nothing in `skills/` names `plugins/`, `build_plugins.py` or dev-tools. Saying that dev-tools' generated folders use it is data in this repository's own `scope.json` and rulings.
- Apply the [standing design rules](../../../../.devtools/project.md#standing-design-rules) by name at each spec gate, including paired plugin coverage (`devtools/plugin_inventory.json`, `tests/fixtures/plugin-parity/cells.json`).

## 1. Scope, sources and authority

Observed at 016de540 with a script in the session scratchpad that recomputes each pin from `git ls-tree` and `git cat-file`. It reproduced both pinned digests, `8c2ae993…` for `plugins/dvtm` and `ba38bc66…` for `plugins/dvtp`, with 58 counted files each.

| ID | Source and observed constraint | Obligation and proof |
|---|---|---|
| O1 | [#247](https://github.com/vasiloglou/dev-tools/issues/247) "What goes wrong" steps 1–4. In `authorized_exclusions` (`skills/components/scripts/components_index.py` lines 3313–3371), `inventory_sha256` is `index_digest` over `[[path, sha256(bytes)]]` of every member. Of the 39 commits that changed `scope.json` since 2026-12-14, 36 changed a plugin row. 2 of those added the rows, and in 33 of the other 34 the plugin folders' file list was unchanged; only the bytes changed. | Phase 1: a row may say `"pin": "paths"`, and then `inventory_sha256` is `index_digest` over the sorted member paths only. |
| O2 | `CONTRIBUTING.md` "A release changes the component scope" and `skills/components/references/build.md` "Scope exclusions and their approval" (lines 52–88) describe only the content pin, and say that adding *or editing* a member renews the approval. | Phase 1 documents both pins and states when an approval is renewed for each. Phase 1 rewrites dev-tools' release section: a release that only edits or bumps needs no approval. |
| O3 | dev-tools' own `plugins/dvtm` and `plugins/dvtp` rows use the content pin. `build_plugins.py --check` and `tests/test_plugins.py` already fail unless `plugins/` is exactly what a build writes from `skills/` (#247 "Why the content pin adds nothing here"). | Phase 1 moves those two rows and their rulings to `"pin": "paths"`. That needs one owner approval of the resulting `scope.json` digest, the last one for those rows until a generated script is added, removed or renamed. |
| O4 | #247 "Proposed", last paragraph: "add a command that refreshes the pins of a changed exclusion". Today pins are recomputed by hand (#247; confirmed by the session that hit #246). | Phase 2: a `components_index.py` subcommand recomputes the pins of named or stale rows, under §2. |
| O5 | The exclusion is shipped in both plugins (`skills/components/scripts/components_index.py` → `plugins/dvtm`, `plugins/dvtp`). | Each phase ships in both plugins: `release_plugins.py bump`, the `build_plugins.py --check` gate, the parity cells. |
| O6 *(only if Q2 is ruled (b))* | `devtools/ci_local.sh` is a one-file exclusion, "outside the Python reader's language coverage", with a content pin. Its pin changed in 23 of the 37 `scope.json` commits after the 2 that added the rows. Under O1 alone, those 23 would still have needed an approval (one of them also renamed plugin files); only the other 14 would not. | Phase 1 also moves that row to `"pin": "paths"` (data only, no further code). |

Authority: the owner asked for this as milestone work (evidence lane) on 2026-12-21. Scope as #247 states it: generated folders only, other exclusions keep content pins. O6 departs from that, and only an owner ruling on Q2 adds it.

## 2. Proposed behavior

- **Row and ruling.** Today's five-key row is unchanged in meaning. A six-key row adds `"pin": "paths"`; no other value is valid. The ruling file then has `"pin": "paths"` too: `{"version":1,"decision":"exclude","owner":…,"root":…,"reason":…,"pin":"paths","inventory_sha256":…}`. `"pin": "content"` is not accepted. That keeps one spelling per meaning, so the digest of an existing content row never changes because of this milestone.
- **Paths inventory.** `inventory_sha256 = sha256(wire(sorted(member paths)))`, with the same member census as today (counted `.py` and unsupported-suffix files under the root, after `counted_source`). A byte change to a member leaves it unchanged. An addition, removal or rename changes it, so the row, the ruling and the approval are renewed as today.
- **Index proof.** The workflow proof already folds in the `scope.json` and ruling digests (`index_inventory`'s authority rows). With paths pins, a member's byte change no longer changes those. The phase confirms that the proof stays valid across such a change (expected consequence, to be observed, not assumed).
- **Refresh command (phase 2).** `components_index.py scope-refresh [--root ROOT ...]`. For each named row, or every row whose recorded inventory no longer matches when none is named, it recomputes `inventory_sha256` under the row's own pin. It rewrites the ruling, keeping `owner`, `root`, `reason` and `pin`, then the row's `ruling_sha256`, then `scope.json` in its canonical form. It prints each changed root with old and new inventory, then the new `scope.json` SHA-256 and the `git config` line for the owner to run. It never writes an approval. It does not add, remove or re-pin rows. It refuses (exit 2, nothing written) an unknown root, a row with no members, or an alias or overlap that the reader would refuse. It exits 0 with "nothing to refresh" when every pin matches. It writes atomically: all files or none.
- **Release in dev-tools after this milestone.** A skill edit or version bump leaves `scope.json` unchanged. A release that adds, removes or renames a generated script runs `scope-refresh --root plugins/dvtm --root plugins/dvtp`, and the owner adds the printed digest beside the old one, as today.

## 3. Dependencies and artifact homes

The component search for this milestone (2026-12-21, `search --workflow milestone --target generated-scope-pins`) found the owner to extend, `components.index` (`authorized_exclusions`, `index_digest`, `wire`, `counted_source`, the census in `workflow_scope`). It found no existing refresh command. Also involved: `commits.check` (`skills/commit-checks/scripts/check.py`, whose staged and range views call the reader; unchanged unless Q4 shows otherwise), the tests (`tests/test_commit_checks.py`, whose `ruled`/`exclude`/`scoped` fixtures build rulings; `tests/test_tools.py`), `.devtools/components/scope.json` and `scope-rulings/generated-dvt{m,p}.json` (O3), `skills/components/references/build.md`, `CONTRIBUTING.md`, `docs/components.html` (the `scope-approval` paragraph) and the generated copies under `plugins/`. Public test observations go under `evidence/phase-N`. Phase 2 depends on phase 1's pin field.

## 4. Phases, criteria and inherited residuals

### Phase 1: Pin an exclusion by its file list

dvt-obligation {"id":"O1","producer":"phase-1","consumer":"phase-1"}

dvt-obligation {"id":"O2","producer":"phase-1","consumer":"phase-1"}

dvt-obligation {"id":"O3","producer":"phase-1","consumer":"phase-1"}

dvt-obligation {"id":"O5","producer":"phase-1","consumer":"phase-2"}

dvt-obligation {"id":"O6","producer":"phase-1","consumer":"phase-1"}

The reader accepts and checks `"pin": "paths"` (O1). Both docs are written (O2). dev-tools' two generated rows move over, with the pins computed once by the phase's own test helper and checked by `workflow-check` (O3). Both plugins ship it (O5). O6 applies only on a Q2 ruling of (b); otherwise it is deferred to Q2's answer and recorded as a residual. Criteria: every refusal and acceptance in the `dvt-mvp` line. dev-tools' own tree at the phase head passes `workflow-check` after a throwaway content edit to a skill script and a rebuild, with the `scope.json` digest unchanged. Existing `scope_approval` and index tests still hold.

### Phase 2: Refresh a changed exclusion's pins by command

dvt-obligation {"id":"O4","producer":"phase-2","consumer":"phase-2"}

The `scope-refresh` subcommand as §2 describes, shipped in both plugins (O5 consumer). Criteria (proposed selector `-k scope_refresh`): it refreshes a paths row after an added member and a content row after an edited member, and the reader then accepts each under an approval naming the printed digest. It leaves rows whose pins match byte for byte. "Nothing to refresh" exits 0 and writes nothing. It refuses an unknown root and a memberless row with exit 2 and no file written. No approval is written in any case. The release steps in `CONTRIBUTING.md` and `build.md` name the command.

Inherited residual from `ci-scope-approval` (its §6): the first hosted run of the manual checks after merge. This milestone inherits the same limit for its own format change (Q4).

## 5. Documentation, skills and compatibility surfaces

- `skills/components/references/build.md` "Scope exclusions and their approval": both pins, the ruling's `pin`, when an approval is renewed for each, and when to choose a paths pin. It is for a folder whose bytes another committed check already proves. Then the refresh command (phase 2). `skills/components/SKILL.md` gets one line linking it, if its `ambiguous_scope` guidance names the format.
- `CONTRIBUTING.md` "A release changes the component scope" is rewritten. `docs/components.html#scope-approval` is updated in the same pull request.
- **Compatibility.** Existing five-key rows and their digests are unchanged, so adopting projects need do nothing. A six-key row is refused as `ambiguous_scope` by a reader older than this release. So a project, or a clone running an older installed plugin, that adopts paths pins must run this release or later. `build.md` says so. Wording changes cite #247 as what prompted them.

## 6. Risks and required controls

- **Unindexed code hidden by editing a paths-pinned member.** A paths pin no longer catches a hand edit inside the folder. Control: the docs restrict it to folders whose bytes another committed check proves. In dev-tools that is `build_plugins.py --check` in the automatic Phase checks job and `tests/test_plugins.py`. The owner's ruling, which repeats `pin`, is the authority. A test shows that a hand edit to a paths-pinned member passes the reader, and the docs say this plainly.
- **A forged pin.** The reader requires the ruling to repeat `pin` exactly. A row-only or ruling-only `pin`, or another value, is refused (in the `dvt-mvp` line).
- **The format change in its own pull request (Q4).** `gates.yml`'s `commits` job runs the merge base's `check.py` when `.devtools/reachability.json` exists. If that runner, or the reader it selects, is the merge base's, it cannot read a six-key row, and the introducing PR's commit checks refuse. To settle at the phase-1 spec gate by reading `check.py` (about lines 318–376) and `gates.yml` lines 122–140. If it holds, split phase 1's delivery: release the reader first, then move dev-tools' rows in a follow-up pull request once `main` carries the reader.
- **Refresh overwriting an owner-authored ruling.** It keeps every field but the inventory. It refuses where the reader would refuse. It writes all files or none. Tests cover each.

## 7. Out of scope

- Binding an exclusion to a builder or any command run by the reader (Q1, option B).
- Growing evidence folders (#235 Impact 1, the `ci-scope-approval` carryover candidate). A paths pin still renews on every added file, so it does not solve append-only folders. That stays for a later milestone.
- Adding or removing rows by command, or changing which roots are excluded.
- The #246 fix and its branch. This milestone does not unblock it (Q5).
- Any change to how the approval is read (D3, `ci-scope-approval`).

## 8. Execution, approval and review protocol

Plan review: one independent round with agy (Gemini), the owner's standing choice, after the owner allows the draft to be committed. It is not run yet. The plan ruling follows. Each phase runs under `process-milestone-phase` with its spec at an owner gate, `auto=false`. Coding-job sampling follows `.devtools/project.md` before each spec gate. Focused checks run only over SSH on beast-3. Commits, pushes, the pull request, release tagging and every GitHub post happen only on the owner's word. Time budget: one working day per phase. First-result checkpoint as in the `dvt-mvp` line.

## 9. Per-phase verification story, expected results and affected consumers

- **Phase 1**, on beast-3: `pytest tests/test_commit_checks.py -k scope_pin`, exit 0, covering every case in the `dvt-mvp` line. Also `-k scope_approval` and the `tests/test_tools.py` index selection, still exit 0, and `build_plugins.py --check`, exit 0. Real consumer: dev-tools' own `workflow-check --verify-stdin` on the phase head, before and after a throwaway edit to `skills/workflow-routing/scripts/prompt.py` plus a rebuild, with the `scope.json` SHA-256 printed both times and equal. Affected consumers: the staged hook, `check.py --range`, `workflow-check`, ontology admission, every search.
- **Phase 2**, on beast-3: `pytest tests/test_commit_checks.py -k scope_refresh`, exit 0. Real consumer: `scope-refresh` on dev-tools' tree after a fixture adds a generated script prints the new digest, and the reader accepts it under a clone approval naming that digest. Done in a disposable worktree, not committed.
- **Close**: the `dvt-close` requirements above, and the slow fresh-clone job simulation on beast-3.

## 10. Owner decisions and open questions

- **Q1, design (pending; recommendation: A).** (A) Pin the file list, as §2 describes. (B) Bind the exclusion to the builder. B needs the reader either to run `build_plugins.py --check` from the checkout under judgment, which a pull request could rewrite to pass, or to trust that another job ran it, which the reader cannot see. It also names a dev-tools program in a shared skill and adds a full plugin render to every search and hook run. A keeps the reader self-contained and general.
- **Q2, `devtools/ci_local.sh` (pending; recommendation: rule (b)).** Its content pin changed in 23 of the 37 later `scope.json` changes. Only 14 changed the plugin rows alone. So O1–O3 alone remove only part of the friction #247 describes. (a) Keep its content pin, as #247 and the brief say, and accept that edits to it still need approval. (b) Pin it by paths too (O6). Its exclusion rests on the language, not its bytes, and the reader can't index shell either way. The cost is that a hand edit to it is no longer an owner gate.
- **Q3, names (pending; proposed):** the field `pin` with the one value `paths`, and the subcommand `scope-refresh`.
- **Q4, the format change's own pull request (open, for the phase-1 spec gate):** see §6. It may split phase 1's delivery into two pull requests.
- **Q5, #246 (pending; recommendation: approve #246's digest now).** #246 is a separate fix and should not wait on a milestone. Once this milestone's O3 lands, rebasing a fix like it leaves `scope.json` untouched.
