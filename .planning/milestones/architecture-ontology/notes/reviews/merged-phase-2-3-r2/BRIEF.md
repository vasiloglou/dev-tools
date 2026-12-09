# Independent follow-up review of ontology repairs
Review the exact repair commit 44c9f9b673fd634f4f4eaf8e7d812c88f016bd2d against the previously reviewed public merge 11abff45b7b2be8e5ff886ac672278b2542102fe. This is an independent static follow-up, using only the supplied diff and notes. Previous blocking findings concerned enhanced receipt eligibility comparing the whole counted Python view, including unrelated files but excluding cited Rust evidence, and exact lookup rejecting valid builder outputs without optional structural evidence. A third defect turned explicitly withdrawn rows stale if later mapping input omitted them. Assess whether the changes fix those issues without regressing ordinary receipts, authored authority boundaries, ancestry, distinct lookup or snapshot history. Flag only concrete reproducible blockers, and separately state hardening and evidence gaps. Check any edge cases introduced by the fixes, especially digest checks, older valid records, staged/range selection and withdrawn state. State what executable checks you could not perform. Use exact file/function anchors and conclude READY or CHANGES_REQUESTED. Signed start admission and the original search ranking miss are outside scope.

The local repair suite reported 36 passed. Rebuilt plugin copies and strict component checks exited 0. Cumulative replay reported 9 obligations, 0 missing. Treat these as reported local evidence. No sealed fixtures, private results, credentials, or session logs appear in this packet.

## Exact scoped diff

diff --git a/docs/components.html b/docs/components.html
index 50b3a333..aa4d6b96 100644
--- a/docs/components.html
+++ b/docs/components.html
@@ -282,7 +282,7 @@ the main paths through the system are not described
 
 <section><div class="wrap narrow">
   <h2>Search a current ontology snapshot</h2>
-  <p>Pass <code>--ontology PATH</code> to <code>components search</code> to query a project-relative snapshot for the clean current Git view. Supply an exact responsibility ID, assertion ID, or component ID. Results show reviewed assertions and observed relationships with their source locations. The lookup abstains when the ID has no current reviewed assertion and counts unsupported or unresolved paths. Use ordinary component search for free-text discovery. Add <code>--record</code> to bind the receipt to the snapshot digest and the reviewed mapping IDs it used.</p>
+  <p>Pass <code>--ontology PATH</code> to <code>components search</code> to query a project-relative snapshot for the clean current Git view. Supply an exact responsibility ID, assertion ID, or component ID. Results show reviewed assertions and observed relationships with their source locations. The lookup abstains when the ID has no current reviewed assertion and counts unsupported or unresolved paths. Use ordinary component search for free-text discovery. Add <code>--record</code> to bind the receipt to the snapshot digest and the reviewed mapping IDs it used. A change to the cited source, catalogue or snapshot makes the receipt ineligible. Changes to unrelated source files preserve eligibility.</p>
 
   <h2>Verify ontology maintenance against the selected Git view</h2>
   <p>Run the repository's <code>devtools/ontology_snapshot.py</code> with <code>--staged --check-only</code> before committing an annotated source change. For the cumulative committed check, replace <code>--staged</code> with <code>--range-base BASE</code>, using the revision of the preceding verified snapshot. Supply the component exporter, selected source scope, previous snapshot, and repository-relative mappings, review artifacts, and consultation receipt. The verifier exports facts from an isolated checkout of the selected view. A source edit with stale evidence stops verification. A byte-identical Git-recognized move can carry forward its prior ruling when only the locator paths change. Projects using commit checks can add the same verification to their configured commands with <code>--hook-view --check-only</code>. The verifier selects the commit check&rsquo;s staged index or committed checkout.</p>
diff --git a/skills/components/scripts/components_index.py b/skills/components/scripts/components_index.py
index 1bea120f..fc86d227 100644
--- a/skills/components/scripts/components_index.py
+++ b/skills/components/scripts/components_index.py
@@ -1600,6 +1600,38 @@ def phase_register(root, tree):
     return name, set(re.findall(r'^\|\s*(DEC-\d{3})\s*\|', (register or b'').decode('utf-8'), re.M))
 
 
+def ontology_receipt_current(root, tree, head, catalogue, binding):
+    """Check the bound snapshot, catalogue and cited source in the selected view."""
+    try:
+        raw = view_file(root, tree, binding['path'])
+        if raw is None or hashlib.sha256(raw).hexdigest() != binding['sha256']:
+            return False
+        snapshot = search_json(binding['path'], raw)
+        if snapshot['format'] != 'devtools-ontology/1' or snapshot['revision'] != head:
+            return False
+        mappings = snapshot['mappings']
+        if not isinstance(mappings, dict):
+            return False
+        if view_file(root, tree, catalogue) != view_file(root, head, catalogue):
+            return False
+        source_digests = {}
+        for identifier in binding['mappings']:
+            row = mappings[identifier]
+            locators = row['mapping']['evidence']
+            if row['state'] != 'active' or not locators:
+                return False
+            for locator in locators:
+                name = locator['path']
+                if name not in source_digests:
+                    source = view_file(root, tree, name)
+                    source_digests[name] = hashlib.sha256(source).hexdigest() if source is not None else None
+                if source_digests[name] != locator['sha256']:
+                    return False
+    except (KeyError, TypeError, ValueError):
+        return False
+    return True
+
+
 def search_facts(root, files, revision, docs=None, *, tree=None, baseline=False):
     docs = BASE if docs is None else docs
     modules = sorted(path for path in files if path.endswith('.py'))
@@ -1611,12 +1643,6 @@ def search_facts(root, files, revision, docs=None, *, tree=None, baseline=False)
     observed_by_receipt = {}
     eligible = set()
     ancestry = {}
-    prior_sources = {}
-
-    def search_sources(view):
-        return {path: raw for path, raw in view.items()
-                if path.endswith('.py') or path == docs + 'COMPONENTS.md'}
-
     for receipt, row in search_records(files, 'receipts', docs, baseline=baseline):
         head = row['head']
         observed = set(row['modules'])
@@ -1624,17 +1650,8 @@ def search_facts(root, files, revision, docs=None, *, tree=None, baseline=False)
         if head not in ancestry:
             ancestry[head] = git(root, 'merge-base', head, revision, check=False).strip() == head
         binding = row.get('ontology')
-        current = True
-        if binding:
-            raw = view_file(root, tree, binding['path'])
-            current = raw is not None and hashlib.sha256(raw).hexdigest() == binding['sha256']
-            if current and ancestry[head]:
-                snapshot = search_json(binding['path'], raw)
-                if head not in prior_sources:
-                    prior_sources[head] = search_sources(search_inputs(root, head))
-                current = (isinstance(snapshot, dict) and snapshot.get('revision') == head
-                           and search_sources(files) == prior_sources[head])
-        if ancestry[head] and current:
+        if ancestry[head] and (
+                not binding or ontology_receipt_current(root, tree, head, docs + 'COMPONENTS.md', binding)):
             eligible.add(receipt)
             add('eligible', receipt=receipt)
         for path in sorted(observed):
@@ -1921,7 +1938,7 @@ def ontology_search(root: Path, path: str, query: str, entries: list[dict], limi
             or git(root, 'status', '--porcelain', '--untracked-files=no')):
         raise SearchInputError("ontology snapshot does not match the clean current Git view")
 
-    available = {entry['id']: entry for entry in entries if not subsystem(entry) and not is_retired(entry)}
+    listed = {entry['id']: entry for entry in entries if not subsystem(entry)}
     requested = query.strip().casefold()
     ranked = {}
     supported = {}
@@ -1969,8 +1986,11 @@ def ontology_search(root: Path, path: str, query: str, entries: list[dict], limi
             relation = mapping['relation']
             names = mapping['components']
             if ((relation, len(names)) not in {('owns', 1), ('delegates', 2)}
-                    or len(set(names)) != len(names) or any(name not in available for name in names)):
+                    or len(set(names)) != len(names) or any(name not in listed for name in names)):
                 raise ValueError("reviewed mapping has invalid component endpoints")
+            if any(is_retired(listed[name]) for name in names):
+                stale += 1
+                continue
             subject = names[0]
             target = f' -> {names[1]}' if relation == 'delegates' else ''
             summary = (f'{relation} {subject}{target}: {mapping["assertion"]} '
@@ -1994,7 +2014,7 @@ def ontology_search(root: Path, path: str, query: str, entries: list[dict], limi
                  for summary in supported.get(component, {}).values()
                  if summary != ranked[component][1]['summary']]
     try:
-        observed = data['structure']['evidence']
+        observed = data.get('structure', {}).get('evidence', {})
         for key, label, field in (('component_uses', 'imports', 'imports'), ('component_runs', 'loads', 'loads')):
             for edge in observed.get(key, []):
                 caller, callee = edge['caller'], edge['callee']
diff --git a/skills/components/scripts/ontology_snapshot.py b/skills/components/scripts/ontology_snapshot.py
index f2bb3e03..8fc2f8f5 100644
--- a/skills/components/scripts/ontology_snapshot.py
+++ b/skills/components/scripts/ontology_snapshot.py
@@ -85,6 +85,9 @@ def mapping_state(mapping: dict, components: set[str], inventory: dict,
     for field in ("id", "author", "reviewer", "ruling", "assertion", "responsibility", "review_sha256"):
         if not isinstance(mapping[field], str) or not mapping[field].strip():
             raise ValueError(f"mapping {field} must be a nonblank string")
+    for field in ("id", "responsibility"):
+        if mapping[field] != mapping[field].strip():
+            raise ValueError(f"mapping {field} must not have surrounding whitespace")
     if mapping["review_sha256"] not in reviews:
         raise ValueError("the referenced review artifact is missing or changed")
     if mapping.get("disposition", "accepted") not in ("accepted", "withdrawn"):
@@ -135,10 +138,13 @@ def snapshot(root: Path, facts_bytes: bytes, mappings: list, prefixes: list,
         raise ValueError("component facts must describe the selected HEAD revision")
 
     rows = facts["facts"]
-    components = {row["component"] for row in rows["component_is_listed"]}
+    listed = {row["component"] for row in rows["component_is_listed"]}
+    retired = {row["component"] for row in rows.get("component_has_status", [])
+               if row["status"] in {"deprecated", "duplicate-of"}}
+    components = listed - retired
     owners = {}
     for row in rows["component_has_module"]:
-        if row["component"] not in components:
+        if row["component"] not in listed:
             raise ValueError("component module fact has an unknown endpoint")
         owners.setdefault(row["path"], set()).add(row["component"])
     owners = {path: sorted(names) for path, names in owners.items()}
@@ -194,7 +200,7 @@ def snapshot(root: Path, facts_bytes: bytes, mappings: list, prefixes: list,
         accepted[identifier] = {"state": "withdrawn" if withdrawal else state, "mapping": mapping}
     for identifier, row in last.items():
         if identifier not in accepted:
-            accepted[identifier] = {"state": "stale", "mapping": row["mapping"]}
+            accepted[identifier] = row if row["state"] == "withdrawn" else {"state": "stale", "mapping": row["mapping"]}
         if accepted[identifier] != row:
             history[encode(row)] = row
     return {
diff --git a/tests/test_ontology_snapshot.py b/tests/test_ontology_snapshot.py
index 6def1522..4e69f533 100644
--- a/tests/test_ontology_snapshot.py
+++ b/tests/test_ontology_snapshot.py
@@ -2,6 +2,7 @@ import hashlib
 import json
 import shlex
 from pathlib import Path
+import runpy
 import subprocess
 import sys
 
@@ -58,6 +59,8 @@ def test_mutations_and_atomic_refusal(tmp_path):
     commit(["src/original.py"])
     mappings.write_text(json.dumps([mapping]))
     for invalid in ({**mapping, "id": 7}, {
+        **mapping, "responsibility": "original.operation ",
+    }, {
         **mapping,
         "evidence": [{"path": "src/opaque.rs", "start": 1, "end": 1,
                       "sha256": hashlib.sha256((src / "opaque.rs").read_bytes()).hexdigest()}],
@@ -75,6 +78,14 @@ def test_mutations_and_atomic_refusal(tmp_path):
     assert output.read_bytes() == initial_bytes
 
     original_facts = facts.read_bytes()
+    retired = json.loads(original_facts)
+    retired["facts"]["component_has_status"] = [{"component": "sample.owner", "status": "deprecated"}]
+    facts.write_text(json.dumps(retired))
+    run("--previous", str(output), "--require-current", code=2)
+    assert output.read_bytes() == initial_bytes
+    assert run("--previous", str(output))["mappings"]["m1"]["state"] == "stale"
+    output.write_bytes(initial_bytes)
+
     omitted = json.loads(original_facts)
     omitted["facts"]["component_has_module"] = []
     facts.write_text(json.dumps(omitted))
@@ -307,3 +318,23 @@ def test_staged_and_range_maintenance_use_only_the_selected_view(tmp_path):
     git(root, "add", mappings.name, "withdraw-review.json")
     assert json.loads(run(*withdraw_args))["view"] == "staged"
     assert updated.read_bytes() == (json.dumps(refreshed, sort_keys=True, ensure_ascii=True, indent=2) + "\n").encode()
+
+    # Input can omit a previously published withdrawal without making it stale.
+    module = runpy.run_path(str(CLI.parent.parent / "skills/components/scripts/ontology_snapshot.py"))
+    pre_commit.unlink()
+    git(root, "commit", "-qm", "record reviewed withdrawal")
+    current_facts = module["encode"]({**refreshed["structure"], "revision": git(root, "rev-parse", "HEAD")})
+    withdrawn = module["snapshot"](root, current_facts, [good, retained], ["src"], refreshed, {
+        good["review_sha256"]: (root / "withdraw-review.json").read_bytes(),
+        retained["review_sha256"]: (root / "keep-review.json").read_bytes(),
+    }, maintenance=True)
+    mappings.write_text(json.dumps([retained]))
+    git(root, "add", mappings.name)
+    git(root, "commit", "-qm", "prune recorded withdrawal")
+    current_facts = module["encode"]({**refreshed["structure"], "revision": git(root, "rev-parse", "HEAD")})
+    pruned = module["snapshot"](root, current_facts, [retained], ["src"], withdrawn, {
+        retained["review_sha256"]: (root / "keep-review.json").read_bytes(),
+    }, maintenance=True)
+    module["check_current"](pruned)
+    assert pruned["mappings"]["scan"] == withdrawn["mappings"]["scan"]
+    assert pruned["mappings"]["scan"]["state"] == "withdrawn"
diff --git a/tests/test_tools.py b/tests/test_tools.py
index ed09c200..385f0c44 100644
--- a/tests/test_tools.py
+++ b/tests/test_tools.py
@@ -5020,6 +5020,7 @@ def test_wave_replays_a_legacy_planning_rename_receipt(project):
 
 def test_ontology_search_receipt_and_stale_evidence(project):
     import hashlib
+    import runpy
 
     index_settings(project, require_search=True)
     catalogue = project / "docs/components/COMPONENTS.md"
@@ -5032,23 +5033,31 @@ def test_ontology_search_receipt_and_stale_evidence(project):
     )
     source = project / "src/widget/job.py"
     source.write_text("def queue_render():\n    pass\n")
+    scanner = project / "src/widget/scanner.rs"
+    scanner.write_text("fn scan() {}\n")
+    (project / "src/widget/support.rs").write_text("fn support() {}\n")
     commit(project)
     head = git_in(project, "rev-parse", "HEAD")
-    tree = git_in(project, "rev-parse", "HEAD^{tree}")
     file = project / "snapshot.json"
-    data = {
-        "format": "devtools-ontology/1", "revision": head, "tree": tree,
-        "inventory": {"support.rs": {"disposition": "unsupported"}},
-        "structure": {"evidence": {}},
-        "mappings": {"r1": {"state": "active", "mapping": {
-            "responsibility": "dispatch.inventory", "relation": "delegates",
-            "assertion": "Dispatch inventory enumeration to the scanner.",
-            "components": ["widget.job", "widget.scan"], "ruling": "review-1",
-            "author": "fixture author", "reviewer": "fixture reviewer", "review_sha256": "1" * 64,
-            "evidence": [{"path": "src/widget/job.py", "start": 1, "end": 2,
-                          "sha256": hashlib.sha256(source.read_bytes()).hexdigest()}],
-        }}},
+    facts = {"format": "devtools-facts/1", "revision": head, "facts": {
+        "component_is_listed": [{"component": "widget.job"}, {"component": "widget.scan"}],
+        "component_has_module": [{"component": "widget.job", "path": "src/widget/job.py"},
+                                 {"component": "widget.scan", "path": "src/widget/__init__.py"}],
+    }}
+    review = b"Synthetic review artifact for the public fixture."
+    review_sha = hashlib.sha256(review).hexdigest()
+    mapping = {
+        "id": "r1", "responsibility": "dispatch.inventory", "relation": "delegates",
+        "assertion": "Dispatch inventory enumeration to the scanner.",
+        "components": ["widget.job", "widget.scan"], "ruling": "review-1",
+        "author": "fixture author", "reviewer": "fixture reviewer", "review_sha256": review_sha,
+        "evidence": [{"path": path.relative_to(project).as_posix(), "start": 1, "end": 1,
+                      "sha256": hashlib.sha256(path.read_bytes()).hexdigest()} for path in (source, scanner)],
     }
+    build = runpy.run_path(str(ROOT / "skills/components/scripts/ontology_snapshot.py"))
+    data = build["snapshot"](project, json.dumps(facts).encode(), [mapping], ["src"], None,
+                             {review_sha: review}, manual={"src/widget/scanner.rs": "widget.scan"})
+    build["check_current"](data)
     file.write_text(json.dumps(data))
     result = run_index(project, "search", "--ontology", file.name, "--record", "dispatch.inventory")
     assert result.returncode == 0, result.stderr
@@ -5059,6 +5068,11 @@ def test_ontology_search_receipt_and_stale_evidence(project):
     receipt_dir = project / "docs/components/receipts"
     binding = json.loads((receipt_dir / f"{enhanced}.json").read_text())["ontology"]
     assert binding["path"] == file.name and binding["mappings"] == ["r1"]
+    for exact_id in ("r1", "widget.scan"):
+        exact = run_index(project, "search", "--ontology", file.name, exact_id)
+        assert exact.returncode == 0 and "delegates widget.job -> widget.scan" in exact.stdout
+    missing = run_index(project, "search", "--ontology", file.name, "unrelated-id")
+    assert missing.returncode == 0 and "ontology abstains" in missing.stdout
 
     result = run_index(project, "search", "--record", "enumerate entries")
     assert result.returncode == 0, result.stderr
@@ -5069,6 +5083,16 @@ def test_ontology_search_receipt_and_stale_evidence(project):
     eligible = json.loads(before.stdout)["comparisons"][0]["head"]["eligible"]
     assert {"receipt": enhanced} in eligible and {"receipt": legacy} in eligible
 
+    (project / "src/widget/extra.py").write_text("def unrelated():\n    pass\n")
+    unrelated = run_index(project, "facts", "--search")
+    assert unrelated.returncode == 0, unrelated.stderr
+    assert json.loads(unrelated.stdout)["comparisons"][0]["head"]["eligible"] == eligible
+    scanner.write_text("fn renamed() {}\n")
+    changed_scanner = run_index(project, "facts", "--search")
+    assert changed_scanner.returncode == 0, changed_scanner.stderr
+    assert json.loads(changed_scanner.stdout)["comparisons"][0]["head"]["eligible"] == [{"receipt": legacy}]
+    scanner.write_text("fn scan() {}\n")
+
     data["mappings"]["r1"]["state"] = "stale"
     file.write_text(json.dumps(data))
     result = run_index(project, "search", "--ontology", file.name, "dispatch.inventory")
@@ -5086,6 +5110,18 @@ def test_ontology_search_receipt_and_stale_evidence(project):
     result = run_index(project, "search", "--ontology", file.name, "dispatch.inventory")
     assert result.returncode == 2 and "clean current Git view" in result.stderr
 
+    source.write_text("def queue_render():\n    pass\n")
+    scanner.write_text("fn renamed() {}\n")
+    git_in(project, "add", file.name, scanner.relative_to(project).as_posix(),
+           receipt_dir.relative_to(project).as_posix())
+    staged = run_index(project, "facts", "--search", "--staged")
+    assert staged.returncode == 0, staged.stderr
+    assert json.loads(staged.stdout)["comparisons"][0]["head"]["eligible"] == [{"receipt": legacy}]
+    git_in(project, "commit", "-m", "Edit cited Rust source")
+    cumulative = run_index(project, "facts", "--search", "--range", f"{head}..HEAD")
+    assert cumulative.returncode == 0, cumulative.stderr
+    assert json.loads(cumulative.stdout)["comparisons"][0]["head"]["eligible"] == [{"receipt": legacy}]
+
 
 def test_required_panel_dedup_refuses_legacy_review(project):
     planned(project)
