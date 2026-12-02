## PR #73 review, round 4: repair 4c62b4e..cf13c92

I'm reading the bytes the brief names: the hash of `.pr-73-r4/diff.patch` matches (`d47c2028…2cadd`), and HEAD is `cf13c92`.

### The question: when does takeover give upgrade advice?

`_prose_facts` adds "Verify v2 extraction evidence with GND 0.6.7 or later" (`skills/dev-handoff/scripts/handoff.py:1241-1250`) only when all of these hold:
1. `gnd extract` exited 0. A failed extract never gets the advice.
2. `gnd verify` exited non-zero.
3. The sidecar's `schema_version` compares equal to 2 in Python. This also matches the float `2.0`.
4. GND's stdout parses as JSON and has an `issues` list with an issue whose `rule_id` is `extraction:sidecar-invalid` and whose `path` is `schema_version`.

A sidecar that names a different document never gets that far: the script's own binding check at line 1225 rejects it before GND runs. Undecodable or non-JSON output on stdout also gives no advice.

### Findings

**F1 (hardening): an up-to-date receiver still gets upgrade advice for one kind of damaged sidecar.** The problem is at `skills/dev-handoff/scripts/handoff.py:1241`, and the same line in both plugin copies.
- **What is wrong:** `binding.get("schema_version") == 2` is true for the float `2.0`. GND 0.7.1 rejects any `schema_version` that is not an `int` (`type(version) is not int`). It reports that as `extraction:sidecar-invalid` at path `schema_version`, so the issue check passes too.
- **Observable consequence:** a receiver already on GND 0.7.1 is told to get "GND 0.6.7 or later" for a sidecar that no GND version accepts. This is the same kind of wrong advice as round 3's F1, which this repair was meant to fix.
- **Reproduction:** I ran it. Using the fixture from `test_verified_prose_in_a_fresh_clone`, I called `handoff._prose_facts` with GND 0.7.1 on PATH:
  - `schema_version: 2` returned `({'waived': [{'path': 'out 1/'}], 'running_job': []}, '')`.
  - `schema_version: 2.0` returned `({}, 'GND verify exited 3; the prose facts do not bind. Verify v2 extraction evidence with GND 0.6.7 or later')`.
- **Fix:** require `type(binding.get("schema_version")) is int`. Or compare the receiver's own `gnd --version` with 0.6.7, which would make the advice depend on the receiver's version rather than on the shape of the issue.

### Claim C1: "The fresh-clone test verifies both legacy and current extraction evidence"

**Partly met. It holds only on GND 0.6.7 or later.**
- I ran the test with GND 0.6.0, 0.6.7 and 0.7.1 on PATH. Each run had 2 passed.
- On GND older than 0.6.7, the v2 case returns early at `tests/test_handoff.py:1511-1514`. That run only checks the upgrade error; it does not verify v2 evidence. That is expected, but the claim doesn't hold on those versions. CI's pin is commit `391db8d` of gnd-public. I assumed that is 0.7.1 and did not check.
- The new assertion at line 1527 tests less than it seems:
  - For `schema_version` 1 it can never fail, because the advice is only built for v2.
  - Of the two overrides, `{"document": "other.md"}` is rejected at line 1225 before GND runs. Only `projection_sha256` reaches the repaired branch, and only on GND 0.6.7 or later.
  - No test covers the advice being given on new GND for a malformed version (F1), and the negative case is never checked on old GND.

### What I checked and found true

- The three `handoff.py` copies have the same diff, and the rebuilt plugins match the source.
- The component index line numbers (1311, 1502) match the 8 added lines.
- GND 0.6.0 rejects a valid v2 sidecar with `extraction:sidecar-invalid` at path `schema_version` (its model is `Literal[1]`). The advice appears, which is correct.
- GND 0.7.1 accepts a valid v2 sidecar, and gives no advice when the projection digest is corrupted.
- `json.loads` on bytes that aren't valid UTF-8 raises `UnicodeDecodeError`, which is a subclass of `ValueError`, so the code catches it.
- **Matchers I tried, for the brief's standing check:**
  - The `rule_id`/`path` check on GND's JSON report uses the parsed data, not a pattern over text, so that part is right.
  - `== 2` with the float `2.0` fails (F1).
  - `== 2` with `True` and with `"2"` gives no advice, which is correct.

### What I could not check

- GND 0.6.1 to 0.6.6 and 0.5.x, which aren't installed here. Round 3 says 0.6.6 behaves like 0.6.0.
- Which GND version CI's pinned commit is.

VERDICT: CHANGES_REQUESTED
