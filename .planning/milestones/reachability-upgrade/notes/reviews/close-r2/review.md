The close-r1 code repairs hold at d1eb89c and I found no blocking acceptance issue. One completeness finding remains: the committed test and two record sentences don't show the interpreter claim they make. I hashed all eight files the brief names at HEAD d1eb89c, and every hash matches.

## Findings

**F1 (completeness, not blocking): the interpreter claim is true but not shown by the committed test.**
- **Where:** `tests/test_reach_upgrade.py:308` and `:315`/`:320`, and the wording in `notes/close-sweep.md:19` and `close-r1/FINDINGS.md` row F3.
- **What the records say:** the behavioural witness uses a dependency "available only in that interpreter's environment", meaning the interpreter that runs `enable`.
- **What the test actually does:** both `enable` calls end with missing receipts, so neither replays anything. The dependency is reached only by the workflow shell's `python3` (`components-check.yml:37`), through the `PATH` override at line 308.
- **Consequence:** if `enable` stopped passing its interpreter to the replay, the test would still pass.
- **How I reproduced it** (on modified copies of the test in `/tmp/close-r2-mut`; the repository was not changed):
  - With the `enable` calls switched to the default interpreter, the test still passes.
  - With only the `PATH` override removed, it fails at line 339 (the second workflow-shell run).
  - The behaviour itself is right. I added the receipt before an `enable` on the enabled base:
    - With the venv interpreter it exits 0 with `evidence_ok: true`.
    - Without the dependency it exits 1, and the error names `ModuleNotFoundError: upgrade_demo_dependency`, so the cause is visible.
- **Fix:** either add that assertion (receipt present, `enable` with `python=python`, exit 0) or change the two sentences to say the dependency is exercised by the PR job's `python3` on `PATH`.

**F2 (hardening, found by reading only): a declined project and malformed configuration both exit 2.**
- `enable` on a declined project raises a plain `ValueError` (`reach_adopt.py:137-138`) and exits 2 (`reach_upgrade.py:335`), the same code as malformed configuration.
- Automation can still tell them apart, because `inspect` and `advice --json` return `next_actions: ["reconsider"]` (`reach_upgrade.py:285`, `:309`). Exit codes alone can't.

**F3 (style):** the recipe in `close-sweep.md:17` says "the pinned GND environment" but doesn't name the pin. It is `gnd-public@391db8de…` in `.github/workflows/gates.yml:37` and `:84`.

## What I checked and found true

- **Byte-for-byte witness:** I ran `replay-witness.py` twice with Python 3.12.13 and the GND build installed from the CI pin `391db8de`. Both runs exited 0 and matched `close-witness.json` byte for byte.
- **Without GND:** the run fails loudly (exit 2, "No module named 'gnd'") instead of producing different JSON.
- **Exit 3 versus exit 2:**
  - `SelectionRequired` is caught before the general `ValueError` handler (`reach_upgrade.py:330-335`).
  - It is raised inside `prepare` against the disposable clone, so exit 3 writes nothing to the project.
  - `read_config(project)` at `reach_adopt.py:279` makes malformed `.devtools.toml` exit 2 before any selection is attempted.
  - `inspect`, `advice --json` and `enable` return the same `next_actions`.
- **Shipped copies:** the `plugins/dvt-milestone` copies of `reach_upgrade.py` and `reach_adopt.py` are byte-identical to `skills/`.
- **Tests:** `tests/test_reach_upgrade.py` gave 21 passed.
- **Repository:** my checks left it unchanged.

## What I could not check

- The full local suite, which the brief says is gated separately.
- Windows, Git clean/smudge filters, and the remote CI matrix.

While I worked, an untracked `.planning/milestones/reachability-upgrade/README.md` appeared. I didn't create it; presumably the author's session did, and I didn't review it.

VERDICT: APPROVE
