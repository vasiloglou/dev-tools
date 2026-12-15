# Review brief: a phase's diff

You are an independent reviewer, working in a different tool from the one that produced
this work. Nothing here asks you to agree with it. Answer from the files themselves, not
from any summary of them, including this brief's.

## The question

Review the complete phase 1 implementation against the attached specification. Independently attempt to break its configuration grammar and trial isolation. Check round 1 repairs for missing colons, doubled key quotes, invalid field visibility, pin family attribution, and direct challenge errors. Include refactoring assessment. Distinguish configuration from Markdown and evidence work deferred to phases 2 and 3. Report findings as F1. etc, with exact inputs and observed consequences. Report whether you saw the end of the focused material and any omitted files. The following public excerpts precede generated mirrors to preserve coverage if the client truncates the packet.
# Phase 1 — Parse Prove configuration and trial bindings

## 1. Status

Approved under the owner's auto=true delegation on 2026-12-15. Entry still requires the branch and usage gates.

## 2. Provenance

[Plan](structured-prove-parsing-plan.md) (r2) revised plan SHA-256 39ece888c937e9a3ed93caf806715a8c1947a8422f186dd9e2f8e75f1b495b6b, §§0–6 and 8–10. Baseline d7864913. PR #163 second review, claims 2–3 and measurement 5. Gemini read draft 2b2b2390cd910b86af6e525c68ce3cdcba9e9edbeb5d62d48c8d28aa63e539d6 as context. Revisions (r1) respond to plan findings 1–4. Gemini reviewed draft 790bee1f5b54a9575ff996aa799e163bd57a83f65eb079605ee573952ea09863 in round 2. The resulting edits are unreviewed. Reconfirm the integrated baseline before the spec gate.

## 3. Obligations

| Source | Obligation | Discharge |
|---|---|---|
| C1 and owner direction | No regex or third-party parser in the configuration path | §6 grammar, T1, T8 |
| Round 2 claims 2 | Quoted claim controls cannot hide a mismatch | T1–T2 |
| Round 2 claims 3 and measurement 5 | Distinguish unrelated metadata from malformed pins and suppress conflicted proposals | T3–T5 |
| Plan §§2, 4 and 6, previous phase 1 and 4–6 contracts | Keep opt-in semantics, plain trials, separate pins and immutable evidence | T2–T7 |
| Plan §§5,8,9 and project standing rules | Both plugin layouts, synced clients, source tests, gates and capture | §§4,8,11 |

## 4. Standing rules

- **One interpretation.** T6 checks all Prove callers use the parsed scalar value, including the trial home.
- **No regular expressions.** T8 audits the lexer, parser, binding validators and delegated lexical helpers.
- **Visible failures.** T2–T5 require locations and stable errors without raw values or lock writes.
- **Compatibility.** T1, T6 and T7 preserve valid clients and deliberate unselected behavior.
- **A script change comes with a test.** Add public-command examples before changing phase_tool.py. Exercise positive and negative cases.
- **The plugins are rebuilt, and released under a new version.** Run release_plugins.py bump and regenerate the index, then BUILD, INDEX and PARITY. No release tag.
- **A wording change says what prompted it.** Document the quoted-key false success and malformed-pin proposal.
- **Shared skills stay general.** Generic field grammar, no project path or named test trial in product logic.
- **Both agents read the same file.** Check both synced clients and installed command behavior in T7.
- **Captures on the site are real output.** Reproduce any changed output from a disposable example.
- **The page that describes it is updated too.** Update docs/phase.html and link the grammar in trials.md.

## 5. Goal

Given a kept trial with a wrong allow observation, plain and quoted required claim settings both yield check --prove exit 1 with the same mismatch. A correct pair exits 0. A malformed conflicting plan binding produces an issue and zero replay proposals for the affected trial. An independent valid trial retains its own verdict and eligible proposal.

## 6. Design

| Capability | Component searches and result | Decision |
|---|---|---|
| Frontmatter | frontmatter scalar, quoted settings. phase.state has split_frontmatter and parse_frontmatter. routing.setup has separate line handling. Source search for parse_yaml and Frontmatter found no grammar | Adapt phase.state. Keep general planning commands outside this migration |
| Trial pins | trial bindings, evidence digest. phase.state holds _trial_bindings, _challenge_settings, trial_home, trial_facts and check_challenge | Reuse trial ownership and evidence checks. Replace their Prove setting scans |
| Installed checks | installed parity, plugin verification. plugins.parity and plugins.release | Reuse existing probes, catalog and build pipeline |

### Surface

In skills/phase/process-phase/scripts/phase_tool.py, estimate 220–320 source lines including integration. Keep the standalone file available. Preserve check_prove(pl, nn: str, notes=None) and the public command surface. Proposed internal interfaces follow.

```python
def _front_tokens(text: str, *, role: str) -> list[FrontToken]: ...
def _prove_settings(text: str, *, role: str) -> ProveSettings: ...
def _resolve_pins(settings: ProveSettings, *, trials: set[str]) -> TrialPins: ...
```

Use source positions counted from one. FrontToken holds kind, decoded text, line and column. Token kinds are start, end, key, colon, scalar, comment, newline and error. Use immutable records for settings and diagnostics. ProveSettings keeps role, ordered occurrences with locations, distinct resolved fields, errors and the boundary of the body. TrialPins separates fault plans and imports by trial with invalid trial IDs and unresolved errors. No raw diagnostic values. Preserve the same bound inputs for the duration of one command. Scope state to the command, never a process-global cache.

### Grammar and normative order

Publish the grammar once in references/trials.md. The following proposes the behavior for that document.

1. Read UTF-8 with LF or CRLF. Only an exact first line of three hyphens opens a block. Require an exact closing delimiter on its own line. A heading rule inside the body cannot select settings. Unclosed blocks and invalid text yield located issues. Preserve line numbers for C2.
2. Read top-level flat entries by token boundaries. Recognize blank lines, horizontal whitespace around a colon, and comments outside quotes after separating whitespace. A key can be plain or enclosed by matching single or double quotes. A scalar can be plain or quoted. A colon inside quotes belongs to the token. Preserve embedded hashes in paths. Single quotes allow doubled single quotes. Double quotes allow escaped backslash and double quote. Reject unsupported escapes on controlled fields. No interpolation, alias expansion, implicit typing or YAML object construction. Ignore unrelated fields and their indented continuations. A top-level controlled key with accidental indentation and no parent must fail. Reject multiline values for controlled keys.
3. CONTEXT owns trial_home, claim_controls, challenge, challenge_replays, fault_plan_ plus trial ID and inheritance_ plus trial ID. The proof owns prove_format. Preserve absent selectors and legacy format. Explicit modes are claim_controls required, challenge advisory or required, challenge_replays propose and prove_format 2. Use exact decoded names, case sensitive. Other unrelated keys such as a quoted challenge:note, inheritance_notes and inheritance_policy have no effect. Preserve existing trial_home path and symlink rules. A blank required value, unsupported syntax or duplicate controlled key is an error even for two equal values.
4. Read trial IDs with a character cursor. Consume EXP-, three ASCII digits, a hyphen, one lowercase ASCII alphanumeric and zero or more lowercase ASCII alphanumerics or hyphens. Require full consumption. Read exactly 64 lowercase hex digits for a pin. (r1) Reserve fault_plan_ and reserve inheritance_ only when the suffix begins with ASCII EXP in any case followed by a nonletter or end of key (r2), including a hyphen, underscore or digit. Thus inheritance_expected and inheritance_explanation remain metadata. A reserved field in the wrong document is a global configuration error. Refuse unregistered or malformed reserved IDs. Other inheritance metadata remains ordinary text.
5. (r1) Classify before applying the error policy. (r2) A quoted key is complete only when its closing quote is followed by optional horizontal space and a colon. A complete quoted key containing a colon is never split. If no complete key and separator can be read, use the first colon on that physical line to identify a damaged reserved key, even when its value begins with a quote. Consume only that line. Remove the unmatched delimiter for identification only. Never accept the recovered value. Treat a recognized pin defect as trial-local even for an unclosed quote or duplicate, and never also classify it as a broken document. Other malformed controlled settings and wrong-role keys are global. Unrecognized unrelated fields cannot select a mode. Preserve damaged key tokens. A missing closing quote before the separator on a recognizable binding records the affected trial as invalid. Resolve duplicates across all spellings before issuing proposals. Never overwrite an earlier value. A recognized malformed binding that cannot be attributed to one trial prevents proposals for the entire check. An exact unregistered ID counts as identified and never matches another ID by prefix or number. A malformed ID counts as unattributable. When a conflict identifies one trial, suppress only that trial's proposal and support. Other valid trials still run. Errors in global mode or document structure suppress every proposal.
6. Resolve modes before reading evidence. Global errors take priority and exit 1. Only non-pin controls are global selectors. Preserve the existing distinction for trial-specific binding and evidence failures. In required challenge mode these exit 1, in valid advisory mode report them as notes without changing unrelated exits. No invalid binding earns support. Preserve all premise, method and authorization checks. Return issues through the existing public envelope. No mutation of contexts, trials, fixtures or locks.

Route check_prove, check_challenge, check_claim_controls, trial_home and the relevant trial_facts paths through the same settings view. Require registration, close and the public facts command to use the same trial_home resolution. Parse each present document once per command and reuse it across checks. Keep the existing public call signatures by adding only optional internal keyword arguments where needed. Remove displaced selectors once callers migrate. Keep unrelated consumers of generic frontmatter intact.

## 7. Decisions

| ID | Proposed ruling | Alternative and cost | Status |
|---|---|---|---|
| D1 | Document the flat scalar grammar and reject unsupported controlled syntax | General YAML requires another runtime contract and more features | Approved |
| D2 | Duplicate global selectors always fail. A trial-local pin error preserves advisory exit and prevents that trial's proposal | Failing every advisory check changes the opt-in contract | Approved |
| D3 | Reserve only the trial-shaped names in §6.4 | Reserving every inheritance key breaks notes. Ignoring malformed IDs can bypass a binding | Approved |

## 8. Tests

Extend tests/test_phase_trials.py. For each public input run phase_tool.py through the existing project fixture with JSON output, check the precise issue or note and exit, and compare evidence bytes before and after. Expected outcomes are authored independently of the lexer. Start with the reproduced failures.

| Test | Inputs and expected results |
|---|---|
| T1 | Cross three key spellings and three value spellings with LF and CRLF and a trailing comment present or absent. For each global selector at each supported value, all 36 valid combinations give identical parsed values. Correct claims exit 0 and a wrong allow exits 1 in each required form |
| T2 | Global fields only. Wrong-role settings, plain plus quoted duplicates in both orders, duplicate identical values, unsupported modes, unclosed frontmatter, malformed quoting, invalid escape, controlled multiline value, empty value, invalid encoding and orphan indentation exit 1 with location. Body examples and unrelated quoted keys leave the baseline exit unchanged |
| T3 | Valid distinct trial IDs and pins bind. Vary length, alphabet, separator, case, registration and uppercase hex independently. Required exits 1 on every bad pin. Advisory reports it. No affected trial earns support or a replay |
| T4 | Combine a valid pin with the same key missing its closing quote in both orders. Repeat with plain, single-quoted and double-quoted digests, including a value whose opening quote resembles the missing key delimiter. Include a second valid trial. With no other failure require advisory exit 0 with notes and required exit 1 with an issue, in both orders. Require zero suggestions for the first and unchanged eligible suggestions for the second. With no identifiable trial require zero suggestions overall |
| T5 | Compare inheritance_notes, inheritance_policy, inheritance_expected, inheritance_explanation, quoted keys containing colons, inherited trial typos, comments and trailing text. Only unrelated keys are ignored. (r2) inheritance_EXP_001-a is malformed and suppresses all proposals. With EXP-001-a registered and EXP-001-b absent, a pin for b reports an error but leaves a's proposal eligible. Require advisory exit 0 and required exit 1 with otherwise valid evidence. Exercise absent, advisory and required settings |
| T6 | (r1) Register and close a trial with a quoted trial_home. Run facts --phase 04 --trials and check --prove 04. Assert all four commands agree on trial ID and evidence location, using a valid method after close. Verify legacy, format 2, quoted trial_home, paths with a hash, safe subfolders, absolute paths, parent traversal, symlinks, unrelated continuations and prior premise failure. Valid cases exit 0. Refusals keep the established command error and cannot issue support |
| T7 | Repeat a valid pair, wrong allow and conflicting pin with both installed providers and both synced clients. Require matching outcomes and pin isolation. Update the reviewed parity catalog and runner digests as necessary |
| T8 | (r1) Add test_prove_parser_contract. Trace command dispatch for trial creation, close, facts and check --prove, including check --all --prove 04. Require exactly one frontmatter tokenization per consumed document, no displaced Prove reader calls, and no fallback. Inject a second parse and verify failure. Audit the parser inventory in §6 by AST and runtime tracing. Inject direct, aliased and delegated pattern calls in disposable copies and require test failure. Exercise long delimiters, Unicode, quoted escapes, tabs, repeated separators and input ending at each token boundary. No traceback or silent acceptance of a malformed controlled token |

Require all six integration checks in plan §4 before phase 1. Run FOCUS, AUDIT, BUILD, INDEX and PARITY from plan §9 and MUTATIONS if the probes change. Test the enabled reachability policy against the real base. Capture concrete focused selections and expected exits at the owner gate. Use the designated remote host only. Record actual branch counts and missing cases. Full matrix once at close.

## 9. Outside phase 1

No Markdown structure rewrite, change to JSON evidence formats, revised product verdict semantics, GND work or general-purpose YAML support. The final Prove-wide regex inventory belongs to C3.

## 10. Size

Estimate 220–320 source lines, 220–340 test lines and 30–60 documentation lines, excluding generated mirrors and index churn. Measure at record time.

## 11. Approval instrument

Use the committed [corpus](phase-1-corpus/README.md) at a1c795b8. Its 320 inputs and separate answer key precede implementation. The [baseline](phase-1-corpus/baseline.md) exited 1 with 91 disagreements in a 109-case subset. Run the public command tests before changing the reader. No separate acceptance lock or optional spec review. Keep the required independent diff and refactoring reviews.

## 12. Integration and verification selection

The two parents shared 16d5a48372b2d1d5569fec7b9225b547750ab3cf. Merge 39f4a6dde1ee911a0e95a59c5c98cf7b42fd78ca integrated main abfbdc00c8c7b30c7f401717b1b2732e758838ed, preserving alternate wave approvals and Prove. The release tool generated 0.2.34. The remote main tip was reconfirmed before this ruling.

On the integrated revision, FOCUS with four xdist workers exited 0 for 358 tests. BUILD and INDEX exited 0. WAVE exited 0 for one test. PARITY exited 0 for 8 solo and 12 dual cases, 194 paths, 56 executable pairs and zero skips. The cumulative reach check exited 0 with zero obligations. MUTATIONS with ten xdist workers exited 1 with 308 successes and eight failures. Subprocesses reported 240-second timeouts. Retrying all eight using --lf --lfnf=none with two workers exited 0 for eight tests on the same revision. All 316 cases succeeded across the two runs. The ten-worker invocation remains a failed run. GitHub phase checks and grants succeeded on the corpus commit.

For C1, run these commands in order on the designated remote machine. Each must exit 0 with no skipped required cases. FOCUS covers T1 through T6 and command regressions. BUILD and INDEX check distribution and discoverability. PARITY and MUTATIONS cover T7 across the changed probes. AUDIT covers T8 including the injected failures. Record the actual counts and negative controls. Repeat all six after the change. Reserve the full platform matrix for close.

```sh
uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_phase_trials.py tests/test_phase_trial_rules.py -q
uv run --no-project --python 3.11 python devtools/build_plugins.py --check
uv run --no-project --python 3.11 python plugins/dvtm/skills/components/scripts/components_index.py --check --strict
bash devtools/ci_local.sh parity
uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_plugin_parity.py tests/test_release_plugins.py -q
uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_phase_trials.py -k prove_parser_contract -q
```

dvt-verification {"driver":"codex","slow":{"command":"devtools/ci_local.sh","trigger":"milestone close","reason":"full platform matrix once at close"}}
diff --git a/devtools/PLUGIN_VERSION b/devtools/PLUGIN_VERSION
index 69ca2125..d4ca806c 100644
--- a/devtools/PLUGIN_VERSION
+++ b/devtools/PLUGIN_VERSION
@@ -1 +1 @@
-0.2.34
+0.2.36
diff --git a/devtools/ci_local.sh b/devtools/ci_local.sh
index a09edc72..f6a10f5b 100755
--- a/devtools/ci_local.sh
+++ b/devtools/ci_local.sh
@@ -35,18 +35,18 @@ if [ "$#" -eq 1 ] && [ "$1" = parity ]; then
   # Verify the reviewed program and selection before accepting any report.
   # Keep these independent of the copies in release_plugins.py.
   python3 -I -S -B - <<'PY' || exit 1
 from hashlib import sha256
 from pathlib import Path
 import sys
 
 for name, expected in {
-    "devtools/plugin_parity.py": "58334800e6056dbb0da2da51c1a82fce187798f5a1a13826136dd191b9791373",
-    "tests/fixtures/plugin-parity/cells.json": "948238b50b2c8a0d992bd34bd49e60a3b87d18f30432b970bdf72e2c3b6ef92e",
+    "devtools/plugin_parity.py": "3b1900d7481d4d6f704c40c7697819ed16b0ff6c95e8dfd29fee87e1f3f4c8bf",
+    "tests/fixtures/plugin-parity/cells.json": "618f3aeb13b5b73fb3a7149acbb103cc2a686bb4750618b2bac480d8944d692c",
 }.items():
     path = Path(name)
     if path.is_symlink() or not path.is_file() or sha256(path.read_bytes()).hexdigest() != expected:
         sys.exit(f"plugin parity: missing or unreviewed {name}")
 PY
   expected='^plugin parity: 8 solo, 12 dual, 194 paths, 56 executable pairs, 0 skipped, sha256=[0-9a-f]{64}$'
   if ! report=$(python3 -I -S -B devtools/plugin_parity.py) || ! [[ $report =~ $expected ]]; then
     echo "plugin parity failed or returned incomplete evidence" >&2
diff --git a/devtools/plugin_parity.py b/devtools/plugin_parity.py
index fc8cd9b3..a16a9d85 100644
--- a/devtools/plugin_parity.py
+++ b/devtools/plugin_parity.py
@@ -86,17 +86,17 @@ def preview(provider, workflow, harness, *, both=False) -> int:
             return code
 
 
 CASES = "tests/fixtures/plugin-parity/cells.json"
 WORKFLOW = ".github/workflows/gates.yml"
 WORKFLOW_SHA256 = "cce6ccd1867da03846d2e404556d8362f88706ec157835e5afa7d846f26a926b"
 # The independent case review includes owner assignments, both controls,
 # applicability, static content and the observed answers for every probe.
-CASE_SHA256 = "948238b50b2c8a0d992bd34bd49e60a3b87d18f30432b970bdf72e2c3b6ef92e"
+CASE_SHA256 = "618f3aeb13b5b73fb3a7149acbb103cc2a686bb4750618b2bac480d8944d692c"
 CLIENTS = ("codex", "claude")
 MODES = {
     "phase": {"planning", "roadmap", "exposure"},
     "milestone": {"milestone"},
     "both": {"identity", "routing", "acceptance", "execution", "roles", "attribution", "usage", "review",
              "components", "ownership", "audit", "choices", "governance", "commits", "reach", "upgrade", "handoff", "cleanup"},
 }
 ROUTER = "skills/workflow-routing/scripts/setup.py"
@@ -1801,17 +1801,17 @@ print(sys.argv[1])
         """Remove a negative case and rebind every digest so only the pair is missing."""
         planning = project / ".planning"
         phase = planning / "phases/04-lending"
         evidence = phase / "04-EVIDENCE"
         evidence.mkdir(parents=True)
         (planning / "STATE.md").write_text("---\ncurrent_phase: 04\n---\n")
         (planning / "ROADMAP.md").write_text("## Phase 4: Lending\n- **Slug:** lending\n")
         (phase / "04-CONTEXT.md").write_text(
-            "---\ntrial_home: trials\nclaim_controls: required\n---\n## Goals and targets\n"
+            "---\ntrial_home: 'trials'\n'claim_controls': 'required' # paired\n---\n## Goals and targets\n"
             "| Goal id | Verdict |\n|---|---|\n| G1 | Go |\n")
 
         def run(*args, code=0):
             return json.loads(command(path, "--root", project, "--format", "json", *args,
                                       env=environment(project.parent), code=code)[0])
 
         trial = run("trial", "--phase", "04", "--new", "--question", "Can inactive patrons borrow?",
                     "--asset", "copy", "--rerun", "local replay")["data"]["id"]
@@ -1840,16 +1840,21 @@ print(sys.argv[1])
                 return run("check", "--prove", "04", code=code)
             except ValueError as exc:
                 # The isolated worker reports only the last line of the exception.
                 raise ValueError(f"claim controls: {str(exc).splitlines()[0]}") from exc
 
         good = {"id": "a", "observed": "allow"}
         bad = {"id": "b", "observed": "deny"}
         pair = prove({"a": "active", "b": "inactive"}, {"a": "allow", "b": "deny"}, [good, bad], 0)
+        mismatch = prove({"a": "active", "b": "inactive"}, {"a": "allow", "b": "deny"},
+                         [good, dict(bad, observed="allow")], 1)
+        require(any("mismatch" in i["message"] for i in mismatch["data"]["issues"]),
+                "claim controls: expected a wrong allow")
+        prove({"a": "active", "b": "inactive"}, {"a": "allow", "b": "deny"}, [good, bad], 0)
         advisory, enforced = self._challenge(phase, trial, run, save)
         (project / "trials" / trial / "challenge.json").unlink()
         missing = prove({"a": "active"}, {"a": "allow"}, [good], 1)
         return (pair["data"]["checks"], [i["message"] for i in missing["data"]["issues"]],
                 advisory, enforced)
 
     def _challenge(self, phase, trial, run, save):
         """Compare broken and frozen evidence before removing the paired controls."""
@@ -1941,16 +1946,21 @@ print(sys.argv[1])
                 try:
                     data = run("check", "--prove", "04", code=int(refusal))["data"]
                 except ValueError as exc:
                     raise ValueError(f"challenge validation: {str(exc).splitlines()[0]}") from exc
                 messages = [r["message"] for r in data["issues"]] if refusal else data["notes"]
                 require(any(m.startswith(f"challenge {trial} {status},") for m in messages),
                         "challenge validation: wrong score or priority")
             if status == "supported":
+                conflict = f'"fault_plan_{trial}: "{pin}"\n'
+                context.write_text(bound.replace("trial_home:", conflict + "trial_home:"))
+                notes = run("check", "--prove", "04")["data"]["notes"]
+                require(any("invalid evidence for fault plan" in n for n in notes)
+                        and not any(" supported," in n for n in notes), "challenge: conflicting trial pin")
                 self._inheritance_probe(context, original, trial, run, save, canonical_hash, frozen["obligations"][0], pin)
             outcomes.append(status)
         context.write_text(original)
         return outcomes
 
     def _inheritance_probe(self, context, original, trial, run, save, canonical_hash, obligation, pin):
         """Compare a complete snapshot with both an expanded scope and an altered link."""
         folder = context.parents[3] / "trials" / trial
diff --git a/devtools/release_plugins.py b/devtools/release_plugins.py
index 720c1a5e..bf23fe14 100644
--- a/devtools/release_plugins.py
+++ b/devtools/release_plugins.py
@@ -188,18 +188,18 @@ def check_exports(checker: bytes, base: str, exports: dict[str, tuple[bytes, int
         if done.returncode:
             raise Stop(done.stderr.decode(errors="replace").strip() or "plugin parity comparison failed")
 
 
 def check_behavior(head: str) -> None:
     """Exercise only committed files, without checkout filters, ignored replacements or release credentials."""
     runner = "devtools/plugin_parity.py"
     reviewed = {
-        runner: "58334800e6056dbb0da2da51c1a82fce187798f5a1a13826136dd191b9791373",
-        "tests/fixtures/plugin-parity/cells.json": "948238b50b2c8a0d992bd34bd49e60a3b87d18f30432b970bdf72e2c3b6ef92e",
+        runner: "3b1900d7481d4d6f704c40c7697819ed16b0ff6c95e8dfd29fee87e1f3f4c8bf",
+        "tests/fixtures/plugin-parity/cells.json": "618f3aeb13b5b73fb3a7149acbb103cc2a686bb4750618b2bac480d8944d692c",
     }
     inputs = [*reviewed, "devtools/build_plugins.py", ".github/workflows/gates.yml",
               ".claude-plugin/marketplace.json", "devtools/PLUGIN_VERSION"]
     packages, inventory = build_plugins.git_packages(ROOT, head)
     if not inventory:
         raise Stop("plugin parity: missing committed inventory")
     exports = {f"plugins/{side}/{name}": (entry.data, entry.git_mode)
                for side, package in packages.items() for name, entry in package.items()}
diff --git a/docs/phase.html b/docs/phase.html
index 27d9f693..c79e6640 100644
--- a/docs/phase.html
+++ b/docs/phase.html
@@ -224,16 +224,21 @@ override: None
 <section><div class="wrap">
   <div class="section-head">
     <h2>Checking both sides of a claim</h2>
     <p>An active member gets a loan. Would an inactive member get one too?
       To require both cases, set <code>claim_controls: required</code> alongside
       <code>trial_home</code> in CONTEXT. Use format 2 and the Claim controls
       table in section 4 of <code>prove.md</code>. Bind each Go or measured Pivot
       to its kept trial and the SHA-256 of <code>controls.json</code>.</p>
+    <p>Put settings between <code>---</code> lines at the top of the file.
+      Quoted keys and values work too. For example,
+      <code>'claim_controls': 'required'</code> checks the same pair.
+      A repeated selector stops the check. A conflicting trial pin blocks
+      support and replay proposals for that trial.</p>
     <p>A pair can miss branch boundaries. Freeze required variants, separate
       answers and uncovered counts in each trial before execution. By default
       <code>challenge: advisory</code> reports supplied challenges in notes.
       With <code>challenge: required</code>, missing or incomplete evidence
       exits 1. A generated corpus with zero observations still reports
       <code>inadequate_measurement</code>.</p>
     <p>Renaming a patron should preserve the decision. Moving activation
       past checkout should change it. Compare both subjects against frozen
diff --git a/skills/phase/process-phase/references/trials.md b/skills/phase/process-phase/references/trials.md
index 59c4091a..ddf37f16 100644
--- a/skills/phase/process-phase/references/trials.md
+++ b/skills/phase/process-phase/references/trials.md
@@ -44,16 +44,46 @@ the question resolutions and evidence references that GND validates.
 In an unpaid, plain-folder phase, `check --prove` checks the method table
 and prints a note when GND is unavailable to judge the trial rules.
 Existing contexts without a trial home retain their old method-record format.
 
 Trial writers share `.trials.lock` in the trial home. Leave the file in
 place between commands so concurrent writers use the same lock. To keep
 it out of Git status, add `/.trials.lock` to that directory's `.gitignore`.
 
+## Prove configuration
+
+Use UTF-8 with LF or CRLF. Put an exact `---` on the first line and another
+on its own line before the body. Body examples cannot turn a check on or off.
+Write each setting once at the left margin. Spaces and tabs around the colon
+are optional. A space or tab before `#` starts a comment outside quotes.
+A hash inside a path such as `data/#04` stays in the path.
+
+Keys and values may be plain, single quoted or double quoted. Double a
+single quote inside single quotes. Inside double quotes, escape only a
+double quote or backslash with a backslash. Use one flat scalar per line.
+Lists, aliases, block values and continuations are unsupported for these
+settings. Unrelated metadata may have indented continuations.
+
+In CONTEXT use `trial_home`, `claim_controls: required`, `challenge: advisory`
+or `challenge: required`, and `challenge_replays: propose` as needed. In
+prove.md use `prove_format: 2` for trials. A duplicate, misplaced or malformed
+selector stops the check even if one spelling is quoted.
+
+In CONTEXT append a registered trial ID to `fault_plan_` or `inheritance_`.
+Use `EXP-`, three ASCII digits, a hyphen and a lowercase ASCII letter or
+digit, then lowercase ASCII letters, digits or hyphens. Supply exactly 64
+lowercase hexadecimal digits. Reserve every fault plan key. After
+`inheritance_`, reserve EXP in any case followed by a nonletter or the end
+of the key. Names like `inheritance_notes` remain ordinary metadata.
+
+An invalid or repeated binding prevents support and replay proposals for
+that trial. An unrecognizable trial ID blocks all proposals. Advisory mode
+reports binding problems in notes. Required mode exits 1.
+
 ## Frozen challenges
 
 A matched pair can miss every branch boundary. List variants before
 generation. Use `trial_home`, format 2 and a separate registered trial
 for each seed. Close the trial as kept with its result unchanged. The
 following setting in CONTEXT is independent of claim_controls.
 
 - Omit `challenge` or use `challenge: advisory` to report supplied evidence
diff --git a/skills/phase/process-phase/scripts/phase_tool.py b/skills/phase/process-phase/scripts/phase_tool.py
index fd11d207..6dc8b6ca 100644
--- a/skills/phase/process-phase/scripts/phase_tool.py
+++ b/skills/phase/process-phase/scripts/phase_tool.py
@@ -62,16 +62,18 @@ import os
 import shlex
 import tempfile
 import uuid
 import warnings
 from contextlib import contextmanager
 from html import escape
 from html.parser import HTMLParser
 from pathlib import Path
+from types import MappingProxyType
+from typing import NamedTuple
 
 VERSION = "1.0.0"
 SCRIPT_DIR = Path(__file__).resolve().parent
 TEMPLATES_DIR = SCRIPT_DIR.parent / "templates"
 GATES_FILE = SCRIPT_DIR / "gates.json"
 
 
 
@@ -396,16 +398,17 @@ def phase_list(raw: str) -> list:
 
 class Planning:
     """Lazy accessors over the .planning/ directory of a repo root."""
 
     def __init__(self, root: Path, *, history=None):
         self.root = root
         self.history = history or (root, "HEAD")
         self.dir = root / PLANNING
+        self.prove_documents = {}
         self.gnd_command = None
         self.gnd_python = None
         self.ontology_confirmation = None
 
     def require(self) -> None:
         if not self.dir.is_dir():
             raise ToolError("NO_PLANNING", "no %s/ under %s" % (PLANNING, self.root),
                             "run from the repo root or pass --root; a new project starts with 'phase_tool.py setup'")
@@ -2866,23 +2869,254 @@ def markdown_tables(text: str) -> list:
             if len(table) >= 2 and len(table[0][1]) == len(table[1][1])
             and all(re.fullmatch(r":?-+:?", c) for c in table[1][1])]
 
 
 # The original header belongs to already-written prove records, independent of the installed template.
 PROVE_HEADER = ["Goal", "Asset (hash)", "Metric before → after; items lost", "Inputs given (paths)",
                 "Tools allowed", "Instruction file (path, sha256)", "Model, effort", "Turns", "Wall",
                 "Spend", "Evidence folder"]
-TRIAL_ID = re.compile(r"EXP-(\d{3})-[a-z0-9][a-z0-9-]*")
+class FrontToken(NamedTuple):
+    kind: str
+    text: str
+    line: int
+    column: int
+
+
+class SettingError(NamedTuple):
+    line: int
+    column: int
+    message: str
+    trial: str | None = None
+
+
+class ProveSettings(NamedTuple):
+    role: str
+    occurrences: tuple
+    fields: MappingProxyType
+    errors: tuple
+    body_line: int
+
+
+class TrialPins(NamedTuple):
+    faults: MappingProxyType
+    imports: MappingProxyType
+    invalid: frozenset
+    errors: tuple
+
+
+def _trial_id(value):
+    if not isinstance(value, str) or not value.startswith("EXP-") or len(value) < 9:
+        return False
+    return (value[7] == "-" and value[8] != "-" and all(c in "0123456789" for c in value[4:7])
+            and all(c in "abcdefghijklmnopqrstuvwxyz0123456789-" for c in value[8:]))
+
+
+def _pin_prefix(key):
+    if key.startswith("fault_plan_"):
+        return "fault_plan_"
+    if key.startswith("inheritance_"):
+        suffix = key[len("inheritance_"):]
+        if suffix[:3].upper() == "EXP" and not (suffix[3:4].isascii() and suffix[3:4].isalpha()):
+            return "inheritance_"
+    return None
+
+
+def _quoted_scalar(line, pos):
+    quote = line[pos]
+    pos += 1
+    decoded = []
+    valid = True
+    while pos < len(line):
+        char = line[pos]
+        pos += 1
+        if char == quote:
+            if quote != "'" or line[pos:pos+1] != "'":
+                return "".join(decoded), pos, valid
+            pos += 1
+        elif quote == '"' and char == "\\":
+            if pos == len(line):
+                break
+            char = line[pos]
+            pos += 1
+            if char not in ('"', "\\"):
+                valid = False
+        decoded.append(char)
+    return "".join(decoded), pos, False
+
+
+def _horizontal(line, pos):
+    while pos < len(line) and line[pos] in " \t":
+        pos += 1
+    return pos
+
+
+def _front_entry(line, start, number):
+    """Recover a damaged key only to classify the error, never to accept a value."""
+    valid = True
+    colon = -1
+    decoded = None
+    if line[start] in "'\"":
+        decoded, end, valid = _quoted_scalar(line, start)
+        after = _horizontal(line, end)
+        if line[after:after+1] == ":":
+            key, colon = decoded, after
+        else:
+            valid = False
+    if colon < 0:
+        colon = line.find(":", start)
+        key = line[start:colon if colon >= 0 else len(line)].rstrip(" \t")
+        if decoded and (colon < 0 or end <= colon):
+            key = decoded
+            valid = False
+        else:
+            # Only a complete quoted key can contain spaces. Recover the
+            # first name from a damaged entry without accepting its value.
+            stop = 0
+            while stop < len(key) and key[stop] not in " \t":
+                stop += 1
+            recovered = key[:stop].strip("'\"")
+            if recovered != key:
+                key = recovered
+                valid = False
+    yield FrontToken("key", key, number, start + 1)
+    if colon < 0:
+        yield FrontToken("error", "", number, len(line) + 1)
+        return
+    yield FrontToken("colon", ":", number, colon + 1)
+    pos = _horizontal(line, colon + 1)
+    if pos < len(line) and line[pos] in "'\"":
+        value, end, complete = _quoted_scalar(line, pos)
+        rest = _horizontal(line, end)
+        valid = valid and complete and (rest == len(line) or rest > end and line[rest] == "#")
+    else:
+        rest = pos
+        while rest < len(line) and not (line[rest] == "#" and line[rest-1] in " \t"):
+            rest += 1
+        value = line[pos:rest].rstrip(" \t")
+        valid = valid and not value.startswith(("|", ">", "&", "*", "!", "[", "{"))
+    valid = valid and bool(value.strip(" \t")) and "\x00" not in value
+    yield FrontToken("scalar" if valid else "error", value, number, pos + 1)
+    if rest < len(line) and line[rest] == "#":
+        yield FrontToken("comment", line[rest:], number, rest + 1)
+
+
+def _front_tokens(text, *, role):
+    lines = text.replace("\r\n", "\n").split("\n")
+    if lines[0] != "---":
+        return
+    yield FrontToken("start", "---", 1, 1)
+    for number, line in enumerate(lines[1:], 2):
+        if line == "---":
+            yield FrontToken("end", "---", number, 1)
+            return
+        start = _horizontal(line, 0)
+        if start < len(line):
+            if line[start] == "#":
+                yield FrontToken("comment", line[start:], number, start + 1)
+            else:
+                yield from _front_entry(line, start, number)
+        yield FrontToken("newline", "", number, len(line) + 1)
+    yield FrontToken("error", "", 1, 1)
+
+
+def _prove_settings(text, *, role):
+    modes = {"claim_controls": ("required",), "challenge": ("advisory", "required"),
+             "challenge_replays": ("propose",), "prove_format": ("2",), "trial_home": None}
+    occurrences, errors, fields, seen = [], [], {}, set()
+    parent = None
+    body = 1
+    for token in _front_tokens(text, role=role):
+        if token.kind == "end":
+            body = token.line + 1
+        elif token.kind == "key":
+            key = token
+        elif token.kind == "error" and token.line == 1:
+            errors.insert(0, SettingError(1, 1, "unclosed frontmatter"))
+        elif token.kind in ("scalar", "error"):
+            name = key.text
+            pin = _pin_prefix(name)
+            if key.column > 1 and parent is not None:
+                if parent:
+                    previous, value = occurrences[-1]
+                    occurrences[-1] = previous, value._replace(kind="error")
+                    fields.pop(previous.text, None)
+                    if not _pin_prefix(previous.text):
+                        errors.append(SettingError(key.line, key.column, "unexpected scalar continuation"))
+                continue
+            if key.column == 1:
+                parent = name in modes or bool(pin)
+            if not pin and name not in modes:
+                continue
+            if (role == "proof") != (name == "prove_format"):
+                parent = False
+                errors.append(SettingError(key.line, key.column, "setting belongs in the other document"))
+                continue
+            bad = key.column != 1 or token.kind == "error" or name in seen
+            seen.add(name)
+            if not pin and modes[name] and token.text not in modes[name]:
+                bad = True
+            if bad and not pin:
+                errors.append(SettingError(key.line, key.column, name + " needs one valid setting"))
+            occurrences.append((key, token._replace(kind="error") if bad else token))
+            if bad:
+                fields.pop(name, None)
+            else:
+                fields[name] = token.text
+    if errors:
+        fields.clear()
+    return ProveSettings(role, tuple(occurrences), MappingProxyType(fields), tuple(errors), body)
+
+
+def _resolve_pins(settings, *, trials):
+    faults, imports, invalid, errors = {}, {}, set(), []
+    for key, scalar in settings.occurrences:
+        prefix = _pin_prefix(key.text)
+        if not prefix:
+            continue
+        trial = key.text[len(prefix):]
+        target = faults if prefix == "fault_plan_" else imports
+        digest = scalar.text
+        if (not _trial_id(trial) or trial not in trials or trial in target
+                or scalar.kind == "error" or len(digest) != 64 or any(c not in "0123456789abcdef" for c in digest)):
+            invalid.add(trial)
+            faults.pop(trial, None)
+            imports.pop(trial, None)
+            label = "fault plan" if target is faults else "inheritance"
+            errors.append(SettingError(key.line, key.column, f"challenge invalid evidence for {label} bindings",
+                                       trial if _trial_id(trial) else None))
+        elif trial not in invalid:
+            target[trial] = digest
+    return TrialPins(MappingProxyType(faults), MappingProxyType(imports), frozenset(invalid), tuple(errors))
+
+
+def _prove_document(pl, path, role):
+    """Planning is created per command. Bind all consumers to the same document bytes."""
+    if path not in pl.prove_documents:
+        raw = path.read_bytes() if path and path.is_file() else b""
+        try:
+            text = raw.decode("utf-8").replace("\r\n", "\n")
+        except UnicodeDecodeError as exc:
+            line = raw.count(b"\n", 0, exc.start) + 1
+            error = SettingError(line, 1, "invalid UTF-8")
+            result = "", ProveSettings(role, (), MappingProxyType({}), (error,), 1)
+        else:
+            result = text, _prove_settings(text, role=role)
+        pl.prove_documents[path] = result
+    return pl.prove_documents[path]
 
 
 def trial_home(pl, nn):
     folder = pl.phase_dir(nn)
     context = folder / (nn + "-CONTEXT.md") if folder else None
-    value = parse_frontmatter(context.read_text(encoding="utf-8")).get("trial_home") if context and context.is_file() else None
+    _, settings = _prove_document(pl, context, "context")
+    if settings.errors:
+        error = settings.errors[0]
+        raise ToolError("TRIAL_HOME", f"CONTEXT line {error.line}: {error.message}")
+    value = settings.fields.get("trial_home")
     if not value:
         return None
     relative = Path(value)
     home = pl.root / relative
     if relative.is_absolute() or ".." in relative.parts or home.resolve() == pl.root or home.resolve() != home:
         raise ToolError("TRIAL_HOME", "trial_home must name a folder inside the project without symbolic links")
     return home
 
@@ -2895,17 +3129,17 @@ def read_trials(home):
     if not path.exists():
         return rows
     try:
         with path.open("rb") as stream:
             for n, line in enumerate(stream, 1):
                 try:
                     row = json.loads(line)
                     if (not isinstance(row, dict) or not isinstance(row.get("id"), str)
-                            or not TRIAL_ID.fullmatch(row["id"]) or row["id"] in rows
+                            or not _trial_id(row["id"]) or row["id"] in rows
                             or type(row.get("experiment")) is not bool or row.get("version") != 1):
                         raise ValueError("invalid or repeated registration")
                     if "close" in row:
                         close = row["close"]
                         if (not isinstance(close, dict) or not isinstance(close.get("sha256"), str)
                                 or not re.fullmatch(r"[0-9a-f]{64}", close["sha256"])):
                             raise ValueError("close must contain a SHA-256 digest")
                         if "result" in close and not isinstance(close["result"], str):
@@ -3003,17 +3237,17 @@ def trial_directory(home, ident):
     return folder.is_dir() and not folder.is_symlink()
 
 
 def trial_folders(home):
     """Match GND's recursive experiment inventory, without descending directory links."""
     found = set()
     for prefix, dirs, _ in os.walk(home):
         for name in dirs:
-            if TRIAL_ID.fullmatch(name):
+            if _trial_id(name):
                 found.add((Path(prefix) / name).relative_to(home).as_posix())
     return found
 
 
 def conclusions_digest(folder):
     path = folder / "CONCLUSIONS.md"
     try:
         if not path.is_file() or path.is_symlink():
@@ -3220,19 +3454,19 @@ def cmd_trial(pl, args):
         if args.new:
             for name in ("question", "asset", "rerun"):
                 if not (getattr(args, name) or "").strip():
                     raise ToolError("TRIAL_INPUT", f"trial --new requires --{name}", exit_code=2)
             if args.paid:
                 require_dec(pl, args.decision)
             folders = trial_folders(home)
             ids = folders | rows.keys()
-            seq = max((int(TRIAL_ID.fullmatch(Path(i).name)[1]) for i in ids), default=0) + 1
+            seq = max((int(Path(i).name[4:7]) for i in ids), default=0) + 1
             ident = f"EXP-{seq:03d}-trial"
-            if not TRIAL_ID.fullmatch(ident):
+            if not _trial_id(ident):
                 raise ToolError("TRIAL_ID", "no three-digit experiment id remains in this trial home")
             branch = f"trial/{nn}/{seq:03d}" if args.branch else None
             if branch:
                 state = pl.state()
                 if norm_phase(state.get("current_phase", "00")) != nn:
                     raise ToolError("TRIAL_BRANCH", f"the registered phase branch is for phase {state.get('current_phase')}, not {nn}")
                 base = state.get("phase_branch") or state.get("base_branch")
                 if not base or git(pl.root, "show-ref", "--verify", "refs/heads/" + base) is None:
@@ -3677,37 +3911,16 @@ def _validation_status(execution, pin, gaps):
     eligible = pin and execution["complete"] and not gaps
     if "withheld" in validation:
         view = validation["withheld"]
         status = _measurement_verdict(eligible and view["adequate"], view["product"])
         execution["summary"] += f", {view['summary']} {status}, {view['details']}"
     return _measurement_verdict(eligible and validation["adequate"], validation["product"])
 
 
-def _trial_bindings(front, trials, prefix):
-    """Parse plain or quoted flat scalars and isolate conflicts to the named trial."""
-    pins, invalid = {}, set()
-    marker = prefix + "EXP-" if prefix == "inheritance_" else prefix
-    for line in front or []:
-        if not re.match(r"""^['"]?""" + re.escape(marker), line):
-            continue
-        raw_key, separator, value = line.partition(":")
-        key = raw_key.rstrip()
-        if len(key) >= 2 and key[0] in ("'", '"') and key[0] == key[-1]:
-            key = key[1:-1]
-        trial = key.removeprefix(prefix)
-        match = re.fullmatch(r"""\s*(['"]?)([a-f0-9]{64})\1(?:\s+#.*)?\s*""", value)
-        if not separator or not match or trial not in trials or trial in pins or trial in invalid:
-            invalid.add(trial)
-            pins.pop(trial, None)
-        else:
-            pins[trial] = match[2]
-    return pins, invalid
-
-
 def _replay_proposal(*, manifest: dict, execution: dict, variations: dict, reduction: dict) -> dict:
     """Freeze the lineage of a checked discrepancy without copying run timing."""
     source = next(c for c in manifest["cases"] if c["id"] == reduction["source"])
     rule = next(o for o in manifest["obligations"] if o["id"] == source["obligation"])
     return dict(version=1, trial=execution["trial"], seed=manifest["seed"],
                 obligation=rule["id"], rule_sha256=rule["rule_sha256"], dependencies=rule["dependencies"],
                 manifest_sha256=execution["manifest_sha256"], variations_sha256=execution["variations_sha256"],
                 adapter_sha256=variations["adapter_sha256"], subjects_sha256=execution["subjects_sha256"],
@@ -3857,17 +4070,17 @@ def _challenge_inheritance(folder: Path, *, phase: str, pin: str, local_pin: str
     report = _control_file(folder, "inheritance.json", pin)
     _execution_fields(report, "version trial source obligations")
     _execution_require(type(report["version"]) is int and report["version"] == 1 and report["trial"] == folder.name)
     meta = report["source"]
     _execution_fields(meta, "phase trial revision challenge_sha256 validation_sha256 plan_sha256")
     previous, trial = meta["phase"], meta["trial"]
     _execution_require(isinstance(previous, str) and re.fullmatch(PHASE_ID, previous)
                        and norm_phase(previous) == previous and phase_key(previous) < phase_key(phase))
-    _execution_require(TRIAL_ID.fullmatch(trial) and re.fullmatch(r"[a-f0-9]{40}(?:[a-f0-9]{24})?", meta["revision"]))
+    _execution_require(_trial_id(trial) and re.fullmatch(r"[a-f0-9]{40}(?:[a-f0-9]{24})?", meta["revision"]))
     home = folder / "inherited"
     _execution_require(trial_directory(folder, "inherited") and trial_directory(home, trial))
     snapshot = home / trial
     _execution_require(not _has_import(snapshot))
     for name in ("challenge", "validation", "plan"):
         _execution_source(snapshot, "fault-plan.json" if name == "plan" else name + ".json", meta[name + "_sha256"])
     prior = {}
     status, counts = _challenge_manifest(snapshot, trial, meta["plan_sha256"], details=prior)
@@ -4005,125 +4218,135 @@ def _challenge_manifest(folder, trial, pin=None, *, proposals=None, details=None
         proposals.extend(_replay_proposal(manifest=manifest, execution=execution["report"],
                                           variations=execution["variations"], reduction=row)
                          for _, row in sorted(execution.get("candidates", {}).items()))
     if details is not None:
         details.update(obligations)
     return status, counts
 
 
-def _challenge_settings(front, key):
-    """Recognize only the flat setting itself, including malformed quoting for validation."""
-    settings = []
-    for line in front or []:
-        # A colon inside a quoted key belongs to its name.
-        quoted = re.match(r"""^("(?:[^"\\]|\\.)*"|'(?:[^']|'')*')\s*(?::|$)""", line)
-        if quoted:
-            if quoted[1][1:-1] == key:
-                settings.append(line)
-        elif re.match(r"""^['"]?""" + re.escape(key) + r"""['"]?\s*(?::|$)""", line):
-            settings.append(line)
-    return settings
-
-
 def check_challenge(pl: Planning, nn: str, methods: list, *, facts: dict, notes: list | None) -> list:
     """Report supplied evidence by default. A frozen corpus has no subject observations."""
     phase = pl.phase_dir(nn)
     context = phase / (nn + "-CONTEXT.md") if phase else None
     if not context or not context.is_file():
         return []
-    text = context.read_text(encoding="utf-8")
-    front, _ = split_frontmatter(text)
-    settings = _challenge_settings(front, "challenge")
+    _, settings = _prove_document(pl, context, "context")
     location = rel(pl.root, context)
-    replay_settings = _challenge_settings(front, "challenge_replays")
-    if replay_settings and (len(replay_settings) != 1 or not re.fullmatch(
-            r"""(['"]?)challenge_replays\1\s*:\s*(['"]?)propose\2(?:\s+#.*)?\s*""", replay_settings[0])):
-        return [issue(location, 0, "prove", "challenge_replays needs one propose setting")]
-    mode = "advisory"
-    if settings:
-        match = re.fullmatch(r"""(['"]?)challenge\1\s*:\s*(['"]?)(advisory|required)\2(?:\s+#.*)?\s*""", settings[0])
-        if len(settings) != 1 or not match:
-            return [issue(location, 0, "prove", "challenge needs advisory or required")]
-        mode = match[3]
+    if settings.errors:
+        return [issue(location, e.line, "prove", e.message) for e in settings.errors]
+    replay_settings = settings.fields.get("challenge_replays")
+    mode = settings.fields.get("challenge", "advisory")
     home = trial_home(pl, nn)
     messages = []
     inside = {row["method"] for row in facts.get("method_inside_home", [])}
     if mode == "required" and (not home or not methods or len(inside) != len(methods)):
         messages.append("challenge needs a registered method inside the trial home")
     trials = {row["trial"] for row in facts.get("method_trial", []) if row["method"] in inside}
-    imports, bad_imports = _trial_bindings(front, trials, "inheritance_")
-    if bad_imports:
-        messages.append("challenge invalid evidence for inheritance bindings")
-    pins, invalid = _trial_bindings(front, trials, "fault_plan_")
-    if invalid:
-        messages.append("challenge invalid evidence for fault plan bindings")
+    bindings = _resolve_pins(settings, trials=trials)
+    imports, pins = bindings.imports, bindings.faults
+    allow_proposals = replay_settings and notes is not None and all(e.trial for e in bindings.errors)
+    problems = [issue(location, e.line, "prove", e.message) for e in bindings.errors]
     if home:
         for trial in sorted(trials):
             required = ("trial", "trial_folder", "closed_trial", "closable_trial", "kept_trial",
                         "answered_trial", "unchanged_conclusions")
-            if not TRIAL_ID.fullmatch(trial) or not trial_directory(home, trial):
+            if not _trial_id(trial) or not trial_directory(home, trial):
                 if mode == "required" or trial in imports:
                     messages.append("challenge needs a phase-local trial directory")
                 continue
             folder = home / trial
-            importing = trial in imports or trial in bad_imports or _has_import(folder)
+            if trial in bindings.invalid:
+                continue
+            importing = trial in imports or _has_import(folder)
             report = folder / "challenge.json"
             if (not importing and not report.exists() and not report.is_symlink() and mode == "advisory"
                     and trial not in pins and not _has_validation(folder)):
                 continue
             if not all({"trial": trial} in facts.get(key, []) for key in required):
                 messages.append(f"challenge {trial} needs an unchanged kept trial in phase {nn}")
                 continue
             try:
-                proposals = [] if replay_settings and notes is not None and trial not in invalid else None
+                proposals = [] if allow_proposals else None
                 if importing:
-                    _execution_require(trial not in invalid and trial in imports)
+                    _execution_require(trial in imports)
                     status, counts = _challenge_inheritance(folder, phase=nn, pin=imports[trial],
                                                             local_pin=pins.get(trial), proposals=proposals)
                 else:
                     status, counts = _challenge_manifest(folder, trial, pins.get(trial), proposals=proposals)
             except (OSError, ValueError, TypeError, KeyError, RecursionError):
                 messages.append(f"challenge {trial} missing or invalid evidence")
             else:
                 if proposals:
                     notes.extend("replay proposal " + json.dumps(p, sort_keys=True, separators=(",", ":"))
                                  for p in proposals)
                 message = f"challenge {trial} {status}, {counts}"
                 if status != "supported":
                     messages.append(message)
                 elif notes is not None:
                     notes.append(message)
     if mode == "required":  # enforce challenge
-        return [issue(location, 0, "prove", message) for message in messages]
+        return problems + [issue(location, 0, "prove", message) for message in messages]
     if notes is not None:
+        notes.extend(f"{e.message} at line {e.line}" for e in bindings.errors)
         notes.extend(messages)
     return []
 
 
 def _goal_section(text: str, *, include_subsections: bool) -> str:
     """Keep nested targets for required controls and preserve the legacy section boundary."""
     heading = re.search(r"^(#{1,6}) (?:[0-9]+\. )?Goals and targets[^\n]*$", text, re.M)
     if not heading:
         return ""
     depth = len(heading[1]) if include_subsections else 6
     return re.split(rf"^#{{1,{depth}}} ", text[heading.end():], maxsplit=1, flags=re.M)[0]
 
 
+def _measured_verdict(value):
+    if value.startswith("Pivot:"):
+        return bool(value[len("Pivot:"):].strip())
+    if value.startswith("Kill"):
+        return len(value) == 4 or not (value[4].isalnum() or value[4] == "_")
+    return value == "Go"
+
+
+def _selected_goals(context_text, goals, location, issues, *, required):
+    """Check target coverage and return measured verdicts for required controls."""
+    goal_section = _goal_section(context_text, include_subsections=required)
+    selected = {}
+    for table in markdown_tables(goal_section):
+        if not table or "Verdict" not in table[0][1]:
+            continue
+        verdict = table[0][1].index("Verdict")
+        for _, cells in table[1:]:
+            if len(cells) > verdict and cells[verdict].startswith(("Go", "Pivot")) and cells[0] not in goals:
+                issues.append(issue(location, 0, "prove", "missing method record for " + cells[0]))
+            if required:
+                value = cells[verdict] if len(cells) > verdict else ""
+                if not cells[0] or cells[0] in selected or not _measured_verdict(value):
+                    issues.append(issue(location, 0, "prove", "expected a unique goal and measured verdict"))
+                selected[cells[0]] = value
+    return selected
+
+
 def check_prove(pl: Planning, nn: str, notes=None) -> list:
     pdir = pl.phase_dir(nn)
     folder = pdir or pl.dir / "phases" / nn
     try:
         _, context, path = _premise_notes(pl, folder, nn)
     except (OSError, ValueError, RuntimeError) as exc:
         return [issue(rel(pl.root, folder), 0, "premise", f"premise: {exc}")]
-    text = path.read_text(encoding="utf-8") if path.is_file() else ""
-    context_text = context.read_text(encoding="utf-8") if pdir and context.is_file() else ""
-    mode = parse_frontmatter(context_text).get("claim_controls")
-    version = parse_frontmatter(text).get("prove_format")
+    text, proof = _prove_document(pl, path, "proof")
+    context_text, settings = _prove_document(pl, context if pdir else None, "context")
+    errors = [issue(rel(pl.root, source), e.line, "prove", e.message)
+              for source, doc in ((context, settings), (path, proof)) for e in doc.errors]
+    if errors:
+        return errors
+    mode = settings.fields.get("claim_controls")
+    version = proof.fields.get("prove_format")
     if mode == "required":
         text = _claim_markdown(text)
         context_text = _claim_markdown(context_text)
     heading, tables = method_table(text)
     expected = PROVE_HEADER + (["Trial id"] if version == "2" else [])
     issues, goals = premise_issues(pl, nn), set()
     if version not in (None, "2") or (version is None and trial_home(pl, nn) is not None):
         issues.append(issue(rel(pl.root, path), 0, "prove", "a phase with a trial home requires prove_format: 2"))
@@ -4131,37 +4354,21 @@ def check_prove(pl: Planning, nn: str, notes=None) -> list:
         issues.append(issue(rel(pl.root, path), 0, "prove", "Method record requires the template's %d-column table" % len(expected)))
     else:
         offset = text[:heading.end()].count("\n")
         for lineno, cells in tables[0][1:]:
             goals.add(cells[0])
             if len(cells) != len(expected) or any(not c or "to fill" in c.lower() for c in cells):
                 issues.append(issue(rel(pl.root, path), offset + lineno, "prove",
                                     "method record row has empty, To fill or missing cells"))
-    goal_section = _goal_section(context_text, include_subsections=mode == "required")
-    selected = {}
-    for table in markdown_tables(goal_section):
-        if not table or "Verdict" not in table[0][1]:
-            continue
-        verdict = table[0][1].index("Verdict")
-        for _, cells in table[1:]:
-            if len(cells) > verdict and cells[verdict].startswith(("Go", "Pivot")) and cells[0] not in goals:
-                issues.append(issue(rel(pl.root, path), 0, "prove", "missing method record for " + cells[0]))
-            if mode == "required":
-                value = cells[verdict] if len(cells) > verdict else ""
-                if not cells[0] or cells[0] in selected or not re.fullmatch(r"Go|Pivot:\s*\S.*|Kill(?:\b.*)?", value):
-                    issues.append(issue(rel(pl.root, path), 0, "prove", "expected a unique goal and measured verdict"))
-                selected[cells[0]] = value
+    selected = _selected_goals(context_text, goals, rel(pl.root, path), issues, required=mode == "required")
     if mode is not None and (mode != "required" or version != "2"):
         issues.append(issue(rel(pl.root, path), 0, "prove", "claim_controls needs required and prove_format: 2"))
         return issues
-    front, _ = split_frontmatter(context_text)
-    if version != "2" and (_challenge_settings(front, "challenge")
-                           or _challenge_settings(front, "challenge_replays")
-                           or _trial_bindings(front, set(), "inheritance_")[1]):
+    if version != "2" and any(key.text != "trial_home" for key, _ in settings.occurrences):
         issues.extend(check_challenge(pl, nn, [], facts={}, notes=notes))
     if version == "2":
         methods = [cells for _, cells in tables[0][1:]] if tables and tables[0][0][1] == expected else []
         facts = trial_facts(pl, nn, methods)
         issues.extend(check_challenge(pl, nn, methods, facts=facts, notes=notes))
         if mode == "required":
             if not facts.get("trial_log"):
                 return issues + [issue(rel(pl.root, path), 0, "prove", "Claim controls require a trial home and log")]
@@ -6921,17 +7128,17 @@ def branch_facts(pl, nn, state, trials=None):
     trial_refs = set()
     home = trial_home(pl, nn)
     for trial in inventory.get("trials", []):
         ident = trial["id"]
         if not home or not trial_directory(home, ident):
             raise ToolError("BRANCH_SCAN", f"cannot verify branch registration for missing trial folder {ident}", exit_code=2)
         branch = trial.get("branch")
         if branch:
-            if branch != f"trial/{nn}/{TRIAL_ID.fullmatch(ident)[1]}":
+            if branch != f"trial/{nn}/{ident[4:7]}":
                 raise ToolError("BRANCH_SCAN", f"branch {branch} does not match registration {ident}", exit_code=2)
             trial_refs.add(branch)
     directory = pl.phase_dir(nn)
     if directory is None:
         phase = pl.phase(nn) or {}
         directory = pl.dir / "phases" / (nn + "-" + (phase.get("slug") or "phase"))
     paths = {":(literal)" + rel(pl.root, directory)}
     try:
diff --git a/tests/fixtures/plugin-parity/cells.json b/tests/fixtures/plugin-parity/cells.json
index 56fdc9ea..a769aa32 100644
--- a/tests/fixtures/plugin-parity/cells.json
+++ b/tests/fixtures/plugin-parity/cells.json
@@ -496,17 +496,17 @@
     "skills/process-phase/references/review-tool.md": "d3bd834ddd3b9c743ead9b254129c5b95d7283897e35fdae956cf08fc2480c01",
     "skills/process-phase/references/routing-planning-root.md": "375ae9aa7332311a94cec997f3602832c1ba355167b856f840d773e1c0897194",
     "skills/process-phase/references/spec-note-contract.md": "8af40d405f35f0a3a7dc7fdf36a19b287b2e39219e06ce85191a05ab7f2ca209",
     "skills/process-phase/references/specify.md": {
       "dvtp": "dd227a7ba85d62d53846ff44bf4b60cc6fbda421d502248ba6aa9030ea744df7",
       "dvtm": "f921fb1983d3bbc1bbd1e8e19fd456b998e32bc7c9355c02a84f8467e5284e26"
     },
     "skills/process-phase/references/standing-rules.md": "83b979d30c05d2bb6eebbd790fa331fcada930bc5150ff3d62fd237eb3bb03c9",
-    "skills/process-phase/references/trials.md": "e3a700cb759f70fb003cde1bd0e1071b0cfc01e8766c6c73d325f54489e04cee",
+    "skills/process-phase/references/trials.md": "5e2920ca31955e44069a7a88b4b349ed1ee4cf86a3bb0d466b872469b33bf89c",
     "skills/process-phase/references/verification-selection.md": "2dbc244474b57b663407ada775ca8ac3ccb54165273f3b8e195bc6313ea1bc7a",
     "skills/process-phase/references/verify.md": {
       "dvtp": "6b98aea0be27897c6d142efe542fd0b29e1f229eeac3925960cedf8b54b46097",
       "dvtm": "0753791d7d554b4254c204d7edadfdc5fc6e9d8dd12225d9ab571aa2a11053a3"
     },
     "skills/process-phase/scripts/gates.json": "7f827b4ee5e9ad11705eee98834b328b6fb946b8de5aa03bbaafbfbed4870446",
     "skills/process-phase/templates/BRIEF.md": "5aa45626767a6e246f19f8cc47ce6bfc34a33c953e890aa1f55823bcd382d4a9",
     "skills/process-phase/templates/CONTEXT.md": "889776620fbfa71ef672f8b3423112e595c7807f0c01544d5eed7e72f4aacb60",
@@ -548,17 +548,17 @@
     "skills/process-roadmap-phase/references/plan.md": {
       "dvtp": "35ba47044628b3716b230913a320b4cfa800ebefcab1b05ad5df5a8b898beccd",
       "dvtm": "6ba0f8abc5cfa83e1c0ab31c627d2dc9e1dbe1ba6acf1edf6e835e046d9dc687"
     },
     "skills/process-roadmap-phase/references/specify.md": {
       "dvtp": "dd227a7ba85d62d53846ff44bf4b60cc6fbda421d502248ba6aa9030ea744df7",
       "dvtm": "f921fb1983d3bbc1bbd1e8e19fd456b998e32bc7c9355c02a84f8467e5284e26"
     },
-    "skills/process-roadmap-phase/references/trials.md": "e3a700cb759f70fb003cde1bd0e1071b0cfc01e8766c6c73d325f54489e04cee",
+    "skills/process-roadmap-phase/references/trials.md": "5e2920ca31955e44069a7a88b4b349ed1ee4cf86a3bb0d466b872469b33bf89c",
     "skills/process-roadmap-phase/references/verify.md": {
       "dvtp": "6b98aea0be27897c6d142efe542fd0b29e1f229eeac3925960cedf8b54b46097",
       "dvtm": "0753791d7d554b4254c204d7edadfdc5fc6e9d8dd12225d9ab571aa2a11053a3"
     },
     "skills/process-roadmap-phase/scripts/gates.json": "7f827b4ee5e9ad11705eee98834b328b6fb946b8de5aa03bbaafbfbed4870446",
     "skills/process-roadmap-phase/templates/BRIEF.md": "5aa45626767a6e246f19f8cc47ce6bfc34a33c953e890aa1f55823bcd382d4a9",
     "skills/process-roadmap-phase/templates/CONTEXT.md": "889776620fbfa71ef672f8b3423112e595c7807f0c01544d5eed7e72f4aacb60",
     "skills/process-roadmap-phase/templates/DEFERRED.md": "961b7fe97943eaffbcb23adeffe9b7ca9df6c158216a349bdc673fe712882010",
diff --git a/tests/test_phase_trials.py b/tests/test_phase_trials.py
index b92e27a7..06156f61 100644
--- a/tests/test_phase_trials.py
+++ b/tests/test_phase_trials.py
@@ -520,20 +520,25 @@ def test_claim_controls_refuse(project, case):
 @pytest.mark.parametrize("client", ["codex", "claude"])
 def test_claim_controls_synced(project, client, monkeypatch):
     from test_sync import mixed_example
 
     repo, run = project
     skills = mixed_example(repo, "phase", client)
     monkeypatch.setattr(sys.modules[__name__], "TOOL", skills / "process-phase/scripts/phase_tool.py")
     folder = claim_fixture(project, "plain")
+    context = repo / ".planning/phases/04-local/04-CONTEXT.md"
+    context.write_text(context.read_text().replace("claim_controls: required", "'claim_controls': 'required'"))
     run("check", "--prove", "04", plain=True)
     (folder / "inputs.json").unlink()
     refused = run("check", "--prove", "04", plain=True, code=1)
     assert "invalid claim files" in json.dumps(refused)
+    claim_fixture(project, "wrong allow")
+    context.write_text(context.read_text().replace("claim_controls: required", "'claim_controls': 'required'"))
+    assert "mismatch" in str(run("check", "--prove", "04", plain=True, code=1))
 
 
 @pytest.mark.parametrize("fragment,where,code", [
     ("~~~sh\n# replay\n~~~", "before", 0),
     ("````sh\n```\n# replay\n````", "inside", 0),
     ("<!-- draft\n### Claim controls\n### Method record\n-->", "before", 0),
     ("<!--\n{table}\n-->", "replace", 1),
     ("~~~md\n{table}\n~~~", "replace", 1),
@@ -1977,8 +1982,290 @@ def test_inheritance_dimensions(project, case):
     elif case == "local conflict":
         assert "invalid evidence" in result
     elif case == "unbound local":
         assert "inadequate_measurement" in result and "remaining=reciprocal" in result
     elif case == "source null":
         assert "demo=unknown" in result
     else:
         assert "demo=changed" in result and "scope." in result
+
+
+def test_prove_configuration_corpus():
+    import runpy
+    api = runpy.run_path(str(TOOL))
+    corpus = ROOT / ".planning/milestones/structured-prove-parsing/notes/phase-1-corpus"
+    observations = {}
+    for case in json.loads((corpus / "inputs.json").read_bytes()):
+        settings = api["_prove_settings"](case["document"], role=case["role"])
+        pins = api["_resolve_pins"](settings, trials={"EXP-001-a", "EXP-002-b"})
+        if settings.errors:
+            result = dict(error="global", line=settings.errors[0].line)
+        elif pins.errors:
+            problem = pins.errors[0]
+            result = dict(error="unattributed", line=problem.line)
+            if problem.trial:
+                result.update(error="trial", trial=problem.trial)
+                assert problem.trial not in pins.faults and problem.trial not in pins.imports
+                if pins.faults:
+                    result.update(unaffected=next(iter(pins.faults)))
+        else:
+            result = dict(fields=dict(settings.fields))
+        assert case["id"] not in observations
+        observations[case["id"]] = result
+    answers = json.loads((corpus / "answers.json").read_bytes())
+    assert len(answers) == len(observations) == 320
+    for key, result in observations.items():
+        assert result == answers[key], key
+
+
+@pytest.mark.parametrize("case", ["plain", "wrong allow"])
+def test_prove_configuration_claim(project, case):
+    repo, run = project
+    claim_fixture(project, case)
+    context = repo / ".planning/phases/04-local/04-CONTEXT.md"
+    original = context.read_text()
+    corpus = ROOT / ".planning/milestones/structured-prove-parsing/notes/phase-1-corpus"
+    for item in json.loads((corpus / "inputs.json").read_bytes()):
+        if item["id"].startswith("claim_controls-"):
+            setting = item["document"].splitlines()[1]
+            body = original.replace("claim_controls: required", setting)
+            context.write_bytes(body.replace("\n", "\r\n" if "\r" in item["document"] else "\n").encode())
+            result = run("check", "--prove", "04", plain=True, code=int(case != "plain"))
+            if case != "plain":
+                assert "mismatch" in str(result)
+
+
+def test_prove_configuration_invalid(project):
+    repo, run = project
+    claim_fixture(project, "plain")
+    path = repo / ".planning/phases/04-local/04-CONTEXT.md"
+    data = path.read_bytes()
+    for value in (b'claim_controls: required\n"claim_controls": required', b"claim_controls: 'required",
+                  b"claim_controls: \xff", b"prove_format: 2\n  more", b"claim_controls: required\n  more",
+                  b'"claim_controls" junk: required', b"trial_home: a\x00b"):
+        path.write_bytes(data.replace(b"claim_controls: required", value))
+        issues = run("check", "--prove", "04", plain=True, code=1)["data"]["issues"]
+        assert issues[0]["line"] >= 3 and "CONTEXT.md" in str(issues[0])
+
+
+def test_prove_configuration_home(project):
+    repo, run = project
+    path = repo / ".planning/phases/04-local/04-CONTEXT.md"
+    path.write_text("---\nnotes: |\n  challenge: optional\n\"trial_home\": 'data/#04' # safe\n---\n")
+    trial = register(run, plain=True)
+    assert (repo / "data/#04" / trial).is_dir()
+    run("trial", "--phase", "04", "--close", trial, "--result", "measured", "--disposition", "kept", plain=True)
+    assert trial in str(run("facts", "--phase", "04", "--trials", plain=True))
+    method(repo, trial, folder="data/#04")
+    proof = path.parent / "04-EVIDENCE/prove.md"
+    proof.write_text(proof.read_text().replace("prove_format: 2", "'prove_format': '2' # version"))
+    run("check", "--prove", "04", plain=True)
+
+
+@pytest.mark.parametrize("client", ["source", "codex", "claude"])
+def test_prove_configuration_isolation(project, client, monkeypatch):
+    repo, run = project
+    if client != "source":
+        from test_sync import mixed_example
+        skills = mixed_example(repo, "phase", client)
+        monkeypatch.setattr(sys.modules[__name__], "TOOL", skills / "process-phase/scripts/phase_tool.py")
+    first, one = fault_fixture(project, "ok")
+    proof = repo / ".planning/phases/04-local/04-EVIDENCE/prove.md"
+    row = proof.read_text().splitlines()[-1]
+    second, two = fault_fixture(project, "ok")
+    proof.write_text(proof.read_text() + row.replace("G1", "G2") + "\n")
+    context = fault_context(repo, first, one)
+    base = f"trial_home: trials/04\n'challenge_replays': 'propose'\nfault_plan_{second}: {two}\n"
+    good = f"fault_plan_{first}: {one}\n"
+
+    def observe(mode, extra, invalid=True):
+        selector = f"challenge: {mode}\n" if mode else ""
+        context.write_text("---\n" + base + selector + extra + "---\n")
+        result = run("check", "--prove", "04", plain=True, code=int(invalid and mode == "required"))
+        assert ("invalid evidence" in str(result)) == invalid
+        notes = result["data"].get("notes", [])
+        return {p["trial"]: p for p in (json.loads(n.removeprefix("replay proposal ")) for n in notes
+                                       if n.startswith("replay proposal "))}
+
+    expected = observe("", good, False)
+    assert set(expected) == {first, second}
+    for mode in ("required", "advisory", ""):
+        for quote in ("", "'", '"'):
+            broken = f'"fault_plan_{first}: {quote}{one}{quote}\n'
+            for conflict in (broken + good, good + broken):
+                assert observe(mode, conflict) == {second: expected[second]}
+        assert observe(mode, good + f"inheritance_EXP_001-a: {one}\n") == {}
+        assert observe(mode, good + f"inheritance_EXP-001-b: {one}\n") == expected
+        assert observe(mode, good + "inheritance_expected: ok\n'challenge:note': ok\n", False) == expected
+
+
+def test_prove_parser_contract(project, monkeypatch, capsys, tmp_path):
+    import ast
+    import symtable
+    import runpy
+    repo, _ = project
+    monkeypatch.setenv("PATH", str(tmp_path / "plain-bin"))
+    api = runpy.run_path(str(TOOL))
+    calls = []
+    original = api["_front_tokens"]
+
+    def tokens(text, *, role):
+        calls.append(role)
+        return original(text, role=role)
+
+    namespace = api["main"].__globals__
+    monkeypatch.setitem(namespace, "_front_tokens", tokens)
+    legacy = api["parse_frontmatter"]
+
+    def guard(text):
+        assert "trial_home:" not in text and "prove_format:" not in text
+        return legacy(text)
+
+    monkeypatch.setitem(namespace, "parse_frontmatter", guard)
+
+    def command(*args):
+        calls.clear()
+        code = api["main"](["--root", str(repo), "--format", "json", *args])
+        response = json.loads(capsys.readouterr().out)
+        assert code == 0 or "--all" in args and response["error"]["code"] == "CHECK_FAILED", response
+        assert sorted(calls) == (["context", "proof"] if "--prove" in args else ["context"])
+        return response["data"]
+
+    trial = command("trial", "--phase", "04", "--new", "--question", "Demo?", "--asset", "copy",
+                    "--rerun", "demo")["id"]
+    command("trial", "--phase", "04", "--close", trial, "--disposition", "kept", "--result", "done")
+    method(repo, trial)
+    command("facts", "--phase", "04", "--trials")
+    command("check", "--prove", "04")
+    command("check", "--all", "--prove", "04")
+    with monkeypatch.context() as patch:
+        patch.setitem(namespace, "_front_tokens", lambda text, **kw: tokens(text, **kw) and tokens(text, **kw))
+        with pytest.raises(AssertionError):
+            command("check", "--prove", "04")
+
+    def audit(source):
+        tree = ast.parse(source)
+        functions = {n.name: n for n in tree.body if isinstance(n, ast.FunctionDef)}
+        scopes = {child.get_name(): child for child in symtable.symtable(source, str(TOOL), "exec").get_children()}
+        pending = ["_prove_settings", "_resolve_pins", "_prove_document", "_trial_id"]
+        visited = set()
+        while pending:
+            name = pending.pop()
+            if name in visited:
+                continue
+            visited.add(name)
+            for node in ast.walk(functions[name]):
+                if isinstance(node, ast.Name):
+                    assert node.id not in {"re", "parse_frontmatter", "split_frontmatter"}
+                    if node.id in functions and node.id in scopes[name].get_globals():
+                        pending.append(node.id)
+                if isinstance(node, ast.Import):
+                    assert all(alias.name != "re" for alias in node.names)
+                if isinstance(node, ast.ImportFrom):
+                    assert node.module != "re"
+        assert {"_front_tokens", "_quoted_scalar", "_front_entry", "_pin_prefix"} <= visited
+
+    source = TOOL.read_text()
+    audit(source)
+    for extra in ("re.match('', value)", "import re as engine\n    engine.match('', value)", "helper(value)"):
+        changed = source.replace("def _trial_id(value):", "def _trial_id(value):\n    " + extra)
+        with pytest.raises(AssertionError):
+            audit(changed + "\ndef helper(value):\n    return re.match('', value)\n")
+
+    def profile(frame, event, arg):
+        if event == "call":
+            assert frame.f_globals.get("__name__") != "re"
+
+    previous = sys.getprofile()
+    try:
+        sys.setprofile(profile)
+        for value in ("'a''b'", '"a\\\\b"', '"a\\"b"', "Ω", "-" * 5000):
+            document = "---\ntrial_home\t:\t" + value + "\n---\n"
+            assert not api["_prove_settings"](document, role="context").errors
+        line = '"challenge": "required"'
+        for i in range(1, len(line)):
+            result = api["_prove_settings"]("---\n" + line[:i] + "\n---\n", role="context")
+            if i >= len('"challenge'):
+                assert result.errors
+        for value in (": required", "required:", "required required", "'required'junk"):
+            assert api["_prove_settings"]("---\nchallenge: " + value + "\n---", role="context").errors
+        doc = "---\nfault_plan_EXP-001-a: " + "a" * 64 + "\n---"
+        api["_resolve_pins"](api["_prove_settings"](doc, role="context"), trials={"EXP-001-a"})
+    finally:
+        sys.setprofile(previous)
+
+
+def test_prove_configuration_unsafe_home(project):
+    repo, run = project
+    path = repo / ".planning/phases/04-local/04-CONTEXT.md"
+    (repo / "alias").symlink_to(repo.parent, target_is_directory=True)
+    for value in (str(repo / "other"), "../other", "alias/other"):
+        path.write_text(f'---\n"trial_home": "{value}"\n---\n')
+        for args in (("facts", "--trials"), ("trial", "--new", "--question", "Demo?", "--asset", "copy",
+                                           "--rerun", "demo")):
+            assert run(*args, "--phase", "04", code=1, plain=True)["error"]["code"] == "TRIAL_HOME"
+        assert not (repo / "other").exists() and not (repo.parent / "other").exists()
+
+
+def test_prove_configuration_bad_pins(project):
+    repo, run = project
+    trial, pin = fault_fixture(project, "ok")
+    context = fault_context(repo, trial, pin)
+    for mode in ("required", "advisory"):
+        for wrong in (pin.upper(), pin[:-1], pin + "b", pin + " junk", "g" + pin[1:], '"' + pin):
+            context.write_text(f"---\ntrial_home: trials/04\nchallenge: {mode}\nchallenge_replays: propose\n"
+                               f"fault_plan_{trial}: {wrong}\n---\n")
+            result = run("check", "--prove", "04", plain=True, code=int(mode == "required"))
+            assert "invalid evidence for fault plan" in str(result)
+            assert " supported," not in str(result) and "replay proposal " not in str(result)
+            assert wrong not in str(result)
+
+
+@pytest.mark.parametrize("key", ['"claim_controls" required', '""claim_controls": required',
+                                 "''claim_controls': required", "claim_controls required"])
+def test_prove_damaged_selector(project, key):
+    repo, run = project
+    claim_fixture(project, "wrong allow")
+    path = repo / ".planning/phases/04-local/04-CONTEXT.md"
+    path.write_text(path.read_text().replace("claim_controls: required", key))
+    result = run("check", "--prove", "04", plain=True, code=1)
+    assert any(i["line"] == 3 and "claim_controls" in i["message"] for i in result["data"]["issues"])
+
+
+@pytest.mark.parametrize("key", ['"fault_plan_{trial}" {pin}', '""fault_plan_{trial}": {pin}'])
+def test_prove_damaged_pin(project, key):
+    repo, run = project
+    trial, pin = fault_fixture(project, "ok")
+    context = fault_context(repo, trial, pin, mode="advisory")
+    extra = key.format(trial=trial, pin=pin)
+    context.write_text(context.read_text().replace("trial_home:", extra + "\ntrial_home:"))
+    result = run("check", "--prove", "04", plain=True)
+    assert "invalid evidence" in str(result) and " supported," not in str(result)
+
+
+@pytest.mark.parametrize("body,lines", [('challenge: ""\nchallenge: required\n---', [2, 3]),
+                                         ("challenge: bogus\n---", [2]), ("claim_controls: required", [1])])
+def test_prove_invalid_field_view(body, lines):
+    import runpy
+    doc = runpy.run_path(str(TOOL))["_prove_settings"]("---\n" + body, role="context")
+    assert [e.line for e in doc.errors] == lines
+    assert not doc.fields
+
+
+@pytest.mark.parametrize("reverse", [False, True])
+def test_prove_distinct_pin_errors(reverse):
+    import runpy
+    api = runpy.run_path(str(TOOL))
+    lines = ["inheritance_EXP-001-a: bad", "fault_plan_EXP-001-a: " + "0" * 64]
+    doc = api["_prove_settings"]("\n".join(["---", *lines[::-1 if reverse else 1], "---"]), role="context")
+    pins = api["_resolve_pins"](doc, trials={"EXP-001-a"})
+    assert not pins.faults and not pins.imports and pins.invalid == {"EXP-001-a"}
+    assert len(pins.errors) == 1 and "inheritance" in pins.errors[0].message
+
+
+def test_prove_challenge_direct(project):
+    import runpy
+    api = runpy.run_path(str(TOOL))
+    path = project[0] / ".planning/phases/04-local/04-CONTEXT.md"
+    path.write_text("---\ntrial_home: trials/04\nchallenge: bogus\n---\n")
+    issues = api["check_challenge"](api["Planning"](project[0]), "04", [], facts={}, notes=[])
+    assert issues[0]["line"] == 3 and issues[0]["rule"] == "prove"
END OF FOCUSED MATERIAL for b3f72771. The helper also supplies the full patch and files.

## The change under review

The work from `2a2b0681780d537b6d8469f2ae1f72d27576fbc0` to the working tree at `b3f72771c673`. Its diff is `.planning/milestones/structured-prove-parsing/notes/reviews/phase-1-r2/diff.patch`.

## What to read

Paths are relative to the repository root, the directory you start in. Before you rely
on a file, check its SHA-256 (`shasum -a 256 <path>`); if one differs, say so first in
your answer: you are not reading the bytes this brief names.

| File | SHA-256 |
|---|---|
| `.planning/milestones/structured-prove-parsing/notes/reviews/phase-1-r2/diff.patch` | `eef2f6e64592ec31270501cdf1c8e65532ae2716df8fcd34bbcd13fb67279a20` |
| `.devtools/components/COMPONENTS.md` | `0114c62e0dc0993b26f71b4899ca6b48007931836d510d2f0993f6f2195cb364` |
| `.devtools/components/modules/_root.md` | `aebaf01456bcfd97597c8ea903a4939fa04ae376bdc95892f0e40ce3fea641f0` |
| `.devtools/components/modules/skills.md` | `80d409c73229798995a89f11f89d9388996d7622c307fcdb0a8fe2e4afa013b1` |
| `.devtools/reach-evidence.json` | `535e70ba4e72e2aa212d0411f17e4d174bef310bdf23d2ce7627225aea353d66` |
| `.planning/milestones/structured-prove-parsing/notes/phase-1-REACH-START.json` | `1836db2998946cdaf3c932014a890d8768aa7e47133a0d026c9431444fe67663` |
| `.planning/milestones/structured-prove-parsing/notes/phase-1-progress.json` | `97879175aa596737d62567e67c5543c95dbe679936a0900d459fcff278118d68` |
| `devtools/PLUGIN_VERSION` | `8f3d87ebe1ab258b499ab9a8f288ce4a81e474218fb5d9075f102cd14cb8ab3b` |
| `devtools/ci_local.sh` | `883110915fd0d3e87eff6d8e6902354068177532ca0dc1150a4d358a3a46b016` |
| `devtools/plugin_parity.py` | `3b1900d7481d4d6f704c40c7697819ed16b0ff6c95e8dfd29fee87e1f3f4c8bf` |
| `devtools/release_plugins.py` | `d76501d89cc26110587b2720d3e72184569b5e3cfbb34dab434e9a3ca7db251a` |
| `docs/phase.html` | `1d978133055901890d96e1c0f7e6e0ee50d7368f53b389c9c7cb822c0c27fd86` |
| `plugins/dvtm/.claude-plugin/plugin.json` | `41321bf64aa18190b79e5299d03a9bfab74053146dc7f51ec21ae1ea909e4699` |
| `plugins/dvtm/skills/commit-checks/references/phase_tool.sha256` | `013b473908427dc0abb2c9f93ca53899a7514888776a07a28031d47c993b4186` |
| `plugins/dvtm/skills/process-phase/references/trials.md` | `5e2920ca31955e44069a7a88b4b349ed1ee4cf86a3bb0d466b872469b33bf89c` |
| `plugins/dvtm/skills/process-phase/scripts/phase_tool.py` | `d6008cea8329b041d1e82fc8884349c4d42e3e8e77df70d7c60796d38d59a2a1` |
| `plugins/dvtm/skills/process-roadmap-phase/references/trials.md` | `5e2920ca31955e44069a7a88b4b349ed1ee4cf86a3bb0d466b872469b33bf89c` |
| `plugins/dvtm/skills/process-roadmap-phase/scripts/phase_tool.py` | `d6008cea8329b041d1e82fc8884349c4d42e3e8e77df70d7c60796d38d59a2a1` |
| `plugins/dvtp/.claude-plugin/plugin.json` | `e0d7bf6a5c37050c6059836ea5e80a99876b091cf0260b1a2c24ec1a11e169a8` |
| `plugins/dvtp/skills/commit-checks/references/phase_tool.sha256` | `013b473908427dc0abb2c9f93ca53899a7514888776a07a28031d47c993b4186` |
| `plugins/dvtp/skills/process-phase/references/trials.md` | `5e2920ca31955e44069a7a88b4b349ed1ee4cf86a3bb0d466b872469b33bf89c` |
| `plugins/dvtp/skills/process-phase/scripts/phase_tool.py` | `d6008cea8329b041d1e82fc8884349c4d42e3e8e77df70d7c60796d38d59a2a1` |
| `plugins/dvtp/skills/process-roadmap-phase/references/trials.md` | `5e2920ca31955e44069a7a88b4b349ed1ee4cf86a3bb0d466b872469b33bf89c` |
| `plugins/dvtp/skills/process-roadmap-phase/scripts/phase_tool.py` | `d6008cea8329b041d1e82fc8884349c4d42e3e8e77df70d7c60796d38d59a2a1` |
| `skills/phase/process-phase/references/trials.md` | `7e931331557c5b1ad4e52cbf04f70d23410e8bd6f226a8c30efd057e4df6838b` |
| `skills/phase/process-phase/scripts/phase_tool.py` | `d6008cea8329b041d1e82fc8884349c4d42e3e8e77df70d7c60796d38d59a2a1` |
| `tests/fixtures/plugin-parity/cells.json` | `618f3aeb13b5b73fb3a7149acbb103cc2a686bb4750618b2bac480d8944d692c` |
| `tests/test_phase_trials.py` | `a695b264bd8340f4719081a5ce1b65be548c648bd09bb8eb04065da877ebe35c` |
| `.planning/milestones/structured-prove-parsing/notes/phase-1-spec.md` | `892bac873e0ed85acdd278d1608f2daeb1bbbe0d3070cff88d1bac6cbd331dd7` |

You may read anything else in the repository that helps you answer.

## A standing check: code fitted to its examples

Whatever the question above, also look in the code this change adds or changes for a
solution that handles the examples in its tests and fixtures, and not the whole class of
input it is given:

- a regular expression, string split, slice or index over structured text (JSON, YAML,
  TOML, source code, paths, command lines) that a parser or an existing reader in this
  repository already reads;
- a pattern over output this project renders itself (a report, a table, a log line), where
  the code could have been handed the data instead;
- a pattern fitted to the fixtures: it matches every committed example and fails on a
  legal input with other whitespace, quoting, casing, nesting, Unicode or a line break;
- a branch on one literal name, file or message, added to make one case pass;
- a second matcher for something an existing helper already does.

A regular expression is not a finding in itself: one that states the whole grammar of a
flat token (an identifier, a version number, a hex digest) is the right tool. For each
suspect, build a legal input that the tests and fixtures lack and run the code on it.
Report a finding only with that input: what the code returned and what it should have
returned. A suspicion with no breaking input is style: label it so. In your list of what
you checked, name each matcher you tried and the input you tried it with.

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
