# Review brief: a phase's diff

You are an independent reviewer, working in a different tool from the one that produced
this work. Nothing here asks you to agree with it. Answer from the files themselves, not
from any summary of them, including this brief's.

## The question

Review the repaired phase 1 implementation for C1 and T1–T7. Did the repair resolve the Markdown finding for ordinary HTML block comments, backtick and tilde fences, while preserving legacy behavior? Verify actual effects and refusal paths. Each finding starts on a new line F1. or F2. with line, reproduction and consequence. State scope and limits. Use the early source excerpts for the current revision if repeated generated files truncate the tail. The prior review is historical only. End with VERDICT: APPROVE or VERDICT: CHANGES_REQUESTED.

## Claims to test

The author claims what follows. For each, try to show where it is false: a claim is
met only if you looked for the case that breaks it and did not find one.

- C1. The approved phase 1 obligations are met. Spec verbatim from the named file:
# Phase 1 — A claim and its controls

Delegated approval (auto=true), 2026-12-14. Implementation awaits verified entry.

## 2. Provenance

[Plan](prove-experiments-plan.md) §§0–4 and 9, draft SHA-256 bb91ab08fef0f24ffbfe172172b23598519d9ba5c0c9f72954ea4c19b65ee269. Repository baseline 378d6ef2. Gemini reviewed this initial draft alongside the plan. The following (r1) amendments follow the revised plan 3d43bdb5c656de4bf077a48c66147436d244dafacbd5b43c616c74b6c43bf1b7. Plan record 001-plan.md binds the amendment.

## 3. Obligations

| Source | Obligation | Discharge |
|---|---|---|
| Plan C1, §§2 and 9 | A refutable claim and paired controls on a kept method | §6, T1–T4 |
| held-by-checks close OO.1, OO.2, OO.7, Q6 | Use registration, native close and prior decisions unchanged | §6, T5 |
| Plan §§0, 5, 6, 8 | Independent labels, visible limits, deterministic replay and compatibility | §§4, 6, T6–T7 |
| Project gates and CONTRIBUTING.md | Both plugins, focused tests and documentation | §§4, 8 |

## 4. Standing rules

- **Independent expectations.** Author the two labels before evaluating the lending example. T3 reverses the observed answer.
- **Visible limits.** Missing or indeterminate observations cannot satisfy a required control. T2–T4 exercise each refusal.
- **Reproducibility.** Bind the report to an existing trial ID and a content digest in the method evidence. T4 changes the bytes.
- **Compatibility.** T5–T7 preserve existing trials and installed behavior.
- **A script change comes with a test.** Exercise check_prove and check_claim_controls through the public command in tests/test_phase_trials.py.
- **The plugins are rebuilt, and released under a new version.** Rebuild both packages, verify parity and run release_plugins.py status. Coordinate release_plugins.py bump before release. No tag here.
- **A wording change says what prompted it.** A complete method table can omit a discriminating pair. Add that example to the trial guidance.
- **Shared skills stay general.** Only the example refers to lending. Controls express a binary claim in any project.
- **Both agents read the same file.** Check Claude Code and Codex invocation paths for the installed phase tool in both layouts and the synced copy.
- **Captures on the site are real output.** No capture proposed.
- **The page that describes it is updated too.** Update docs/phase.html with the selected mode and exact limit.

## 5. Goal

For an explicitly selected phase, check --prove exits 0 only when existing checks succeed and each retained method has evidence of both control outcomes. A missing or mismatched control exits 1. Report a structural check of supplied observations. The command never executes the application.

## 6. Design

| Capability | Index searches and source inspection | Decision |
|---|---|---|
| Read methods and trials | “prove method record”, “trial evidence”, phase.state | Adapt check_prove, reuse read_trials, trial_home and trial_directory |
| Judge observations | “generated rule cases”, “synth population”, “inherited claims”, “oracle verification”, git grep check_prove and generated | Keep structural checks in phase.state. components.rules generates rule examples, a different responsibility |
| Preserve existing locks | “testlock fixture”, “acceptance lock”, git grep check_testlock | Reuse existing paths unchanged. Promotion belongs to phase 5 |

No new module planned. Collect required search decision IDs at phase harvest before adding any module.

Normative behavior belongs in skills/phase/process-phase/references/trials.md. Add a pointer in discuss.md and an optional example in templates/PROVE.md. In skills/phase/process-phase/scripts/phase_tool.py retain check_prove(pl: Planning, nn: str, notes=None) -> list. Add check_claim_controls(pl: Planning, nn: str, methods: list) -> list returning ordinary prove issues.

1. Read the phase CONTEXT front matter. Absent claim_controls preserves current behavior. The only explicit value is required. A separate later challenge report handles advisory results and expected unknowns. Reject any other value. Require prove_format 2 and a trial home in required mode.
2. Apply existing method and trial checks. For every Go or Pivot goal require one method row and a kept, closed trial in this phase. Use the registered directory under the trial home. Do not infer folder ownership from a method path. Retain existing Kill and deferral rules.
3. (r1) In prove.md under §4 require exactly one level-three heading “Claim controls” and one table with columns Goal, Trial id, SHA256. Use raw lowercase 64-hex digests and the exact registered trial ID. The existing prose oracle table summarizes the cases and cannot override the files. Match exactly the retained goals and trial IDs. One trial can cover several goals. Bind each row to the raw bytes of controls.json in that trial. Reject missing, nonregular, symlinked, escaped or digest-mismatched files. Reject invalid UTF-8, duplicate JSON keys and unknown fields.
4. (r1) In the same directory require inputs.json and expectations.json, subject to the same file checks. Exact shapes below. Bind their raw byte hashes in controls.json. Each digest placeholder stands for a lowercase 64-hex value. Case IDs are unique across this trial and must match across all three files. The input value is an opaque nonempty string. The summary projects retained controls only. Keep failed exploration for other goals in the raw trial results and conclusions.

```json
{"active":"eligible patron","inactive":"inactive patron"}
```

```json
{"active":"allow","inactive":"deny"}
```

```json
{"version":1,"trial":"EXP-001-trial","inputs_sha256":"<inputs digest>","expectations_sha256":"<expectations digest>","claims":[{"goal":"G1","hypothesis":"Only active members may borrow.","scope":"One available copy at one branch","falsifier":"Inactive member allowed","limits":"No renewals","controls":[{"id":"active","observed":"allow"},{"id":"inactive","observed":"deny"}]}]}
```

5. Require integer version 1, matching trial, one claim per linked goal, nonblank strings, unique control IDs per claim, both allow and deny expectations, and matching observations for all controls. An observed unknown yields a distinct inconclusive issue. Report goal, trial and control ID where available. Do not print payloads. Never silently drop a failed control. A failed exploration remains in the trial log. A Pivot documents the replacement claim and keeps the earlier evidence separately.

## 7. Decisions

| ID | Options and cost | Ruling |
|---|---|---|
| D1 | Explicit required mode refuses incomplete evidence with exit 1. Default enforcement would break existing trial consumers. | Delegated 2026-12-14, first option |
| D2 | Binary controls permit paired checks now. Rich outcomes require a later schema and new refusal tests. | Delegated 2026-12-14, first option |

## 8. Tests

In tests/test_phase_trials.py use separate parametrized cases per branch. Expected codes below are command exits.

- T1. Valid native trial, plain trial, two goals sharing a trial, mixed Go/Kill with failed evidence preserved separately, measured Pivot and correctly deferred Kill each exit 0.
- T2. Missing side, empty list, duplicate ID, blank text, wrong enum, extra field, invalid version, malformed JSON, duplicate key or invalid encoding each exit 1.
- T3. Wrong allow, wrong deny and unknown each exit 1 with distinguishable diagnostics.
- T4. Duplicate heading, invalid digest, unpaired ID, changed input or expectation, missing goal, extra goal, duplicate method, duplicate binding, trial mismatch, changed digest, missing file, directory, symlink or outside path each exit 1.
- T5. Open, dropped or foreign trial, malformed mode or selected legacy format each exit 1. Unselected legacy and format 2 retain prior exits. Paid authorization tests remain unchanged.
- T6. Rechecking identical inputs exits 0 with identical verdict and no subject invocation.
- T7. Add installed cases to tests/fixtures/plugin-parity/cells.json and update devtools/plugin_inventory.json as required. Both plugins accept the pair and refuse the missing negative. Verify sync paths without a source checkout.

Focused gates, each expected to exit 0 after implementation, with Python 3.11 and the project GND pin:

```sh
uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_phase_trials.py tests/test_phase_trial_rules.py -q
uv run --no-project --python 3.11 python devtools/build_plugins.py --check
uv run --no-project --python 3.11 python plugins/dvtm/skills/components/scripts/components_index.py --check --strict
bash devtools/ci_local.sh parity
```

Record driver, private token capture, focused gates, slow cadence, acceptance selection and any required search receipts at the phase gate. Full matrix at milestone close.

### Verification selection, delegated 2026-12-14

C1 uses FOCUS for T1–T6 through the public command and trial rules. T7 uses PARITY for installed paths. BUILD checks generated copies and INDEX checks strict coverage. Run these commands on the remote CI host. Broader historical suites remain at milestone close. Retain readiness exit 0 after worktree hook setup in phase-1-readiness.json. The initial inspection exited 1 for missing hooks. Reachability is enabled.

dvt-verification {"driver": "codex", "slow": {"command": "devtools/ci_local.sh", "trigger": "milestone close", "reason": "full platform matrix once at close"}}

## 9. Outside phase 1

No synthetic generation, fault injection, automatic promotion, claims about authentic execution, or change to any existing lock.

## 10. Size

Estimate 120 Python lines, 190 test lines and 60 guidance and fixture lines, excluding generated copies. Record actuals separately.

## 11. Approval instrument

Delegated 2026-12-14. Use prose with the concrete file triplet and T1–T7. The change judges the binding between mutable trial directories, close records and byte digests. A static answer corpus alone cannot exercise that lifecycle. Generate each state with existing public trial fixtures in focused tests before changing the checker. No separate spec review requested. The independent phase diff review remains required.

## 12. Implementation findings and amendment, 2026-12-14

The installed phase probe lives in devtools/plugin_parity.py. T7 requires editing its case and runner pins in devtools/ci_local.sh and devtools/release_plugins.py and proving a mutation in tests/test_plugin_parity.py. Include devtools/PLUGIN_VERSION and the generated marketplace in the local bump. No export path changes. The existing four gates remain selected. Add focused mutation and synced-copy checks for T7. The installed native attestation selects Claude for Codex even when the review helper accepts Gemini. Retain the authorized Gemini evidence and leave completion pending until the instrument conflict is resolved.
- C2. The trial reader, required mode and Markdown parser handle the stated inputs. Current skills/phase/process-phase/scripts/phase_tool.py with line numbers:
   334	def split_frontmatter(text: str):
   335	    """Return (frontmatter lines, body) or (None, text) when there is no frontmatter."""
   336	    if not text.startswith("---\n"):
   337	        return None, text
   338	    end = text.find("\n---", 3)
   339	    if end < 0:
   340	        return None, text
   341	    block = text[4:end]
   342	    body = text[end + 4:]
   343	    return block.splitlines(), body
   344	
   345	
   346	def parse_frontmatter(text: str) -> dict:
   347	    lines, _ = split_frontmatter(text)
   348	    result = {}
   349	    for line in lines or []:
   350	        if not line.strip() or line.startswith((" ", "\t", "#")) or ":" not in line:
   351	            continue
   352	        key, _, value = line.partition(":")
   353	        result[key.strip()] = value.strip().strip('"').strip("'")
   354	    return result
   355	
   356	
   357	def format_value(key: str, value) -> str:
  2096	def markdown_tables(text: str) -> list:
  2097	    """Return pipe tables as lists of (line number, cells), excluding separators."""
  2098	    tables, current = [], []
  2099	    for lineno, line in enumerate(text.splitlines(), 1):
  2100	        if line.strip().startswith("|"):
  2101	            cells = [c.strip() for c in line.strip().strip("|").split("|")]
  2102	            current.append((lineno, cells))
  2103	        elif current:
  2104	            tables.append(current)
  2105	            current = []
  2106	    if current:
  2107	        tables.append(current)
  2108	    return [table[:1] + table[2:] for table in tables
  2109	            if len(table) >= 2 and len(table[0][1]) == len(table[1][1])
  2110	            and all(re.fullmatch(r":?-+:?", c) for c in table[1][1])]
  2111	
  2112	
  2113	# The original header belongs to already-written prove records, independent of the installed template.
  2114	PROVE_HEADER = ["Goal", "Asset (hash)", "Metric before → after; items lost", "Inputs given (paths)",
  2115	                "Tools allowed", "Instruction file (path, sha256)", "Model, effort", "Turns", "Wall",
  2116	                "Spend", "Evidence folder"]
  2117	TRIAL_ID = re.compile(r"EXP-(\d{3})-[a-z0-9][a-z0-9-]*")
  2118	
  2119	
  2120	def trial_home(pl, nn):
  2121	    folder = pl.phase_dir(nn)
  2122	    context = folder / (nn + "-CONTEXT.md") if folder else None
  2123	    value = parse_frontmatter(context.read_text(encoding="utf-8")).get("trial_home") if context and context.is_file() else None
  2124	    if not value:
  2125	        return None
  2126	    relative = Path(value)
  2127	    home = pl.root / relative
  2128	    if relative.is_absolute() or ".." in relative.parts or home.resolve() == pl.root or home.resolve() != home:
  2129	        raise ToolError("TRIAL_HOME", "trial_home must name a folder inside the project without symbolic links")
  2130	    return home
  2131	
  2132	
  2133	def read_trials(home):
  2134	    path = home / "trials.jsonl"
  2135	    if path.is_symlink() or (path.exists() and not path.is_file()):
  2136	        raise ToolError("TRIAL_LOG", f"{path} must be a regular file", exit_code=2)
  2137	    rows = {}
  2138	    if not path.exists():
  2139	        return rows
  2140	    try:
  2141	        with path.open("rb") as stream:
  2142	            for n, line in enumerate(stream, 1):
  2143	                try:
  2144	                    row = json.loads(line)
  2145	                    if (not isinstance(row, dict) or not isinstance(row.get("id"), str)
  2146	                            or not TRIAL_ID.fullmatch(row["id"]) or row["id"] in rows
  2147	                            or type(row.get("experiment")) is not bool or row.get("version") != 1):
  2148	                        raise ValueError("invalid or repeated registration")
  2149	                    if "close" in row:
  2150	                        close = row["close"]
  2151	                        if (not isinstance(close, dict) or not isinstance(close.get("sha256"), str)
  2152	                                or not re.fullmatch(r"[0-9a-f]{64}", close["sha256"])):
  2153	                            raise ValueError("close must contain a SHA-256 digest")
  2154	                        if "result" in close and not isinstance(close["result"], str):
  2155	                            raise ValueError("close result must be text")
  2156	                        if not row["experiment"] and ("result" not in close or close.get("disposition") not in ("kept", "dropped")):
  2157	                            raise ValueError("a plain trial close needs a result and a kept or dropped disposition")
  2158	                    rows[row["id"]] = row
  2159	                except ValueError as exc:
  2160	                    raise ToolError("TRIAL_LOG", f"{path}:{n}: {exc}", exit_code=2) from exc
  2161	    except OSError as exc:
  2162	        raise ToolError("TRIAL_LOG", f"could not read {path}: {exc}", exit_code=2) from exc
  2163	    return rows
  2164	
  2165	
  2166	def trial_registration(pl, nn, trial_id):
  2339	def literal_cell(cell):
  2340	    """The literal value of a plain cell or a complete Markdown inline code span."""
  2341	    match = re.fullmatch(r"(`+)(?!`)(.+?)(?<!`)\1", cell)
  2342	    if not match:
  2343	        return cell
  2344	    value = match[2]
  2345	    return value[1:-1] if value.startswith(" ") and value.endswith(" ") and value.strip() else value
  2346	
  2347	
  2348	def trial_facts(pl, nn, methods=None):
  2349	    facts = {"prove_document": [{"phase": nn}]}
  2350	    def add(relation, **roles):
  2351	        facts.setdefault(relation, []).append(roles)
  2352	    home = trial_home(pl, nn)
  2353	    if home is None:
  2354	        return facts
  2355	    add("trial_home", phase=nn)
  2356	    if (home / "trials.jsonl").is_file():
  2357	        add("trial_log", phase=nn)
  2358	    rows = read_trials(home)
  2359	    own = [row for row in rows.values() if row.get("phase") == nn]
  2360	    folders = trial_folders(home)
  2361	    others = {key for key, row in rows.items() if row.get("phase") != nn}
  2362	    for folder in sorted(folders - others):
  2363	        add("folder_id", trial=folder)
  2364	    for branch in sorted(trial_branches(pl, nn)):
  2365	        add("local_branch", branch=branch)
  2366	    register = pl.dir / "DECISIONS.md"
  2367	    for decision in sorted(set(DEC_ROW.findall(register.read_text(encoding="utf-8") if register.is_file() else ""))):
  2368	        add("known_decision", decision=decision)
  2369	    native = experiment_list(pl, home) if any(r["experiment"] for r in own) else {}
  2370	    for row in own:
  2371	        ident = row["id"]
  2372	        folder = home / ident
  2373	        add("trial", trial=ident)
  2374	        if isinstance(row.get("rerun"), str) and row["rerun"].strip():
  2375	            add("trial_rerun", trial=ident)
  2376	        if trial_directory(home, ident):
  2377	            add("trial_folder", trial=ident)
  2378	        meta = trial_metadata(home, row, native)
  2379	        branch = trial_branch(row, meta, nn)
  2380	        if branch:
  2381	            add("registered_branch", trial=ident, branch=branch)
  2382	        if meta.get("cost") == "paid":
  2383	            add("paid_trial", trial=ident)
  2384	        if meta.get("spend_decision"):
  2385	            add("trial_decision", trial=ident, decision=meta["spend_decision"])
  2386	        close = row.get("close")
  2387	        if not close:
  2388	            continue
  2389	        add("closed_trial", trial=ident)
  2390	        if row["experiment"]:
  2391	            disposition = meta.get("disposition")
  2392	            if meta.get("close_exit") == 0 and trial_directory(home, ident):
  2393	                add("closable_trial", trial=ident)
  2394	                if any(outcome == "answered" for _, outcome in experiment_outcomes(pl, folder)):
  2395	                    add("answered_trial", trial=ident)
  2396	            digest = conclusions_digest(folder) if trial_directory(home, ident) else None
  2397	        else:
  2398	            disposition = close.get("disposition")
  2399	            result = close.get("result", "")
  2400	            digest = hashlib.sha256(result.encode()).hexdigest()
  2401	            if result.strip() and disposition in ("kept", "dropped"):
  2402	                add("closable_trial", trial=ident)
  2403	                if disposition == "kept":
  2404	                    add("answered_trial", trial=ident)
  2405	        if digest is not None and digest == close.get("sha256"):
  2406	            add("unchanged_conclusions", trial=ident)
  2407	        if disposition == "kept":
  2408	            add("kept_trial", trial=ident)
  2409	    if methods is None:
  2410	        path = (pl.phase_dir(nn) or pl.dir / "phases" / nn) / (nn + "-EVIDENCE/prove.md")
  2411	        text = path.read_text(encoding="utf-8") if path.is_file() else ""
  2412	        _, tables = method_table(text)
  2413	        methods = [cells for _, cells in tables[0][1:]] if tables and tables[0][0][1] == PROVE_HEADER + ["Trial id"] else []
  2414	    for index, cells in enumerate(methods, 1):
  2415	        if len(cells) != len(PROVE_HEADER) + 1:
  2416	            continue
  2417	        goal = cells[0]
  2418	        evidence, trial = (literal_cell(cell) for cell in cells[-2:])
  2419	        method = f"{goal} (method row {index})"
  2420	        add("method_trial", method=method, trial=trial)
  2421	        path = pl.root / evidence
  2422	        if not Path(evidence).is_absolute() and path.resolve().is_relative_to(home) and path.is_dir():
  2423	            add("method_inside_home", method=method)
  2424	    return facts
  2425	
  2426	
  2540	
  2541	def method_table(text):
  2542	    heading = re.search(r"^### Method record(?:[ \t].*)?$", text, re.M)
  2543	    section = re.split(r"^#{1,3} ", text[heading.end():], maxsplit=1, flags=re.M)[0] if heading else ""
  2544	    return heading, markdown_tables(section)
  2545	
  2546	
  2547	def _claim_markdown(text):
  2548	    """Keep line positions while excluding fenced examples and HTML comments."""
  2549	    lines, fence, comment = [], None, False
  2550	    for line in text.split("\n"):
  2551	        # Follow plan_reuse_fields for fence length, indentation and info strings.
  2552	        marker = re.match(r" {0,3}(`{3,}|~{3,})", line)
  2553	        if fence:
  2554	            if marker and marker[1].startswith(fence) and not line[marker.end():].strip():
  2555	                fence = None
  2556	            lines.append("")
  2557	            continue
  2558	        if not comment and marker and not (marker[1][0] == "`" and "`" in line[marker.end():]):
  2559	            fence = marker[1]
  2560	            lines.append("")
  2561	            continue
  2562	        visible = ""
  2563	        while line:
  2564	            if comment:
  2565	                _, end, line = line.partition("-->")
  2566	                comment = not end
  2567	            else:
  2568	                prefix, start, line = line.partition("<!--")
  2569	                visible += prefix
  2570	                comment = bool(start)
  2571	        lines.append(visible)
  2572	    return "\n".join(lines)
  2573	
  2574	
  2575	def _control_file(folder, name, expected):
  2576	    """Read exactly the bytes bound by the parent document."""
  2577	    def unique(pairs):
  2578	        result = dict(pairs)
  2579	        if len(result) != len(pairs):
  2580	            raise ValueError
  2581	        return result
  2582	
  2583	    path = folder / name
  2584	    if path.is_symlink() or not path.is_file():
  2585	        raise ValueError
  2586	    raw = path.read_bytes()
  2587	    if hashlib.sha256(raw).hexdigest() != expected:
  2588	        raise ValueError
  2589	    obj = json.loads(raw.decode("utf-8"), object_pairs_hook=unique)
  2590	    if not isinstance(obj, dict):
  2591	        raise ValueError
  2592	    return obj
  2593	
  2594	
  2595	def _claim_cases(folder, digest, goals):
  2596	    """Validate the trial projection and return all observed discrepancies."""
  2597	    def text(value):
  2598	        return isinstance(value, str) and value.strip()
  2599	
  2600	    report = _control_file(folder, "controls.json", digest)
  2601	    if (report.keys() != {"version", "trial", "inputs_sha256", "expectations_sha256", "claims"}
  2602	            or type(report["version"]) is not int or report["version"] != 1
  2603	            or report["trial"] != folder.name or not isinstance(report["claims"], list)):
  2604	        raise ValueError
  2605	    inputs = _control_file(folder, "inputs.json", report["inputs_sha256"])
  2606	    labels = _control_file(folder, "expectations.json", report["expectations_sha256"])
  2607	    if (inputs.keys() != labels.keys() or not all(map(text, inputs.values()))
  2608	            or any(value not in ("allow", "deny") for value in labels.values())):
  2609	        raise ValueError
  2610	    seen, cases, problems = set(), set(), []
  2611	    fields = {"goal", "hypothesis", "scope", "falsifier", "limits"}
  2612	    for claim in report["claims"]:
  2613	        if (not isinstance(claim, dict) or claim.keys() != fields | {"controls"}
  2614	                or not all(text(claim[k]) for k in fields) or not isinstance(claim["controls"], list)):
  2615	            raise ValueError
  2616	        goal = claim["goal"]
  2617	        if goal not in goals or goal in seen:
  2618	            raise ValueError
  2619	        seen.add(goal)
  2620	        sides = set()
  2621	        for control in claim["controls"]:
  2622	            if not isinstance(control, dict) or control.keys() != {"id", "observed"}:
  2623	                raise ValueError
  2624	            key, observed = control["id"], control["observed"]
  2625	            if not text(key) or key in cases or key not in labels:
  2626	                raise ValueError
  2627	            cases.add(key)
  2628	            sides.add(labels[key])
  2629	            if observed != labels[key]:
  2630	                reason = "inconclusive" if observed == "unknown" else "mismatch"
  2631	                problems.append(f"{goal} control {key}: {reason}")
  2632	        if sides != {"allow", "deny"}:
  2633	            problems.append(f"{goal} needs both allow and deny controls")
  2634	    if seen != goals or cases != inputs.keys():
  2635	        raise ValueError
  2636	    return problems
  2637	
  2638	
  2639	def _claim_bindings(text, methods, retained):
  2640	    """Join methods to a single controls table under section 4."""
  2641	    headings = list(re.finditer(r"^### Claim controls[ \t]*$", text, re.M))
  2642	    if len(headings) != 1:
  2643	        raise ValueError
  2644	    heading = headings[0]
  2645	    parents = re.findall(r"^#{1,2} .*$", text[:heading.start()], re.M)
  2646	    if not parents or not parents[-1].startswith("## 4. "):
  2647	        raise ValueError
  2648	    body = re.split(r"^#{1,3} ", text[heading.end():], maxsplit=1, flags=re.M)[0]
  2649	    tables = markdown_tables(body)
  2650	    if len(tables) != 1 or tables[0][0][1] != ["Goal", "Trial id", "SHA256"]:
  2651	        raise ValueError
  2652	    wanted = {row[0]: literal_cell(row[-1]) for row in methods}
  2653	    if len(wanted) != len(methods) or wanted.keys() != retained:
  2654	        raise ValueError
  2655	    bindings = {}
  2656	    for _, (goal, trial, digest) in tables[0][1:]:
  2657	        if wanted.pop(goal, None) != trial or not re.fullmatch(r"[0-9a-f]{64}", digest):
  2658	            raise ValueError
  2659	        first, goals = bindings.setdefault(trial, (digest, set()))
  2660	        if first != digest:
  2661	            raise ValueError
  2662	        goals.add(goal)
  2663	    if wanted:
  2664	        raise ValueError
  2665	    return bindings
  2666	
  2667	
  2668	def check_claim_controls(pl: Planning, nn: str, methods: list, *, facts, retained, text, path) -> list:
  2669	    """Use the same trial facts even when the plain-folder rule judge is unavailable."""
  2670	    def problem(message):
  2671	        return issue(rel(pl.root, path), 0, "prove", "Claim controls: " + message)
  2672	
  2673	    home = trial_home(pl, nn)
  2674	    try:
  2675	        bindings = _claim_bindings(text, methods, retained)
  2676	    except ValueError:
  2677	        return [problem("expected one section 4 binding per retained method with a trial id and SHA256")]
  2678	    if len(facts.get("method_inside_home", [])) != len(methods):
  2679	        return [problem("method evidence must be inside the trial home")]
  2680	    problems = []
  2681	    for trial, (digest, goals) in bindings.items():
  2682	        required = ("trial", "trial_folder", "closed_trial", "closable_trial", "kept_trial",
  2683	                    "answered_trial", "unchanged_conclusions")
  2684	        if not all({"trial": trial} in facts.get(key, []) for key in required):
  2685	            problems.append(problem(f"{trial} needs a kept, unchanged close in phase {nn}"))
  2686	            continue
  2687	        try:
  2688	            discrepancies = _claim_cases(home / trial, digest, goals)
  2689	        except (OSError, ValueError, RecursionError):
  2690	            problems.append(problem(f"{trial} invalid claim files or digests for {', '.join(sorted(goals))}"))
  2691	        else:
  2692	            problems.extend(problem(f"{trial} {message}") for message in discrepancies)
  2693	    return problems
  2694	
  2695	
  2696	def check_prove(pl: Planning, nn: str, notes=None) -> list:
  2697	    pdir = pl.phase_dir(nn)
  2698	    path = (pdir or pl.dir / "phases" / nn) / (nn + "-EVIDENCE/prove.md")
  2699	    text = path.read_text(encoding="utf-8") if path.is_file() else ""
  2700	    context = pdir / (nn + "-CONTEXT.md") if pdir else None
  2701	    context_text = context.read_text(encoding="utf-8") if context and context.is_file() else ""
  2702	    mode = parse_frontmatter(context_text).get("claim_controls")
  2703	    version = parse_frontmatter(text).get("prove_format")
  2704	    if mode == "required":
  2705	        text = _claim_markdown(text)
  2706	        context_text = _claim_markdown(context_text)
  2707	    heading, tables = method_table(text)
  2708	    expected = PROVE_HEADER + (["Trial id"] if version == "2" else [])
  2709	    issues, goals = [], set()
  2710	    if version not in (None, "2") or (version is None and trial_home(pl, nn) is not None):
  2711	        issues.append(issue(rel(pl.root, path), 0, "prove", "a phase with a trial home requires prove_format: 2"))
  2712	    if not heading or not tables or not tables[0] or tables[0][0][1] != expected:
  2713	        issues.append(issue(rel(pl.root, path), 0, "prove", "Method record requires the template's %d-column table" % len(expected)))
  2714	    else:
  2715	        offset = text[:heading.end()].count("\n")
  2716	        for lineno, cells in tables[0][1:]:
  2717	            goals.add(cells[0])
  2718	            if len(cells) != len(expected) or any(not c or "to fill" in c.lower() for c in cells):
  2719	                issues.append(issue(rel(pl.root, path), offset + lineno, "prove",
  2720	                                    "method record row has empty, To fill or missing cells"))
  2721	    goal_heading = re.search(r"^#{1,6} (?:[0-9]+\. )?Goals and targets[^\n]*$", context_text, re.M)
  2722	    goal_section = re.split(r"^#{1,6} ", context_text[goal_heading.end():], maxsplit=1, flags=re.M)[0] if goal_heading else ""
  2723	    selected = {}
  2724	    for table in markdown_tables(goal_section):
  2725	        if not table or "Verdict" not in table[0][1]:
  2726	            continue
  2727	        verdict = table[0][1].index("Verdict")
  2728	        for _, cells in table[1:]:
  2729	            if len(cells) > verdict and cells[verdict].startswith(("Go", "Pivot")) and cells[0] not in goals:
  2730	                issues.append(issue(rel(pl.root, path), 0, "prove", "missing method record for " + cells[0]))
  2731	            if mode == "required":
  2732	                value = cells[verdict] if len(cells) > verdict else ""
  2733	                if not cells[0] or cells[0] in selected or not re.fullmatch(r"Go|Pivot:\s*\S.*|Kill(?:\b.*)?", value):
  2734	                    issues.append(issue(rel(pl.root, path), 0, "prove", "expected a unique goal and measured verdict"))
  2735	                selected[cells[0]] = value
  2736	    if mode is not None and (mode != "required" or version != "2"):
  2737	        issues.append(issue(rel(pl.root, path), 0, "prove", "claim_controls needs required and prove_format: 2"))
  2738	        return issues
  2739	    if version == "2":
  2740	        methods = [cells for _, cells in tables[0][1:]] if tables and tables[0][0][1] == expected else []
  2741	        facts = trial_facts(pl, nn, methods)
  2742	        if mode == "required":
  2743	            if not facts.get("trial_log"):
  2744	                return issues + [issue(rel(pl.root, path), 0, "prove", "Claim controls require a trial home and log")]
  2745	            if not selected or len(tables) != 1 or len(re.findall(r"^### Method record\b", text, re.M)) != 1:
  2746	                issues.append(issue(rel(pl.root, path), 0, "prove", "expected goal verdicts and one method table"))
  2747	            retained = {goal for goal, value in selected.items() if value.startswith(("Go", "Pivot"))}
  2748	            issues.extend(check_claim_controls(pl, nn, methods, facts=facts, retained=retained, text=text, path=path))
  2749	        # Plain, unpaid registrations keep the original structural prove gate on a machine
  2750	        # without GND. An enabled requirement or native experiment still needs its judge.
  2751	        if (trial_gnd(pl) or SETTINGS.get("paid_entry_points") or facts.get("paid_trial")
  2752	                or not facts.get("trial_home") or not facts.get("trial_log")):
  2753	            issues.extend(judge_phase_facts(pl, facts))
  2754	        elif notes is not None:
  2755	            notes.append("GND is unavailable. The method table was checked. The trial rules were not judged.")
  2756	    return issues
  2757
- C3. The public cases and parity checks discriminate. Current diff for shared guidance, tests and checker callers:
diff --git a/devtools/ci_local.sh b/devtools/ci_local.sh
index 2d5df7d3..c3320155 100755
--- a/devtools/ci_local.sh
+++ b/devtools/ci_local.sh
@@ -39,8 +39,8 @@ from pathlib import Path
 import sys
 
 for name, expected in {
-    "devtools/plugin_parity.py": "1d778f728ecd6851c33f32197f0d3a5dc53e0d2e0f02ec2dccc4eea49b4c5c6f",
-    "tests/fixtures/plugin-parity/cells.json": "622f675f51b3f742c8e653d4b7129d7285f920587ebfc102ec4491f2d687e4ff",
+    "devtools/plugin_parity.py": "56b84177031c664a57475291734030288c3857784334248900f876a113b23e27",
+    "tests/fixtures/plugin-parity/cells.json": "f35d202f65bb0f402c33adae0beabfde66cda2450b4d486ee0798b25d2236233",
 }.items():
     path = Path(name)
     if path.is_symlink() or not path.is_file() or sha256(path.read_bytes()).hexdigest() != expected:
diff --git a/devtools/plugin_parity.py b/devtools/plugin_parity.py
index 44ececc6..199442e1 100644
--- a/devtools/plugin_parity.py
+++ b/devtools/plugin_parity.py
@@ -91,7 +91,7 @@ WORKFLOW = ".github/workflows/gates.yml"
 WORKFLOW_SHA256 = "9bf8acbae1f2d5d69d54e0e1227989efb127bc3b80922542e71a2ed169a18dc0"
 # The independent case review includes owner assignments, both controls,
 # applicability, static content and the observed answers for every probe.
-CASE_SHA256 = "622f675f51b3f742c8e653d4b7129d7285f920587ebfc102ec4491f2d687e4ff"
+CASE_SHA256 = "f35d202f65bb0f402c33adae0beabfde66cda2450b4d486ee0798b25d2236233"
 CLIENTS = ("codex", "claude")
 MODES = {
     "phase": {"planning", "roadmap", "exposure"},
@@ -1029,7 +1029,60 @@ class Probes:
         planning.rmdir()
         with tempfile.TemporaryDirectory() as temp:
             found, refused = self._exposure(path, project_at(Path(temp)))
-        return [entry["id"], found], [denied["error"]["code"], refused]
+        with tempfile.TemporaryDirectory() as temp:
+            pair, missing = self._claim_controls(path, project_at(Path(temp)))
+        return [entry["id"], found, pair], [denied["error"]["code"], refused, missing]
+
+    def _claim_controls(self, path, project):
+        """Remove a negative case and rebind every digest so only the pair is missing."""
+        planning = project / ".planning"
+        phase = planning / "phases/04-lending"
+        evidence = phase / "04-EVIDENCE"
+        evidence.mkdir(parents=True)
+        (planning / "STATE.md").write_text("---\ncurrent_phase: 04\n---\n")
+        (planning / "ROADMAP.md").write_text("## Phase 4: Lending\n- **Slug:** lending\n")
+        (phase / "04-CONTEXT.md").write_text(
+            "---\ntrial_home: trials\nclaim_controls: required\n---\n## Goals and targets\n"
+            "| Goal id | Verdict |\n|---|---|\n| G1 | Go |\n")
+
+        def run(*args, code=0):
+            return json.loads(command(path, "--root", project, "--format", "json", *args,
+                                      env=environment(project.parent), code=code)[0])
+
+        trial = run("trial", "--phase", "04", "--new", "--question", "Can inactive patrons borrow?",
+                    "--asset", "copy", "--rerun", "local replay")["data"]["id"]
+        run("trial", "--phase", "04", "--close", trial, "--disposition", "kept", "--result", "measured")
+
+        def save(name, value):
+            raw = json.dumps(value).encode()
+            (project / "trials" / trial / name).write_bytes(raw)
+            return digest(raw)
+
+        def prove(inputs, expected, controls, code):
+            claim = dict(goal="G1", hypothesis="Active members only", scope="One branch",
+                         falsifier="Inactive loan", limits="No renewals", controls=controls)
+            sha = save("controls.json", dict(version=1, trial=trial, claims=[claim],
+                       inputs_sha256=save("inputs.json", inputs),
+                       expectations_sha256=save("expectations.json", expected)))
+            (evidence / "prove.md").write_text(
+                "---\nprove_format: 2\n---\n## 4. Validated oracle cases\n### Claim controls\n"
+                f"| Goal | Trial id | SHA256 |\n|---|---|---|\n| G1 | {trial} | {sha} |\n"
+                "## 5. Contract\n### Method record\n"
+                "| Goal | Asset (hash) | Metric before → after; items lost | Inputs given (paths) | "
+                "Tools allowed | Instruction file (path, sha256) | Model, effort | Turns | Wall | Spend | "
+                "Evidence folder | Trial id |\n|" + "---|" * 12 + "\n| G1 |" + " none |" * 9 +
+                f" trials | {trial} |\n")
+            try:
+                return run("check", "--prove", "04", code=code)
+            except ValueError as exc:
+                # The isolated worker reports only the last line of the exception.
+                raise ValueError(f"claim controls: {str(exc).splitlines()[0]}") from exc
+
+        good = {"id": "a", "observed": "allow"}
+        bad = {"id": "b", "observed": "deny"}
+        pair = prove({"a": "active", "b": "inactive"}, {"a": "allow", "b": "deny"}, [good, bad], 0)
+        missing = prove({"a": "active"}, {"a": "allow"}, [good], 1)
+        return pair["data"]["checks"], [i["message"] for i in missing["data"]["issues"]]
 
     def _exposure(self, path, project):
         """Exercise preview and comparison in both clients on separate sibling histories."""
diff --git a/devtools/release_plugins.py b/devtools/release_plugins.py
index f2ef5910..b6584b3b 100644
--- a/devtools/release_plugins.py
+++ b/devtools/release_plugins.py
@@ -193,8 +193,8 @@ def check_behavior(head: str) -> None:
     """Exercise only committed files, without checkout filters, ignored replacements or release credentials."""
     runner = "devtools/plugin_parity.py"
     reviewed = {
-        runner: "1d778f728ecd6851c33f32197f0d3a5dc53e0d2e0f02ec2dccc4eea49b4c5c6f",
-        "tests/fixtures/plugin-parity/cells.json": "622f675f51b3f742c8e653d4b7129d7285f920587ebfc102ec4491f2d687e4ff",
+        runner: "56b84177031c664a57475291734030288c3857784334248900f876a113b23e27",
+        "tests/fixtures/plugin-parity/cells.json": "f35d202f65bb0f402c33adae0beabfde66cda2450b4d486ee0798b25d2236233",
     }
     inputs = [*reviewed, "devtools/build_plugins.py", ".github/workflows/gates.yml",
               ".claude-plugin/marketplace.json", "devtools/PLUGIN_VERSION"]
diff --git a/docs/phase.html b/docs/phase.html
index 73fc4431..9cb9c58d 100644
--- a/docs/phase.html
+++ b/docs/phase.html
@@ -208,6 +208,20 @@ override: None
 </div></section>
 
 <section><div class="wrap">
+  <div class="section-head">
+    <h2>Checking both sides of a claim</h2>
+    <p>An active member gets a loan. Would an inactive member get one too?
+      To require both cases, set <code>claim_controls: required</code> alongside
+      <code>trial_home</code> in CONTEXT. Use format 2 and the Claim controls
+      table in section 4 of <code>prove.md</code>. Bind each Go or measured Pivot
+      to its kept trial and the SHA-256 of <code>controls.json</code>.</p>
+    <p>Write <code>inputs.json</code> and independent <code>expectations.json</code>
+      first. Record observations and both file hashes in <code>controls.json</code>.
+      <code>check --prove NN</code> requires matching allow and deny cases per claim.
+      A missing case, mismatch or unknown observation exits 1. The check compares
+      saved files without running the application or verifying authorship.
+      Omit the setting to keep existing behavior.</p>
+  </div>
   <div class="section-head">
     <h2>Rehearsing a paid launch</h2>
     <p>A project can require a rehearsal for a specific request and set of code paths. Its launcher checks the receipt on both start and resume. In this local fixture, each mode dispatched once. Editing the launcher required a fresh rehearsal.</p>
diff --git a/skills/phase/process-phase/references/discuss.md b/skills/phase/process-phase/references/discuss.md
index ee70bf80..85e8e5be 100644
--- a/skills/phase/process-phase/references/discuss.md
+++ b/skills/phase/process-phase/references/discuss.md
@@ -74,6 +74,9 @@ the artifact check.
 4. **Validated oracle cases.** Run each check the tests will rely on (counters,
    census rules, reference builders) once on a known-good and a known-bad real
    case from the prototype, and record the expected and actual answers.
+   A complete method row can still describe a check that always allows.
+   To require a discriminating pair, select `claim_controls: required` in
+   CONTEXT and follow “Paired claim controls” in `references/trials.md`.
 5. **Smallest outcome contract.** Only the targets that held and the outcomes
    the prototype showed matter. Specify locks exactly these. Fill the **method
    record**: one row per Go or Pivot goal with the asset hash, metric
diff --git a/skills/phase/process-phase/references/trials.md b/skills/phase/process-phase/references/trials.md
index ea231198..f2c9db14 100644
--- a/skills/phase/process-phase/references/trials.md
+++ b/skills/phase/process-phase/references/trials.md
@@ -49,6 +49,63 @@ Trial writers share `.trials.lock` in the trial home. Leave the file in
 place between commands so concurrent writers use the same lock. To keep
 it out of Git status, add `/.trials.lock` to that directory's `.gitignore`.
 
+## Paired claim controls
+
+A lending check that always allows can look right on an active member.
+Before measuring, write down a case that must fail too. To require this
+pair, set `claim_controls: required` alongside `trial_home` in the phase
+CONTEXT front matter. Omit the setting for existing behavior. Use
+`prove_format: 2` in prove.md. Under §4 add the template's single
+`### Claim controls` table. For each Go and measured Pivot in CONTEXT,
+supply exactly one method row and one binding with the same goal and
+registered trial id. Use the lowercase SHA-256 of the exact controls.json
+bytes. A shared trial repeats that digest for all its retained goals.
+
+For example, save these three UTF-8 JSON objects in the kept trial's own
+directory. Use regular files without links. Replace each digest placeholder
+with the lowercase SHA-256 of the named file's raw bytes. Keep only these
+fields, with unique keys and nonblank text.
+
+1. Write opaque case inputs in `inputs.json` before running the subject.
+
+   ```json
+   {"a":"active member","b":"inactive member"}
+   ```
+
+2. Record independent answers in `expectations.json` before measuring.
+
+   ```json
+   {"a":"allow","b":"deny"}
+   ```
+
+3. Write the observed results in `controls.json`.
+
+   ```json
+   {
+     "version": 1, "trial": "EXP-001-trial",
+     "inputs_sha256": "<inputs digest>",
+     "expectations_sha256": "<expectations digest>",
+     "claims": [{
+       "goal": "G1", "hypothesis": "Only active members may borrow",
+       "scope": "One available copy at one branch",
+       "falsifier": "An inactive member borrows", "limits": "No renewals",
+       "controls": [{"id":"a","observed":"allow"},{"id":"b","observed":"deny"}]
+     }]
+   }
+   ```
+
+Use one claim per retained goal, both labels per claim and each case id
+exactly once across the trial's claims. The same ids must appear in all
+three files. Keep failed explorations and killed goals in raw results and
+conclusions. For a Pivot, bind the measured replacement and preserve the
+earlier evidence separately. Keep the usual deferrals and owner decisions.
+
+`check --prove NN` checks registration, kept close, file bindings and
+agreement even for a plain folder. Missing evidence, a mismatch or an
+inconclusive `unknown` observation exits 1. The oracle summary cannot
+override the files. This checks structure only. It neither runs the subject
+nor establishes who wrote the answers or when.
+
 ## Rehearse a paid launch
 
 A project that declares paid entry points configures a zero-cost rehearsal
diff --git a/skills/phase/process-phase/templates/PROVE.md b/skills/phase/process-phase/templates/PROVE.md
index 5aa0247d..c8addfbd 100644
--- a/skills/phase/process-phase/templates/PROVE.md
+++ b/skills/phase/process-phase/templates/PROVE.md
@@ -24,6 +24,14 @@ Print the trial summary with `phase_tool.py status --phase NN`. The trial log an
 | Case id | Check | Real case (good/bad) | Expected | Actual | Evidence |
 |---|---|---|---|---|---|
 
+<!-- Only for claim_controls: required, uncomment this block and fill one row
+per retained goal with the SHA-256 of the trial's controls.json. See references/trials.md.
+### Claim controls
+| Goal | Trial id | SHA256 |
+|---|---|---|
+| G1 | EXP-001-trial | replace with lowercase digest |
+-->
+
 ## 5. Smallest outcome contract
 <!-- Only the targets that held (Go, or a Pivot whose measured replacement target held in §3) and the observable outcomes the prototype showed matter. Specify locks exactly these; NN-01 automates this prototype on the same asset and metric. -->
 
diff --git a/tests/fixtures/plugin-parity/cells.json b/tests/fixtures/plugin-parity/cells.json
index e524515c..a7b5127b 100644
--- a/tests/fixtures/plugin-parity/cells.json
+++ b/tests/fixtures/plugin-parity/cells.json
@@ -445,7 +445,7 @@
     "skills/process-phase/references/architect-overrides.md": "468d535ea4216e7974ef2c285677088dd5ab976782f591d7dea0d21d70180638",
     "skills/process-phase/references/artifact-formats.md": "ec3d175a1cfd7b9e839045a09af061329e06ed27ec54b6fd0f11c913acd37b20",
     "skills/process-phase/references/close.md": "fc778b2eb0e35ebfe91b39c4cb544010f0f974083796352b6bb2f6ab58e2ccd0",
-    "skills/process-phase/references/discuss.md": "9a1a1255f478d7489b8c9e4df7d7cdc1265a0648b8e67f5b5b70275771e7c9f6",
+    "skills/process-phase/references/discuss.md": "286b1085c0c4fa721b6abee30dc6976869e6ec918accf69c48a9ace5ae1fb0db",
     "skills/process-phase/references/gates.md": "08db12d8bf58d9008f490790e2b431a9e27679c732ecd8fbc88e099df368a5fc",
     "skills/process-phase/references/implement.md": {
       "dvtp": "76ed932c3598de1f3828f2be0f73b3155d9822e98730480fc9244d3249162af2",
@@ -467,7 +467,7 @@
       "dvtm": "ed9494aafedae941f321a4c7b49136e5ae09e15ac0d8f09fecc297c65baaadfd"
     },
     "skills/process-phase/references/standing-rules.md": "83b979d30c05d2bb6eebbd790fa331fcada930bc5150ff3d62fd237eb3bb03c9",
-    "skills/process-phase/references/trials.md": "c1493eb9b92b75e059243dbce7d61108ccfea9daea39cf85aefafd35d027ce87",
+    "skills/process-phase/references/trials.md": "c9e0ce9360e6617175b8f0af26f8b7b2f18e76f0e71403efc6052771b5cec215",
     "skills/process-phase/references/verification-selection.md": "140a298778c977a90262e86e97833356994a32d3855357dfe700a4bc7e5e6ca6",
     "skills/process-phase/references/verify.md": {
       "dvtp": "3aba2e039daa8039ca75ac01635f7c0583b05a428e87bb2ae410fdcb24c53b39",
@@ -479,7 +479,7 @@
     "skills/process-phase/templates/DEFERRED.md": "961b7fe97943eaffbcb23adeffe9b7ca9df6c158216a349bdc673fe712882010",
     "skills/process-phase/templates/DISCUSSION-LOG.md": "da60454eecf5144fe95e7bcf89930502d602a9bf266efcb0c9e827054fbdaa53",
     "skills/process-phase/templates/PLAN.md": "dd840bb77041c55ce968db9eaa3ce49ea8538947eedc201f6d907d58ec0be6b0",
-    "skills/process-phase/templates/PROVE.md": "707f337bfea44800c0ddc68fbfafc924618db402d7687b1201992f9071d8cbd7",
+    "skills/process-phase/templates/PROVE.md": "ecec6cf3f97a2b7e01a0f83646a6cfe10309f40b04608db12ac5ed3387407f2c",
     "skills/process-phase/templates/RESEARCH.md": "ba2762023a953850979c5ebb45b7dc23386bfb19e3c779c684c77d8cfc38966f",
     "skills/process-phase/templates/SUMMARY.md": "b4b3b0c63b1014d0a1b4787cb9120277a5bb71abe3c785d3f5be2dc18badb6d3",
     "skills/process-phase/templates/TESTS.md": "f13d5a436a3ba3f1bfcd508426d5ad12c4e07b819e5fb77b55ea58de20c472c5",
@@ -504,7 +504,7 @@
     "skills/process-roadmap-phase/agents/openai.yaml": "a1499d95abd8447558c535fe5554adcc3c9b988a0a39264a6283d430effe1e94",
     "skills/process-roadmap-phase/references/artifact-formats.md": "ec3d175a1cfd7b9e839045a09af061329e06ed27ec54b6fd0f11c913acd37b20",
     "skills/process-roadmap-phase/references/close.md": "fc778b2eb0e35ebfe91b39c4cb544010f0f974083796352b6bb2f6ab58e2ccd0",
-    "skills/process-roadmap-phase/references/discuss.md": "9a1a1255f478d7489b8c9e4df7d7cdc1265a0648b8e67f5b5b70275771e7c9f6",
+    "skills/process-roadmap-phase/references/discuss.md": "286b1085c0c4fa721b6abee30dc6976869e6ec918accf69c48a9ace5ae1fb0db",
     "skills/process-roadmap-phase/references/gates.md": "08db12d8bf58d9008f490790e2b431a9e27679c732ecd8fbc88e099df368a5fc",
     "skills/process-roadmap-phase/references/implement.md": {
       "dvtp": "76ed932c3598de1f3828f2be0f73b3155d9822e98730480fc9244d3249162af2",
@@ -519,7 +519,7 @@
       "dvtp": "a42eb39aa6e84657b1c328ffe6f8cd3645a7a076798d45334c8eb4ff20c7b855",
       "dvtm": "ed9494aafedae941f321a4c7b49136e5ae09e15ac0d8f09fecc297c65baaadfd"
     },
-    "skills/process-roadmap-phase/references/trials.md": "c1493eb9b92b75e059243dbce7d61108ccfea9daea39cf85aefafd35d027ce87",
+    "skills/process-roadmap-phase/references/trials.md": "c9e0ce9360e6617175b8f0af26f8b7b2f18e76f0e71403efc6052771b5cec215",
     "skills/process-roadmap-phase/references/verify.md": {
       "dvtp": "3aba2e039daa8039ca75ac01635f7c0583b05a428e87bb2ae410fdcb24c53b39",
       "dvtm": "88f7106a04d91cfa212854417a228151081c02b4e7b5da537005664d7484359b"
@@ -530,7 +530,7 @@
     "skills/process-roadmap-phase/templates/DEFERRED.md": "961b7fe97943eaffbcb23adeffe9b7ca9df6c158216a349bdc673fe712882010",
     "skills/process-roadmap-phase/templates/DISCUSSION-LOG.md": "da60454eecf5144fe95e7bcf89930502d602a9bf266efcb0c9e827054fbdaa53",
     "skills/process-roadmap-phase/templates/PLAN.md": "dd840bb77041c55ce968db9eaa3ce49ea8538947eedc201f6d907d58ec0be6b0",
-    "skills/process-roadmap-phase/templates/PROVE.md": "707f337bfea44800c0ddc68fbfafc924618db402d7687b1201992f9071d8cbd7",
+    "skills/process-roadmap-phase/templates/PROVE.md": "ecec6cf3f97a2b7e01a0f83646a6cfe10309f40b04608db12ac5ed3387407f2c",
     "skills/process-roadmap-phase/templates/RESEARCH.md": "ba2762023a953850979c5ebb45b7dc23386bfb19e3c779c684c77d8cfc38966f",
     "skills/process-roadmap-phase/templates/SUMMARY.md": "b4b3b0c63b1014d0a1b4787cb9120277a5bb71abe3c785d3f5be2dc18badb6d3",
     "skills/process-roadmap-phase/templates/TESTS.md": "f13d5a436a3ba3f1bfcd508426d5ad12c4e07b819e5fb77b55ea58de20c472c5",
@@ -674,7 +674,8 @@
             2,
             ["partial", [], null, null, null, []]
           ]
-        }
+        },
+        ["prove"]
       ],
       [
         "UNKNOWN_PHASE",
@@ -695,7 +696,8 @@
             "WORKFLOW",
             "WORKFLOW"
           ]
-        }
+        },
+        ["Claim controls: EXP-001-trial G1 needs both allow and deny controls"]
       ]
     ],
     "milestone_state": [
diff --git a/tests/test_phase_trials.py b/tests/test_phase_trials.py
index e3c994aa..735eb0ab 100644
--- a/tests/test_phase_trials.py
+++ b/tests/test_phase_trials.py
@@ -1,4 +1,5 @@
 """Public phase commands for registered analysis experiments and legacy prove records."""
+import hashlib
 import json
 import os
 from pathlib import Path
@@ -339,3 +340,204 @@ def test_blank_explicit_native_result_uses_the_answer(project):
     conclusions(home / trial)
     run("trial", "--close", trial, "--phase", "04", "--result", " \n ")
     assert json.loads((home / "trials.jsonl").read_text())["close"]["result"] == "Q1: answered"
+
+
+def claim_fixture(project, case):
+    repo, run = project
+    phase = repo / ".planning/phases/04-local"
+    context = phase / "04-CONTEXT.md"
+    plain = case != "native"
+    trial = register(run, plain=plain)
+    folder = repo / "trials/04" / trial
+    if not plain:
+        conclusions(folder)
+    if case != "open":
+        run("trial", "--phase", "04", "--close", trial, "--result", "measured",
+            "--disposition", "dropped" if case == "dropped" else "kept", plain=plain)
+    log = folder.parent / "trials.jsonl"
+    if case in ("foreign", "stale close"):
+        row = json.loads(log.read_text())
+        if case == "foreign":
+            row["phase"] = "05"
+        else:
+            row["close"]["result"] = "changed"
+        log.write_text(json.dumps(row) + "\n")
+    mode = "optional" if case == "mode" else "required"
+    home = "" if case == "no home" else "trial_home: trials/04\n"
+    verdict = "Pivot: replacement measured" if case == "pivot" else "Go"
+    goals = "| Goal id | Verdict |\n|---|---|\n| G1 | " + verdict + " |\n"
+    if case == "shared":
+        goals += "| G2 | Go |\n"
+    if case == "mixed":
+        goals += "| G2 | Kill |\n"
+        (folder / "failed.txt").write_text("G2 failed, no renewals\n")
+    if case == "missing verdict":
+        goals = goals.replace("Go |", " |")
+    context.write_text(f"---\n{home}claim_controls: {mode}\n---\n## Goals and targets\n" + goals)
+    method(repo, trial, version=case != "legacy")
+    proof = phase / "04-EVIDENCE/prove.md"
+    methods = proof.read_text()
+    row = methods.splitlines()[-1]
+    if case == "missing verdict":
+        methods = methods.removesuffix(row + "\n")
+    if case == "second method table":
+        methods += methods[methods.index("### Method record"):]
+    if case in ("shared", "duplicate method"):
+        methods += (row.replace("G1", "G2") if case == "shared" else row) + "\n"
+    if case == "outside evidence":
+        methods = methods.replace("trials/04", ".planning")
+    if case == "mixed":
+        methods += "\n## 6. Deferrals\n| Deferred item | Reason | Destination |\n|---|---|---|\n| G2 | failed.txt | todo |\n"
+
+    def save(name, obj):
+        raw = json.dumps(obj).encode()
+        if name == "controls":
+            if case == "duplicate key":
+                raw = b'{"version":1,' + raw[1:]
+            elif case == "encoding":
+                raw += b"\xff"
+            elif case == "malformed":
+                raw = raw[:-1]
+        (folder / (name + ".json")).write_bytes(raw)
+        return hashlib.sha256(raw).hexdigest()
+
+    claims, inputs, expected = [], {}, {}
+    for goal in (["G1", "G2"] if case == "shared" else ["G1"]):
+        good, bad = goal + "-active", goal + "-inactive"
+        inputs.update({good: "eligible patron", bad: "inactive patron"})
+        expected.update({good: "allow", bad: "deny"})
+        if case == "one side":
+            expected[bad] = "allow"
+        controls = [{"id": good, "observed": "allow"}, {"id": bad, "observed": expected[bad]}]
+        claims.append(dict(goal=goal, hypothesis="Only active patrons borrow", scope="One copy",
+                           falsifier="Inactive patron borrows", limits="No renewals", controls=controls))
+    if case == "unpaired":
+        del inputs[bad]
+    if case == "blank input":
+        inputs[good] = " "
+    report = dict(version=1, trial=trial, inputs_sha256=save("inputs", inputs),
+                  expectations_sha256=save("expectations", expected), claims=claims)
+    if case == "empty":
+        controls.clear()
+    elif case == "repeat":
+        controls.append(controls[0])
+    elif case == "blank":
+        claims[0]["limits"] = " "
+    elif case == "enum":
+        controls[0]["observed"] = "yes"
+    elif case == "wrong allow":
+        controls[1]["observed"] = "allow"
+    elif case in ("wrong deny", "unknown"):
+        controls[0]["observed"] = "deny" if case == "wrong deny" else "unknown"
+    elif case == "field":
+        report["extra"] = True
+    elif case == "version":
+        report["version"] = True
+    elif case == "trial":
+        report["trial"] = "EXP-099-trial"
+    elif case == "missing goal":
+        claims.clear()
+    elif case == "extra goal":
+        claims.append(dict(claims[0], goal="G3"))
+    digest = save("controls", report)
+    heading = "### Claim controls\n"
+    binding = f"| G1 | {trial} | {digest} |\n"
+    section = "## 4. Validated oracle cases\n" + heading + "| Goal | Trial id | SHA256 |\n|---|---|---|\n" + binding
+    if case == "missing verdict":
+        section = section.removesuffix(binding)
+    if case == "shared":
+        section += binding.replace("G1", "G2")
+    elif case == "duplicate binding":
+        section += binding
+    elif case == "duplicate heading":
+        section += heading
+    elif case == "invalid digest":
+        section = section.replace(digest, digest.upper())
+    elif case == "wrong section":
+        section = section.replace("4.", "3.")
+    elif case == "missing table":
+        section = ""
+    proof.write_text(methods.replace("### Method record", section + "\n## 5. Contract\n### Method record", 1))
+    if case in ("controls", "inputs", "expectations"):
+        with (folder / (case + ".json")).open("ab") as stream:
+            stream.write(b"\n")
+    if case in ("missing", "directory", "symlink"):
+        path = folder / "controls.json"
+        path.rename(repo / "outside")
+        if case == "directory":
+            path.mkdir()
+        if case == "symlink":
+            path.symlink_to(repo / "outside")
+    if case == "linked folder":
+        folder.rename(repo / "outside")
+        folder.symlink_to(repo / "outside")
+    return folder
+
+
+@pytest.mark.parametrize("case", ["plain", "pivot", "shared", "mixed",
+                                  pytest.param("native", marks=pytest.mark.skipif(not GND, reason="requires GND"))])
+def test_claim_controls_replay(project, case):
+    folder = claim_fixture(project, case)
+    run = project[1]
+    result = run("check", "--prove", "04", plain=case != "native")
+    assert run("check", "--prove", "04", plain=case != "native") == result
+    if case == "mixed":
+        assert (folder / "failed.txt").read_text() == "G2 failed, no renewals\n"
+
+
+@pytest.mark.parametrize("case", [
+    "one side", "empty", "repeat", "blank", "enum", "field", "version", "malformed",
+    "duplicate key", "encoding", "wrong allow", "wrong deny", "unknown", "duplicate heading",
+    "missing verdict", "second method table", "wrong section", "missing table", "invalid digest", "unpaired", "blank input", "inputs",
+    "expectations", "controls", "missing goal", "extra goal", "duplicate method", "duplicate binding",
+    "trial", "missing", "directory", "symlink", "linked folder", "outside evidence", "open",
+    "dropped", "foreign", "mode", "legacy", "no home", "stale close",
+])
+def test_claim_controls_refuse(project, case):
+    folder = claim_fixture(project, case)
+    response = project[1]("check", "--prove", "04", plain=True, code=1)
+    assert response["error"]["code"] == "CHECK_FAILED"
+    result = json.dumps(response)
+    assert "eligible patron" not in result
+    if case in ("wrong allow", "wrong deny", "unknown"):
+        assert folder.name in result and ("G1-inactive" if case == "wrong allow" else "G1-active") in result
+        assert ("inconclusive" if case == "unknown" else "mismatch") in result
+
+
+@pytest.mark.parametrize("client", ["codex", "claude"])
+def test_claim_controls_synced(project, client, monkeypatch):
+    from test_sync import mixed_example
+
+    repo, run = project
+    skills = mixed_example(repo, "phase", client)
+    monkeypatch.setattr(sys.modules[__name__], "TOOL", skills / "process-phase/scripts/phase_tool.py")
+    folder = claim_fixture(project, "plain")
+    run("check", "--prove", "04", plain=True)
+    (folder / "inputs.json").unlink()
+    refused = run("check", "--prove", "04", plain=True, code=1)
+    assert "invalid claim files" in json.dumps(refused)
+
+
+@pytest.mark.parametrize("fragment,where,code", [
+    ("~~~sh\n# replay\n~~~", "before", 0),
+    ("````sh\n```\n# replay\n````", "inside", 0),
+    ("<!-- draft\n### Claim controls\n### Method record\n-->", "before", 0),
+    ("<!--\n{table}\n-->", "replace", 1),
+    ("~~~md\n{table}\n~~~", "replace", 1),
+])
+def test_claim_controls_markdown(project, fragment, where, code):
+    repo, run = project
+    claim_fixture(project, "plain")
+    proof = repo / ".planning/phases/04-local/04-EVIDENCE/prove.md"
+    start, heading, tail = proof.read_text().partition("### Claim controls\n")
+    table, rest = tail.split("\n## 5.", 1)
+    if where == "replace":
+        table = fragment.format(table=table)
+    elif where == "before":
+        start += fragment + "\n"
+    else:
+        heading += fragment + "\n"
+    proof.write_text(start + heading + table + "\n## 5." + rest)
+    response = run("check", "--prove", "04", plain=True, code=code)
+    if code:
+        assert "Claim controls" in json.dumps(response["data"]["issues"])
diff --git a/tests/test_plugin_parity.py b/tests/test_plugin_parity.py
index 1ccb86b0..00e6c6e3 100644
--- a/tests/test_plugin_parity.py
+++ b/tests/test_plugin_parity.py
@@ -668,3 +668,16 @@ def advance(route, selection, supervisor):
 """)
     done = run_installed_probe(repo, side, path, "usage_controller", expected)
     assert done.returncode == 1 and path in done.stderr, (done.stdout, done.stderr)
+
+
+@pytest.mark.parametrize("provider", SIDES)
+def test_parity_claim_controls(repo, provider):
+    script = repo / "skills/phase/process-phase/scripts/phase_tool.py"
+    dispatch = "def check_prove(pl: Planning, nn: str, notes=None) -> list:"
+    original = script.read_text()
+    assert original.count(dispatch) == 1
+    script.write_text(original.replace(dispatch, dispatch + "\n    return []"))
+    rebuild(repo)
+    done = run_probe(repo, "phase_tool", provider)
+    assert done.returncode == 1 and "phase_tool.py: claim controls:" in done.stderr, done.stderr
+    assert "expected exit 1" in done.stderr and "got 0" in done.stderr

## The change under review

The work from `78ec64ecf9219ebcd595effda5b2dc994d9d4c26` to the working tree at `0a316d6c48dd`. Its diff is `.planning/milestones/prove-experiments/notes/reviews/phase-1-r2/diff.patch`.

## What to read

Paths are relative to the repository root, the directory you start in. Before you rely
on a file, check its SHA-256 (`shasum -a 256 <path>`); if one differs, say so first in
your answer: you are not reading the bytes this brief names.

| File | SHA-256 |
|---|---|
| `.planning/milestones/prove-experiments/notes/reviews/phase-1-r2/diff.patch` | `a7a55ce56eaf2dbfff63b2e6adcf81f8defad2fddfb0fb5db882b64e1b3eba6c` |
| `.devtools/components/COMPONENTS.md` | `f45ac82236738faa145f4a46b3c177ecb87076fee8253d548afd02eb76675ac4` |
| `.devtools/components/modules/_root.md` | `dfde7ca47334370d849ac8a1f3f3ad6ff1caf98f2328ac5661b7f313e9f25025` |
| `.devtools/components/modules/skills.md` | `74b263de1380a8d27c1efe70357f4ff9acb34c775c3cc9168fb9038253f44839` |
| `.planning/milestones/prove-experiments/evidence/phase-1/verification.json` | `b2ca44aaf121667e3eeb1ad7e851b293b21450a20d3134877dd128dcd1e5eaeb` |
| `.planning/milestones/prove-experiments/notes/phase-1-progress.json` | `2b48a4cb80f5eaf78b1b1e87f3c4e180f21fa6452203b2f9684feebd1789f7c9` |
| `.planning/milestones/prove-experiments/notes/reviews/phase-1-r1/BRIEF.md` | `559358d7a05e422b23539068810c295ffe537973809bb4a261f683aec67eb4e3` |
| `.planning/milestones/prove-experiments/notes/reviews/phase-1-r1/FINDINGS.md` | `c0a8af57cdf0322203efa8392fb67f4a7732ee36c5c2d163ee542f27bba80508` |
| `.planning/milestones/prove-experiments/notes/reviews/phase-1-r1/brief.json` | `0808e7541018d61b23833dc89f77c0d2aa3d970779c396db2bfb710423b0c728` |
| `.planning/milestones/prove-experiments/notes/reviews/phase-1-r1/diff.patch` | `89d5647ac7549db1e65abc895d0425d05a1961fa8d9c6c86a79bcf61f9ee4308` |
| `.planning/milestones/prove-experiments/notes/reviews/phase-1-r1/review.md` | `960a0d1126e77c7c6d6d58a12abb3146af292fff0519d563c3e80a2322459f62` |
| `.planning/milestones/prove-experiments/notes/reviews/phase-1-r1/run.json` | `4b0833579a402dabf3be8c01bd6f2a34ca2545f3b1fffee706eb608c466eddac` |
| `devtools/PLUGIN_VERSION` | `13b377964e3a32083a6f53e6c4a9c0e4d81594f31035faed41aba7c4cb340e0f` |
| `devtools/ci_local.sh` | `b03c6681ed0fea292504d8d44540e070f55b7491e3275d284f0cd63ebaa41311` |
| `devtools/plugin_parity.py` | `56b84177031c664a57475291734030288c3857784334248900f876a113b23e27` |
| `devtools/release_plugins.py` | `49f390070fca1919e93136b332ab83889299214903e526a430f74741ed67f4b4` |
| `docs/phase.html` | `05f50f660faf4376254ba87bf6fcc138daafb3a90d1f64548a44dee80eab2b7f` |
| `plugins/dvtm/.claude-plugin/plugin.json` | `41191af5aa20e15ee1d71ef6747b335c72f85d8df19a5a0c060047524dd6a3a3` |
| `plugins/dvtm/skills/commit-checks/references/phase_tool.sha256` | `3e4821fc3d2b9a268360d0785bf78f8a358b26e0a04c0c720bfaabed8a233bdd` |
| `plugins/dvtm/skills/process-phase/references/discuss.md` | `286b1085c0c4fa721b6abee30dc6976869e6ec918accf69c48a9ace5ae1fb0db` |
| `plugins/dvtm/skills/process-phase/references/trials.md` | `c9e0ce9360e6617175b8f0af26f8b7b2f18e76f0e71403efc6052771b5cec215` |
| `plugins/dvtm/skills/process-phase/scripts/phase_tool.py` | `ef946a2ec06fd43710425539fedea8fcc1eab719f9428e9e5c41d11e107da0a0` |
| `plugins/dvtm/skills/process-phase/templates/PROVE.md` | `ecec6cf3f97a2b7e01a0f83646a6cfe10309f40b04608db12ac5ed3387407f2c` |
| `plugins/dvtm/skills/process-roadmap-phase/references/discuss.md` | `286b1085c0c4fa721b6abee30dc6976869e6ec918accf69c48a9ace5ae1fb0db` |
| `plugins/dvtm/skills/process-roadmap-phase/references/trials.md` | `c9e0ce9360e6617175b8f0af26f8b7b2f18e76f0e71403efc6052771b5cec215` |
| `plugins/dvtm/skills/process-roadmap-phase/scripts/phase_tool.py` | `ef946a2ec06fd43710425539fedea8fcc1eab719f9428e9e5c41d11e107da0a0` |
| `plugins/dvtm/skills/process-roadmap-phase/templates/PROVE.md` | `ecec6cf3f97a2b7e01a0f83646a6cfe10309f40b04608db12ac5ed3387407f2c` |
| `plugins/dvtp/.claude-plugin/plugin.json` | `91ff9c5a1e86c4d09078edec4716c31a29a471cce5319d7ae8780a0d255adf33` |
| `plugins/dvtp/skills/commit-checks/references/phase_tool.sha256` | `3e4821fc3d2b9a268360d0785bf78f8a358b26e0a04c0c720bfaabed8a233bdd` |
| `plugins/dvtp/skills/process-phase/references/discuss.md` | `286b1085c0c4fa721b6abee30dc6976869e6ec918accf69c48a9ace5ae1fb0db` |
| `plugins/dvtp/skills/process-phase/references/trials.md` | `c9e0ce9360e6617175b8f0af26f8b7b2f18e76f0e71403efc6052771b5cec215` |
| `plugins/dvtp/skills/process-phase/scripts/phase_tool.py` | `ef946a2ec06fd43710425539fedea8fcc1eab719f9428e9e5c41d11e107da0a0` |
| `plugins/dvtp/skills/process-phase/templates/PROVE.md` | `ecec6cf3f97a2b7e01a0f83646a6cfe10309f40b04608db12ac5ed3387407f2c` |
| `plugins/dvtp/skills/process-roadmap-phase/references/discuss.md` | `286b1085c0c4fa721b6abee30dc6976869e6ec918accf69c48a9ace5ae1fb0db` |
| `plugins/dvtp/skills/process-roadmap-phase/references/trials.md` | `c9e0ce9360e6617175b8f0af26f8b7b2f18e76f0e71403efc6052771b5cec215` |
| `plugins/dvtp/skills/process-roadmap-phase/scripts/phase_tool.py` | `ef946a2ec06fd43710425539fedea8fcc1eab719f9428e9e5c41d11e107da0a0` |
| `plugins/dvtp/skills/process-roadmap-phase/templates/PROVE.md` | `ecec6cf3f97a2b7e01a0f83646a6cfe10309f40b04608db12ac5ed3387407f2c` |
| `skills/phase/process-phase/references/discuss.md` | `960eff6f87ad052fbdf2518c95821ad81d6c6447e3b980cacb9d1a64ea40e0e9` |
| `skills/phase/process-phase/references/trials.md` | `f5f4650054feadcfb277ecf20520b00987b61e12a6bebeed32f66ae42c7c98d7` |
| `skills/phase/process-phase/scripts/phase_tool.py` | `ef946a2ec06fd43710425539fedea8fcc1eab719f9428e9e5c41d11e107da0a0` |
| `skills/phase/process-phase/templates/PROVE.md` | `ecec6cf3f97a2b7e01a0f83646a6cfe10309f40b04608db12ac5ed3387407f2c` |
| `tests/fixtures/plugin-parity/cells.json` | `f35d202f65bb0f402c33adae0beabfde66cda2450b4d486ee0798b25d2236233` |
| `tests/test_phase_trials.py` | `f5cf13043f96042d6609c103a543eba9617bdaca9b9eb610174eb0ceca8e3252` |
| `tests/test_plugin_parity.py` | `fad024b2e90a0dc5d3bb6ee9966369b2eed73a7da6e8e48574a0d5c1ac8d0d3c` |
| `.planning/milestones/prove-experiments/notes/phase-1-spec.md` | `0ae642001d80d6b3de43e38d34ec1b22d022752481840cf9d142446a9be91173` |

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
