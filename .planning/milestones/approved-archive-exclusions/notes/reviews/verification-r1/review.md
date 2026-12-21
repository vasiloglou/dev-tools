No brief hash differs: all three SHA-256 values match and HEAD is `3a98dd5caa7f`. I read files and ran only `shasum`, `jq`, `find`/`grep` and read-only git commands; no project code, tests or network commands ran.

**Answer:** yes. The final tests, site paragraph and search proof support the close claims for a local close on base `34e4d29a`. I found no demonstrable gap.

## 1. Findings

None.

## 2. Checked and found true

- **What changed after phase-1-r1.**
  - Nothing outside this milestone's folder changed after `5e809ce5`, and the three reader copies are still identical at `00546ae1…`, the digest phase-1-r1 read.
  - The reviewed test and site blobs were never committed, so I diffed the hunks in `diff.patch` against the final files. The differences are confined to the guards test, the refresh test and the two site paragraphs. The helper and `test_approved_planning_archive` are unchanged.
- **F2, both readers (`tests/test_tools.py:266-324`).**
  - The guards and refresh tests are now parametrized over `dvtm` and `dvtp`, and every reader call in them uses the selected copy.
  - That gives 2 + 20 + 2 = 24 cases, matching the recorded "24 passed". The original 2 + 9 + 1 = 12 matches the ledger.
- **F3, exact link (`tests/test_tools.py:301, 303`).**
  - The assertions match the reader's output character for character:
    - `at {refused},` against `Resolve unsafe_path at {detail}, then retry` (`components_index.py:3110`);
    - `unsafe_path at {refused};` against the scope-refresh message (`:3411`).
  - The delimiters stop `.planning` from matching `docs/.planning` or `.planning/STATE.md`.
  - By reading, in each of the ten fixtures `directory_aliases` (`:3513-3548`) admits every link, so the refusal comes from the new condition at `:3360-3363`. Each case stops being refused if its own condition is removed.
  - In `second-link`, `.planning` sorts first and passes, so `mirror` is the link refused.
- **New `nested-link` case.** `docs/.planning -> ../.history` is the only link in that fixture. It resolves to `.history`, passes `directory_aliases`, and is refused only by `alias != root / '.planning'`. A rule that matched the link's name without its location would fail this case.
- **Spec T2 and T3.** The paired test still asserts all of these for both readers:
  - stale proof when the link is added;
  - the same modules and search hits linked and unlinked;
  - holds for a changed member, a changed ruling, a sibling source file and a missing approval;
  - `unsafe_path`, then `stale_proof`, then verified for the retarget;
  - the proof unchanged across every refusal (line 260).
- **F4, site wording (`docs/components.html:112-113`).** Each statement matches the reader:

  | Site wording | Reader |
  |---|---|
  | "at the repository root" | `alias != root / '.planning'` |
  | "the real directory" | `safe_index_path` refuses a redirected row, and `is_dir()` is required |
  | "pin its contents" | a `paths` pin is refused |
  | "strictly below a named milestone" | under `target/milestones` with at least two segments |
  | "neither contain nor lie inside a source root" | two-way `overlaps` over `source_roots` |
  | "checks the link name literally" | the literal comparison, as accepted under F1 |
  | "including their ancestors" | two-way `overlaps` at `:3354` and `:3356` |

  The `#scope-approval` anchor exists at line 170, and no test pins the site text.
- **Search proof (`.devtools/components/verification.json`).**
  - The shape is what `read_proof` accepts: version 1, `inventory_sha256`, and 33 cases with exactly the six keys.
  - The case set equals the catalog's 33 non-subsystem entries. Every case ranks its own component first and has no negative hit.
  - All 33 `source_sha256` values recompute from the current files and the catalog's module lists. Three differ from phase start: `components.index`, `plugins.parity` and `plugins.release`.
  - `inventory_sha256` recomputes exactly to `a74b5130…` from `index_inventory`'s definition: 55 counted modules, the settings file, the catalog, `graph.md`, two module pages, `scope.json` and its 21 rulings, with the merged settings.
  - The proof therefore binds the current reader, scope `bc51ae8d…` and catalog.
  - The queries are unchanged since `b3d9e288`. The shifts in the observed lists are `components.index` appearing in more lists, which fits its lengthened `does` line.
  - The milestone folder holds no file with a counted suffix, so its records do not disturb the scope.
- **Records.**
  - The digests in `002-phase-1.md` for the three briefed files, `scope.json`, `observations.md` and the ledger match.
  - `evidence/close/verification.json` is `ac8682dc…`, its plan digest is `97956ce8…` and its phase-record digest is `08c1d8ba…`; all match.
  - This clone's approval lists `bc51ae8d…` among ten digests.
  - `origin/main..32202309` is nine commits, as the close sweep says; HEAD makes ten.

## 3. Could not check

- **Every run-only claim.** This covers the 24, 51 and 51 case counts, the parity, build, strict-index, staged and range exits, and the beast-3 host. In particular, whether the `phases` guard routes cleanly with `--workflow phase` under both plugins rests on the recorded "24 passed".
- **That the recorded search hits are what the reader returns today.** I confirmed the proof's digests and shape, not the ranking, which needs a replay. `../queries.json` is outside the checkout.
- **The final-tree staged and range replay** that close-sweep item F2 says will be reported separately. HEAD is one commit past the last recorded range.
- **Anything after integration with #251.** Local `origin/main` is still `34e4d29a`; the sweep already limits the claim to this base.
- **The guide.** `skills/components/references/build.md:44-50` still omits the root-location and literal-name limits. This is the deferred phase-1-r1 F4, unchanged, and the sweep's statement that only the site states them is accurate.

VERDICT: APPROVE
