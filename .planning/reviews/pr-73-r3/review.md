I reviewed PR #73 at `4c62b4e` (base for this round: `77e1457`). The repairs work, and I found one small regression in the new error message. I changed nothing in the repository. The only things I created were scratch virtual environments for GND 0.6.0 and 0.6.6, plus probe scripts, all under `/private/tmp`. The diff's SHA-256 matches the brief (`9783f010…80ca`) and HEAD is `4c62b4e`.

## 1. Findings

**F1 (hardening): the new upgrade hint appears even when the receiver's GND is already new enough.**
- **Where:** `skills/dev-handoff/scripts/handoff.py:1240-1243`, and the same lines in both plugin copies.
- **What's wrong:** the hint is added after *any* non-zero `gnd verify` exit on a v2 sidecar. The code never checks which GND version is installed or why verification failed. With GND 0.7.1, a genuinely broken sidecar gets the same advice as an old receiver.
- **What a user sees:** on GND 0.7.1, takeover reports `GND verify exited 3; the prose facts do not bind. Verify v2 extraction evidence with GND 0.6.7 or later`. They already have 0.7.1, so the advice sends them to their GND version when the real problem is the evidence. The test's own override cases (`document`, `projection_sha256`) hit this path when `schema_version` is 2, but they only check that `prose_error` is non-empty.
- **How to reproduce (I ran this):** call `handoff._prose_facts` with the 0.7.1 `gnd`, on a v2 sidecar whose `population_sha256` is 64 zeros. It returned exactly the message above. Verify's own JSON gave the real cause: `extraction:binding-mismatch`.
- **Possible fix:** add the hint only when the installed GND is older than 0.6.7 (`gnd --version`, read once). Or add it only when verify's parsed JSON issues include `extraction:sidecar-invalid` on `schema_version`.

**F2 (style, no observable consequence):** the check is `binding.get("schema_version") == 2`, which matches one literal. A future v3 sidecar would get no hint. Nothing breaks today.

## 2. What I checked and found true

- **The previous round's F1 is confirmed by running it, and resolved by documentation plus a diagnostic.** I installed GND 0.6.6 and 0.6.0 and ran `gnd verify` on fixture sidecars:
  - Both versions exit 3 on a v2 sidecar, with `extraction:sidecar-invalid` on `schema_version` ("Input should be 1") and on `feedback` ("Extra inputs are not permitted").
  - Both exit 0 on a v1 sidecar.
  - 0.7.1 exits 0 on v2.

  So "0.6.0 through 0.6.6 reads only v1 sidecars" (`references/handoff.md:238`) is accurate. This round documents the limit and adds the diagnostic; it does not raise the minimum version. `check.py` and the doctor still accept GND 0.6.0, so an old receiver only learns of the limit when takeover fails.
- **C1 holds under GND 0.7.1, and holds in its adjusted form on older GND.**
  - With 0.7.1, `test_verified_prose_in_a_fresh_clone` runs the full path for both cases.
  - With 0.6.6 and with 0.6.0, both cases also exited 0 (2 passed). There the v1 case runs the full path. The v2 case takes the early return: it asserts the "0.6.7 or later" message and that nothing is waived and the hand-off is not ready.

  So on an older GND the "current" case checks that verification fails correctly, not that it succeeds. That is the intended behaviour, not a defect.
- **The previous round's F2 is partly addressed.** The v2 case now behaves according to the installed version. The `skill_version="0.7.1"` label is still only a text field.
- **The previous round's F3 is fixed.** The `experiment_outcomes` docstring and `.devtools/components/modules/skills.md:497` are updated. The line numbers in the `skills.md` handoff table (1303, 1494) match the 3 added lines.
- **The previous round's F4** (the `COMPONENTS.md` reread lines) is unchanged, and was style.
- **Gates:**
  - `python3 devtools/build_plugins.py --check` exited 0.
  - `tests/test_handoff.py` with GND 0.7.1 gave 131 passed.
- **Standing check, matchers I tried:**
  - The test's `gnd --version` parse (`.strip().split()[-1]`), tried on real output `gnd 0.7.1`, `gnd 0.6.6` and `gnd 0.6.0`: correct each time. Output with a trailing word, such as `gnd 0.7.1 (dev)`, would break it. I built no real GND that prints that, so this is style only.
  - The `packaging` import comes in as a dependency of pytest, so it is available in the CI command `--with pytest`.
  - `binding.get("schema_version") == 2`: covered by F2.

## 3. What I could not check

- I did not run the full suite, the Linux / Python 3.11 matrix, or the three `gates.yml` jobs.
- I did not test GND 0.6.7 itself; my claim that it is the first version to accept v2 rests on the previous round's reading of GND's source.
- I did not run a real `gnd-populate` extraction with a model.

VERDICT: APPROVE
