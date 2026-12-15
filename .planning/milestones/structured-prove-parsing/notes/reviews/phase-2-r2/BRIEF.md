# Review brief: a phase's diff

You are an independent reviewer, working in a different tool from the one that produced
this work. Nothing here asks you to agree with it. Answer from the files themselves, not
from any summary of them, including this brief's.

## The question

Review this dev-tools phase-2 candidate for correctness, requirements and refactoring. Try to refute concrete behavior with minimal reproducible cases. Use only the included material. Report distinct findings with IDs, paths, exact evidence and impact or explicitly no findings. Generated copies are omitted from the focused material. Review the repaired candidate focusing on remaining concrete problems. trial_home already guards bad settings and absent phases. Verify the end marker.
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
diff --git a/devtools/PLUGIN_VERSION b/devtools/PLUGIN_VERSION
index 4a35e177..655b3ef4 100644
--- a/devtools/PLUGIN_VERSION
+++ b/devtools/PLUGIN_VERSION
@@ -1 +1 @@
-0.2.38
+0.2.40
diff --git a/devtools/ci_local.sh b/devtools/ci_local.sh
index a910ce6e..af58563a 100755
--- a/devtools/ci_local.sh
+++ b/devtools/ci_local.sh
@@ -39,10 +39,10 @@ from hashlib import sha256
 from pathlib import Path
 import sys
 
 for name, expected in {
-    "devtools/plugin_parity.py": "ba861647090537af2ce0af09d913f5a558eceeb8873f848780fde331de7abb1e",
-    "tests/fixtures/plugin-parity/cells.json": "0259fadbc0945405c9561022d43e6d37f3bd567078bd4f70e94cb0b79b616f18",
+    "devtools/plugin_parity.py": "03e7170a4e4b2b0e61a4d634eba2abf9398c032db9624f612bc406812daecda7",
+    "tests/fixtures/plugin-parity/cells.json": "7f5daae87278b0bcdc5eac74faae954c7f97cda4ffd2962d384c7e34b9849dca",
 }.items():
     path = Path(name)
     if path.is_symlink() or not path.is_file() or sha256(path.read_bytes()).hexdigest() != expected:
         sys.exit(f"plugin parity: missing or unreviewed {name}")
diff --git a/devtools/plugin_parity.py b/devtools/plugin_parity.py
index e7f477ba..e7549d87 100644
--- a/devtools/plugin_parity.py
+++ b/devtools/plugin_parity.py
@@ -90,9 +90,9 @@ CASES = "tests/fixtures/plugin-parity/cells.json"
 WORKFLOW = ".github/workflows/gates.yml"
 WORKFLOW_SHA256 = "cce6ccd1867da03846d2e404556d8362f88706ec157835e5afa7d846f26a926b"
 # The independent case review includes owner assignments, both controls,
 # applicability, static content and the observed answers for every probe.
-CASE_SHA256 = "0259fadbc0945405c9561022d43e6d37f3bd567078bd4f70e94cb0b79b616f18"
+CASE_SHA256 = "7f5daae87278b0bcdc5eac74faae954c7f97cda4ffd2962d384c7e34b9849dca"
 CLIENTS = ("codex", "claude")
 MODES = {
     "phase": {"planning", "roadmap", "exposure"},
     "milestone": {"milestone"},
diff --git a/devtools/release_plugins.py b/devtools/release_plugins.py
index f8d5a5f8..84bc0e08 100644
--- a/devtools/release_plugins.py
+++ b/devtools/release_plugins.py
@@ -192,10 +192,10 @@ def check_exports(checker: bytes, base: str, exports: dict[str, tuple[bytes, int
 def check_behavior(head: str) -> None:
     """Exercise only committed files, without checkout filters, ignored replacements or release credentials."""
     runner = "devtools/plugin_parity.py"
     reviewed = {
-        runner: "ba861647090537af2ce0af09d913f5a558eceeb8873f848780fde331de7abb1e",
-        "tests/fixtures/plugin-parity/cells.json": "0259fadbc0945405c9561022d43e6d37f3bd567078bd4f70e94cb0b79b616f18",
+        runner: "03e7170a4e4b2b0e61a4d634eba2abf9398c032db9624f612bc406812daecda7",
+        "tests/fixtures/plugin-parity/cells.json": "7f5daae87278b0bcdc5eac74faae954c7f97cda4ffd2962d384c7e34b9849dca",
     }
     inputs = [*reviewed, "devtools/build_plugins.py", ".github/workflows/gates.yml",
               ".claude-plugin/marketplace.json", "devtools/PLUGIN_VERSION"]
     packages, inventory = build_plugins.git_packages(ROOT, head)
diff --git a/docs/phase.html b/docs/phase.html
index c79e6640..8be26bcb 100644
--- a/docs/phase.html
+++ b/docs/phase.html
@@ -233,8 +233,13 @@ override: None
       Quoted keys and values work too. For example,
       <code>'claim_controls': 'required'</code> checks the same pair.
       A repeated selector stops the check. A conflicting trial pin blocks
       support and replay proposals for that trial.</p>
+      <p>Keep one visible <code>### Method record</code> and one table.
+      A fenced example before a failed method could previously hide the
+      failure. Trial facts and checks now read the visible table. Put a
+      literal pipe inside a code span or escape it with a backslash.
+      Required controls reject competing records, even identical copies.</p>
     <p>A pair can miss branch boundaries. Freeze required variants, separate
       answers and uncovered counts in each trial before execution. By default
       <code>challenge: advisory</code> reports supplied challenges in notes.
       With <code>challenge: required</code>, missing or incomplete evidence
diff --git a/skills/phase/process-phase/references/trials.md b/skills/phase/process-phase/references/trials.md
index ddf37f16..d719a9a8 100644
--- a/skills/phase/process-phase/references/trials.md
+++ b/skills/phase/process-phase/references/trials.md
@@ -33,8 +33,17 @@ your own `--result`.
 A kept method cites that trial id and an evidence folder inside the home.
 `status --phase 04` lists trials and branches. `check --prove 04` checks
 the method record against registration and close evidence.
 
+Keep one visible `### Method record` with one pipe table. For example, a
+sample inside a tilde fence used to hide a later failed method. Now both
+checking and trial facts select the visible method. Fences, HTML comments
+and four-column indentation keep examples out of the record. Escape a
+literal pipe with a backslash or put it inside a matched code span. Keep
+each row on one line with exactly the header's number of cells. Required
+controls reject competing records. Put claim controls under section 4 and
+keep nested goal tables within Goals and targets.
+
 Native experiments and the rule judge use the components checker's
 `gnd_command` setting. Install the pinned GND release for these checks.
 Without GND, a trial
 uses a marked plain folder and a local registration. Give its result and
diff --git a/skills/phase/process-phase/scripts/phase_tool.py b/skills/phase/process-phase/scripts/phase_tool.py
index c2dec16a..292ea783 100644
--- a/skills/phase/process-phase/scripts/phase_tool.py
+++ b/skills/phase/process-phase/scripts/phase_tool.py
@@ -3068,8 +3068,12 @@ def _prove_settings(text, *, role):
         fields.clear()
     return ProveSettings(role, tuple(occurrences), MappingProxyType(fields), tuple(errors), body)
 
 
+def _pin_digest(value):
+    return isinstance(value, str) and len(value) == 64 and all(c in "0123456789abcdef" for c in value)
+
+
 def _resolve_pins(settings, *, trials):
     faults, imports, invalid, errors = {}, {}, set(), []
     for key, scalar in settings.occurrences:
         prefix = _pin_prefix(key.text)
@@ -3078,9 +3082,9 @@ def _resolve_pins(settings, *, trials):
         trial = key.text[len(prefix):]
         target = faults if prefix == "fault_plan_" else imports
         digest = scalar.text
         if (not _trial_id(trial) or trial not in trials or trial in target
-                or scalar.kind == "error" or len(digest) != 64 or any(c not in "0123456789abcdef" for c in digest)):
+                or scalar.kind == "error" or not _pin_digest(digest)):
             invalid.add(trial)
             faults.pop(trial, None)
             imports.pop(trial, None)
             label = "fault plan" if target is faults else "inheritance"
@@ -3331,12 +3335,12 @@ def trial_status(pl, nn):
 
 
 def literal_cell(cell):
     """The literal value of a plain cell or a complete Markdown inline code span."""
-    match = re.fullmatch(r"(`+)(?!`)(.+?)(?<!`)\1", cell)
-    if not match:
+    if not cell.startswith("`") or _tick_pairs(cell).get(0) != len(cell):
         return cell
-    value = match[2]
+    width = len(cell) - len(cell.lstrip("`"))
+    value = cell[width:-width]
     return value[1:-1] if value.startswith(" ") and value.endswith(" ") and value.strip() else value
 
 
 def trial_facts(pl, nn, methods=None):
@@ -3401,11 +3405,27 @@ def trial_facts(pl, nn, methods=None):
         if disposition == "kept":
             add("kept_trial", trial=ident)
     if methods is None:
         path = (pl.phase_dir(nn) or pl.dir / "phases" / nn) / (nn + "-EVIDENCE/prove.md")
-        text = path.read_text(encoding="utf-8") if path.is_file() else ""
-        _, tables = method_table(text)
-        methods = [cells for _, cells in tables[0][1:]] if tables and tables[0][0][1] == PROVE_HEADER + ["Trial id"] else []
+        if not path.is_file():
+            return facts
+        text, proof = _prove_document(pl, path, "proof")
+        _, context, _ = _premise_notes(pl, pl.phase_dir(nn), nn)
+        _, settings = _prove_document(pl, context, "context")
+        if proof.errors:
+            raise ToolError("PROVE", f"prove.md line {proof.errors[0].line}: {proof.errors[0].message}")
+        if proof.fields.get("prove_format") != "2" and not any(
+                key.text != "trial_home" for key, _ in settings.occurrences):
+            return facts
+        doc = _prove_blocks(text, proof)
+        methods, errors, ambiguous, _, explicit = _method_selection(doc, settings, proof)
+        if ambiguous and explicit:
+            raise ToolError("PROVE", f"prove.md line {ambiguous}: ambiguous method record")
+        if errors:
+            line, message = errors[0]
+            raise ToolError("PROVE", f"prove.md line {line}: {message}")
+        if proof.fields.get("prove_format") != "2":
+            return facts
     for index, cells in enumerate(methods, 1):
         if len(cells) != len(PROVE_HEADER) + 1:
             continue
         goal = cells[0]
@@ -3531,68 +3551,195 @@ def cmd_trial(pl, args):
         save_trials(home, rows)
         return {"id": ident, "disposition": disposition, "sha256": close["sha256"]}
 
 
-def method_table(text):
-    heading = re.search(r"^### Method record(?:[ \t].*)?$", text, re.M)
-    section = re.split(r"^#{1,3} ", text[heading.end():], maxsplit=1, flags=re.M)[0] if heading else ""
-    return heading, markdown_tables(section)
+class ProveBlocks(NamedTuple):
+    methods: list
+    controls: list
+    goals: list
+    errors: list
 
 
-def _claim_comment(line):
-    """Find a comment opener outside a literal span on a heading or table line."""
-    # Pair maximal runs of equal length as in workflow routing's claude_imports.
-    following, pairs = {}, {}
-    for mark in reversed(list(re.finditer(r"`+", line))):
-        width = len(mark[0])
+def _tick_pairs(line):
+    """Link each maximal backtick run to its next equal-width run."""
+    pairs, runs = {}, []
+    pos = 0
+    while pos < len(line):
+        if line[pos] != "`":
+            pos += 1
+            continue
+        begin = pos
+        while pos < len(line) and line[pos] == "`":
+            pos += 1
+        width = pos - begin
+        runs.append((begin, width))
+    following = {}
+    for begin, width in reversed(runs):
         if width in following:
-            pairs[mark.start()] = following[width]
-        following[width] = mark.end()
-    end = 0
-    for token in re.finditer(r"\\.|<!--|`+", line):
-        if token.start() < end:
+            pairs[begin] = following[width]
+        # An escaped first tick can leave a shorter opener. Inside a span
+        # only the full run can close it, even after a backslash.
+        if width > 1 and width - 1 in following:
+            pairs[begin + 1] = following[width - 1]
+        following[width] = begin + width
+    return pairs
+
+
+def _inline_row(line, number, comment):
+    """Return visible text and pipe cells without interpreting code payloads."""
+    pairs = _tick_pairs(line)
+    visible, cells, cell = [], [], []
+    pos, unmatched = 0, False
+    row = line.startswith("|") and not comment
+    block = comment or line.startswith("<!--")
+    while pos < len(line):
+        if comment or line.startswith("<!--", pos):
+            end = line.find("-->", pos if comment else pos + 2)
+            if end == -1:
+                comment = comment or number
+                break
+            comment, pos = 0, end + 3
             continue
-        if token[0] == "<!--":
-            return token.start()
-        end = pairs.get(token.start(), token.end())
-    return -1
-
-
-def _claim_markdown(text):
-    """Keep line positions while excluding fenced examples and HTML comments."""
-    lines, fence, comment = [], None, False
-    for line in text.split("\n"):
-        # Follow plan_reuse_fields for fence length, indentation and info strings.
-        marker = re.match(r" {0,3}(`{3,}|~{3,})", line)
+        start = pos
+        char = line[pos]
+        pos += 1
+        if char == "\\" and pos < len(line) and line[pos] in "\\|<`":
+            pos += 1
+            cell.append(line[pos-1] if line[pos-1] == "|" else line[start:pos])
+        elif char == "`":
+            if start in pairs:
+                pos = pairs[start]
+            else:
+                while pos < len(line) and line[pos] == "`":
+                    pos += 1
+                unmatched = True
+            cell.append(line[start:pos])
+        elif row and char == "|":
+            if start:
+                cells.append("".join(cell).strip())
+            cell = []
+        else:
+            cell.append(char)
+        visible.append(line[start:pos])
+    if row and "".join(cell).strip():
+        cells.append("".join(cell).strip())
+    return "" if block else "".join(visible).rstrip(), cells if row else None, comment, row and unmatched
+
+
+def _prove_lines(text, body_line):
+    """Preserve physical line numbers and never promote hidden text to a block."""
+    fence, comment = None, 0
+    for number, raw in enumerate(text.split("\n"), 1):
+        if number < body_line:
+            continue
+        line = raw.lstrip(" \t")
+        indent = len(raw[:len(raw)-len(line)].expandtabs(4))
         if fence:
-            if marker and marker[1].startswith(fence) and not line[marker.end():].strip():
+            marker, width, _ = fence
+            tail = line.lstrip(marker)
+            if indent <= 3 and len(line) - len(tail) >= width and not tail.strip(" \t"):
                 fence = None
-            lines.append("")
             continue
-        if not comment and marker and not (marker[1][0] == "`" and "`" in line[marker.end():]):
-            fence = marker[1]
-            lines.append("")
+        if not comment and indent > 3:
+            yield number, "", None, False
             continue
-        if not comment and line.expandtabs(4).startswith("    "):
-            lines.append("")
+        if not comment and line and line[0] in ("~", "`"):
+            marker = line[0]
+            tail = line.lstrip(marker)
+            width = len(line) - len(tail)
+            if width >= 3 and (marker == "~" or marker not in tail):
+                fence = marker, width, number
+                yield number, "", None, False
+                continue
+        visible, cells, comment, unmatched = _inline_row(line, number, comment)
+        yield number, visible, cells, unmatched
+    if fence or comment:
+        yield fence[2] if fence else comment, "", None, True
+
+
+def _prove_blocks(text, settings, *, required=False):
+    """Attach each table to its enclosing section in one forward walk."""
+    doc = ProveBlocks([], [], [], [])
+    section = table = None
+    depth, parent = 0, ""
+    for number, line, cells, unmatched in _prove_lines(text, settings.body_line):
+        if cells is None:
+            table = None
+            if unmatched and not line:
+                doc.errors.append((number, "unclosed code fence or comment"))
+            title = line.lstrip("#")
+            level = len(line) - len(title)
+            if not 1 <= level <= 6 or not title.startswith((" ", "\t")):
+                continue
+            title = title.strip()
+            if level <= depth or (settings.role == "context" and not required):
+                section = None
+            if level <= 2:
+                parent = title if level == 2 else ""
+            if settings.role == "context":
+                prefix, dot, rest = title.partition(".")
+                if dot and prefix.isascii() and prefix.isdigit():
+                    title = rest.lstrip()
+                if title == "Goals and targets" or title.startswith(("Goals and targets ", "Goals and targets\t")):
+                    section, depth = doc.goals, level
+            elif level == 3:
+                if title == "Method record" or title.startswith(("Method record ", "Method record\t")):
+                    section, depth = [], level
+                    doc.methods.append((number, section))
+                elif title == "Claim controls":
+                    section, depth = [], level
+                    doc.controls.append((number, parent.startswith(("4. ", "4.\t")), section))
             continue
-        # An HTML block owns the entire closing line. Never shift a suffix
-        # into column zero where it could become a new heading or table.
-        block = comment or line.lstrip().startswith("<!--")
-        visible = []
-        while line:
-            start = 0 if comment else _claim_comment(line)
-            if start < 0:
-                visible.append(line)
-                break
-            visible.append(line[:start])
-            end = line.find("-->", start if comment else start + 2)
-            comment = end < 0
-            if comment:
-                break
-            line = line[end + 3:]
-        lines.append("" if block else "".join(visible))
-    return "\n".join(lines)
+        if section is None:
+            continue
+        if table is None:
+            table = []
+            section.append(table)
+        if unmatched:
+            doc.errors.append((number, "unmatched code delimiter in table"))
+        table.append((number, cells))
+    return doc
+
+
+def _prove_table(rows, errors, label):
+    """Keep row locations while validating the separator and every cell count."""
+    first, names = rows[0]
+    if len(rows) < 2 or not names:
+        errors.append((first, label + " needs a header and delimiter"))
+        return []
+    lineno, separator = rows[1]
+    if len(separator) != len(names) or any(set(c.removeprefix(":").removesuffix(":")) != {"-"} for c in separator):
+        errors.append((lineno, label + " has an invalid delimiter"))
+        return []
+    for n, cells in rows[2:]:
+        if cells == names:
+            errors.append((n, label + " has a repeated header"))
+            return []
+        if len(cells) != len(names):
+            errors.append((n, label + " row has missing or extra cells"))
+            return []
+    return rows[:1] + rows[2:]
+
+
+def _method_selection(doc, settings, proof):
+    """Share method identity and ambiguity policy between checking and facts."""
+    errors = list(doc.errors)
+    first, tables = doc.methods[0] if doc.methods else (proof.body_line, [])
+    ambiguous = doc.methods[1][0] if len(doc.methods) > 1 else 0
+    if len(tables) > 1:
+        ambiguous = tables[1][0][0]
+    fields = settings.fields
+    required = fields.get("challenge") == "required" or fields.get("claim_controls") == "required"
+    explicit = any(k.text != "trial_home" for k, _ in settings.occurrences)
+    expected = PROVE_HEADER + (["Trial id"] if proof.fields.get("prove_format") == "2" else [])
+    table = _prove_table(tables[0], errors, "Method record") if tables else []
+    if not errors and (not table or table[0][1] != expected):
+        errors.append((table[0][0] if table else first,
+                       "Method record requires the template's %d-column table" % len(expected)))
+    for number, cells in table[1:]:
+        if any(not c or "to fill" in c.lower() for c in cells):
+            errors.append((number, "method record row has empty, To fill or missing cells"))
+    return [cells for _, cells in table[1:]], errors, ambiguous, required, explicit
 
 
 _REPORT_ROOT = object()
 
@@ -3663,25 +3810,22 @@ def _claim_cases(folder, digest, goals):
 
 
 def _claim_bindings(text, methods, retained):
     """Join methods to a single controls table under section 4."""
-    headings = list(re.finditer(r"^### Claim controls[ \t]*$", text, re.M))
-    if len(headings) != 1:
+    if len(text.controls) != 1:
         raise ValueError
-    heading = headings[0]
-    parents = re.findall(r"^#{1,2} .*$", text[:heading.start()], re.M)
-    if not parents or not parents[-1].startswith("## 4. "):
+    _, parent, tables = text.controls[0]
+    if not parent or len(tables) != 1:
         raise ValueError
-    body = re.split(r"^#{1,3} ", text[heading.end():], maxsplit=1, flags=re.M)[0]
-    tables = markdown_tables(body)
-    if len(tables) != 1 or tables[0][0][1] != ["Goal", "Trial id", "SHA256"]:
+    table = _prove_table(tables[0], [], "Claim controls")
+    if not table or table[0][1] != ["Goal", "Trial id", "SHA256"]:
         raise ValueError
     wanted = {row[0]: literal_cell(row[-1]) for row in methods}
     if len(wanted) != len(methods) or wanted.keys() != retained:
         raise ValueError
     bindings = {}
-    for _, (goal, trial, digest) in tables[0][1:]:
-        if wanted.pop(goal, None) != trial or not re.fullmatch(r"[0-9a-f]{64}", digest):
+    for _, (goal, trial, digest) in table[1:]:
+        if wanted.pop(goal, None) != trial or not _pin_digest(digest):
             raise ValueError
         first, goals = bindings.setdefault(trial, (digest, set()))
         if first != digest:
             raise ValueError
@@ -3693,9 +3837,9 @@ def _claim_bindings(text, methods, retained):
 
 def check_claim_controls(pl: Planning, nn: str, methods: list, *, facts, retained, text, path) -> list:
     """Use the same trial facts even when the plain-folder rule judge is unavailable."""
     def problem(message):
-        return issue(rel(pl.root, path), 0, "prove", "Claim controls: " + message)
+        return issue(rel(pl.root, path), text.controls[0][0] if text.controls else 1, "prove", "Claim controls: " + message)
 
     home = trial_home(pl, nn)
     try:
         bindings = _claim_bindings(text, methods, retained)
@@ -4293,17 +4437,8 @@ def check_challenge(pl: Planning, nn: str, methods: list, *, facts: dict, notes:
         notes.extend(messages)
     return []
 
 
-def _goal_section(text: str, *, include_subsections: bool) -> str:
-    """Keep nested targets for required controls and preserve the legacy section boundary."""
-    heading = re.search(r"^(#{1,6}) (?:[0-9]+\. )?Goals and targets[^\n]*$", text, re.M)
-    if not heading:
-        return ""
-    depth = len(heading[1]) if include_subsections else 6
-    return re.split(rf"^#{{1,{depth}}} ", text[heading.end():], maxsplit=1, flags=re.M)[0]
-
-
 def _measured_verdict(value):
     if value.startswith("Pivot:"):
         return bool(value[len("Pivot:"):].strip())
     if value.startswith("Kill"):
@@ -4312,81 +4447,116 @@ def _measured_verdict(value):
 
 
 def _selected_goals(context_text, goals, location, issues, *, required):
     """Check target coverage and return measured verdicts for required controls."""
-    goal_section = _goal_section(context_text, include_subsections=required)
     selected = {}
-    for table in markdown_tables(goal_section):
+    errors = list(context_text.errors)
+    for rows in context_text.goals:
+        if "Verdict" not in rows[0][1]:
+            continue
+        table = _prove_table(rows, errors, "Goals and targets")
         if not table or "Verdict" not in table[0][1]:
             continue
         verdict = table[0][1].index("Verdict")
-        for _, cells in table[1:]:
+        for number, cells in table[1:]:
             if len(cells) > verdict and cells[verdict].startswith(("Go", "Pivot")) and cells[0] not in goals:
-                issues.append(issue(location, 0, "prove", "missing method record for " + cells[0]))
+                issues.append(issue(location, number, "prove", "missing method record for " + cells[0]))
             if required:
                 value = cells[verdict] if len(cells) > verdict else ""
                 if not cells[0] or cells[0] in selected or not _measured_verdict(value):
-                    issues.append(issue(location, 0, "prove", "expected a unique goal and measured verdict"))
+                    issues.append(issue(location, number, "prove", "expected a unique goal and measured verdict"))
                 selected[cells[0]] = value
-    return selected
+    issues.extend(issue(location, n, "prove", message) for n, message in errors)
+    return selected, errors
 
 
-def check_prove(pl: Planning, nn: str, notes=None) -> list:
-    pdir = pl.phase_dir(nn)
-    folder = pdir or pl.dir / "phases" / nn
-    try:
-        _, context, path = _premise_notes(pl, folder, nn)
-    except (OSError, ValueError, RuntimeError) as exc:
-        return [issue(rel(pl.root, folder), 0, "premise", f"premise: {exc}")]
+def _check_trial_evidence(pl, nn, methods, *, mode, selected, doc, path, ambiguous, notes):
+    """Evaluate format 2 only after method and goal selection."""
+    issues = []
+    facts = trial_facts(pl, nn, methods)
+    if not ambiguous:
+        issues.extend(check_challenge(pl, nn, methods, facts=facts, notes=notes))
+    if mode == "required":
+        if not facts.get("trial_log"):
+            return issues + [issue(rel(pl.root, path), 0, "prove", "Claim controls require a trial home and log")]
+        if not selected:
+            issues.append(issue(rel(pl.root, path), 0, "prove", "expected goal verdicts and one method table"))
+        retained = {goal for goal, value in selected.items() if value.startswith(("Go", "Pivot"))}
+        issues.extend(check_claim_controls(pl, nn, methods, facts=facts, retained=retained, text=doc, path=path))
+    # Plain, unpaid registrations keep the original structural prove gate on a machine
+    # without GND. An enabled requirement or native experiment still needs its judge.
+    if (trial_gnd(pl) or SETTINGS.get("paid_entry_points") or facts.get("paid_trial")
+            or not facts.get("trial_home") or not facts.get("trial_log")):
+        issues.extend(judge_phase_facts(pl, facts))
+    elif notes is not None:
+        notes.append("GND is unavailable. The method table was checked. The trial rules were not judged.")
+    return issues
+
+
+class ProveSelection(NamedTuple):
+    settings: ProveSettings
+    version: str | None
+    doc: ProveBlocks
+    methods: list
+    selected: dict
+    ambiguous: int
+
+
+def _select_prove_evidence(pl, nn, context, path, notes, *, has_phase):
+    """Return a complete selection or stop before consulting trial results."""
     text, proof = _prove_document(pl, path, "proof")
-    context_text, settings = _prove_document(pl, context if pdir else None, "context")
+    context_text, settings = _prove_document(pl, context if has_phase else None, "context")
     errors = [issue(rel(pl.root, source), e.line, "prove", e.message)
               for source, doc in ((context, settings), (path, proof)) for e in doc.errors]
     if errors:
-        return errors
+        return None, errors
     mode = settings.fields.get("claim_controls")
     version = proof.fields.get("prove_format")
-    if mode == "required":
-        text = _claim_markdown(text)
-        context_text = _claim_markdown(context_text)
-    heading, tables = method_table(text)
-    expected = PROVE_HEADER + (["Trial id"] if version == "2" else [])
-    issues, goals = premise_issues(pl, nn), set()
-    if version not in (None, "2") or (version is None and trial_home(pl, nn) is not None):
-        issues.append(issue(rel(pl.root, path), 0, "prove", "a phase with a trial home requires prove_format: 2"))
-    if not heading or not tables or not tables[0] or tables[0][0][1] != expected:
-        issues.append(issue(rel(pl.root, path), 0, "prove", "Method record requires the template's %d-column table" % len(expected)))
-    else:
-        offset = text[:heading.end()].count("\n")
-        for lineno, cells in tables[0][1:]:
-            goals.add(cells[0])
-            if len(cells) != len(expected) or any(not c or "to fill" in c.lower() for c in cells):
-                issues.append(issue(rel(pl.root, path), offset + lineno, "prove",
-                                    "method record row has empty, To fill or missing cells"))
-    selected = _selected_goals(context_text, goals, rel(pl.root, path), issues, required=mode == "required")
+    doc = _prove_blocks(text, proof)
+    targets = _prove_blocks(context_text, settings, required=mode == "required")
+    methods, errors, ambiguous, required, explicit = _method_selection(doc, settings, proof)
+    location = rel(pl.root, path)
+    issues = premise_issues(pl, nn)
+    if version is None and trial_home(pl, nn) is not None:
+        issues.append(issue(location, 1, "prove", "a phase with a trial home requires prove_format: 2"))
+    issues.extend(issue(location, n, "prove", message) for n, message in errors)
+    if errors:
+        return None, issues
+    goals = {row[0] for row in methods}
+    selected, goal_errors = _selected_goals(targets, goals, rel(pl.root, context), issues, required=mode == "required")
+    if goal_errors:
+        return None, issues
+    if ambiguous:
+        message = "ambiguous method record"
+        if required:
+            issues.append(issue(location, ambiguous, "prove", message))
+        elif notes is not None:
+            notes.append(f"{message} at line {ambiguous}")
+        if explicit:
+            return None, issues
     if mode is not None and (mode != "required" or version != "2"):
         issues.append(issue(rel(pl.root, path), 0, "prove", "claim_controls needs required and prove_format: 2"))
+        return None, issues
+    return ProveSelection(settings, version, doc, methods, selected, ambiguous), issues
+
+
+def check_prove(pl: Planning, nn: str, notes=None) -> list:
+    pdir = pl.phase_dir(nn)
+    folder = pdir or pl.dir / "phases" / nn
+    try:
+        _, context, path = _premise_notes(pl, folder, nn)
+    except (OSError, ValueError, RuntimeError) as exc:
+        return [issue(rel(pl.root, folder), 0, "premise", f"premise: {exc}")]
+    selection, issues = _select_prove_evidence(pl, nn, context, path, notes, has_phase=bool(pdir))
+    if selection is None:
         return issues
+    settings, version, doc, methods, selected, ambiguous = selection
+    mode = settings.fields.get("claim_controls")
     if version != "2" and any(key.text != "trial_home" for key, _ in settings.occurrences):
         issues.extend(check_challenge(pl, nn, [], facts={}, notes=notes))
     if version == "2":
-        methods = [cells for _, cells in tables[0][1:]] if tables and tables[0][0][1] == expected else []
-        facts = trial_facts(pl, nn, methods)
-        issues.extend(check_challenge(pl, nn, methods, facts=facts, notes=notes))
-        if mode == "required":
-            if not facts.get("trial_log"):
-                return issues + [issue(rel(pl.root, path), 0, "prove", "Claim controls require a trial home and log")]
-            if not selected or len(tables) != 1 or len(re.findall(r"^### Method record\b", text, re.M)) != 1:
-                issues.append(issue(rel(pl.root, path), 0, "prove", "expected goal verdicts and one method table"))
-            retained = {goal for goal, value in selected.items() if value.startswith(("Go", "Pivot"))}
-            issues.extend(check_claim_controls(pl, nn, methods, facts=facts, retained=retained, text=text, path=path))
-        # Plain, unpaid registrations keep the original structural prove gate on a machine
-        # without GND. An enabled requirement or native experiment still needs its judge.
-        if (trial_gnd(pl) or SETTINGS.get("paid_entry_points") or facts.get("paid_trial")
-                or not facts.get("trial_home") or not facts.get("trial_log")):
-            issues.extend(judge_phase_facts(pl, facts))
-        elif notes is not None:
-            notes.append("GND is unavailable. The method table was checked. The trial rules were not judged.")
+        issues.extend(_check_trial_evidence(pl, nn, methods, mode=mode, selected=selected,
+                                            doc=doc, path=path, ambiguous=ambiguous, notes=notes))
     return issues
 
 
 _AUDIT_ROWS = """Perform a fresh semantic duplication review using only this packet, its index and necessary
diff --git a/tests/fixtures/plugin-parity/cells.json b/tests/fixtures/plugin-parity/cells.json
index 7ffa45c2..b54ef0d7 100644
--- a/tests/fixtures/plugin-parity/cells.json
+++ b/tests/fixtures/plugin-parity/cells.json
@@ -514,9 +514,9 @@
       "dvtp": "dd227a7ba85d62d53846ff44bf4b60cc6fbda421d502248ba6aa9030ea744df7",
       "dvtm": "f921fb1983d3bbc1bbd1e8e19fd456b998e32bc7c9355c02a84f8467e5284e26"
     },
     "skills/process-phase/references/standing-rules.md": "83b979d30c05d2bb6eebbd790fa331fcada930bc5150ff3d62fd237eb3bb03c9",
-    "skills/process-phase/references/trials.md": "5e2920ca31955e44069a7a88b4b349ed1ee4cf86a3bb0d466b872469b33bf89c",
+    "skills/process-phase/references/trials.md": "18655d08ed7ad30b89a81a770056474b982fdde19e182f469eca80f046110add",
     "skills/process-phase/references/verification-selection.md": "2dbc244474b57b663407ada775ca8ac3ccb54165273f3b8e195bc6313ea1bc7a",
     "skills/process-phase/references/verify.md": {
       "dvtp": "6b98aea0be27897c6d142efe542fd0b29e1f229eeac3925960cedf8b54b46097",
       "dvtm": "0753791d7d554b4254c204d7edadfdc5fc6e9d8dd12225d9ab571aa2a11053a3"
@@ -566,9 +566,9 @@
     "skills/process-roadmap-phase/references/specify.md": {
       "dvtp": "dd227a7ba85d62d53846ff44bf4b60cc6fbda421d502248ba6aa9030ea744df7",
       "dvtm": "f921fb1983d3bbc1bbd1e8e19fd456b998e32bc7c9355c02a84f8467e5284e26"
     },
-    "skills/process-roadmap-phase/references/trials.md": "5e2920ca31955e44069a7a88b4b349ed1ee4cf86a3bb0d466b872469b33bf89c",
+    "skills/process-roadmap-phase/references/trials.md": "18655d08ed7ad30b89a81a770056474b982fdde19e182f469eca80f046110add",
     "skills/process-roadmap-phase/references/verify.md": {
       "dvtp": "6b98aea0be27897c6d142efe542fd0b29e1f229eeac3925960cedf8b54b46097",
       "dvtm": "0753791d7d554b4254c204d7edadfdc5fc6e9d8dd12225d9ab571aa2a11053a3"
     },
diff --git a/tests/test_phase_trials.py b/tests/test_phase_trials.py
index 729c81f4..4449c773 100644
--- a/tests/test_phase_trials.py
+++ b/tests/test_phase_trials.py
@@ -2121,14 +2121,23 @@ def test_prove_parser_contract(project, monkeypatch, capsys, tmp_path):
         return legacy(text)
 
     monkeypatch.setitem(namespace, "parse_frontmatter", guard)
 
+    blocks = []
+    def observe_blocks(text, settings, **kwargs):
+        blocks.append(settings.role)
+        return api["_prove_blocks"](text, settings, **kwargs)
+
+    monkeypatch.setitem(namespace, "_prove_blocks", observe_blocks)
+
     def command(*args):
         calls.clear()
+        blocks.clear()
         code = api["main"](["--root", str(repo), "--format", "json", *args])
         response = json.loads(capsys.readouterr().out)
         assert code == 0 or "--all" in args and response["error"]["code"] == "CHECK_FAILED", response
-        assert sorted(calls) == (["context", "proof"] if "--prove" in args else ["context"])
+        assert sorted(calls) == (["context"] if args[0] == "trial" else ["context", "proof"])
+        assert sorted(blocks) == {"trial": [], "facts": ["proof"], "check": ["context", "proof"]}[args[0]]
         return response["data"]
 
     trial = command("trial", "--phase", "04", "--new", "--question", "Demo?", "--asset", "copy",
                     "--rerun", "demo")["id"]
@@ -2145,18 +2154,19 @@ def test_prove_parser_contract(project, monkeypatch, capsys, tmp_path):
     def audit(source):
         tree = ast.parse(source)
         functions = {n.name: n for n in tree.body if isinstance(n, ast.FunctionDef)}
         scopes = {child.get_name(): child for child in symtable.symtable(source, str(TOOL), "exec").get_children()}
-        pending = ["_prove_settings", "_resolve_pins", "_prove_document", "_trial_id"]
+        pending = ["_prove_settings", "_resolve_pins", "_prove_document", "_trial_id",
+                   "_prove_blocks", "_method_selection", "_selected_goals", "_claim_bindings", "literal_cell"]
         visited = set()
         while pending:
             name = pending.pop()
             if name in visited:
                 continue
             visited.add(name)
             for node in ast.walk(functions[name]):
                 if isinstance(node, ast.Name):
-                    assert node.id not in {"re", "parse_frontmatter", "split_frontmatter"}
+                    assert node.id not in {"re", "parse_frontmatter", "split_frontmatter", "markdown_tables"}
                     if node.id in functions and node.id in scopes[name].get_globals():
                         pending.append(node.id)
                 if isinstance(node, ast.Import):
                     assert all(alias.name != "re" for alias in node.names)
@@ -2165,8 +2175,11 @@ def test_prove_parser_contract(project, monkeypatch, capsys, tmp_path):
         assert {"_front_tokens", "_quoted_scalar", "_front_entry", "_pin_prefix"} <= visited
 
     source = TOOL.read_text()
     audit(source)
+    for call in ("markdown_tables(text)", "re.match('', text)"):
+        with pytest.raises(AssertionError):
+            audit(source.replace("    doc = ProveBlocks(", "    " + call + "\n    doc = ProveBlocks("))
     for extra in ("re.match('', value)", "import re as engine\n    engine.match('', value)", "helper(value)"):
         changed = source.replace("def _trial_id(value):", "def _trial_id(value):\n    " + extra)
         with pytest.raises(AssertionError):
             audit(changed + "\ndef helper(value):\n    return re.match('', value)\n")
@@ -2177,8 +2190,13 @@ def test_prove_parser_contract(project, monkeypatch, capsys, tmp_path):
 
     previous = sys.getprofile()
     try:
         sys.setprofile(profile)
+        doc = api["_prove_settings"]("", role="proof")
+        for width in (1, 2, 5000):
+            example = "`" * width + "a|b" + "`" * width
+            assert api["literal_cell"](example) == "a|b"
+            api["_prove_blocks"]("### Method record\n| " + example + " |", doc)
         for value in ("'a''b'", '"a\\\\b"', '"a\\"b"', "Ω", "-" * 5000):
             document = "---\ntrial_home\t:\t" + value + "\n---\n"
             assert not api["_prove_settings"](document, role="context").errors
         line = '"challenge": "required"'
@@ -2288,4 +2306,125 @@ def test_prove_space_in_reserved_key():
     line = f"fault_plan_{trial}"
     doc = api["_prove_settings"](f"---\n{line} note: draft\n{line}: " + "b" * 64 + "\n---", role="context")
     pins = api["_resolve_pins"](doc, trials={trial})
     assert pins.errors[0].trial is None and trial in pins.faults
+
+
+@pytest.mark.parametrize("client", ["source", "codex", "claude"])
+def test_visible_methods(project, client, monkeypatch):
+    repo, run = project
+    if client != "source":
+        from test_sync import mixed_example
+        skills = mixed_example(repo, "phase", client)
+        monkeypatch.setattr(sys.modules[__name__], "TOOL", skills / "process-phase/scripts/phase_tool.py")
+    corpus = ROOT / ".planning/milestones/structured-prove-parsing/notes/phase-2-corpus"
+    cases = json.loads((corpus / "inputs.json").read_bytes())
+    answers = json.loads((corpus / "answers.json").read_bytes())
+    assert len(cases) == len(answers) == len({i["id"] for i in cases}) == 40
+    phase = repo / ".planning/phases/04-local"
+    context, proof = phase / "04-CONTEXT.md", phase / "04-EVIDENCE/prove.md"
+    ids, pins, blocks = {}, {}, {}
+    for label, kind in [("A", "ok"), ("B", "defect")]:
+        ids[label], pins[label] = fault_fixture(project, kind)
+        blocks[label] = proof.read_text().partition("### Method record")[2].strip()
+    def snapshot():
+        return {p: hashlib.sha256(p.read_bytes()).digest() for p in (repo / "trials").rglob("*") if p.is_file()}
+    frozen = snapshot()
+    heading = "### Method record (required)\n"
+    for case in cases:
+        name, order, shape, mode = (case[k] for k in ("id", "order", "shape", "mode"))
+        expected = answers[name]
+        if client != "source" and name not in ("fence-required-B", "table-advisory-AB", "single-required-A"):
+            continue
+        visible = order[-1]
+        pin = f"fault_plan_{ids[visible]}: {pins[visible]}"
+        selector = {"required": "challenge: required", "advisory": "challenge: advisory",
+                    "claim": "claim_controls: required", "none": "", "replay": "challenge_replays: propose",
+                    "pin": pin}[mode]
+        if not expected["withhold"]:
+            selector += "\n" + pin
+        context.write_text(f"---\ntrial_home: trials/04\n{selector}\n---\n")
+        first = heading + blocks[order[0]]
+        prior = {"single": "", "table": first, "heading": first, "comment": "<!--\n" + first + "\n-->",
+                 "indent": "\n".join("    " + row for row in first.splitlines()),
+                 "fence": "````md\n```\n" + first + "\n````"}[shape]
+        doc = "---\nprove_format: 2\n---\n" + prior + "\n\n" + ("" if shape == "table" else heading) + blocks[visible]
+        proof.write_bytes(doc.replace("\n", "\r\n").encode())
+        before = context.read_bytes(), proof.read_bytes()
+        response = run("check", "--prove", "04", plain=True, code=expected["check"])
+        result = str(response["data"])
+        if expected["withhold"]:
+            assert "ambiguous" in result and " supported," not in result and "replay proposal " not in result, name
+        else:
+            status = "supported" if visible == "A" else "product_defect"
+            assert f"challenge {ids[visible]} {status}," in result, name
+            for hidden in set(order) - {visible}:
+                assert f"challenge {ids[hidden]} " not in result, name
+        facts = run("facts", "--phase", "04", "--trials", plain=True, code=expected["facts"])
+        if expected["facts"]:
+            assert "ambiguous" in str(facts["error"]) and "method_trial" not in str(facts)
+        else:
+            rows = facts["data"]["facts"]["method_trial"]
+            assert [row["trial"] for row in rows] == [ids[k] for k in expected["methods"]], name
+        assert before == (context.read_bytes(), proof.read_bytes())
+    assert frozen == snapshot()
+
+
+def test_prove_literal_rows(project):
+    repo, run = project
+    trial = register(run, plain=True)
+    method(repo, trial)
+    proof = repo / ".planning/phases/04-local/04-EVIDENCE/prove.md"
+    original = proof.read_text()
+    for cell in ("Ω\\|π", "`a|b`", "``a`|<!--|b``", "x <!-- | --> y"):
+        proof.write_text(original.replace("none", cell, 1))
+        run("check", "--prove", "04", plain=True)
+        assert trial in str(run("facts", "--phase", "04", "--trials", plain=True))
+    for bad in (original + original[original.index("|"):], original.replace("--- |", "--x |", 1), original.replace("none", "a|b", 1),
+                original + "\n~~~md\n", original + "\n<!--\n", original.replace("none", "`broken", 1)):
+        proof.write_text(bad)
+        result = run("check", "--prove", "04", plain=True, code=1)
+        assert result["data"]["issues"][0]["line"] > 0
+        run("facts", "--phase", "04", "--trials", plain=True, code=1)
+
+
+@pytest.mark.parametrize("case", ["comment", "escape", "goals", "context", "draft", "tabs", "fence", "after"])
+def test_prove_document_edges(project, case):
+    repo, run = project
+    trial, pin = fault_fixture(project, "ok")
+    phase = repo / ".planning/phases/04-local"
+    context, proof = phase / "04-CONTEXT.md", phase / "04-EVIDENCE/prove.md"
+    settings = f"---\ntrial_home: trials/04\nchallenge: required\nfault_plan_{trial}: {pin}\n---\n"
+    context.write_text(settings)
+    original = proof.read_text()
+    if case in ("draft", "context"):
+        context.write_text("---\ntrial_home: trials/04\n" + ("challenge: bad\n" if case == "context" else "") + "---\n")
+        if case == "draft":
+            proof.write_text("# Draft\n")
+        result = run("facts", "--phase", "04", "--trials", plain=True, code=int(case == "context"))
+        assert "method_trial" not in str(result)
+        return
+    if case == "after":
+        other, _ = fault_fixture(project, "defect")
+        hidden = proof.read_text().partition("### Method record")[2]
+        context.write_text(settings)
+        proof.write_text(original + "\n~~~\n### Method record" + hidden + "\n~~~\n")
+        assert other not in str(run("check", "--prove", "04", plain=True)["data"])
+        facts = run("facts", "--phase", "04", "--trials", plain=True)["data"]["facts"]
+        assert [row["trial"] for row in facts["method_trial"]] == [trial]
+        return
+    if case == "goals":
+        context.write_text(settings + "## Goals and targets\n| Goal | Verdict |\n|--|bad|\n| G1 | Go |\n")
+    elif case == "tabs":
+        context.write_text(settings + "## Goals and targets\t(test)\n| Goal | Verdict |\n|--|--|\n| G9 | Go |\n")
+    elif case == "escape":
+        proof.write_text(original.replace("none", "\\``a|b`", 1))
+    else:
+        proof.write_text(original + ("\n<!-- note --> `\n" if case == "comment" else "\n~~~\n~~~\u00a0\n"))
+    bad = case in ("goals", "tabs", "fence")
+    data = run("check", "--prove", "04", plain=True, code=int(bad))["data"]
+    if case in ("goals", "fence"):
+        assert " supported," not in str(data) and "replay proposal " not in str(data)
+    elif case == "tabs":
+        assert "missing method record for G9" in str(data)
+    else:
+        assert " supported," in str(data)
END OF FOCUSED MATERIAL

## The change under review

The work from `7e51258837016379b8aa1011532a1fc233e77572` to the working tree at `c75568dfed86`. Its diff is `.planning/milestones/structured-prove-parsing/notes/reviews/phase-2-r2/diff.patch`.

## What to read

Paths are relative to the repository root, the directory you start in. Before you rely
on a file, check its SHA-256 (`shasum -a 256 <path>`); if one differs, say so first in
your answer: you are not reading the bytes this brief names.

| File | SHA-256 |
|---|---|
| `.planning/milestones/structured-prove-parsing/notes/reviews/phase-2-r2/diff.patch` | `dfd523352c5ebf44ebe2698a800e3398c318ab8c08d48a166a5553dc8ef26107` |
| `.devtools/components/COMPONENTS.md` | `2dd1b1f8aeb4794f2b7d2ad1f61fa6470283c333fc7f581e87c567bb7a4cf881` |
| `.devtools/components/modules/skills.md` | `52a9bfd208308ffa70ca0d8ae531af724e009c13971729a5a21392d89176f614` |
| `.devtools/reach-evidence.json` | `e01b6f175ac79255424357829abe3a8c59b10ddd9729fa805fea728cc9746179` |
| `devtools/PLUGIN_VERSION` | `6cb43d087d789cb4c8e4425586f1b1e1ca73bed25d947e788ea26783736d125f` |
| `devtools/ci_local.sh` | `0404e93836b5aaac7693cbab829251789a1a5ceb44da2c9d3a56304ade1f49b5` |
| `devtools/plugin_parity.py` | `03e7170a4e4b2b0e61a4d634eba2abf9398c032db9624f612bc406812daecda7` |
| `devtools/release_plugins.py` | `7b439a11f09ef11747201428b676e461ae56d2b3afabf27476475b987924d561` |
| `docs/phase.html` | `57afdd2565c44542383fd412b54012c2574d645ef37b321936a1c76871b191e9` |
| `plugins/dvtm/.claude-plugin/plugin.json` | `64b4856ec8c6fb7bff2d012e5f8301b07ce19434922e4c5b85fb3497d6996117` |
| `plugins/dvtm/skills/commit-checks/references/phase_tool.sha256` | `80dcd78e607bee00529bf858ca21d44b5952f03f091534a5b2ffc404f622432f` |
| `plugins/dvtm/skills/process-phase/references/trials.md` | `18655d08ed7ad30b89a81a770056474b982fdde19e182f469eca80f046110add` |
| `plugins/dvtm/skills/process-phase/scripts/phase_tool.py` | `ca24aee361a7b839ec43ac5eb70a3877082476934c6c063569c8e813b9e0546c` |
| `plugins/dvtm/skills/process-roadmap-phase/references/trials.md` | `18655d08ed7ad30b89a81a770056474b982fdde19e182f469eca80f046110add` |
| `plugins/dvtm/skills/process-roadmap-phase/scripts/phase_tool.py` | `ca24aee361a7b839ec43ac5eb70a3877082476934c6c063569c8e813b9e0546c` |
| `plugins/dvtp/.claude-plugin/plugin.json` | `4fe35c5aa54c36b811de392816d230379cc3e36ef071464c48ca0d81c5aad04f` |
| `plugins/dvtp/skills/commit-checks/references/phase_tool.sha256` | `80dcd78e607bee00529bf858ca21d44b5952f03f091534a5b2ffc404f622432f` |
| `plugins/dvtp/skills/process-phase/references/trials.md` | `18655d08ed7ad30b89a81a770056474b982fdde19e182f469eca80f046110add` |
| `plugins/dvtp/skills/process-phase/scripts/phase_tool.py` | `ca24aee361a7b839ec43ac5eb70a3877082476934c6c063569c8e813b9e0546c` |
| `plugins/dvtp/skills/process-roadmap-phase/references/trials.md` | `18655d08ed7ad30b89a81a770056474b982fdde19e182f469eca80f046110add` |
| `plugins/dvtp/skills/process-roadmap-phase/scripts/phase_tool.py` | `ca24aee361a7b839ec43ac5eb70a3877082476934c6c063569c8e813b9e0546c` |
| `skills/phase/process-phase/references/trials.md` | `9d1eca2f289b0427c8e6584bed2634ea38627273ae721258d46c504c0ecde213` |
| `skills/phase/process-phase/scripts/phase_tool.py` | `ca24aee361a7b839ec43ac5eb70a3877082476934c6c063569c8e813b9e0546c` |
| `tests/fixtures/plugin-parity/cells.json` | `7f5daae87278b0bcdc5eac74faae954c7f97cda4ffd2962d384c7e34b9849dca` |
| `tests/test_phase_trials.py` | `0cbaea66e0d515bf35a03fbcc2c2671e4424fa0a01f4cb2f494fd546a1e0ff65` |
| `.planning/milestones/structured-prove-parsing/notes/phase-2-spec.md` | `91ba5db28c8fe3ba45ddcc6d8f1a5c17ad5ae1e82e2ebfcd1867321cf7e800b8` |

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
