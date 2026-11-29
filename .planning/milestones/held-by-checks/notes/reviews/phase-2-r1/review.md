I couldn't do two things the brief asks for, so they come first. I had no shell in this session, only file read and search tools. So I **could not compute any SHA-256**, and I can't confirm these are the bytes the brief names. I also **ran nothing**: every finding below comes from reading the source, and each reproduction is what I expect to happen, not something I saw. The files I needed were all present, and the copies under `plugins/` that the brief gives identical hashes for have the same content as their `skills/` sources.

## 1. Findings

**F1 · blocking: a filename that isn't valid UTF-8 crashes `write`, `check`, text-mode `takeover`, `ignored` and `carry`.** `skills/dev-handoff/scripts/handoff.py:183-186`, `:949`, `:1303`, `:1338`, `:1440`, `:561`, `:447`
- **What's wrong:** `_git_fields` now turns such bytes into stand-in characters ("surrogates") that can't be written as UTF-8. The note is escaped correctly (`_CONTROL` covers surrogates). But the same strings reach text-mode stdout unescaped:
  - the `handoff/ignored` finding's detail, which joins the first 8 ignored paths;
  - `missing ignored path:` in takeover;
  - `_render_ignored` and `_render_carry`;
  - the text-mode pipes to `git check-ignore` (in `_recheck`) and to `rsync`.
- **What someone would see:** in a UTF-8 locale (GitHub's Linux runners, the podman image), stdout rejects these characters and the command dies with a `UnicodeEncodeError` traceback, exit 1. That breaks spec F6 ("public write exits 0") and P2.7 (takeover exits 0 in plain CLI output, not only JSON).
- **Test impact:** `tests/test_handoff.py::test_filesystem_names_survive_git_and_the_writer` creates `nonutf8-\xff.dat`. Sorted by path, it is third among the 11 equal-size `.dat` files, so it lands in the printed detail. The test should fail on Linux. It passes on macOS only because APFS refuses the name, so the test drops it (`raw = None`).
- **To reproduce (expected, not run):** on Linux, `LANG=C.UTF-8`, in a repo that ignores `*.dat`, run `touch $'nonutf8-\xff.dat'`, then `python3 handoff.py write --base main`.
- **Fix:** pass printed and piped text through `_one_line` or an equivalent escape. Alternatively, pipe NUL-separated bytes and write stdout with `errors="backslashreplace"`.

**F2 · completeness: verified prose waivers and running jobs are thrown away whenever the rules checker didn't run.** `handoff.py:1272-1278`
- **What's wrong:** `waived_ignored` and `running_jobs` are only filled `if not rules_error`. A verified extraction (GND present, sidecar bound, verify exited 0) is discarded when:
  - `rules_script` is `""`;
  - the components skill isn't installed;
  - the checker reports `unclear`.
- **Why it matters:** spec section 5 and the receiver-JSON row make waivers and jobs depend only on "bound and accepted facts". Running jobs have nothing to do with the rules.
- **What someone would see:** `running_jobs: []` for a note whose verified "Outside git" section names a running job. The test at `test_handoff.py:3229-3231` (`absent["waived_ignored"] == []`) fixes this coupling in place rather than catching it.

**F3 · completeness: the spec F3 gate isn't wired in, and its passing path is never exercised.**
- **Not run by CI:** `rules_check.py test --handoff --require` appears in neither `.github/workflows/gates.yml` nor `devtools/ci_local.sh`.
- **Only failure paths tested:** the only tests (`test_handoff.py:3235-3244`) cover a missing GND and report version 999. Nothing asserts exit 0 against real GND with both verdicts for each of the three IDs.
- **Install case untested:** the "no-phase-tool installation" case from spec F3 has no test.
- **Negation untested:** the `negate` clause of `folder_count_matches` (`skills/components/references/handoff-rules.json:157-164`) has no example where a waiver suppresses the count rule, though P2.12 names negation explicitly.
- **What someone would see:** a GND change that breaks these rules still passes CI.

**F4 · completeness: a bad line-ending setting is never named, as spec F2 requires.** `handoff.py:836-849`, `:1063-1066`
- **What's wrong:** `_handoff_attributes` only appends lines that are missing. It never checks the effective attributes (for example with `git check-attr`). A later line in the user's `.gitattributes`, or `.git/info/attributes` (which takes precedence), can still change the bytes, and nothing names the setting responsible. The reader explains nothing either:
  - **CRLF note:** every line ends `-->\r`, the `line.endswith(" -->")` test fails, and the report says "the note needs one bound inventory; run handoff.py write on the leaving checkout".
  - **Converted companion:** only "inventory digest differs" is reported.
- **Input (expected, not run):** convert a valid note to CRLF, then run `takeover`. It returns that "needs one bound inventory" message. It should name CRLF or the attribute.
- **Related:** if `.gitattributes` is a directory, `path.open("ab")` raises an uncaught `IsADirectoryError`, a traceback.

**F5 · hardening: an old-format note is misclassified as new by a substring test.** `handoff.py:1259`
- **What's wrong:** `cut = None if META_PREFIX in snap else _CUT.search(snap)` checks for the marker anywhere in the snapshot, not for a metadata line.
- **Input:** a note from the 0.1.9 writer with more than 25 ignored paths (`- and 3 smaller paths (…)`), plus an uncommitted file literally named `<!-- handoff-inventory: x`. The old writer prints that name as a dirty-file bullet with nothing escaped.
- **Result (traced, not run):** `unlisted_ignored` is `null`. It should be `3`, per D11/D12 ("Legacy notes supply a remaining count only when explicitly stated"). Readiness is withheld either way.
- **Fix:** decide by the metadata lines `read_inventory` already parses, not by a substring.

**F6 · hardening: a failing git command now crashes with a traceback instead of reporting.** `handoff.py:183-186`
- **What's wrong:** `_git_fields` uses `check=True`, and `snapshot`, `ignored_inventory` and `_tracked` all use it. The `CalledProcessError` is uncaught. `_git` used to return `""`.
- **What someone would see:** if git refuses a checkout ("dubious ownership", a broken `.git`), `check`, `write`, local `pull --from-checkout` and `carry` die with a traceback, exit 1. The documented contract is exit 2 with an explanation for a command that cannot run.

**F7 · minor: notes and inventories become owner-only (mode 0600).** `handoff.py:824-833`
- **What's wrong:** `NamedTemporaryFile` creates the file 0600, and `os.replace` keeps that mode. After `write`, the note and its inventory are `-rw-------`; before, the note was 0644 under the umask.
- **What someone would see:** other users on a shared machine can no longer read the note. Git doesn't notice, because it records only the executable bit.

**F8 · minor: missing key files get a rule finding that says to copy them.**
- **What's wrong:** `listed_present_or_waived` binds every `listed` row, including `kind: "key"`. A key file deliberately left behind therefore produces "Copy the listed path or document its waiver." That contradicts the key policy ("copy by hand if needed", not blocking).
- **Doubled finding:** a missing listed folder also fires both `listed_present_or_waived` and `folder_count_matches`.

**F9 · style:**
- `rules_check.py` `judge()` now accepts schema version 17 for every diagnosed call, component rules included, as an unexplained literal next to `DIAGNOSED = 16`.
- `examples/rules-check.yml:20-21` still says "0.3.1 is the one last tried" above the v0.5.2 pin.
- For an old-format note, takeover prints "the note has no snapshot head", which isn't true: the note has a head that just isn't read.
- The `rules_script` setting only accepts the default path or `""`, so it is in effect an on/off switch (this is documented).

## 2. What I checked and found true

- **Inventory reader:** `read_inventory` checks the whole file before returning any row:
  - exactly one metadata line;
  - the companion's name is derived from the note's path, never taken from the rendered text;
  - symlinks are refused, and the head is a hex token (a regular expression is the right tool for that);
  - the SHA-256 is checked before parsing;
  - the header must equal exactly what the writer emits;
  - each path's percent-encoding must be canonical (`wire == quote_from_bytes(fsencode(rel))`);
  - duplicates and unsafe parts are refused, the kind must be one of the three, and a bool doesn't pass as a count;
  - deep nesting (`RecursionError`) and wrong types are caught.
- **Metadata line:** it can't be forged from a path. Every path line starts with `- `, `json.dumps(ensure_ascii=True)` leaves no control characters, and note basenames are limited to `[\w.-]`.
- **Readiness:** a bad inventory always withholds it (`not problem`), even with an explicit old count of 0.
- **Prose binding:** `_prose_facts` binds `document`, `document_sha256` and `population` to this note before trusting GND. It verifies copies in a temporary directory, runs GND with an argument list (no shell) and a timeout, and checks the role types. Waivers are matched against the decoded literal path, so `out 1/` and `out%201/` stay distinct (spec F5).
- **Rules checker call:** it runs via `sys.executable -I`, is limited to the installed sibling script, and the note can't choose any executable.
- **Matchers I tried by tracing inputs:**
  - `META_PREFIX` startswith/endswith: an LF note works, a CRLF note fails (F4);
  - `META_PREFIX in snap`: breaks on a dirty filename containing the marker (F5);
  - the `head` regex `[0-9a-f]{4,64}`: a short hash, a full hash and an empty head all behave correctly;
  - `quote_from_bytes` canonical round trip: `%`, space and `\xff` all round-trip;
  - `_handoff_attributes` `splitlines`: a line with two spaces or a CRLF line is at worst appended again, harmless;
  - `_inside`: `a//b`, `./` and `..` are all rejected.
- **Compatibility:** the 0.1.9 reader is loaded from the `plugins-v0.1.9` git object and run on 3- and 30-entry notes. The old cut line and `ignored-rest` line are still written.
- **Python 3.9:** the constructs used (`is_relative_to`, `removeprefix`, `unlink(missing_ok=)`) all exist in 3.9.
- **GND pin:** the same pin is in `gates.yml`, `ci_local.sh` and `examples/rules-check.yml`, and `test_ci_local.py` checks the first two match.

## 3. What I could not check, and why

- **SHA-256 of every listed file, and any test, gate or corpus run:** no shell was available.
- **F1 on Linux:** reasoned from Python's rules for encoding stdout, not observed.
- **The GND 0.5.2 contract:** I didn't read GND's source. That covers its sidecar keys, verify's resolution rules, report schema 16 or 17, and what `--guarded-diagnostics` reports under 0.5.2.
- **Spec coverage I found no test for:** the "two installation roots" assertion (spec F1), a Python 3.9 receiver run (P2.8), and the section 9 scratch clone with 30 missing paths.

VERDICT: CHANGES_REQUESTED
