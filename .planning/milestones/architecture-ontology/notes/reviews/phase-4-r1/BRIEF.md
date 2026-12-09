Review these unpublished Phase 4 source and test changes and the maintenance specification. This packet excludes the custodian data, trial results and credentials. Review staged or range input integrity, consultation, Git continuity, changed-ruling binding and commit-check integration. Report reproducible faults with exact anchors and disposition. End with APPROVE or CHANGES_REQUESTED.

# Phase 4 maintenance specification

Delegated approval, auto=true, 2026-12-08. The owner approved the Gate C fallback and directed completion of the remaining phases. Base 188271d. The scope follows the effective plan and amendment A2.

Verify the staged and cumulative committed views against the last verified snapshot. Export component facts from an isolated checkout of the selected view. Read the mappings, ruling artifacts and consultation receipt from that view, so unstaged repairs cannot satisfy a staged check. Retain existing callers of the committed-tree adapter. The verification command reports the exact view and preserves verified output on refusal. Its consultation binds an ancestral search, with enhanced receipts resolving to the preceding snapshot. Authenticate reviewer authority at admission in Phase 5.

Fresh semantics require an independently identified review artifact. Preserve the same ruling only for a Git-observed, byte-identical rename where the existing meaning, endpoints and source interval remain unchanged. Explicit reviewed withdrawal retains the previous assertion in history. A code-only edit that invalidates required evidence refuses. An unrelated edit preserves assertions and their review digests. Exercise new, extended, renamed, moved, withdrawn and shared responsibilities with code-only and repaired views. Report the direct, orchestrated and resumed routes separately on dev-tools and an adopter. The plan's independent controls, effort reporting and false-refusal thresholds still apply.

Reuse components.index as the structural producer and reuse receipts for planning consultation. Keep selected-view extraction separate from the ordinary working tree. Keep the Git inventory and reviewed mapping validations in ontology_snapshot.py. The component index remains the owner of membership. No new package dependency is required. Update public documentation for the new commands and keep generated copies consistent. Use focused synthetic and live exporter runs before any Phase 5 admission change.


diff --git a/devtools/ontology_snapshot.py b/devtools/ontology_snapshot.py
index f10d062..f1a691b 100644
--- a/devtools/ontology_snapshot.py
+++ b/devtools/ontology_snapshot.py
@@ -8,7 +8,9 @@ import json
 import os
 from pathlib import Path, PurePosixPath
 import subprocess
-from tempfile import NamedTemporaryFile
+import sys
+from contextlib import contextmanager
+from tempfile import NamedTemporaryFile, TemporaryDirectory
 
 
 FORMAT = "devtools-ontology/1"
@@ -66,12 +68,14 @@ def build_inventory(root: Path, revision: str, prefixes: list[str], owners: dict
 
 
 def mapping_state(mapping: dict, components: set[str], inventory: dict,
-                  reviews: set[str]) -> str:
+                  reviews: dict[str, bytes]) -> str:
     for field in ("id", "author", "reviewer", "ruling", "assertion", "responsibility", "review_sha256"):
         if not isinstance(mapping[field], str) or not mapping[field].strip():
             raise ValueError(f"mapping {field} must be a nonblank string")
     if mapping["review_sha256"] not in reviews:
         raise ValueError("the referenced review artifact is missing or changed")
+    if mapping.get("disposition", "accepted") not in ("accepted", "withdrawn"):
+        raise ValueError("unknown mapping disposition")
     reviewer = mapping["reviewer"]
     if reviewer.strip() == mapping["author"].strip():
         raise ValueError("accepted mappings require a distinct reviewer")
@@ -108,7 +112,7 @@ def mapping_state(mapping: dict, components: set[str], inventory: dict,
 
 
 def snapshot(root: Path, facts_bytes: bytes, mappings: list, prefixes: list,
-             previous: dict | None, reviews: set[str]) -> dict:
+             previous: dict | None, reviews: dict[str, bytes], *, maintenance: bool = False) -> dict:
     facts = json.loads(facts_bytes)
     revision = git(root, "rev-parse", "HEAD").decode().strip()
     if git(root, "status", "--porcelain", "--untracked-files=no"):
@@ -143,22 +147,32 @@ def snapshot(root: Path, facts_bytes: bytes, mappings: list, prefixes: list,
     last = previous["mappings"]
     history = {encode(item): item for item in previous["history"]}
     accepted = {}
+    moves = renamed_paths(root, previous["revision"], revision) if maintenance and last else {}
     for mapping in mappings:
         state = mapping_state(mapping, components, inventory, reviews)
         identifier = mapping["id"]
         if identifier in accepted:
             raise ValueError(f"duplicate mapping ID: {identifier}")
         prior = last.get(identifier)
-        if not prior or prior["mapping"] != mapping:
+        changed = prior is None or prior["mapping"] != mapping
+        withdrawal = mapping.get("disposition") == "withdrawn"
+        moved = changed and prior is not None and mechanical_move(prior["mapping"], mapping, moves)
+        if changed and not moved:
             rulings = [item["mapping"] for item in history.values()]
             if prior:
                 rulings.append(prior["mapping"])
             if any(item["id"] == identifier and item["ruling"] == mapping["ruling"]
                    for item in rulings):
                 raise ValueError(f"changed or superseded mapping needs a new review ruling: {identifier}")
-            if state == "stale":
+            if maintenance:
+                if prior and prior["mapping"]["review_sha256"] == mapping["review_sha256"]:
+                    raise ValueError(f"semantic change needs a new review artifact: {identifier}")
+                check_mapping_review(mapping, reviews[mapping["review_sha256"]])
+            if state == "stale" and not withdrawal:
                 raise ValueError(f"new mapping has an unknown endpoint or stale evidence: {identifier}")
-        accepted[identifier] = {"state": state, "mapping": mapping}
+        if withdrawal and (prior is None or prior["mapping"]["components"] != mapping["components"]):
+            raise ValueError(f"withdrawal must cite the preceding mapping: {identifier}")
+        accepted[identifier] = {"state": "withdrawn" if withdrawal else state, "mapping": mapping}
     for identifier, row in last.items():
         if identifier not in accepted:
             accepted[identifier] = {"state": "stale", "mapping": row["mapping"]}
@@ -177,6 +191,98 @@ def snapshot(root: Path, facts_bytes: bytes, mappings: list, prefixes: list,
     }
 
 
+def check_mapping_review(mapping: dict, raw: bytes) -> None:
+    reviewed = {key: value for key, value in mapping.items() if key != "review_sha256"}
+    expected = {
+        "format": "devtools-ontology-review/1",
+        "mapping_sha256": digest(encode(reviewed)),
+        "author": mapping["author"],
+        "reviewer": mapping["reviewer"],
+        "ruling": mapping["ruling"],
+        "disposition": mapping.get("disposition", "accepted"),
+    }
+    if json.loads(raw) != expected:
+        raise ValueError(f"ruling does not bind the selected mapping: {mapping['id']}")
+
+
+def renamed_paths(root: Path, old: str, new: str) -> dict[str, str]:
+    fields = iter(git(root, "diff", "--name-status", "-z", "-M100%", old, new).split(b"\0")[:-1])
+    moves = {}
+    for status in fields:
+        path = os.fsdecode(next(fields))
+        if status.startswith((b"R", b"C")):
+            target = os.fsdecode(next(fields))
+            if status == b"R100":
+                moves[path] = target
+    return moves
+
+
+def mechanical_move(old: dict, new: dict, moves: dict[str, str]) -> bool:
+    if not moves:
+        return False
+    updated = [{**locator, "path": moves.get(locator["path"], locator["path"])} for locator in old["evidence"]]
+    return old["evidence"] != updated and {**old, "evidence": updated} == new
+
+
+@contextmanager
+def selected_checkout(root: Path, staged: bool, base: str | None):
+    """Materialize a clean, isolated checkout of the staged index or committed tip."""
+    if not staged and base is None:
+        yield root
+        return
+    head = git(root, "rev-parse", "--verify", "HEAD").decode().strip()
+    if base:
+        git(root, "merge-base", "--is-ancestor", base, head)
+    selected_tree = git(root, "write-tree").decode().strip() if staged else None
+    env = {**os.environ, "GIT_CONFIG_GLOBAL": os.devnull}
+    with TemporaryDirectory(prefix="ontology-view-") as folder:
+        checkout = Path(folder)
+        subprocess.run(["git", "clone", "--quiet", "--shared", "--no-checkout", "--",
+                        str(root), str(checkout)], env=env, check=True)
+        revision = head
+        if selected_tree:
+            env.update(GIT_AUTHOR_DATE="2000-01-01T00:00:00Z", GIT_COMMITTER_DATE="2000-01-01T00:00:00Z")
+            revision = subprocess.check_output(
+                ["git", "-C", str(checkout), "-c", "user.name=dev-tools view",
+                 "-c", "user.email=ontology@dev-tools.invalid", "commit-tree", selected_tree,
+                 "-p", head, "-m", "Staged ontology source view"],
+                env=env, text=True,
+            ).strip()
+        subprocess.run(["git", "-C", str(checkout), "-c", f"core.hooksPath={os.devnull}",
+                        "checkout", "--quiet", "--detach", revision], env=env, check=True)
+        yield checkout
+
+
+def view_bytes(root: Path, path: Path) -> bytes:
+    relative = relative_path(path.as_posix())
+    name = root / relative
+    if any(part.is_symlink() for part in (name, *name.parents) if part.is_relative_to(root)):
+        raise ValueError(f"selected view file must not be a symlink: {relative}")
+    return name.read_bytes()
+
+
+def check_consultation(root: Path, data: bytes, prior_bytes: bytes) -> None:
+    row = json.loads(data)
+    head = row.get("head")
+    if (row.get("version") != 1 or not isinstance(head, str) or len(head) not in (40, 64)
+            or any(ch not in "0123456789abcdef" for ch in head)
+            or not isinstance(row.get("hits"), list) or not isinstance(row.get("query"), str)):
+        raise ValueError("invalid consultation receipt")
+    git(root, "merge-base", "--is-ancestor", head, "HEAD")
+    binding = row.get("ontology")
+    if binding and binding.get("sha256") != digest(prior_bytes):
+        raise ValueError("consultation refers to a different ontology snapshot")
+
+
+def check_current(result: dict) -> None:
+    states = {row["state"] for row in result["mappings"].values()}
+    if "stale" in states:
+        raise ValueError("stale reviewed mappings prevent verified publication")
+    dispositions = {row["disposition"] for row in result["inventory"].values()}
+    if "unresolved" in dispositions or ("indexed" in dispositions and "active" not in states):
+        raise ValueError("unresolved source or missing mappings prevent verified publication")
+
+
 def publish(path: Path, data: bytes) -> None:
     stream = NamedTemporaryFile(dir=path.parent, prefix=f".{path.name}.", delete=False)
     temporary = Path(stream.name)
@@ -193,33 +299,73 @@ def publish(path: Path, data: bytes) -> None:
 def main() -> None:
     parser = argparse.ArgumentParser(description=__doc__)
     parser.add_argument("--root", type=Path, required=True, help="Git checkout for the fact revision")
-    parser.add_argument("--facts", type=Path, required=True, help="components_index.py facts --modules JSON")
+    producer = parser.add_mutually_exclusive_group(required=True)
+    producer.add_argument("--facts", type=Path, help="components_index.py facts --modules JSON")
+    producer.add_argument("--exporter", type=Path, help="component index script for the selected Git view")
     parser.add_argument("--mappings", type=Path, required=True, help="JSON list of reviewed mappings")
     parser.add_argument("--source", action="append", required=True, help="Git-relative source path or directory")
     parser.add_argument("--previous", type=Path, help="previous snapshot to reconcile")
     parser.add_argument("--review", type=Path, action="append", default=[],
                         help="review artifact referenced by mapping digest")
-    parser.add_argument("--output", type=Path, required=True)
+    parser.add_argument("--output", type=Path)
+    parser.add_argument("--check-only", action="store_true", help="report the verified view without publishing it")
+    parser.add_argument("--consultation", type=Path, help="repository-relative search receipt for maintenance")
+    views = parser.add_mutually_exclusive_group()
+    views.add_argument("--staged", action="store_true", help="verify the Git index in an isolated checkout")
+    views.add_argument("--hook-view", action="store_true",
+                       help="verify the staged or committed view supplied by commit checks")
+    views.add_argument("--range-base", help="verify the committed tip against a preceding snapshot revision")
     parser.add_argument("--require-current", action="store_true",
                         help="refuse publication while any mapping has lost its reviewed evidence")
     args = parser.parse_args()
+    maintenance = args.staged or args.hook_view or args.range_base is not None
+    if args.check_only == (args.output is not None):
+        parser.error("choose one of --output or --check-only")
+    if args.range_base == "":
+        parser.error("--range-base needs a Git revision")
+    if (args.staged or args.hook_view) and not args.check_only:
+        parser.error("staged and hook views only support --check-only")
+    if maintenance and not all((args.exporter, args.previous, args.consultation)):
+        parser.error("selected-view maintenance requires --exporter, --previous and --consultation")
+
     try:
-        if args.output.is_symlink():
+        if args.output and args.output.is_symlink():
             raise ValueError("snapshot output must not be a symlink")
-        if args.output.exists() and (args.previous is None or args.previous.resolve() != args.output.resolve()):
+        if args.output and args.output.exists() and (
+            args.previous is None or args.previous.resolve() != args.output.resolve()
+        ):
             raise ValueError("replacing a snapshot requires passing it as --previous")
-        previous = json.loads(args.previous.read_bytes()) if args.previous else None
-        reviews = {digest(path.read_bytes()) for path in args.review}
-        result = snapshot(args.root, args.facts.read_bytes(), json.loads(args.mappings.read_bytes()),
-                          args.source, previous, reviews)
-        if args.require_current and any(row["state"] == "stale" for row in result["mappings"].values()):
-            raise ValueError("stale reviewed mappings prevent verified publication")
-        if args.require_current:
-            dispositions = {row["disposition"] for row in result["inventory"].values()}
-            if "unresolved" in dispositions or ("indexed" in dispositions and not result["mappings"]):
-                raise ValueError("unresolved source or missing mappings prevent verified publication")
-        publish(args.output, encode(result))
-    except (OSError, ValueError, KeyError, TypeError, subprocess.CalledProcessError) as exc:
+        prior_bytes = args.previous.read_bytes() if args.previous else None
+        previous = json.loads(prior_bytes) if prior_bytes is not None else None
+        root = args.root.resolve()
+        staged = args.staged or (args.hook_view and bool(git(root, "diff", "--cached", "--name-only", "-z")))
+        base_arg = args.range_base
+        if args.hook_view and not staged:
+            base_arg = previous["revision"]
+        if base_arg:
+            base = git(root, "rev-parse", "--verify", "--end-of-options", base_arg + "^{commit}").decode().strip()
+            if not isinstance(previous, dict) or previous.get("revision") != base:
+                raise ValueError("range base must match the preceding snapshot revision")
+        else:
+            base = None
+        with selected_checkout(root, staged, base) as view:
+            if maintenance:
+                check_consultation(view, view_bytes(view, args.consultation), prior_bytes)
+            facts_bytes = (args.facts.read_bytes() if args.facts else
+                           subprocess.check_output([sys.executable, str(args.exporter.resolve()),
+                                                    "facts", "--modules"], cwd=view))
+            read = (lambda path: view_bytes(view, path)) if maintenance else Path.read_bytes
+            reviews = {digest(raw): raw for raw in map(read, args.review)}
+            result = snapshot(view, facts_bytes, json.loads(read(args.mappings)),
+                              args.source, previous, reviews, maintenance=maintenance)
+            if maintenance or args.require_current or args.check_only:
+                check_current(result)
+            data = encode(result)
+            if args.check_only:
+                print(json.dumps({"revision": result["revision"], "tree": result["tree"], "snapshot_sha256": digest(data)}))
+            else:
+                publish(args.output, data)
+    except (AttributeError, OSError, ValueError, KeyError, TypeError, subprocess.CalledProcessError) as exc:
         parser.exit(2, f"ontology snapshot: {exc}\n")
 
 
diff --git a/docs/components.html b/docs/components.html
index fde7af0..62c3f96 100644
--- a/docs/components.html
+++ b/docs/components.html
@@ -284,6 +284,9 @@ the main paths through the system are not described
   <h2>Search a current ontology snapshot</h2>
   <p>Pass <code>--ontology PATH</code> to <code>components search</code> to query a project-relative snapshot for the clean current Git view. Supply an exact responsibility ID, assertion ID, or component ID. Results show reviewed assertions and observed relationships with their source locations. The lookup abstains when the ID has no current reviewed assertion and counts unsupported or unresolved paths. Use ordinary component search for free-text discovery. Add <code>--record</code> to bind the receipt to the snapshot digest and the reviewed mapping IDs it used.</p>
 
+  <h2>Verify ontology maintenance against the selected Git view</h2>
+  <p>Run the repository's <code>devtools/ontology_snapshot.py</code> with <code>--staged --check-only</code> before committing an annotated source change. For the cumulative committed check, replace <code>--staged</code> with <code>--range-base BASE</code>, using the revision of the preceding verified snapshot. Supply the component exporter, selected source scope, previous snapshot, and repository-relative mappings, review artifacts, and consultation receipt. The verifier exports facts from an isolated checkout of the selected view. A source edit with stale evidence stops verification. A byte-identical Git-recognized move can carry forward its prior ruling when only the locator paths change. Projects using commit checks can add the same verification to their configured commands with <code>--hook-view --check-only</code>. The verifier selects the commit check&rsquo;s staged index or committed checkout.</p>
+
   <h2>A search receipt before a new module</h2>
   <p>The <a href="adopt.html">adoption examples</a> install a pre-commit hook that checks the staged tree. Assign each new module to its component in the same commit. The strict change check also flags new callers of deprecated or duplicate components and asks for a <code>reread:</code> response when a component’s code changes. A project still building its index can commit unrelated work with old modules left unassigned. The delivered PR job evaluates each commit against its parent, so a later correction leaves the original failure visible.</p>
   <p>A project can enable <code>require_search</code> to check for a recorded search and a reuse decision. In this scratch checkout the first staged change has neither. The second cites a search taken after <code>src/read.py</code> existed. The third cites a search taken before the file was added.</p>
diff --git a/skills/components/scripts/components_index.py b/skills/components/scripts/components_index.py
index 859a79c..1bea120 100644
--- a/skills/components/scripts/components_index.py
+++ b/skills/components/scripts/components_index.py
@@ -1941,7 +1941,7 @@ def ontology_search(root: Path, path: str, query: str, entries: list[dict], limi
             raise ValueError("expected mapping and census objects")
         unknown = sum(row['disposition'] in ('unresolved', 'unsupported') for row in inventory.values())
         stale = sum(row['state'] == 'stale' for row in rows.values())
-        if any(row['state'] not in ('active', 'stale') for row in rows.values()):
+        if any(row['state'] not in ('active', 'stale', 'withdrawn') for row in rows.values()):
             raise ValueError("invalid mapping state")
         for identifier, row in sorted(rows.items()):
             if row['state'] != 'active':
diff --git a/tests/test_ontology_snapshot.py b/tests/test_ontology_snapshot.py
index 45edd51..ed6a3d7 100644
--- a/tests/test_ontology_snapshot.py
+++ b/tests/test_ontology_snapshot.py
@@ -140,3 +140,105 @@ def test_mutations_and_atomic_refusal(tmp_path):
     facts.unlink()
     run("--previous", str(output), code=2)
     assert output.read_bytes() == before_refusal
+
+
+def test_staged_and_range_maintenance_use_only_the_selected_view(tmp_path):
+    root = tmp_path / "project"
+    root.mkdir()
+    git(root, "init", "-q")
+    git(root, "config", "user.email", "test@example.org")
+    git(root, "config", "user.name", "test")
+    (root / "src").mkdir()
+    source = root / "src/scan.py"
+    source.write_text("def scan():\n    return 1\n")
+    review = root / "review.md"
+    review.write_text("Independent review 1\n")
+    mapping = {
+        "id": "scan", "assertion": "Own source scans", "relation": "owns",
+        "responsibility": "scan.source", "components": ["sample.scans"],
+        "author": "author", "reviewer": "reviewer", "ruling": "review-1",
+        "review_sha256": hashlib.sha256(review.read_bytes()).hexdigest(),
+        "evidence": [{"path": "src/scan.py", "start": 1, "end": 2,
+                      "sha256": hashlib.sha256(source.read_bytes()).hexdigest()}],
+    }
+    mappings = root / "mappings.json"
+    mappings.write_text(json.dumps([mapping]))
+    git(root, "add", "-A")
+    git(root, "commit", "-qm", "reviewed source")
+    base = git(root, "rev-parse", "HEAD")
+    exporter = tmp_path / "exporter.py"
+    exporter.write_text(
+        "import json, pathlib, subprocess\n"
+        "head = subprocess.check_output(['git', 'rev-parse', 'HEAD'], text=True).strip()\n"
+        "print(json.dumps({'format': 'devtools-facts/1', 'revision': head, 'facts': {"
+        "'component_is_listed': [{'component': 'sample.scans'}], "
+        "'component_has_module': [{'component': 'sample.scans', 'path': p.as_posix()} "
+        "for p in pathlib.Path('src').glob('*.py')]}}))\n"
+    )
+    baseline = tmp_path / "verified.json"
+    command = [sys.executable, str(CLI), "--root", str(root), "--source", "src",
+               "--exporter", str(exporter)]
+
+    def run(*args, expected=0):
+        proc = subprocess.run([*command, *map(str, args)], text=True, capture_output=True)
+        assert proc.returncode == expected, proc.stderr
+        return proc.stdout
+
+    run("--mappings", mappings, "--review", review, "--output", baseline, "--require-current")
+    original = baseline.read_bytes()
+    receipt = root / "consultation.json"
+    receipt.write_text(json.dumps({"version": 1, "head": base, "hits": [], "query": "scan.source",
+                                   "ontology": {"sha256": hashlib.sha256(original).hexdigest()}}))
+    options = ("--mappings", mappings.name, "--review", review.name,
+               "--consultation", receipt.name, "--previous", baseline, "--check-only")
+    config = root / ".devtools/commit-checks.settings.json"
+    config.parent.mkdir()
+    hook_command = [sys.executable, str(CLI), "--root", ".", "--source", "src",
+                    "--exporter", str(exporter), *map(str, options), "--hook-view"]
+    config.write_text(json.dumps({"commands": {"ontology maintenance": hook_command}}))
+    checker = CLI.parent.parent / "skills/commit-checks/scripts/check.py"
+
+    def hook(*flags, expected=0):
+        proc = subprocess.run([sys.executable, str(checker), "--root", str(root), *flags],
+                              text=True, capture_output=True)
+        assert proc.returncode == expected, proc.stdout + proc.stderr
+        assert f"ontology maintenance exited {expected}" in proc.stdout
+
+    git(root, "add", receipt.name, config.relative_to(root))
+    git(root, "mv", "src/scan.py", "src/moved.py")
+    moved = root / "src/moved.py"
+    mapping["evidence"][0]["path"] = "src/moved.py"
+    mappings.write_text(json.dumps([mapping]))
+    run("--staged", *options, expected=2)
+    hook("--staged", expected=2)
+    git(root, "add", mappings.name)
+    verified = json.loads(run("--staged", *options))
+    assert verified["tree"] == git(root, "write-tree")
+    assert json.loads(run("--hook-view", *options)) == verified
+    hook("--staged")
+    moved.write_text("def scan():\n    return 2\n")
+    assert json.loads(run("--staged", *options)) == verified
+    git(root, "add", "src/moved.py")
+    refreshed_digest = hashlib.sha256(moved.read_bytes()).hexdigest()
+    mapping["evidence"][0]["sha256"] = refreshed_digest
+    mapping["ruling"] = "review-2"
+    mappings.write_text(json.dumps([mapping]))
+    git(root, "add", mappings.name)
+    run("--staged", *options, expected=2)
+    reviewed = {key: value for key, value in mapping.items() if key != "review_sha256"}
+    binding = (json.dumps(reviewed, sort_keys=True, ensure_ascii=True, indent=2) + "\n").encode()
+    review.write_text(json.dumps({"format": "devtools-ontology-review/1",
+                                  "mapping_sha256": hashlib.sha256(binding).hexdigest(),
+                                  "author": "author", "reviewer": "reviewer",
+                                  "ruling": "review-2", "disposition": "accepted"}))
+    mapping["review_sha256"] = hashlib.sha256(review.read_bytes()).hexdigest()
+    mappings.write_text(json.dumps([mapping]))
+    git(root, "add", mappings.name, review.name)
+    assert json.loads(run("--staged", *options))["tree"] == git(root, "write-tree")
+    git(root, "commit", "-qm", "re-reviewed")
+    cumulative = json.loads(run("--range-base", base, *options))
+    assert cumulative["revision"] == git(root, "rev-parse", "HEAD")
+    assert json.loads(run("--hook-view", *options)) == cumulative
+    hook("--range", f"{base}..HEAD")
+    assert cumulative["tree"] == git(root, "rev-parse", "HEAD^{tree}")
+    assert baseline.read_bytes() == original
diff --git a/tests/test_own_index.py b/tests/test_own_index.py
index 8aca359..afb5f5f 100644
--- a/tests/test_own_index.py
+++ b/tests/test_own_index.py
@@ -166,7 +166,8 @@ def test_the_index_shows_which_script_runs_which():
         call = (ROOT / path).read_text().splitlines()[int(line) - 1]
         found.append((path, component, how, "spec_from_file_location" in call, "run(" in call or "run_path(" in call))
     assert len({row.split(" ")[0] for row in unread}) == len(unread), "each run-time call site should occupy its own line"
-    assert sorted(found) == sorted([("skills/coders/scripts/coders_tool.py", "(coders.attribution)", "runs", False, True),
+    assert sorted(found) == sorted([("devtools/ontology_snapshot.py", "(components.ontology)", "runs", False, False),
+                                    ("skills/coders/scripts/coders_tool.py", "(coders.attribution)", "runs", False, True),
                                     ("skills/components/scripts/components_index.py", "(components.index)", "runs", False, True),
                                     ("skills/phase/process-phase/scripts/codex_gate.py", "(phase.codex_gate)", "runs", False, True),
                                     (rules_script, "(components.rules)", "loads", True, False)]
