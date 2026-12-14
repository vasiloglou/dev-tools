# Review: phase 1 diff, round `phase-1-r1`

All eight SHA-256 values match the brief, and `git diff bf83a17f HEAD` hashes to the same value as `diff.patch`. The review was read-only: nothing in the repository was edited, staged or created.

The diff meets the spec and plan, and I found no blocking failure. C1 holds for the example and both readers. The part of C1 that says "the controls catch regression" is false for the page checks in case F (findings F1 to F3).

## 1. Findings

**F1 · hardening · `tests/test_dependency_exposure.py:259-263`: the link check misses broken links that are not written `href="…"`.**
- `check_links` reads HTML with `re.findall(r'href="([^"]+)"', text)`, although `PageReader` in `tests/test_disk_cleanup.py:1737` already parses the same page.
- Consequence: a broken link on the public page leaves G1 at exit 0, so the "broken-link control" of §8 F only covers one quoting style.
- Reproduce: in memory, replace `<a class="btn" href="phase.html">` with `<a class="btn" href='gone.html'>` or `<a class="btn" href = "gone.html">` and call `test_walkthrough_and_captures`. Both passed; they should fail. The double-quoted form failed with `AssertionError: gone.html`, as intended.
- The README check at line 267 has the same gap: an appended reference-style link `[more][ref]` with `[ref]: gone.md` passed.

**F2 · hardening · `tests/test_dependency_exposure.py:271-278`: the "text alternatives" assertion is satisfied by the hidden diagram itself.**
- The token check uses `itertext()` over the whole `<details>`, which includes the `aria-hidden="true"` `.route` diagrams. The only other check is that the substrings `<figure` and `<figcaption` occur.
- Consequence: a reader using assistive technology can lose the explanation of both imports while G1 still exits 0. Spec §8 F asks the test to assert text alternatives.
- Reproduce: remove both paragraphs under the diagrams (`docs/dependency-exposure.html:98` and `:103`) in memory. The test passed; it should fail. Emptying the first `<figcaption>` also passed.

**F3 · hardening · `tests/test_dependency_exposure.py:279-288`: what the page says about each run, beyond stdout, is unbound.**
- The test compares stdout and hardcodes the expected return code, but never reads the frame's exit label or title. The README table of exits is not compared with `expected.json` either.
- Consequence: the page or README can state an outcome no command produces, with G1 at exit 0. The standing rule "Captures on the site are real output" is only partly enforced.
- Reproduce, each in memory, each passed and should fail:
  - `<em class="bad">exit 1</em>` changed to `exit 0`.
  - `Original · Refused` changed to `Original · Accepted`.
  - "Line 1 of `translate.py`" changed to "Line 9".
  - README row `base | None | 0 | 0` changed to `1 | 0`.

**F4 · hardening · `examples/dependency-exposure/round_trip.py:59-64,78`: an I/O failure exits with the refusal code.**
- `main` rightly lets other errors propagate, but an uncaught exception ends the process with status 1, the same status the README documents as "lists unrecognized fields".
- Consequence: someone following the README's exit table by `$?` reads a failed run as a schema refusal. Spec §6 B says I/O failures must never look like a schema demonstration; the test at lines 217-223 only checks the in-process raise, not the process status.
- Reproduce: run `notice repaired` (documented exit 0) with `pathlib.Path.write_text` patched to raise `OSError(28)`. It printed a traceback and exited 1.
- The same happens on the stock macOS `python3` (3.9.6): `/usr/bin/python3 round_trip.py notice repaired` gives `TypeError … GenericAlias | NoneType` and exit 1. The README does state 3.11 or newer.

**F5 · style · `tests/test_dependency_exposure.py:257,262-263,267,271`: matchers fitted to the committed page.** These fail on legal edits rather than passing wrongly, so the only consequence is a future red G1 with a misleading error.

| Legal input | Result |
|---|---|
| `href="adopt.html#from-gsd"` | `AssertionError` (fragment treated as a file name) |
| `href="https://docs.python.org/3/library/json.html"` | `AssertionError` (external link resolved under `docs/`) |
| `href="https://github.com/vasiloglou/dev-tools/issues"` | `AssertionError` |
| `<br>` or `&nbsp;` inside `<details>` | `ParseError` from `ElementTree.fromstring` |
| `<details open>` | `ParseError`, not the intended `"open" not in attrib` assertion |
| README link `[x](round_trip.py "the script")` | `AssertionError` |
| `<main class="…">` in `index.html` | Read only: `split("<main>")[1]` would raise `IndexError` |

**F6 · style · `docs/index.html:88`: the shortened-command note now covers only the index.**
- The sentence went from "the terminal frames on this site" to "the terminal frames below".
- `adopt.html`, `components.html`, `handoff.html` and `phase.html` still show `phase-tool`, `components`, `handoff` and `devtools-sync` in their frames, and no other page explains the shortening.
- Read only; no test depends on the sentence.

## 2. Checked and found true

- **Gates.** G1 exited 0 (17 passed), and G2, G3 and G4 exited 0, on Python 3.11.15. `check.py --range origin/main..HEAD` exited 0. Both commits carry `Coded-By`.
- **Example (E1b).** All ten scenario and reader pairs give the exits in `expected.json`. A missing argument and `NOTICE` in upper case exit 2.
- **`read_config`.** It checks extra keys first, in sorted order, then the limit, then the optional fields.
  - Inputs tried: whitespace-only notice (accepted), duplicate `limit` key, UTF-8 BOM, invalid UTF-8, `NaN`, `1e2`, a 26-digit integer (accepted), reordered keys with odd whitespace, `Limit`, a list as policy, a bare string, an empty file.
  - Every rejection is a `ValueError`. An absent file raises `FileNotFoundError`, which is not caught.
  - No key-specific branch exists outside the two schema sets.
- **Readers (E1a).** `phase_tool.py` is byte-identical in `plugins/dvtp`, `plugins/dvtm` and `skills/phase/process-phase`. The test runs it from an isolated copy of each plugin and from a synced project that is then renamed.
- **Controls that do work.** The trailing-slash control genuinely loses the read witness, because `overlap` treats `src/books/stops` as a file. The manifest refuses extra, altered and missing files and a later answer in `before/`. An altered capture, a double-quoted broken link and a broken inline README link each fail the test.
- **Page against fixtures.** The import lines, the plan numbers and "5 of 5" agree with the snapshots. Every class and variable the page uses exists in `assets/style.css`, and `.two` stacks at 900 px. The navigation block is unchanged, the index links from inside `<main>`, there are no remote assets, and I saw no private names.
- **Consumers.** I found no test or script that pins the changed index sentence. The only other test that scans `docs/*.html` is the navigation test, which G2 covers.

## 3. Could not check

- **Browser behaviour (M1).** I ran no browser. `notes/phase-1/layout.md`, `layout.json` and two screenshots appeared untracked during this review; they are not in the brief's bytes. The screenshots show stacking at 375 px, side-by-side frames at 1280 px and no clipping. Keyboard toggling is the driver's observation, not mine.
- **Full suite and `ci_local.sh parity`.** Not run; the spec defers them to close.
- **Rendering on GitHub and Pages.** The "Try all five cases" link points at `tree/main/examples/dependency-exposure`, which exists only after merge.
- **Mutants of `round_trip.py`.** Not run, because that needs a modified copy of the tree. By reading, dropping `sorted` would escape the tests on a fraction of runs, since the order check depends on set iteration order.

VERDICT: APPROVE
