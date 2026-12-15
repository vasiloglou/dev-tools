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
