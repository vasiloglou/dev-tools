# Phase 2 — Select visible Prove evidence

## 1. Status

Prepared for delegated approval after record 003. The owner waived phase-specific usage gates for the remaining phases. Keep the gap visible.

## 2. Provenance

[Approved plan](structured-prove-parsing-plan.md) §§2–6 and 8–9, [review ruling](../002-review-ruling.md), PR 163 review of hidden methods and nested goals, phase 1 shared document boundary and the phase template. The current readers at a1dfcd85 include the final C1 repairs and the integration of main 29d98faf.

## 3. Obligations

C2 covers standalone and paired checks, trial facts, claim bindings, goal selection and the method record. Test the same proof through every public consumer. Preserve the current unselected and advisory exits. Never upgrade an earlier refusal. Use the same trial and evidence bytes for checks that differ only in document syntax.

## 4. Standing rules

- **One interpretation.** Parse one document view per role and command. Both facts and checking consume the same method selection.
- **No regular expressions.** Include every new scanner, helper, literal decoder and table selector in the C1 audit. No fallback to generic line readers.
- **Visible failures.** Diagnostics cite a physical line and file. Withhold evidence on ambiguity according to §8.
- **Compatibility.** Keep the original 11 columns for legacy records and the format 2 trial column. Preserve literal cell whitespace rules and the established premise checks.
- **A script change comes with a test.** Exercise both public commands against a failing baseline before the parser changes.
- **The plugins are rebuilt, and released under a new version.** Use the release tool for the version bump and generated mirrors. Run paired acceptance and refusal probes for both providers. Release remains an owner action.
- **Shared skills stay general.** Keep the parser standalone and dependency free. Use fictional examples only in tests and documentation.
- **Both agents read the same file.** Exercise synced Codex and Claude commands on identical fixture bytes.
- **Captures on the site are real output.** Regenerate affected examples from disposable runs.
- **The page that describes it is updated too.** Update trials.md and docs/phase.html. Check both phase templates and the discuss and specify references against the documented grammar.

## 5. Goal

With challenge required and all earlier checks valid, a fenced successful trial cannot hide a visible failing trial. Checking exits 1, names only the visible verdict and emits no support for the hidden trial. Trial facts expose only the visible method ID. With advisory challenge the failure remains visible in notes and preserves exit 0.

## 6. Design

Searches for Markdown heading and table cells found phase.state readers, planning_headings, unfenced_lines and devtools.from_gsd.row_cells. The conversion helper toggles on each backtick and is outside the standalone delivery. The planning readers handle a different grammar. Reuse the C1 document cache, physical body boundary, measured verdicts and existing evidence checks. Adapt the phase_tool.py Prove entry points. Keep generic roadmap callers unchanged.

### Blocks

Scan LF or CRLF lines from the first body line, keeping absolute line and column positions. Count tabs to four-column stops for indentation. Treat four or more columns as literal text outside active blocks. At up to three columns, recognize a fence of at least three consecutive backticks or tildes. A backtick opener cannot have a backtick in its info string. Only the same marker with at least the opening width and horizontal space alone after it closes the fence. Ignore headings, pipes and comments inside. A line starting with an HTML comment cannot promote its suffix into a heading or table. Recognize inline comments only outside matched code spans. Preserve existing short empty comments. Report unmatched controlled block delimiters at the opening line. Never synthesize headings by joining lines.

Build an ordered section tree using one to six hash characters and horizontal whitespace. Bound a section by its next peer or ancestor. Accept the existing Method record suffix and optional numeric prefix on Goals and targets. Require Claim controls under section 4 for required pairs. Deeper goals remain inside their parent for required controls. A heading in frontmatter, an indented example, a comment or a fence contributes no section.

### Cells and evidence

Recognize runs of leading-pipe rows, with an optional closing pipe. Separate on unescaped pipes outside complete single-line code spans. Pair equally long maximal backtick runs. Preserve inner unequal runs. A backslash escapes a pipe outside a span and consecutive backslashes have their ordinary odd or even effect. Decode complete literal cells once, keeping literal hashes and internal whitespace. Strip one surrounding space pair from a nonblank code payload when both ends have a space. Preserve empty cells. Validate delimiter cells as optional colon, one or more ASCII hyphens and optional colon. Validate header and row width before indexing. A malformed controlled row or delimiter produces a located issue. Do not skip a broken row to find a passing one.

Use bounded forward scans, including on unmatched marker runs. Keep original bytes for hashing. Migrate method_table, the Prove uses of markdown_tables, _claim_markdown, _claim_bindings, _goal_section, literal_cell and their consumers in check_prove, trial_facts and check_claim_controls. Preserve the standalone script and existing command envelopes. Leave evidence format, GND and actual verdict semantics alone.

## 7. Decisions for the phase gate

Confirm the grammar against the shipped examples and legacy tests. Apply the approved ambiguity policy even when the competing rows are byte-identical. Classify explicit replay and pin settings before examining evidence. Keep literal examples from suppressing visible failures.

## 8. Test matrix

Use distinct supported A and unsupported B in a common trial home. Hold registration, premises, pins, method paths and hashes fixed. Compare only method facts when both trial registrations exist. For a refusal assert the specific issue and absence of unearned support or proposals. The table assumes no prior unrelated failure.

| Case | Input | check --prove 04 | facts --phase 04 --trials |
|---|---|---|---|
| M1 | Only A visible, required challenge without paired controls | 0, A supported | 0, A |
| M2 | Fenced or commented A before visible B, required challenge | 1, B failure only | 0, B |
| M3 | Same as M2 in advisory mode | 0, B failure in notes | 0, B |
| M4 | Visible A then visible B, either requirement active | 1, ambiguity | 1, no methods |
| M5 | Same with advisory, replay request or pin only | 0, ambiguity in notes | 1, no methods |
| M6 | Same with no selection, including format 2 and trial home | 0, retain first structural checks, withhold evidence | 0, A only |
| M7 | Hidden B after A, one visible method | 0, A only | 0, A only |
| M8 | Required paired controls for a nested retained goal without its method | 1, missing method | 0, visible methods only |

Repeat M4–M6 with a second table in one section, a duplicated heading and with each alternative hidden. Run both orders. Preserve previous refusals. M9 covers escaped pipes, equal and unequal code delimiters, inline comment markers, headings nested around goals, duplicate bindings, invalid rows, empty cells, indentation, Unicode, CRLF, long runs and truncation at token boundaries. M10 traces dispatch and deliberately injects a duplicate parse, a delegated regex and a legacy fallback. Each mutation must fail the audit. Compare hashes of contexts, trial logs, evidence and locks before and after read-only commands.

Use the approved FOCUS, BUILD, INDEX, PARITY, MUTATIONS and AUDIT commands from plan §9 on the designated remote machine. Bind exact selections and expected outcomes at the gate. Full matrix at milestone close only.

## 9. Outside this phase

No general Markdown renderer, YAML extension, JSON format change, lock refresh, GND work or revised lending policy. C3 owns remaining Prove validators and integration drift.

## 10. Size

Estimate 300–450 source lines and 220–350 test lines before generated mirrors and component pages. Report actual counts in the record.

## 11. Approval instrument

Use the [40-case corpus](phase-2-corpus/README.md) and §8. Keep the existing provider probe logic. Exercise the new matrix on the generated scripts and both synced layouts directly. No separate optional spec review. Apply the two-round plan budget and the released review convergence rule. Record approval before reader changes.

## 12. Verification

Run FOCUS, BUILD, INDEX, PARITY and AUDIT on the remote test machine. Each must exit 0 with nonempty test selections and no required skips. Run MUTATIONS if provider probes change. Use the phase anchor and compare against the integrated base. Preserve the full platform matrix for close.

```sh
uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_phase_trials.py tests/test_phase_trial_rules.py -q
uv run --no-project --python 3.11 python devtools/build_plugins.py --check
uv run --no-project --python 3.11 python plugins/dvtm/skills/components/scripts/components_index.py --check --strict
bash devtools/ci_local.sh parity
uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_phase_trials.py -k prove_parser_contract -q
uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_plugin_parity.py tests/test_release_plugins.py -q
```
