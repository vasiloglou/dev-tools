# Review brief: the milestone close

You are an independent reviewer, working in a different tool from the one that produced
this work. Nothing here asks you to agree with it. Answer from the files themselves, not
from any summary of them, including this brief's.

## The question

Perform the separate milestone close review. Check all plan obligations, question sweep and the integrated 0.7.4 pin against records, residuals and evidence. This is owner-authorized Gemini evidence only with explicit usage waiver for phases 2 and 3. No native completion, release or merge claim. Report concrete findings with IDs or no findings. Confirm END marker. Focus on closure, not an additional phase diff review.
{
  "milestone": "structured-prove-parsing",
  "kind": "owner-authorized evidence only",
  "native_attestation": false,
  "candidate": "9e78fc7512db540da17c39caca233e0a20601024",
  "base": "32954655d9a0dacd3e13ebe0c8e947e0b3826e94",
  "plan_sha256": "39ece888c937e9a3ed93caf806715a8c1947a8422f186dd9e2f8e75f1b495b6b",
  "files": {
    ".planning/milestones/structured-prove-parsing/notes/structured-prove-parsing-plan.md": "39ece888c937e9a3ed93caf806715a8c1947a8422f186dd9e2f8e75f1b495b6b",
    ".planning/milestones/structured-prove-parsing/001-plan.md": "237c276ea65397e5d31042efb5b948904a85371367020ed9bd9db636a894ac0e",
    ".planning/milestones/structured-prove-parsing/002-review-ruling.md": "79f6bf7479052bb1e86f3cb3f5618d828ffaa7ad9f866b298cb150fefeaf278e",
    ".planning/milestones/structured-prove-parsing/003-phase-1.md": "91a92d9fe3e0005f62197dc794e48e44883a0040f94b8e9a67da61d89a69d9df",
    ".planning/milestones/structured-prove-parsing/004-phase-2.md": "b6a2b7bf9f927bd265ece33a72cb491bd65ff993a2ce3ceed1de4ea72931a713",
    ".planning/milestones/structured-prove-parsing/005-phase-3.md": "594ce87715d6cda7b2265b4192b35f1202abccf53768234e285179b4612a777b",
    ".planning/milestones/structured-prove-parsing/notes/reviews/phase-1-r1/FINDINGS.md": "c11f8450c5578caccbee75a410b79a0c92ba70dd4ef9dafe20a87ad70577a1ab",
    ".planning/milestones/structured-prove-parsing/notes/reviews/phase-1-r2/FINDINGS.md": "c324f6d4582eca68a3c0f059e33b90390ec015470bbae1876afea9a78ce6ee08",
    ".planning/milestones/structured-prove-parsing/notes/reviews/phase-2-r1/FINDINGS.md": "a3716ad8c3aba893bfa00991e95db5be1f3c810c3f9dfc05f2dbacad16e3893d",
    ".planning/milestones/structured-prove-parsing/notes/reviews/phase-2-r2/FINDINGS.md": "9d1240c230089aa3e99d48deebf2df892eb0648aa57f4dbb12e3a7fda91a7d11",
    ".planning/milestones/structured-prove-parsing/notes/reviews/phase-3-r1/FINDINGS.md": "0d2f4de4483179429864644ddfd411e5d1d9d699a9d841d86861f15c95a2e4cb",
    ".planning/milestones/structured-prove-parsing/notes/reviews/phase-3-r2/FINDINGS.md": "423424a9d7bcaa5830dc58a11cfa06321e2b0e7272f06516253d20aff7eddb3f",
    ".planning/milestones/structured-prove-parsing/notes/reviews/plan-r1/FINDINGS.md": "d20ffecfd06a879413fa57b7283cbe8936c5ca00e6a3ee516e1721b3df66a4ec",
    ".planning/milestones/structured-prove-parsing/notes/reviews/plan-r2/FINDINGS.md": "9b3c7d388ebceef569cb5a03f32327eac4dbb896748e56862664b0b052141be4"
  },
  "gates": [
    {
      "command": "uv run --no-project --python 3.11 python devtools/build_plugins.py --check",
      "exit": 0,
      "output": "No generated differences."
    },
    {
      "command": "bash devtools/ci_local.sh parity",
      "exit": 0,
      "output": "plugin parity: 8 solo, 12 dual, 196 paths, 56 executable pairs, 0 skipped, sha256=7298e86b2b8b16b93059036ac81eaddebf21b752380fbe7baba9f27908a2bd79"
    },
    {
      "command": "uv run --no-project --python 3.11 python plugins/dvtm/skills/components/scripts/components_index.py --check --strict",
      "exit": 0,
      "output": "No index differences."
    },
    {
      "command": "uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_phase_trials.py -k prove_parser_contract -q",
      "exit": 0,
      "output": "6 passed, 395 deselected in 2.54s"
    },
    {
      "command": "uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_phase_trials.py tests/test_phase_trial_rules.py -q",
      "exit": 0,
      "output": "407 passed in 76.63s"
    },
    {
      "command": "uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_tools.py::test_wave_accept_alternate_review_receipt_override_and_replay -q",
      "exit": 0,
      "output": "1 passed in 26.66s"
    },
    {
      "command": "uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_tools.py::test_mvp_roadmap_inherited_link tests/test_tools.py::test_mvp_roadmap_snapshot_links_and_legacy_layout -q",
      "exit": 0,
      "output": "4 passed in 13.87s"
    },
    {
      "command": "uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_sync.py::test_parity_upgrade_sync tests/test_tools.py::test_pre_trial_sync_upgrades_and_runs_a_plain_trial_without_gnd -q",
      "exit": 0,
      "output": "14 passed in 86.98s"
    },
    {
      "command": "uv run --no-project --python 3.14 --with pytest python -m pytest tests/test_tools.py::test_phase_numbers_above_99_work_like_any_other tests/test_tools.py::test_plain_pytest_leaves_out_phases_that_are_not_complete tests/test_workflow_routing_rehearsal.py::test_fresh_native_file_provenance -q --tb=short",
      "exit": 0,
      "output": "17 passed in 7.52s"
    },
    {
      "command": "uv run --no-project --python 3.11 python devtools/build_plugins.py --check --parity-base \"$(git merge-base origin/main HEAD)\"",
      "exit": 0,
      "output": "No merge-base export regression."
    },
    {
      "command": "uv run --no-project --python 3.11 python plugins/dvtm/skills/components/scripts/components_index.py changed --base origin/main --strict",
      "exit": 0,
      "output": "312 file(s) differ, 0 to fix, 0 warnings, 0 to reread"
    },
    {
      "command": "uv run --no-project --python 3.11 python skills/commit-checks/scripts/check.py --range origin/main..HEAD",
      "exit": 0,
      "output": "86 commits, cumulative reach 25 obligations and 0 missing."
    }
  ],
  "platform": {
    "command": "devtools/ci_local.sh",
    "candidate": "6eca41abce39811c43b8415accd0012f3e605fa5",
    "exit": 1,
    "environment": "macOS Python 3.14, eight pytest workers, pinned GND 0.7.4. No Linux container runtime.",
    "output": "4 failed, 6426 passed, 4 skipped, 166 warnings in 3832.82s",
    "diagnosis": "Two inner pytest summaries omitted deselections with inherited parallel options. Two routing fixture subprocesses returned 127 without rg. Three filesystem skips and one opt-in live node.",
    "replay": "Clean environment with rg on PATH on the same full-suite clone and again on the integrated revision. 17 passed on each. No single green full-suite exit claimed."
  },
  "reviews": "Gemini 4 Neon High via agy. Earlier rounds cover pinned revisions only. Status exited 1 for both plan and all six phase rounds against the integrated candidate. See original ledgers. No native attestation. Owner waived usage gates after phase 1.",
  "integration": "Main brought in GND 0.7.4 and the roadmap snapshot fix after record 005. The older lending example rejected the new provenance. The example and fixture now follow the tested pin. Both offline clients reproduced inadequate measurement. The later integration kept the same Prove reader and repeated WAVE, snapshot, focused, direct matrix, sync, export and parity checks. Proposed version 0.2.45.",
  "sweep": {
    "Can formatting suppress a required check?": {
      "answer": "Not in the approved grammar and tested corpus. Quoted keys select controls. Malformed selectors or visible ambiguities refuse required evidence. Fences, comments and indented examples cannot establish a visible method. See 003 and 004 and the hidden-method and nesting regressions."
    },
    "Which parser paths are free of regular expressions?": {
      "answer": "The Prove settings, pins, visible Markdown, method and goal selection, literal cells, verdicts, decision IDs and register rows, branch counters, prior phases, hashes, reductions and lending identifier reader use explicit syntax. See 005 and test_prove_parser_contract. General planning, command plumbing and library internals are outside this scope."
    },
    "Verify failures and compatibility against the phase corpus. Track the two plan questions through close.": {
      "answer": "003–005 record red baselines, public command results and repairs. The integrated revision repeated 407 focused cases and the 40-case matrix on four generated layouts."
    },
    "Carry forward whether a future released verifier can accept the actual approved reviewer. This milestone does not change the verifier.": {
      "deferred": "Evaluate supported substitute receipts separately. No native attestation is implied.",
      "owner": "owner",
      "target": "Future released milestone verifier policy review"
    },
    "Can formatting hide a method from standalone challenge checks or facts? C2 owns the visible-method matrix. Which delegated validators still use regular expressions? C3 owns the final inventory.": {
      "answer": "The C2 matrix in 004 selects only visible methods through both commands. C3 removed the remaining Prove-specific direct and delegated validators using regex and tested the audit with mutations. See 005 for explicit audit limits."
    },
    "Can the installed probes detect a changed numeric score and an omitted advisory inheritance result independently?": {
      "answer": "Yes. Each mutation was accepted on the baseline by both providers and rejected on the integrated probes. See 005 and test_parity_prove_numeric_and_advisory."
    }
  }
}
diff --git a/devtools/ci_local.sh b/devtools/ci_local.sh
index e7770447..693011c9 100755
--- a/devtools/ci_local.sh
+++ b/devtools/ci_local.sh
@@ -17,7 +17,7 @@
 # Keep the gate commands below in step with gates.yml; tests/test_ci_local.py checks it.
 set -uo pipefail
 
-GND_PIN='get-nick-done[synth] @ git+https://github.com/vasiloglou/gnd-public@391db8dea8f0fd488d1e07fce7fae34d3579bb52'
+GND_PIN='get-nick-done[synth] @ git+https://github.com/vasiloglou/gnd-public@a3d23770ee9cff395b18614345e26040d0ffb7bf'
 GATES='set -e
 python3 devtools/build_plugins.py --check
 bash devtools/ci_local.sh parity
@@ -40,8 +40,8 @@ from pathlib import Path
 import sys
 
 for name, expected in {
-    "devtools/plugin_parity.py": "8f4686c7e039697139ddda011b3c9ffbcc0a782b1e8621cae456810a711f8dd1",
-    "tests/fixtures/plugin-parity/cells.json": "f0c1ca758ebee3fe69d62f67103f9720e678d2a8570470628bdea8e9d9edebe5",
+    "devtools/plugin_parity.py": "db3c654fa6e1e3a61faf5e3ca6749ffc774e913b4f58b5549d1184e01c5d04d5",
+    "tests/fixtures/plugin-parity/cells.json": "638cb6287eaad0078cca7529f48b8263b9ba31f6f2f89bf126628bdc52a82756",
 }.items():
     path = Path(name)
     if path.is_symlink() or not path.is_file() or sha256(path.read_bytes()).hexdigest() != expected:
diff --git a/devtools/plugin_parity.py b/devtools/plugin_parity.py
index 3bee2661..a53cfbfc 100644
--- a/devtools/plugin_parity.py
+++ b/devtools/plugin_parity.py
@@ -88,10 +88,10 @@ def preview(provider, workflow, harness, *, both=False) -> int:
 
 CASES = "tests/fixtures/plugin-parity/cells.json"
 WORKFLOW = ".github/workflows/gates.yml"
-WORKFLOW_SHA256 = "cce6ccd1867da03846d2e404556d8362f88706ec157835e5afa7d846f26a926b"
+WORKFLOW_SHA256 = "5ed776a390f4a7bc6b879a65f03afc829ec1cda114eae4b6b0b293c705d95841"
 # The independent case review includes owner assignments, both controls,
 # applicability, static content and the observed answers for every probe.
-CASE_SHA256 = "f0c1ca758ebee3fe69d62f67103f9720e678d2a8570470628bdea8e9d9edebe5"
+CASE_SHA256 = "638cb6287eaad0078cca7529f48b8263b9ba31f6f2f89bf126628bdc52a82756"
 CLIENTS = ("codex", "claude")
 MODES = {
     "phase": {"planning", "roadmap", "exposure"},
diff --git a/examples/prove-lending/README.md b/examples/prove-lending/README.md
index 3ea12d76..eebceaad 100644
--- a/examples/prove-lending/README.md
+++ b/examples/prove-lending/README.md
@@ -8,12 +8,12 @@ into a regression and checks what a later phase can reuse.
 
 ## Prepare once
 
-Use Python 3.11 or newer, Git, and GND 0.7.1 with synth. Before going
+Use Python 3.11 or newer, Git, and GND 0.7.4 with synth. Before going
 offline install the pin in CONTRIBUTING.md and copy the entire example and
 one built plugin to a disposable directory. From the dev-tools root run
 
 ```sh
-uv tool install --python 3.11 "get-nick-done[synth] @ git+https://github.com/vasiloglou/gnd-public@391db8dea8f0fd488d1e07fce7fae34d3579bb52"
+uv tool install --python 3.11 "get-nick-done[synth] @ git+https://github.com/vasiloglou/gnd-public@a3d23770ee9cff395b18614345e26040d0ffb7bf"
 demo=$(mktemp -d)
 cp -R examples/prove-lending "$demo/example"
 cp -R plugins/dvtp plugins/dvtm "$demo/"
diff --git a/examples/prove-lending/generate.py b/examples/prove-lending/generate.py
index 86cceaec..f69a3e9c 100644
--- a/examples/prove-lending/generate.py
+++ b/examples/prove-lending/generate.py
@@ -1,4 +1,4 @@
-"""Freeze one fictional checkout trial per seed using GND 0.7.1 with synth."""
+"""Freeze one fictional checkout trial per seed using GND 0.7.4 with synth."""
 import argparse
 import hashlib
 import json
@@ -7,7 +7,7 @@ import subprocess
 import time
 
 TARGET = "fact_types[held].constraints[0]"
-PIN = "0.7.1@391db8dea8f0fd488d1e07fce7fae34d3579bb52"
+PIN = "0.7.4@a3d23770ee9cff395b18614345e26040d0ffb7bf"
 SECONDS = 30
 LIMIT = 50
 
@@ -59,7 +59,7 @@ def population(pop, meta, kind, seed):
     duplicate = bool(duplicates)
     violating = kind == "violating"
     if (duplicate != violating or doc["population"]["label"] != kind or meta["class"] != kind
-            or meta["population_sha256"] != sha(pop) or meta["gnd_version"] != "0.7.1"
+            or meta["population_sha256"] != sha(pop) or meta["gnd_version"] != "0.7.4"
             or meta["generator_version"] != "gnd-synth/1"
             or meta["baseline_seed" if violating else "seed"] != seed
             or meta["expectations"][TARGET]["expected_verdict"] != ("fail" if violating else "pass")
diff --git a/skills/phase/process-phase/scripts/phase_tool.py b/skills/phase/process-phase/scripts/phase_tool.py
index f294e9a4..c337a893 100644
--- a/skills/phase/process-phase/scripts/phase_tool.py
+++ b/skills/phase/process-phase/scripts/phase_tool.py
@@ -8112,7 +8112,7 @@ def judge_phase_facts(pl: Planning, facts: dict, family="trials") -> list:
     checker = trial_checker(pl)
     if not checker.is_file():
         raise ToolError(code, "the installed components rule checker is missing",
-                        "install the components skill and GND 0.7.1", 2)
+                        "install the components skill and GND 0.7.4", 2)
     with tempfile.TemporaryDirectory() as directory:
         packet = Path(directory) / "trial-facts.json"
         packet.write_text(json.dumps({"facts": facts}), encoding="utf-8")
@@ -8121,7 +8121,7 @@ def judge_phase_facts(pl: Planning, facts: dict, family="trials") -> list:
                                 capture_output=True, text=True)
     if result.returncode not in (0, 1):
         raise ToolError(code, result.stderr.strip() or f"{scope} judgment unavailable",
-                        "install the components skill and its configured GND 0.7.1 judge", 2)
+                        "install the components skill and its configured GND 0.7.4 judge", 2)
     try:
         findings = json.loads(result.stdout)["results"]
         if not isinstance(findings, list) or bool(findings) != bool(result.returncode):
diff --git a/tests/test_phase_trials.py b/tests/test_phase_trials.py
index 5a441350..4134aeb5 100644
--- a/tests/test_phase_trials.py
+++ b/tests/test_phase_trials.py
@@ -831,7 +831,7 @@ def test_challenge_grouping(kind, pairs, expected):
     pop = json.dumps(dict(population=dict(label=kind), facts=dict(held=rows))).encode()
     verdict = "fail" if kind == "violating" else "pass"
     meta = {"class": kind, "population_sha256": hashlib.sha256(pop).hexdigest(), "target": api["TARGET"],
-            "seed": 17, "baseline_seed": 17, "isolation_verified": True, "gnd_version": "0.7.1",
+            "seed": 17, "baseline_seed": 17, "isolation_verified": True, "gnd_version": "0.7.4",
             "generator_version": "gnd-synth/1", "expectations": {api["TARGET"]: {"expected_verdict": verdict}}}
     if expected == "reject":
         with pytest.raises(ValueError, match="uniqueness"):
END-OF-INTEGRATION
# Findings ledger: phase-1-r1

One row per finding the review returned, under the reviewer's own id. Fill every cell:

- Reproduced: yes or no. A finding is believed only once it is reproduced against the bytes.
- Class: blocking, hardening or completeness, assigned here, not by the reviewer
  (review-convergence.md).
- Disposition: fixed, deferred, rejected or open.
- Repaired at: for a fixed finding, the commit or tag that holds the repaired bytes. Those
  bytes are unreviewed until a later round reads them; `review_tool.py status` says which.
- Notes: the regression test for a fixed finding, the target for a deferred one, the reason
  for a rejected one.

If the review returned no findings, replace the table with the line: No findings.

| Id | Finding | Reproduced | Class | Disposition | Repaired at | Notes |
|---|---|---|---|---|---|---|
| 1 | Missing colon after quoted name bypasses required checks or loses pin attribution | yes | blocking | fixed | 7e325d0d | test_prove_damaged_selector and test_prove_damaged_pin |
| 2 | Doubled opening delimiter loses controlled names | yes | blocking | fixed | 7e325d0d | Both malformed-key regressions include doubled quotes |
| 3 | Invalid settings remain visible or evade duplicate diagnosis | yes | hardening | fixed | 7e325d0d | test_prove_invalid_field_view |
| 4 | Invalid inheritance pin mislabels a later good fault pin | yes | hardening | fixed | 7e325d0d | test_prove_distinct_pin_errors checks both orders |
| 5 | Direct challenge check raises a trial path error for invalid settings | yes | hardening | fixed | 7e325d0d | test_prove_challenge_direct |
# Findings ledger: phase-1-r2

One row per finding the review returned, under the reviewer's own id. Fill every cell:

- Reproduced: yes or no. A finding is believed only once it is reproduced against the bytes.
- Class: blocking, hardening or completeness, assigned here, not by the reviewer
  (review-convergence.md).
- Disposition: fixed, deferred, rejected or open.
- Repaired at: for a fixed finding, the commit or tag that holds the repaired bytes. Those
  bytes are unreviewed until a later round reads them; `review_tool.py status` says which.
- Notes: the regression test for a fixed finding, the target for a deferred one, the reason
  for a rejected one.

If the review returned no findings, replace the table with the line: No findings.

| Id | Finding | Reproduced | Class | Disposition | Repaired at | Notes |
|---|---|---|---|---|---|---|
| F1 | Unclosed key and missing colon evade selector and pin checks | yes | blocking | fixed | 7d9bbe98 | test_prove_damaged_selector and test_prove_damaged_pin reproduce the unclosed forms. The reader now tracks closure separately. |
| F2 | Recovery truncates complete plain keys containing spaces | yes | blocking | fixed | 7d9bbe98 | test_prove_space_in_metadata and test_prove_space_in_reserved_key distinguish ordinary names from unattributable reserved ones. |
# Findings ledger: phase-2-r1

One row per finding the review returned, under the reviewer's own id. Fill every cell:

- Reproduced: yes or no. A finding is believed only once it is reproduced against the bytes.
- Class: blocking, hardening or completeness, assigned here, not by the reviewer
  (review-convergence.md).
- Disposition: fixed, deferred, rejected or open.
- Repaired at: for a fixed finding, the commit or tag that holds the repaired bytes. Those
  bytes are unreviewed until a later round reads them; `review_tool.py status` says which.
- Notes: the regression test for a fixed finding, the target for a deferred one, the reason
  for a rejected one.

If the review returned no findings, replace the table with the line: No findings.

| Id | Finding | Reproduced | Class | Disposition | Repaired at | Notes |
|---|---|---|---|---|---|---|
| F1 | Closed comment suffix mistaken for an open block | yes | hardening | fixed | c75568df | comment case now ignores unmatched prose ticks |
| F2 | Escaped tick before a code span splits its pipe | yes | hardening | fixed | c75568df | escape case exercises the shorter opener |
| F3 | Invalid goal delimiter permits a support message | yes | blocking | fixed | c75568df | goals case now stops before judging trials |
| F4 | Invalid context or absent phase bypasses validation | no | hardening | rejected | 1181c08c | context case already refused. trial_home checks settings before any export and returns None for an absent phase. |
| F5 | Draft without a format 2 table cannot list registrations | yes | hardening | fixed | c75568df | draft case returns registration facts only for an unselected draft |
| F6 | Horizontal tab drops suffix or section 4 parent | yes | blocking | fixed | c75568df | tabs case detects the missing G9 method. Both predicates accept horizontal tabs. |
| F7 | Hidden alternative after visible method and absence checks | yes | completeness | fixed | c75568df | after case and challenge exclusion in the matrix. Truncations are sampled, not exhaustive. |
| Minor | Nonbreaking space closes a fence | yes | hardening | fixed | c75568df | fence case requires horizontal space |
# Findings ledger: phase-2-r2

One row per finding the review returned, under the reviewer's own id. Fill every cell:

- Reproduced: yes or no. A finding is believed only once it is reproduced against the bytes.
- Class: blocking, hardening or completeness, assigned here, not by the reviewer
  (review-convergence.md).
- Disposition: fixed, deferred, rejected or open.
- Repaired at: for a fixed finding, the commit or tag that holds the repaired bytes. Those
  bytes are unreviewed until a later round reads them; `review_tool.py status` says which.
- Notes: the regression test for a fixed finding, the target for a deferred one, the reason
  for a rejected one.

If the review returned no findings, replace the table with the line: No findings.

| Id | Finding | Reproduced | Class | Disposition | Repaired at | Notes |
|---|---|---|---|---|---|---|
| F1 | CRLF fence closure | no | hardening | rejected | c75568df | _prove_document normalizes CRLF before _prove_lines. test_visible_methods writes CRLF for every case including fences and checks both public commands. |
| F2 | A nested goal label discards a sibling | yes | blocking | fixed | 46e16389 | test_prove_nested_goal_sibling detects the missing method for G2 |
| F3 | Comment removal synthesizes a heading | yes | blocking | fixed | 46e16389 | Both test_prove_heading_marker variants require the original marker separator |
# Findings ledger: phase-3-r1

One row per finding the review returned, under the reviewer's own id. Fill every cell:

- Reproduced: yes or no. A finding is believed only once it is reproduced against the bytes.
- Class: blocking, hardening or completeness, assigned here, not by the reviewer
  (review-convergence.md).
- Disposition: fixed, deferred, rejected or open.
- Repaired at: for a fixed finding, the commit or tag that holds the repaired bytes. Those
  bytes are unreviewed until a later round reads them; `review_tool.py status` says which.
- Notes: the regression test for a fixed finding, the target for a deferred one, the reason
  for a rejected one.

If the review returned no findings, replace the table with the line: No findings.

| Id | Finding | Reproduced | Class | Disposition | Repaired at | Notes |
|---|---|---|---|---|---|---|
| F1 | Unicode phase digits silently normalize | yes | hardening | fixed | c7c44a82 | Require ASCII at Prove entry, retain general planning normalization. Both command examples accepted before repair. |
| F2 | Nested scopes miss delegated patterns | yes | hardening | fixed | c7c44a82 | Follow child globals and module defaults. Added generator and nested default mutations. |
| F3 | Import paths and annotated or unpacked pattern bindings | yes | hardening | fixed | c7c44a82 | Test submodule imports in both sources and both assignment shapes. |
| F4 | Unicode separators manufacture a register row | yes | blocking | fixed | c7c44a82 | Five separators excluded and CRLF retained. |
| F5 | Absent events cause a KeyError | yes | hardening | fixed | c7c44a82 | Missing events now fail the same guard as malformed lists. |
# Findings ledger: phase-3-r2

One row per finding the review returned, under the reviewer's own id. Fill every cell:

- Reproduced: yes or no. A finding is believed only once it is reproduced against the bytes.
- Class: blocking, hardening or completeness, assigned here, not by the reviewer
  (review-convergence.md).
- Disposition: fixed, deferred, rejected or open.
- Repaired at: for a fixed finding, the commit or tag that holds the repaired bytes. Those
  bytes are unreviewed until a later round reads them; `review_tool.py status` says which.
- Notes: the regression test for a fixed finding, the target for a deferred one, the reason
  for a rejected one.

If the review returned no findings, replace the table with the line: No findings.

| Id | Finding | Reproduced | Class | Disposition | Repaired at | Notes |
|---|---|---|---|---|---|---|
No findings.
END-OF-FOCUSED-MATERIAL

## The change under review

The files below, as they stand at `f6a71cdbda5a`.

## What to read

Paths are relative to the repository root, the directory you start in. Before you rely
on a file, check its SHA-256 (`shasum -a 256 <path>`); if one differs, say so first in
your answer: you are not reading the bytes this brief names.

| File | SHA-256 |
|---|---|
| `.planning/milestones/structured-prove-parsing/notes/structured-prove-parsing-plan.md` | `39ece888c937e9a3ed93caf806715a8c1947a8422f186dd9e2f8e75f1b495b6b` |
| `.planning/milestones/structured-prove-parsing/001-plan.md` | `237c276ea65397e5d31042efb5b948904a85371367020ed9bd9db636a894ac0e` |
| `.planning/milestones/structured-prove-parsing/002-review-ruling.md` | `79f6bf7479052bb1e86f3cb3f5618d828ffaa7ad9f866b298cb150fefeaf278e` |
| `.planning/milestones/structured-prove-parsing/003-phase-1.md` | `91a92d9fe3e0005f62197dc794e48e44883a0040f94b8e9a67da61d89a69d9df` |
| `.planning/milestones/structured-prove-parsing/004-phase-2.md` | `b6a2b7bf9f927bd265ece33a72cb491bd65ff993a2ce3ceed1de4ea72931a713` |
| `.planning/milestones/structured-prove-parsing/005-phase-3.md` | `594ce87715d6cda7b2265b4192b35f1202abccf53768234e285179b4612a777b` |
| `.planning/milestones/structured-prove-parsing/evidence/close/verification.json` | `bbace34daa363eadd0af4db98fa9283b067ff46fee865d975eaa5af08a50e952` |

You may read anything else in the repository that helps you answer.

## Rules

- Read only. Do not edit, create, stage, commit, push or post anything.
- Do not open `.env` files, keys, tokens, `auth.json` or any other credential file, and do
  not print environment variables. If you need one, name it and go on without it.
- A finding names its file and line and the consequence someone would observe. Run what
  you can to show it; where you only read, say so.

## What to return

1. Findings, each with an id (F1, F2, ...), file and line, what is wrong, the observable
   consequence, and how to reproduce it. A finding with no observable consequence is
   style: label it so.
2. What you checked and found true.
3. What you could not check, and why.
4. A last line: `VERDICT: APPROVE` or `VERDICT: CHANGES_REQUESTED`.
