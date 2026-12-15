# Phase 1 — Parse Prove configuration and trial bindings

## 1. Status

Awaiting owner review. Draft only. Implementation requires the plan gate and this phase's own gate.

## 2. Provenance

[Plan](structured-prove-parsing-plan.md) draft SHA-256 95a8450222256b2f097e15da9e6f94f6ddea768f2a10fdef565d06fb161580b9, §§0–6 and 8–10. Baseline d7864913. PR #163 second review, claims 2–3 and measurement 5. No independent phase review at drafting. The plan review may inspect this draft as context.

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
4. Read trial IDs with a character cursor. Consume EXP-, three ASCII digits, a hyphen, one lowercase ASCII alphanumeric and zero or more lowercase ASCII alphanumerics or hyphens. Require full consumption. Read exactly 64 lowercase hex digits for a pin. Reserve fault_plan_ and reserve inheritance_ when its suffix starts with EXP case-insensitively, including missing separators. Refuse unregistered or malformed reserved IDs. Other inheritance metadata remains ordinary text.
5. Preserve damaged key tokens. A missing closing quote before the separator on a recognizable binding records the affected trial as invalid. Resolve duplicates across all spellings before issuing proposals. Never overwrite an earlier value. A recognized malformed binding that cannot be attributed to one trial prevents proposals for the entire check. When a conflict identifies one trial, suppress only that trial's proposal and support. Other valid trials still run. Errors in global mode or document structure suppress every proposal.
6. Resolve modes before reading evidence. Invalid selectors and invalid document syntax always exit 1. Preserve the existing distinction for trial-specific binding and evidence failures. In required challenge mode these exit 1, in valid advisory mode report them as notes without changing unrelated exits. No invalid binding earns support. Preserve all premise, method and authorization checks. Return issues through the existing public envelope. No mutation of contexts, trials, fixtures or locks.

Route check_prove, check_challenge, check_claim_controls, trial_home and the relevant trial_facts paths through the same settings view. Inspect registration and close for the same trial_home resolution. Keep the existing public call signatures by adding only optional internal keyword arguments where needed. Remove displaced selectors once callers migrate. Keep unrelated consumers of generic frontmatter intact.

## 7. Decisions

| ID | Proposed ruling | Alternative and cost | Status |
|---|---|---|---|
| D1 | Document the flat scalar grammar and reject unsupported controlled syntax | General YAML requires another runtime contract and more features | Open |
| D2 | Duplicate selectors always fail. A trial-local pin error preserves advisory exit and prevents that trial's proposal | Failing every advisory check changes the opt-in contract | Open |
| D3 | Reserve trial-shaped inheritance suffixes beginning with EXP without regard to case | Reserving every inheritance key breaks notes. Ignoring malformed IDs can bypass a binding | Open |

## 8. Tests

Extend tests/test_phase_trials.py. For each public input run phase_tool.py through the existing project fixture with JSON output, check the precise issue or note and exit, and compare evidence bytes before and after. Expected outcomes are authored independently of the lexer. Start with the reproduced failures.

| Test | Inputs and expected results |
|---|---|
| T1 | Cross three key spellings and three value spellings with LF and CRLF and a trailing comment present or absent. All 36 valid combinations per selector give identical parsed values. Correct claims exit 0 and a wrong allow exits 1 in each required form |
| T2 | Plain plus quoted duplicates in both orders, duplicate identical values, unsupported modes, unclosed frontmatter, malformed quoting, invalid escape, controlled multiline value, empty value, invalid encoding and orphan indentation exit 1 with location. Body examples and unrelated quoted keys leave the baseline exit unchanged |
| T3 | Valid distinct trial IDs and pins bind. Vary length, alphabet, separator, case, registration and uppercase hex independently. Required exits 1 on every bad pin. Advisory reports it. No affected trial earns support or a replay |
| T4 | Combine a valid pin with the same key missing its closing quote in both orders. Include a second valid trial. Require zero suggestions for the first and unchanged eligible suggestions for the second. With no identifiable trial require zero suggestions overall |
| T5 | Compare inheritance_notes, inheritance_policy, quoted keys containing colons, inherited trial typos, comments and trailing text. Only unrelated keys are ignored. Exercise absent, advisory and required settings |
| T6 | Verify legacy, format 2, quoted trial_home, paths with a hash, safe subfolders, absolute paths, parent traversal, symlinks, unrelated continuations and prior premise failure. Valid cases exit 0. Refusals keep the established command error and cannot issue support |
| T7 | Repeat a valid pair, wrong allow and conflicting pin with both installed providers and both synced clients. Require matching outcomes and pin isolation. Update the reviewed parity catalog and runner digests as necessary |
| T8 | Audit the parser inventory in §6 by AST and runtime tracing. Inject direct, aliased and delegated pattern calls in disposable copies and require test failure. Exercise long delimiters, Unicode, quoted escapes, tabs, repeated separators and input ending at each token boundary. No traceback or silent acceptance of a malformed controlled token |

Run FOCUS, BUILD, INDEX and PARITY from plan §9 and MUTATIONS if the probes change. Test the enabled reachability policy against the real base. Capture concrete focused selections and expected exits at the owner gate. Use the designated remote host only. Record actual branch counts and missing cases. Full matrix once at close.

## 9. Outside phase 1

No Markdown structure rewrite, change to JSON evidence formats, revised product verdict semantics, GND work or general-purpose YAML support. The final Prove-wide regex inventory belongs to C3.

## 10. Size

Estimate 220–320 source lines, 220–340 test lines and 30–60 documentation lines, excluding generated mirrors and index churn. Measure at record time.

## 11. Approval instrument

This prose and its test matrix. No separate acceptance lock requested. Before implementation bind the approved plan and spec digests, driver, verification selection, slow cadence, private capture readiness and owner ruling through the released phase protocol. No approval or implementation is recorded here.
