**Read this first: the working tree no longer matches the bytes this brief names.** I had only file-reading tools, so I couldn't run `shasum`. The contents differ anyway:

- `tests/test_phase_rehearsal.py` has 262 lines and two tests the diff lacks: `test_independent_and_concurrent_rehearsals_preserve_all_covered_modes` and `test_current_digest_and_mode_must_belong_to_one_receipt_including_old_files`. The diff's version has 214 lines.
- `skills/phase/process-phase/scripts/phase_tool.py:2477` writes receipts named `{key}-{uuid}.json`. The diff's code at `diff.patch:4275,4302` writes one receipt per key.

Someone is editing during the review. I reviewed `diff.patch` (f141774) as the work under review, and line numbers below point into it unless marked as the working tree.

## 1. Findings

**F1: hardening. Without GND, the new trial checks are skipped and nothing says so.** `diff.patch:4108-4115` (working tree `phase_tool.py:1920-1927`).
- **What's wrong:** for `prove_format: 2`, `check_prove` only calls the judge when one of these holds: GND is installed, a paid entry point is declared, a paid trial exists, or the home or log is missing. In every other case the trial rules are never evaluated.
- **What you'd see:** on a machine without GND, `check --prove 04` exits 0 for a method row whose `Trial id` is `EXP-999-none` (not registered), names a dropped trial, or names an evidence folder outside the home. On a machine with GND it exits 1. No note or warning appears. P4.6 and P4.11 therefore don't hold without GND. `trials.md` still tells adopters that "`check --prove 04` checks the method record against registration and close evidence."
- **Reproduce (read, not run):** use the `project` fixture in `tests/test_phase_trials.py`. Call `register(run, plain=True)`, then `method(repo, "EXP-999-none", "trials/04")`, then `run("check", "--prove", "04", plain=True)`. It returns 0.
- **Expected:** exit 0 is fine (P4.19), but with a note saying the trial rules were not judged.

**F2: blocking. Method-record cells are compared as literal text, so Markdown formatting breaks them.** `diff.patch:3952-3960` (`trial_facts`).
- **What's wrong:** `markdown_tables` only strips whitespace from each cell. The evidence and trial-id cells are then used as written.
- **Input the fixtures lack:** a legal row such as `` … | `trials/04/EXP-001-trial` | `EXP-001-trial` | `` (code spans, which the PROVE template itself uses for assets).
- **What you'd see (read, not run):** `method_inside_home` is never added and the binding names `` `EXP-001-trial` ``. `method_trial_registered`, `method_held_trial` and `method_evidence_in_home` all fail, so `check --prove` exits 1 on a valid trial.
- **Expected:** exit 0.

**F3: hardening. Committed overrides are ignored when the project root is a subfolder of the Git repository.** `diff.patch:4228`.
- **What's wrong:** the code runs `git show "HEAD:" + rel(pl.root, path)`. Git reads `HEAD:<path>` relative to the repository's top folder, not the working directory. `find_root` does allow `.planning/` to sit in a subfolder.
- **What you'd see:** a committed, scoped override is skipped and the launch is refused with `rehearsal_receipt`.
- **Fix:** use `HEAD:./<path>`.
- **Reproduce (read, not run):** take the override test with the project placed in `repo/sub/`.

**F4: hardening. The code digest doesn't match what Git considers changed.** `diff.patch:4198`, `4214`.
- **Permission bits:** the digest hashes `st_mode & 0o111`, but Git only tracks the owner's execute bit. A launcher at `0700` and one at `0755` are both mode 100755 with a clean `git status`, yet their digests differ. A receipt recorded under umask 022 is refused under umask 077 with "Rehearse the current contents of the declared paths."
- **Ignored files:** `--exclude-standard` skips gitignored files, so an ignored config file inside a declared folder can change without invalidating the receipt.

**F5: completeness (in the diff; the working tree seems to have changed this). Recording a second mode silently cancels the first.** `diff.patch:4271,4275,4302`.
- **What's wrong:** the receipt key is `sha256([entry, request])` and the file is replaced on each record.
- **What you'd see:** `record --mode start`, then `record --mode resume` with the same request, leaves only `resume` covered. `check --mode start` then exits 1 (`rehearsal_mode`).

**F6: hardening. An unbalanced quote in a registered rerun command crashes `rehearsal --record`.** `diff.patch:4289`.
- **What's wrong:** `trial --new` accepts any text as `--rerun`, for example `python3 -c 'x`. Later, `shlex.split` raises `ValueError` on it, which nothing catches.
- **What you'd see:** an `INTERNAL` error envelope saying "report this as a phase_tool bug", instead of `REHEARSAL_TRIAL`.

**F7: completeness. The phase page capture isn't the command's real output.** `docs/phase.html` (`diff.patch:561-562`).
- **What's wrong:** for `rehearsal --record`, `render_md` (`phase_tool.py:2798-2815`) prints a `phase_tool.rehearsal: ok` line followed by every receipt field (phase, entry, request, step, assets, modes, trial, trial_home, version, digest). The capture shows only the `receipt:` line.
- **Why it matters:** `docs/index.html` says the output on the site is untouched. The project's standing rule requires real CLI output for site captures.

**F8: hardening. How the phase tool finds GND differs from how `rules_check.py` finds it.** `diff.patch:3774-3802`, `4025`.
- **Different lookups:** `phase_tool.py` uses `shutil.which("gnd")` everywhere, while `rules_check.py` honours `gnd_command` (its own comment documents `uvx --from … gnd`). A project set up that way, with no `gnd` on PATH, gets plain-folder trials and skipped judgments (F1), even though `rules_check` works.
- **Separate Python lookup:** `answered_experiment` looks for `python` next to the resolved `gnd` binary. If `gnd` is a wrapper script (Homebrew or asdf), it falls back to `sys.executable`, which can't import `gnd.exp.conclusions`. Every kept native trial then fails with `EXPERIMENT_DATA` (exit 2).
- **Coupling:** it also relies on GND's internal module, not its public report.

**F9: completeness. A native close can record no result.** `diff.patch:4063-4065`.
- **What you'd see:** `trial --close` on a native trial without `--result` exits 0 and writes no result.
- **Why it matters:** P4.10 and the spec's CLI section say close records a result.

**F10: completeness. A plain-folder trial's close digest can never catch a change.** `diff.patch:3936-3944`, `4070`.
- **What's wrong:** for a plain folder, `sha256` is the hash of the result text stored in the same row, so `closed_trial_digest` always holds. The folder's own files are never hashed.
- **What you'd see:** editing or deleting the evidence in a closed, kept plain trial still gives `check --prove` exit 0. The fallback doesn't tell adopters this.

**F11: style.** Rule examples use branch names like `trial/04/EXP-001`. The only branch shape the code accepts is `trial/NN/NNN` (`is_trial_branch`). There's no runtime effect.

**F12: style.** Two smaller points:
- The pointer check `"trial --new" in text` passes on any mention of the phrase (it is advisory only).
- `trial_writer` leaves an untracked `.trials.lock` in the trial home, which `git status` reports.

## 2. What I checked and found true
- **Errors and exit codes:**
  - `ToolError` defaults to exit 1, so the probe's expected refusal code of 1 matches `PROBE_REFUSAL`.
  - Unknown exceptions become `INTERNAL` with exit 1.
  - `rules_check` exits 2 when GND is missing, and the phase tool passes that on as `TRIAL_JUDGE` exit 2, so a project that opted in still stops with exit 2 (P4.17).
- **Paths:** `find_root` resolves the root, so the `resolve() != path` symlink guards don't misfire on `/tmp` on macOS.
- **Verify gate:** probe problems block the transition into Verify and can't be waived with `--override`. A plain `check` starts no probe. A mode added to the settings, or a changed probe argv, leaves that mode without a pass.
- **Spend rules:** a launch before Verify needs a known decision. The asset minimum is compared against the currently declared minimum. An override is used only when no receipt exists, and only if it is committed, unmodified and scoped to entry, phase, mode, request and files.
- **Trial log:** registration and close hold a lock and write through an atomic replace. Pipes, backticks and line breaks round-trip (`ensure_ascii`, as in the test).
- **Checkout and branches:** by default, registration leaves the checkout and branch list unchanged. `--branch` requires the current phase and an existing phase branch.
- **Interrupted runs:** an interrupted registration leaves a folder that the next `trial --new` and `status` report as an orphan. Native close records nothing when `gnd exp close` fails, and exit codes 3 and 14 map to exit 1.
- **Legacy `prove.md`:** files without a format line keep the hard-coded 11-column header, and are refused when CONTEXT names a home (P4.7).
- **Matchers tried:**
  - Fine (each states the full grammar of a flat token):
    - `TRIAL_ID`. Note that `\d` would also accept Unicode digits, which is contrived (style).
    - `is_trial_branch`.
    - The name regex in `validate_paid_entries`.
  - Fine (each is a real parser or an existing helper):
    - `shlex.split`.
    - `parse_frontmatter`, `DEC_ROW` and `markdown_tables`. Inherited limit: `prove_format: 2  # v2` would read as a wrong version.
  - The method-row cells break (F2).
  - The pointer substring is style only (F12).

## 3. What I could not check
- **No shell in this session:** I couldn't run `shasum`, the test suite, the CI gates, `rules_check test --trials`, or GND. Every reproduction above comes from reading the code, not running it.
- **GND's own behaviour:** I couldn't confirm what `gnd exp list` and `gnd exp close` actually output or change, including the `close_exit` and `path` fields.
- **The working-tree changes:** the files changed after f141774 haven't been reviewed.

VERDICT: CHANGES_REQUESTED
