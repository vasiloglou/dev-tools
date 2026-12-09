Adversarial Phase 3 review for dev-tools ontology lookup. Inspect the public diff for deterministic ranking, reviewed/declared provenance, stale input refusal, backward compatibility and reuse receipt eligibility. Identify reproducible issues by file and hunk. The candidate has only been exercised on public fixture inputs. No sealed benchmark was provided. Treat the evidence requirements as an acceptance target, not an observed claim. End with APPROVE or CHANGES_REQUESTED.

Phase spec SHA-256 5f28248f41b2f1416c0dff5c725b8bedf37a16ec605ba338ab6a2f73a4da0ae6
# Phase 3 retrieval and adjudication draft

This draft uses the canonical architecture ontology plan, amendment A1, the Phase 1 reserve receipt and the Phase 2 committed-tree reconciliation prototype. Phase 2 completion is the implementation prerequisite.

## Obligations and interface

- Accept the existing component search query. When a verified snapshot is configured and matches the requested view, expose candidates from active reviewed responsibilities and typed relations. Keep the existing query path available to callers that have no snapshot.
- Rank exact stable IDs and reviewed aliases ahead of term matches. De-duplicate component endpoints with deterministic ordering. Attach source locators and the exact assertion/ruling to each ontology hit. Show each endpoint's responsibility separately when reporting delegation.
- An ontology query with no supported match abstains. Stale mappings and unresolved inputs provide coverage diagnostics. Surface same-name ambiguity and retain ownership and relation as separate evidence. Any comparison with the existing endpoint projection follows the Phase 1 convention.
- Use the existing reuse decision receipt. Bind a consulted snapshot digest and referenced mapping IDs when the enhanced path is used. Verify that old receipts remain readable and that changing the snapshot invalidates only the corresponding enhanced evidence.
- Build vocabulary from the public catalogue and source-grounded reviewed assertions. Freeze the vocabulary and search implementation before the custodian runs the reserve queries. No sealed input is required to implement this draft.

## Verification

Test exact ID, alias, collision, ordered relation, unknown coverage, abstention, stale exclusion, deterministic tie behavior and old receipt reading on public development inputs. Verify retained evidence against the exact snapshot used by the query. Gate C requires the owner-approved frozen reserve and the separate blinded decision reader. Report ownership top one and top three, related endpoints and typed explanations, unsupported abstention, and paired decisions. The reserve baseline is 9/12 ownership top-three hits. Reaching the plan threshold requires at least 11/12 and retaining every baseline hit. Phase 4 depends on a Gate C result or the plan's express miss disposition.

## Reuse and design boundaries

Extend existing search and receipt entry points. Keep responsibility and component IDs stable and preserve the component index as authority on membership. Retain provenance, unknowns and the existing ruling boundary for semantic equivalence. Use focused script tests and rebuild/release if delivery changes. Keep shared behavior project-neutral, the public captures sourced from actual runs, Claude Code and Codex delivery in sync, and update the existing component documentation with user-visible changes.

## Delegated approval

2026-12-08, auto=true under the owner's milestone continuation and “go on” instruction. Phase 2 closed in aa22b23. Approved scope is a local optional ontology search path, compatible reuse receipts and a public fixture run before sealed evaluation. The default comparator retains its output and ranking. Existing review and custodian boundaries still apply. Include only catalogue declarations and current input-bound mapping/edge evidence. When no reviewed assertion matches, a labelled catalogue declaration can support discovery without being treated as a semantic equivalence ruling. The implementation and vocabulary are frozen before any reserve evaluation. Working public tests cover exact and descriptive queries, directional evidence, ordering, abstention, stale evidence and legacy receipts.

diff --git a/docs/components.html b/docs/components.html
index 1ad742f..e08f979 100644
--- a/docs/components.html
+++ b/docs/components.html
@@ -281,6 +281,9 @@ the main paths through the system are not described
 </div></section>
 
 <section><div class="wrap narrow">
+  <h2>Search a current ontology snapshot</h2>
+  <p>Pass <code>--ontology PATH</code> to <code>components search</code> to query a project-relative snapshot for the clean current Git view. The results distinguish reviewed assertions, catalogue declarations, and observed module relationships. The search abstains when it finds no supported candidate and reports paths with incomplete coverage. Add <code>--record</code> to bind the receipt to the snapshot digest and the reviewed mapping IDs it used.</p>
+
   <h2>A search receipt before a new module</h2>
   <p>The <a href="adopt.html">adoption examples</a> install a pre-commit hook that checks the staged tree. Assign each new module to its component in the same commit. The strict change check also flags new callers of deprecated or duplicate components and asks for a <code>reread:</code> response when a component’s code changes. A project still building its index can commit unrelated work with old modules left unassigned. The delivered PR job evaluates each commit against its parent, so a later correction leaves the original failure visible.</p>
   <p>A project can enable <code>require_search</code> to check for a recorded search and a reuse decision. In this scratch checkout the first staged change has neither. The second cites a search taken after <code>src/read.py</code> existed. The third cites a search taken before the file was added.</p>
diff --git a/skills/components/scripts/components_index.py b/skills/components/scripts/components_index.py
index d930af7..1adde7f 100644
--- a/skills/components/scripts/components_index.py
+++ b/skills/components/scripts/components_index.py
@@ -1516,6 +1516,16 @@ def validate_search_record(kind, identifier, row):
                 or not isinstance(h.get('id'), str) for h in hits) or not isinstance(row.get('time'), str)):
             raise SearchInputError(f'incomplete search receipt: {identifier}')
         record_strings(row, 'modules')
+        binding = row.get('ontology')
+        if binding is not None:
+            if (not isinstance(binding, dict) or not isinstance(binding.get('path'), str)
+                    or not isinstance(binding.get('sha256'), str)
+                    or not re.fullmatch(r'[0-9a-f]{64}', binding['sha256'])):
+                raise SearchInputError(f'invalid ontology binding: {identifier}')
+            path = Path(binding['path'])
+            if path.is_absolute() or '..' in path.parts or path == Path('.'):
+                raise SearchInputError(f'invalid ontology snapshot path: {identifier}')
+            record_strings(binding, 'mappings')
     else:
         reason = row.get('reason')
         if kind == 'overrides' and (not isinstance(reason, str) or not reason.strip()):
@@ -1607,7 +1617,12 @@ def search_facts(root, files, revision, docs=None, *, tree=None, baseline=False)
         observed_by_receipt[receipt] = observed
         if head not in ancestry:
             ancestry[head] = git(root, 'merge-base', head, revision, check=False).strip() == head
-        if ancestry[head]:
+        binding = row.get('ontology')
+        current = True
+        if binding:
+            raw = view_file(root, tree, binding['path'])
+            current = raw is not None and hashlib.sha256(raw).hexdigest() == binding['sha256']
+        if ancestry[head] and current:
             eligible.add(receipt)
             add('eligible', receipt=receipt)
         for path in sorted(observed):
@@ -1808,12 +1823,14 @@ def check_search_brief(root, args):
     return 0
 
 
-def record_search(root: Path, query: str, hits: list[dict]) -> str:
+def record_search(root: Path, query: str, hits: list[dict], ontology=None) -> str:
     """Publish a complete receipt under an independent id for each explicit search."""
     receipt = {'query': query,
                'time': datetime.datetime.now(datetime.timezone.utc).isoformat(),
                'head': git(root, 'rev-parse', '--verify', 'HEAD').strip(),
                'modules': sorted(counted_modules(root)), 'hits': hits}
+    if ontology is not None:
+        receipt['ontology'] = ontology
     return write_record(root, 'receipts', receipt)
 
 
@@ -1876,6 +1893,89 @@ def search(root: Path, query: str, limit: int | None = 5, *,
     return [h for _, h in ranked[:None if limit is None else max(0, limit)]]
 
 
+def ontology_search(root: Path, path: str, query: str, entries: list[dict], limit: int):
+    """Rank current reviewed assertions and catalogue declarations with source provenance."""
+    raw = view_file(root, None, path)
+    if raw is None:
+        raise SearchInputError("ontology snapshot must be a regular project-relative file")
+    data = search_json(path, raw)
+    revision = git(root, 'rev-parse', '--verify', 'HEAD').strip()
+    tree = git(root, 'rev-parse', '--verify', 'HEAD^{tree}').strip()
+    if (not isinstance(data, dict) or data.get('format') != 'devtools-ontology/1'
+            or data.get('revision') != revision or data.get('tree') != tree
+            or git(root, 'status', '--porcelain', '--untracked-files=no')):
+        raise SearchInputError("ontology snapshot does not match the clean current Git view")
+
+    available = {entry['id']: entry for entry in entries if not subsystem(entry) and not is_retired(entry)}
+    words = tokens(query) - {'which', 'what', 'who', 'where', 'how', 'do', 'can', 'should', 'component'}
+    ranked = {}
+    def offer(component, label, text, authority, summary, mapping=None):
+        if component not in available or not words:
+            return
+        label_terms = tokens(label)
+        overlap = words & tokens(text)
+        exact = bool(label_terms) and label_terms <= words
+        if not exact and (len(overlap) < 2 or len(overlap) * 2 < len(words)):
+            return
+        score = (int(exact), authority, len(overlap), -len(label_terms))
+        hit = {'kind': 'component', 'id': component, 'summary': summary,
+               'matched': sorted(overlap), 'mapping': mapping}
+        if component not in ranked or score > ranked[component][0]:
+            ranked[component] = (score, hit)
+
+    for component, entry in available.items():
+        for label in (component, *values(entry, 'verbs')):
+            offer(component, label, f'{label} {entry.get("does", "")}', 0,
+                  f'catalogue declaration [{BASE}COMPONENTS.md, {component}]: {entry.get("does", "")}')
+    try:
+        rows = data['mappings']
+        inventory = data['inventory']
+        if not isinstance(rows, dict) or not isinstance(inventory, dict):
+            raise ValueError("expected mapping and census objects")
+        unknown = sum(row['disposition'] in ('unresolved', 'unsupported') for row in inventory.values())
+        stale = sum(row['state'] == 'stale' for row in rows.values())
+        for identifier, row in sorted(rows.items()):
+            if row['state'] != 'active':
+                continue
+            mapping = row['mapping']
+            locations = ', '.join(f'{shown(loc["path"])}:{loc["start"]}-{loc["end"]}'
+                                  for loc in mapping['evidence'])
+            relation = mapping['relation']
+            names = mapping['components']
+            subject = names[0]
+            target = f' -> {names[1]}' if relation == 'delegates' else ''
+            summary = (f'{relation} {subject}{target}: {mapping["assertion"]} '
+                       f'[{locations}; ruling {mapping["ruling"]}]')
+            label = mapping['responsibility']
+            offer_text = f'{label} {mapping["assertion"]} {" ".join(names)}'
+            for component in names:
+                offer(component, label, offer_text, 1, summary, identifier)
+    except (AttributeError, IndexError, KeyError, TypeError, ValueError) as exc:
+        raise SearchInputError(f'invalid ontology snapshot: {exc}') from exc
+
+    ordered = sorted(ranked.values(), key=lambda item: (
+        *(-value for value in item[0]), item[1]['id'],
+    ))[:max(0, limit)]
+    hits = [hit for _, hit in ordered]
+    selected = {hit['id'] for hit in hits}
+    relations = []
+    try:
+        observed = data['structure']['evidence']
+        for key, label, field in (('component_uses', 'imports', 'imports'), ('component_runs', 'loads', 'loads')):
+            for edge in observed.get(key, []):
+                caller, callee = edge['caller'], edge['callee']
+                if caller in selected and callee in selected and edge[field]:
+                    sources = json.dumps(edge[field], ensure_ascii=True)
+                    relations.append(f'observed {label}: {caller} -> {callee} [{sources}]')
+    except (AttributeError, KeyError, TypeError) as exc:
+        raise SearchInputError(f'invalid ontology structural evidence: {exc}') from exc
+    binding = {'path': Path(path).as_posix(), 'sha256': hashlib.sha256(raw).hexdigest(),
+               'mappings': sorted({hit['mapping'] for hit in hits if hit['mapping']})}
+    return hits, binding, sorted(set(relations)), (
+        f'ontology coverage: {unknown} unsupported or unresolved paths, {stale} stale mappings'
+    )
+
+
 def coverage_line(root: Path, entries: list[dict]) -> str:
     unassigned, total = coverage(root, entries)
     _, versions = recorded_external(root)
@@ -2919,6 +3019,7 @@ def main(argv: list[str] | None = None) -> int:
     find.add_argument('--record', action='store_true', help='write a search receipt under the index')
     find.add_argument('--limit', type=int, default=5)
     find.add_argument('--explain', action='store_true', help='show the query words each hit matched')
+    find.add_argument('--ontology', metavar='PATH', help='query an explicit current ontology snapshot')
     find.add_argument('--no-cache', action='store_true', help='the same as --no-cache before the command')
     decide = commands.add_parser('decision', help='record a reuse decision for named files')
     decide.add_argument('--file', action='append', required=True)
@@ -3012,6 +3113,22 @@ def main(argv: list[str] | None = None) -> int:
         if args.command == 'brief':
             return check_search_brief(args.root, args)
         if args.command == 'search':
+            if args.ontology is not None:
+                query = ' '.join(args.words)
+                entries = read_components(args.root)
+                hits, binding, relations, coverage = ontology_search(args.root, args.ontology, query, entries, args.limit)
+                for hit in hits:
+                    reason = f' [{", ".join(hit["matched"])}]' if args.explain else ''
+                    print(f'component {hit["id"]}{reason}: {hit["summary"]}')
+                for relation in relations:
+                    print(relation)
+                if not hits:
+                    print('ontology abstains: no supported component matched')
+                print(coverage)
+                if args.record:
+                    displayed = [{'kind': hit['kind'], 'id': hit['id']} for hit in hits]
+                    print('receipt:', record_search(args.root, query, displayed, binding))
+                return 0
             hits = search(args.root, ' '.join(args.words), None, cache=not args.no_cache)
             displayed = []
             budget = 7000
diff --git a/tests/test_tools.py b/tests/test_tools.py
index 7cd5934..0d49b5a 100644
--- a/tests/test_tools.py
+++ b/tests/test_tools.py
@@ -5016,3 +5016,63 @@ def test_wave_replays_a_legacy_planning_rename_receipt(project):
     git("merge", "--ff-only", tip)
     code, successor = phase(project, "wave-start", "01", "2")
     assert code == 0, successor
+
+
+def test_ontology_search_receipt_and_stale_evidence(project):
+    index_settings(project, require_search=True)
+    catalogue = project / "docs/components/COMPONENTS.md"
+    catalogue.write_text(
+        "# Widget\n\n"
+        "### widget.scan\n- does: Enumerate source entries.\n- verbs: enumerate entries\n"
+        "- status: canonical\n- modules: src/widget/__init__.py\n\n"
+        "### widget.job\n- does: Create a queued render.\n- verbs: start render\n"
+        "- status: canonical\n- modules: src/widget/job.py\n"
+    )
+    source = project / "src/widget/job.py"
+    source.write_text("def queue_render():\n    pass\n")
+    commit(project)
+    head = git_in(project, "rev-parse", "HEAD")
+    tree = git_in(project, "rev-parse", "HEAD^{tree}")
+    file = project / "snapshot.json"
+    data = {
+        "format": "devtools-ontology/1", "revision": head, "tree": tree,
+        "inventory": {"support.rs": {"disposition": "unsupported"}},
+        "structure": {"evidence": {}},
+        "mappings": {"r1": {"state": "active", "mapping": {
+            "responsibility": "dispatch.inventory", "relation": "delegates",
+            "assertion": "Dispatch inventory enumeration to the scanner.",
+            "components": ["widget.job", "widget.scan"], "ruling": "review-1",
+            "evidence": [{"path": "src/widget/job.py", "start": 1, "end": 2}],
+        }}},
+    }
+    file.write_text(json.dumps(data))
+    result = run_index(project, "search", "--ontology", file.name, "--record", "dispatch inventory")
+    assert result.returncode == 0, result.stderr
+    assert "component widget.job" in result.stdout and "component widget.scan" in result.stdout
+    assert "delegates widget.job -> widget.scan" in result.stdout
+    assert "1 unsupported or unresolved paths" in result.stdout
+    enhanced = result.stdout.split("receipt: ")[-1].strip()
+    receipt_dir = project / "docs/components/receipts"
+    binding = json.loads((receipt_dir / f"{enhanced}.json").read_text())["ontology"]
+    assert binding["path"] == file.name and binding["mappings"] == ["r1"]
+
+    result = run_index(project, "search", "--record", "enumerate entries")
+    assert result.returncode == 0, result.stderr
+    legacy = result.stdout.split("receipt: ")[-1].strip()
+    assert "ontology" not in json.loads((receipt_dir / f"{legacy}.json").read_text())
+    before = run_index(project, "facts", "--search")
+    assert before.returncode == 0, before.stderr
+    eligible = json.loads(before.stdout)["comparisons"][0]["head"]["eligible"]
+    assert {"receipt": enhanced} in eligible and {"receipt": legacy} in eligible
+
+    data["mappings"]["r1"]["state"] = "stale"
+    file.write_text(json.dumps(data))
+    result = run_index(project, "search", "--ontology", file.name, "dispatch inventory")
+    assert result.returncode == 0, result.stderr
+    assert "ontology abstains" in result.stdout and "1 stale mappings" in result.stdout
+    after = run_index(project, "facts", "--search")
+    assert after.returncode == 0, after.stderr
+    assert json.loads(after.stdout)["comparisons"][0]["head"]["eligible"] == [{"receipt": legacy}]
+    source.write_text("def unrelated():\n    pass\n")
+    result = run_index(project, "search", "--ontology", file.name, "dispatch inventory")
+    assert result.returncode == 2 and "clean current Git view" in result.stderr
