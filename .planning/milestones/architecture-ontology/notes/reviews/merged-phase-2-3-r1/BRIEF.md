# Independent final-code review for architecture-ontology
Review the public merged Phase 2 reconciliation repairs and Phase 3 exact lookup fallback at 11abff45b7b2be8e5ff886ac672278b2542102fe. Earlier independent reviewers saw pre-repair Phase 2 and pre-fallback Phase 3 bytes. This round concerns the merged code. No sealed material, private results, credentials, review sessions or logs are supplied.

Does this code and the supplied public test evidence establish the supported behavior, and can you give a concrete legal input that breaks it? Focus on the committed Git census, provenance, stable replay, stale and historical invalidation, and exact lookup/abstention/receipt eligibility. The signed ownership admission service and relative improvements in ranking are separate scopes. Phase 2 mutation expectations are implementation-authored under the owner's ruling. Test assumptions about legacy snapshots and reviewed receipts as well as newly created inputs. Use exact file and line anchors, and describe reproductions or identify the assertion that exercises a behavior. Distinguish blocking defects from evidence gaps or optional hardening. This is a static review; report what you could not run. End with READY or CHANGES_REQUESTED and numbered findings for any discrepancies. Direct your judgment at the merged code and the supported claims, regardless of the target outcome.

## skills/components/scripts/ontology_snapshot.py
Blob SHA-256 8bfc328794734b51ac75be968f1a7c9e141917612aadea484ba2f1e9be0be0eb at 11abff45b7b2be8e5ff886ac672278b2542102fe.

```text
   1  """Build a review-bound architecture snapshot from component facts and Git."""
   2  
   3  from __future__ import annotations
   4  
   5  import argparse
   6  import hashlib
   7  import json
   8  import os
   9  import re
  10  from pathlib import Path, PurePosixPath
  11  import subprocess
  12  import sys
  13  from contextlib import contextmanager
  14  from functools import lru_cache
  15  from tempfile import NamedTemporaryFile, TemporaryDirectory
  16  
  17  
  18  FORMAT = "devtools-ontology/1"
  19  
  20  
  21  def digest(data: bytes) -> str:
  22      return hashlib.sha256(data).hexdigest()
  23  
  24  
  25  def encode(data: object) -> bytes:
  26      return (json.dumps(data, sort_keys=True, ensure_ascii=True, indent=2) + "\n").encode()
  27  
  28  
  29  @lru_cache(maxsize=1)
  30  def git_environment() -> dict[str, str]:
  31      local = subprocess.check_output(["git", "rev-parse", "--local-env-vars"], text=True).split()
  32      return {key: value for key, value in os.environ.items() if key not in local}
  33  
  34  
  35  def git(root: Path, *args: str, selected_index: bool = False) -> bytes:
  36      env = dict(git_environment(), GIT_CONFIG_GLOBAL=os.devnull)
  37      if selected_index and "GIT_INDEX_FILE" in os.environ:
  38          env["GIT_INDEX_FILE"] = os.environ["GIT_INDEX_FILE"]
  39      return subprocess.check_output(["git", "-C", str(root), *args], env=env)
  40  
  41  
  42  def relative_path(value: str) -> PurePosixPath:
  43      path = PurePosixPath(value)
  44      if not value or path.is_absolute() or ".." in path.parts or str(path) != value:
  45          raise ValueError(f"invalid repository path: {value!r}")
  46      return path
  47  
  48  
  49  def build_inventory(root: Path, revision: str, prefixes: list[str], owners: dict, manual: dict) -> dict:
  50      scope = [relative_path(prefix) for prefix in prefixes]
  51      entries = git(root, "ls-tree", "-rz", "--full-tree", revision)
  52      inventory = {}
  53      matched = set()
  54      for entry in entries.rstrip(b"\0").split(b"\0") if entries else ():
  55          metadata, name = entry.split(b"\t", 1)
  56          mode, _, blob = metadata.decode().split()
  57          path = relative_path(os.fsdecode(name))
  58          selected = {prefix for prefix in scope if path.is_relative_to(prefix)}
  59          matched.update(selected)
  60          components = owners.get(str(path), [])
  61          row = {"disposition": "outside_scope"}
  62          if components:
  63              row["components"] = components
  64          if selected:
  65              row.update(disposition="unsupported", object=blob)
  66              if mode in {"100644", "100755"}:
  67                  raw = git(root, "cat-file", "blob", blob)
  68                  row["sha256"] = digest(raw)
  69                  row["lines"] = len(raw.splitlines())
  70                  if str(path) in manual:
  71                      row.update(disposition="indexed", coverage="reviewed manual", components=[manual[str(path)]])
  72                  elif path.suffix == ".py":
  73                      row["disposition"] = "indexed" if components else "unresolved"
  74                      row["components"] = components
  75          inventory[str(path)] = row
  76      if set(scope) - matched - {PurePosixPath(".")}:
  77          raise ValueError("a source scope prefix has no paths in the selected Git tree")
  78      if owners.keys() - inventory.keys():
  79          raise ValueError("component facts name paths absent from the selected Git tree")
  80      return inventory
  81  
  82  
  83  def mapping_state(mapping: dict, components: set[str], inventory: dict,
  84                    reviews: dict[str, bytes]) -> str:
  85      for field in ("id", "author", "reviewer", "ruling", "assertion", "responsibility", "review_sha256"):
  86          if not isinstance(mapping[field], str) or not mapping[field].strip():
  87              raise ValueError(f"mapping {field} must be a nonblank string")
  88      if mapping["review_sha256"] not in reviews:
  89          raise ValueError("the referenced review artifact is missing or changed")
  90      if mapping.get("disposition", "accepted") not in ("accepted", "withdrawn"):
  91          raise ValueError("unknown mapping disposition")
  92      reviewer = mapping["reviewer"]
  93      if reviewer.strip() == mapping["author"].strip():
  94          raise ValueError("accepted mappings require a distinct reviewer")
  95      names = mapping["components"]
  96      if not isinstance(names, list) or not all(isinstance(name, str) and name for name in names):
  97          raise ValueError("mapping components must be a list of component IDs")
  98      endpoints = set(names)
  99      relation = mapping["relation"]
 100      if relation == "owns":
 101          if len(mapping["components"]) != 1 or not mapping["responsibility"]:
 102              raise ValueError("ownership requires one component and a responsibility ID")
 103      elif relation != "delegates" or len(mapping["components"]) != 2 or len(endpoints) != 2:
 104          raise ValueError("delegation requires two distinct ordered component endpoints")
 105      evidence = mapping["evidence"]
 106      if not endpoints or not evidence:
 107          raise ValueError("accepted mappings require component endpoints and source evidence")
 108      current = endpoints <= components
 109      for locator in evidence:
 110          path = str(relative_path(locator["path"]))
 111          start, end = locator["start"], locator["end"]
 112          sha256 = locator["sha256"]
 113          if not (type(start) is int and type(end) is int and 1 <= start <= end):
 114              raise ValueError(f"invalid source locator: {path}")
 115          if len(sha256) != 64 or any(digit not in "0123456789abcdef" for digit in sha256):
 116              raise ValueError(f"invalid evidence digest: {path}")
 117          source = inventory.get(path, {})
 118          indexed_owners = set(source.get("components", []))
 119          if (source.get("sha256") != sha256 or source.get("disposition") != "indexed"
 120                  or (indexed_owners and not endpoints & indexed_owners)):
 121              current = False
 122          elif end > source["lines"]:
 123              raise ValueError(f"source locator exceeds file length: {path}")
 124      return "active" if current else "stale"
 125  
 126  
 127  def snapshot(root: Path, facts_bytes: bytes, mappings: list, prefixes: list,
 128               previous: dict | None, reviews: dict[str, bytes], *, maintenance: bool = False,
 129               manual: dict | None = None) -> dict:
 130      facts = json.loads(facts_bytes)
 131      revision = git(root, "rev-parse", "HEAD").decode().strip()
 132      if git(root, "status", "--porcelain", "--untracked-files=no"):
 133          raise ValueError("selected Git checkout has tracked changes")
 134      if facts["format"] != "devtools-facts/1" or facts["revision"] != revision:
 135          raise ValueError("component facts must describe the selected HEAD revision")
 136  
 137      rows = facts["facts"]
 138      components = {row["component"] for row in rows["component_is_listed"]}
 139      owners = {}
 140      for row in rows["component_has_module"]:
 141          if row["component"] not in components:
 142              raise ValueError("component module fact has an unknown endpoint")
 143          owners.setdefault(row["path"], set()).add(row["component"])
 144      owners = {path: sorted(names) for path, names in owners.items()}
 145      inventory = build_inventory(root, revision, prefixes, owners, manual or {})
 146  
 147      if previous is not None:
 148          if not isinstance(previous, dict) or previous.get("format") != FORMAT:
 149              raise ValueError("unsupported previous snapshot format")
 150          if previous["scope"] != sorted(set(prefixes)):
 151              raise ValueError("previous snapshot uses a different scope")
 152          prior_revision = previous["revision"]
 153          if not isinstance(prior_revision, str) or len(prior_revision) != len(revision) or any(
 154              digit not in "0123456789abcdef" for digit in prior_revision
 155          ):
 156              raise ValueError("invalid previous snapshot revision")
 157          git(root, "merge-base", "--is-ancestor", prior_revision, revision)
 158      if not isinstance(mappings, list):
 159          raise ValueError("mappings must be a list")
 160      previous = previous or {"mappings": {}, "history": []}
 161      last = previous["mappings"]
 162      history = {encode(item): item for item in previous["history"]}
 163      accepted = {}
 164      moves = renamed_paths(root, previous["revision"], revision) if maintenance and last else {}
 165      for mapping in mappings:
 166          state = mapping_state(mapping, components, inventory, reviews)
 167          identifier = mapping["id"]
 168          if identifier in accepted:
 169              raise ValueError(f"duplicate mapping ID: {identifier}")
 170          prior = last.get(identifier)
 171          changed = prior is None or prior["mapping"] != mapping
 172          withdrawal = mapping.get("disposition") == "withdrawn"
 173          moved = changed and prior is not None and mechanical_move(prior["mapping"], mapping, moves)
 174          if changed and not moved:
 175              rulings = [item["mapping"] for item in history.values()]
 176              if prior:
 177                  rulings.append(prior["mapping"])
 178              if any(item["id"] == identifier and item["ruling"] == mapping["ruling"]
 179                     for item in rulings):
 180                  raise ValueError(f"changed or superseded mapping needs a new review ruling: {identifier}")
 181              if maintenance:
 182                  if prior and prior["mapping"]["review_sha256"] == mapping["review_sha256"]:
 183                      raise ValueError(f"semantic change needs a new review artifact: {identifier}")
 184                  check_mapping_review(mapping, reviews[mapping["review_sha256"]])
 185              if state == "stale" and not withdrawal:
 186                  raise ValueError(f"new mapping has an unknown endpoint or stale evidence: {identifier}")
 187          if withdrawal and changed:
 188              fields = {"disposition", "reviewer", "ruling", "review_sha256"}
 189              old = prior["mapping"] if prior else {}
 190              if (not maintenance or not prior or
 191                      {key: value for key, value in old.items() if key not in fields} !=
 192                      {key: value for key, value in mapping.items() if key not in fields}):
 193                  raise ValueError(f"withdrawal must preserve the preceding assertion: {identifier}")
 194          accepted[identifier] = {"state": "withdrawn" if withdrawal else state, "mapping": mapping}
 195      for identifier, row in last.items():
 196          if identifier not in accepted:
 197              accepted[identifier] = {"state": "stale", "mapping": row["mapping"]}
 198          if accepted[identifier] != row:
 199              history[encode(row)] = row
 200      return {
 201          "format": FORMAT,
 202          "revision": revision,
 203          "tree": git(root, "rev-parse", f"{revision}^{{tree}}").decode().strip(),
 204          "facts_sha256": digest(facts_bytes),
 205          "scope": sorted(set(prefixes)),
 206          "inventory": inventory,
 207          "structure": facts,
 208          "mappings": accepted,
 209          "history": [history[key] for key in sorted(history)],
 210      }
 211  
 212  
 213  def check_mapping_review(mapping: dict, raw: bytes) -> None:
 214      reviewed = {key: value for key, value in mapping.items() if key != "review_sha256"}
 215      expected = {
 216          "format": "devtools-ontology-review/1",
 217          "mapping_sha256": digest(encode(reviewed)),
 218          "author": mapping["author"],
 219          "reviewer": mapping["reviewer"],
 220          "ruling": mapping["ruling"],
 221          "disposition": mapping.get("disposition", "accepted"),
 222      }
 223      if json.loads(raw) != expected:
 224          raise ValueError(f"ruling does not bind the selected mapping: {mapping['id']}")
 225  
 226  
 227  def renamed_paths(root: Path, old: str, new: str) -> dict[str, str]:
 228      fields = iter(git(root, "diff", "--name-status", "-z", "-M100%", old, new).split(b"\0")[:-1])
 229      moves = {}
 230      for status in fields:
 231          path = os.fsdecode(next(fields))
 232          if status.startswith((b"R", b"C")):
 233              target = os.fsdecode(next(fields))
 234              if status == b"R100":
 235                  moves[path] = target
 236      return moves
 237  
 238  
 239  def mechanical_move(old: dict, new: dict, moves: dict[str, str]) -> bool:
 240      if not moves:
 241          return False
 242      updated = [{**locator, "path": moves.get(locator["path"], locator["path"])} for locator in old["evidence"]]
 243      return old["evidence"] != updated and {**old, "evidence": updated} == new
 244  
 245  
 246  @contextmanager
 247  def selected_checkout(root: Path, staged: bool, base: str | None):
 248      """Materialize a clean, isolated checkout of the staged index or committed tip."""
 249      if not staged and base is None:
 250          yield root
 251          return
 252      head = git(root, "rev-parse", "--verify", "HEAD").decode().strip()
 253      if base:
 254          git(root, "merge-base", "--is-ancestor", base, head)
 255      selected_tree = git(root, "write-tree", selected_index=True).decode().strip() if staged else None
 256      env = dict(git_environment(), GIT_CONFIG_GLOBAL=os.devnull)
 257      with TemporaryDirectory(prefix="ontology-view-") as folder:
 258          checkout = Path(folder).resolve()
 259          subprocess.run(["git", "clone", "--quiet", "--shared", "--no-checkout", "--",
 260                          str(root), str(checkout)], env=env, check=True)
 261          revision = head
 262          if selected_tree:
 263              env.update(GIT_AUTHOR_DATE="2000-01-01T00:00:00Z", GIT_COMMITTER_DATE="2000-01-01T00:00:00Z")
 264              revision = subprocess.check_output(
 265                  ["git", "-C", str(checkout), "-c", "user.name=dev-tools view",
 266                   "-c", "user.email=ontology@dev-tools.invalid", "commit-tree", selected_tree,
 267                   "-p", head, "-m", "Staged ontology source view"],
 268                  env=env, text=True,
 269              ).strip()
 270          subprocess.run(["git", "-C", str(checkout), "-c", f"core.hooksPath={os.devnull}",
 271                          "checkout", "--quiet", "--detach", revision], env=env, check=True)
 272          yield checkout
 273  
 274  
 275  def view_bytes(root: Path, path: Path) -> bytes:
 276      relative = relative_path(path.as_posix())
 277      name = root / relative
 278      if any(part.is_symlink() for part in (name, *name.parents) if part.is_relative_to(root)):
 279          raise ValueError(f"selected view file must not be a symlink: {relative}")
 280      return name.read_bytes()
 281  
 282  
 283  def previous_snapshot(root: Path, path: Path, maintenance: bool) -> bytes:
 284      if not maintenance:
 285          return path.read_bytes()
 286      source = path.resolve()
 287      admin = Path(os.fsdecode(git(root, "rev-parse", "--absolute-git-dir").rstrip(b"\n"))) / "dvt-ontology"
 288      if source.parent == admin.resolve():
 289          match = re.fullmatch(r"snapshot-([a-f0-9]{64})\.json", source.name)
 290          raw = source.read_bytes()
 291          if not match or digest(raw) != match[1]:
 292              raise ValueError("invalid content-addressed prior ontology snapshot")
 293          return raw
 294      if source.is_relative_to(root):
 295          name = source.relative_to(root).as_posix()
 296          header = git(root, "--literal-pathspecs", "ls-tree", "HEAD", "--", name)
 297          if not header.startswith((b"100644 blob ", b"100755 blob ")):
 298              raise ValueError("an in-repository preceding snapshot must be tracked at HEAD")
 299          return git(root, "show", f"HEAD:{name}")
 300      return source.read_bytes()
 301  
 302  
 303  def check_consultation(root: Path, data: bytes, prior_bytes: bytes) -> None:
 304      row = json.loads(data)
 305      head = row.get("head")
 306      if (row.get("version") != 1 or not isinstance(head, str) or len(head) not in (40, 64)
 307              or any(ch not in "0123456789abcdef" for ch in head)
 308              or not isinstance(row.get("hits"), list) or not isinstance(row.get("query"), str)
 309              or not row["query"].strip()):
 310          raise ValueError("invalid consultation receipt")
 311      git(root, "merge-base", "--is-ancestor", head, "HEAD")
 312      if "ontology" in row:
 313          binding = row["ontology"]
 314          prior = json.loads(prior_bytes)
 315          if (not isinstance(binding, dict) or binding.get("sha256") != digest(prior_bytes)
 316                  or prior.get("revision") != head):
 317              raise ValueError("consultation refers to a different ontology snapshot")
 318  
 319  
 320  def check_current(result: dict) -> None:
 321      states = {row["state"] for row in result["mappings"].values()}
 322      if "stale" in states:
 323          raise ValueError("stale reviewed mappings prevent verified publication")
 324      dispositions = {row["disposition"] for row in result["inventory"].values()}
 325      if "unresolved" in dispositions or ("indexed" in dispositions and "active" not in states):
 326          raise ValueError("unresolved source or missing mappings prevent verified publication")
 327  
 328  
 329  def publish(path: Path, data: bytes) -> None:
 330      stream = NamedTemporaryFile(dir=path.parent, prefix=f".{path.name}.", delete=False)
 331      temporary = Path(stream.name)
 332      try:
 333          with stream:
 334              stream.write(data)
 335              stream.flush()
 336              os.fsync(stream.fileno())
 337          temporary.replace(path)
 338      finally:
 339          temporary.unlink(missing_ok=True)
 340  
 341  
 342  def main() -> None:
 343      parser = argparse.ArgumentParser(description=__doc__)
 344      parser.add_argument("--root", type=Path, required=True, help="Git checkout for the fact revision")
 345      producer = parser.add_mutually_exclusive_group(required=True)
 346      producer.add_argument("--facts", type=Path, help="components_index.py facts --modules JSON")
 347      producer.add_argument("--exporter", type=Path, help="component index script for the selected Git view")
 348      parser.add_argument("--mappings", type=Path, required=True, help="JSON list of reviewed mappings")
 349      parser.add_argument("--source", action="append", required=True, help="Git-relative source path or directory")
 350      parser.add_argument("--previous", type=Path, help="previous snapshot to reconcile")
 351      parser.add_argument("--review", type=Path, action="append", default=[],
 352                          help="review artifact referenced by mapping digest")
 353      parser.add_argument("--output", type=Path)
 354      parser.add_argument("--check-only", action="store_true", help="report the verified view without publishing it")
 355      parser.add_argument("--consultation", type=Path, help="repository-relative search receipt for maintenance")
 356      views = parser.add_mutually_exclusive_group()
 357      views.add_argument("--staged", action="store_true", help="verify the Git index in an isolated checkout")
 358      views.add_argument("--hook-view", action="store_true",
 359                         help="verify the staged or committed view supplied by commit checks")
 360      views.add_argument("--range-base", help="verify the committed tip against a preceding snapshot revision")
 361      parser.add_argument("--require-current", action="store_true",
 362                          help="refuse publication while any mapping has lost its reviewed evidence")
 363      args = parser.parse_args()
 364      maintenance = args.staged or args.hook_view or args.range_base is not None
 365      if args.check_only == (args.output is not None):
 366          parser.error("choose one of --output or --check-only")
 367      if args.range_base == "":
 368          parser.error("--range-base needs a Git revision")
 369      if (args.staged or args.hook_view) and not args.check_only:
 370          parser.error("staged and hook views only support --check-only")
 371      if maintenance and not all((args.exporter, args.previous, args.consultation)):
 372          parser.error("selected-view maintenance requires --exporter, --previous and --consultation")
 373  
 374      try:
 375          if args.output and args.output.is_symlink():
 376              raise ValueError("snapshot output must not be a symlink")
 377          if args.output and args.output.exists() and (
 378              args.previous is None or args.previous.resolve() != args.output.resolve()
 379          ):
 380              raise ValueError("replacing a snapshot requires passing it as --previous")
 381          root = args.root.resolve()
 382          prior_bytes = previous_snapshot(root, args.previous, maintenance) if args.previous else None
 383          previous = json.loads(prior_bytes) if prior_bytes is not None else None
 384          staged = args.staged
 385          base_arg = args.range_base
 386          if args.hook_view:
 387              hook_view = os.environ.get("DVT_COMMIT_CHECK_VIEW")
 388              hook_tip = os.environ.get("DVT_COMMIT_CHECK_TIP")
 389              if hook_view not in ("staged", "range") or hook_tip != git(root, "rev-parse", "HEAD").decode().strip():
 390                  raise ValueError("hook view requires the commit check's selected view and tip")
 391              staged = hook_view == "staged"
 392              if not staged:
 393                  base_arg = previous["revision"]
 394          if args.consultation and not maintenance:
 395              raise ValueError("--consultation requires a maintenance view")
 396          if base_arg:
 397              base = git(root, "rev-parse", "--verify", "--end-of-options", base_arg + "^{commit}").decode().strip()
 398              if not isinstance(previous, dict) or previous.get("revision") != base:
 399                  raise ValueError("range base must match the preceding snapshot revision")
 400          else:
 401              base = None
 402          with selected_checkout(root, staged, base) as view:
 403              if maintenance:
 404                  check_consultation(view, view_bytes(view, args.consultation), prior_bytes)
 405              if args.facts:
 406                  facts_bytes = args.facts.read_bytes()
 407              else:
 408                  exporter = args.exporter.resolve()
 409                  if maintenance and exporter.is_relative_to(root):
 410                      exporter = view / exporter.relative_to(root)
 411                  facts_bytes = subprocess.check_output(
 412                      [sys.executable, str(exporter), "--root", str(view), "facts", "--modules"],
 413                      cwd=view, env=git_environment(),
 414                  )
 415              read = (lambda path: view_bytes(view, path)) if maintenance else Path.read_bytes
 416              reviews = {digest(raw): raw for raw in map(read, args.review)}
 417              result = snapshot(view, facts_bytes, json.loads(read(args.mappings)),
 418                                args.source, previous, reviews, maintenance=maintenance)
 419              if maintenance or args.require_current or args.check_only:
 420                  check_current(result)
 421              data = encode(result)
 422              if args.check_only:
 423                  result_view = "staged" if staged else "range" if base else "committed"
 424                  print(json.dumps({"view": result_view, "base": previous["revision"] if previous else None,
 425                                    "revision": result["revision"], "tree": result["tree"],
 426                                    "snapshot_sha256": digest(data)}))
 427              else:
 428                  publish(args.output, data)
 429      except (AttributeError, OSError, ValueError, KeyError, TypeError, subprocess.CalledProcessError) as exc:
 430          parser.exit(2, f"ontology snapshot: {exc}\n")
 431  
 432  
 433  if __name__ == "__main__":
 434      main()
```

## devtools/ontology_snapshot.py
Blob SHA-256 9a5cf7ce6b946629e6f289b5e214756fbc6bbc9715d191448448e8b08bed2cdb at 11abff45b7b2be8e5ff886ac672278b2542102fe.

```text
   1  """Run the delivered ontology snapshot command from a development checkout."""
   2  
   3  from pathlib import Path
   4  import runpy
   5  
   6  
   7  if __name__ == "__main__":
   8      runpy.run_path(str(Path(__file__).resolve().parents[1] /
   9                         "skills/components/scripts/ontology_snapshot.py"), run_name="__main__")
```

## skills/components/scripts/components_index.py
Blob SHA-256 448b591c3c700cfbf5d7d66b4ebea9d9302e71c01c52a26e86bc86c2d00c0e9c at 11abff45b7b2be8e5ff886ac672278b2542102fe.

```text
1453  def search_inputs(root: Path, tree: str | None, settings: dict | None = None) -> dict[str, bytes]:
1454      """Read counted modules and structured evidence from one tree, index tree, or checkout."""
1455      settings = SETTINGS if settings is None else settings
1456      source_dirs = [settings['package_dir'].strip('/')]
1457      if settings['count_extra_dirs']:
1458          source_dirs.extend(settings['extra_source_dirs'])
1459      directories = [Path(os.path.normpath(root / d)).relative_to(root) for d in source_dirs]
1460      docs = settings['docs_dir'].strip('/') + '/'
1461      records = tuple(docs + name + '/' for name in ('receipts', 'decisions', 'overrides'))
1462      def wanted(name):
1463          if name in {docs + 'COMPONENTS.md', docs + 'search-rules.json'}:
1464              return True
1465          if name.endswith('.json') and any(name.startswith(prefix) and '/' not in name[len(prefix):] for prefix in records):
1466              return True
1467          if not name.endswith('.py'):
1468              return False
1469          path = Path(name)
1470          return any(path.is_relative_to(d) and counted_source(path.relative_to(d)) for d in directories)
1471      if tree is not None:
1472          return files_at(root, tree, [name for name in tree_files(root, tree) if wanted(name)])
1473      names = set(git_paths(root, 'ls-files', '-z', '--cached', '--others', '--exclude-standard'))
1474      files = {}
1475      for name in names:
1476          if name and wanted(name):
1477              path = root / name
1478              if path.is_file() and not any(p.is_symlink() for p in (path, *path.parents) if p.is_relative_to(root)):
1479                  files[name] = path.read_bytes()
1480      return files
1491  def search_json(path, raw):
1492      try:
1493          return json.loads(raw)
1494      except ValueError as exc:
1495          raise SearchInputError(f'{path}: {exc}') from exc
1540  def search_records(files, kind, docs=None, *, baseline=False):
1541      """Only a complete valid record can supply evidence, even in the comparison's parent."""
1542      prefix = (BASE if docs is None else docs) + kind + '/'
1543      for path, raw in sorted(files.items()):
1544          if path.startswith(prefix) and path.endswith('.json'):
1545              identifier = path[len(prefix):-5]
1546              try:
1547                  record = search_json(path, raw)
1548                  if not isinstance(record, dict) or not re.fullmatch(r'[A-Za-z0-9_-]+', identifier) or record.get('version') != 1:
1549                      raise SearchInputError(f'{path}: invalid version or record id')
1550                  validate_search_record(kind, identifier, record)
1551              except (SearchFinding, SearchInputError):
1552                  if baseline:
1553                      continue
1554                  raise
1555              yield identifier, record
1565  def view_file(root: Path, tree: str | None, name: str) -> bytes | None:
1566      # Read a regular file in this view, including an untracked working copy.
1567      relative = Path(name)
1568      if relative.is_absolute() or '..' in relative.parts:
1569          raise ValueError(f'expected a project-relative path: {name}')
1570      name = relative.as_posix()
1571      if tree is not None:
1572          field = git_bytes(root, '--literal-pathspecs', 'ls-tree', '-z', tree, '--', name)
1573          if field.startswith((b'100644 blob ', b'100755 blob ')):
1574              return files_at(root, tree, [name])[name]
1575      else:
1576          path = root / relative
1577          if path.is_file() and not any(p.is_symlink() for p in (path, *path.parents) if p.is_relative_to(root)):
1578              return path.read_bytes()
1579      return None
1585          config = '.claude/skills/process-phase/scripts/phase_tool.settings.json'
1586          receipt = json.loads(view_file(root, tree, '.devtools-receipt.json') or b'{}')
1587          for dest, row in receipt.get('files', {}).items():
1588              if isinstance(row, dict) and row.get('origin') == 'skills/phase/process-phase/scripts/phase_tool.py':
1589                  config = Path(dest).with_suffix('.settings.json').as_posix()
1590                  break
1591      settings = json.loads(view_file(root, tree, config) or b'{}')
1592      if not isinstance(settings, dict) or not isinstance(settings.get('planning_dir', ''), str):
1593          raise ValueError(f'{config}: expected an object with an optional planning_dir string')
1594      planning = Path(settings.get('planning_dir', '.planning'))
1595      name = (planning / 'DECISIONS.md').as_posix()
1596      register = view_file(root, tree, name)
1597      if register is None and view_file(root, tree, (planning / 'STATE.md').as_posix()) is None:
1598          return name, None
1599      # Same row grammar as phase_tool.DEC_ROW, including its DEC-NNN width.
1600      return name, set(re.findall(r'^\|\s*(DEC-\d{3})\s*\|', (register or b'').decode('utf-8'), re.M))
1601  
1602  
1603  def search_facts(root, files, revision, docs=None, *, tree=None, baseline=False):
1604      docs = BASE if docs is None else docs
1605      modules = sorted(path for path in files if path.endswith('.py'))
1606      entries = parse_components(files.get(docs + 'COMPONENTS.md', b'').decode('utf-8'))
1607      facts = {'module': [{'path': p} for p in modules],
1608               'assigned': [{'path': p} for p in modules if any(covers(e, p) for e in entries)]}
1609      def add(relation, **roles):
1610          facts.setdefault(relation, []).append(roles)
1611      observed_by_receipt = {}
1612      eligible = set()
1613      ancestry = {}
1614      prior_sources = {}
1615  
1616      def search_sources(view):
1617          return {path: raw for path, raw in view.items()
1618                  if path.endswith('.py') or path == docs + 'COMPONENTS.md'}
1619  
1620      for receipt, row in search_records(files, 'receipts', docs, baseline=baseline):
1621          head = row['head']
1622          observed = set(row['modules'])
1623          observed_by_receipt[receipt] = observed
1624          if head not in ancestry:
1625              ancestry[head] = git(root, 'merge-base', head, revision, check=False).strip() == head
1626          binding = row.get('ontology')
1627          current = True
1628          if binding:
1629              raw = view_file(root, tree, binding['path'])
1630              current = raw is not None and hashlib.sha256(raw).hexdigest() == binding['sha256']
1631              if current and ancestry[head]:
1632                  snapshot = search_json(binding['path'], raw)
1633                  if head not in prior_sources:
1634                      prior_sources[head] = search_sources(search_inputs(root, head))
1635                  current = (isinstance(snapshot, dict) and snapshot.get('revision') == head
1636                             and search_sources(files) == prior_sources[head])
1637          if ancestry[head] and current:
1638              eligible.add(receipt)
1639              add('eligible', receipt=receipt)
1640          for path in sorted(observed):
1641              add('observed', receipt=receipt, path=path)
1642      omitted = set()
1643      for decision, row in search_records(files, 'decisions', docs, baseline=baseline):
1644          add('known_decision', decision=decision)
1645          citations = row['receipts']
1646          add('unresolved_receipts', decision=decision, count=sum(r not in eligible for r in citations))
1647          for receipt in citations:
1648              add('decision_receipt', decision=decision, receipt=receipt)
1649          for path in row['files']:
1650              add('decision_file', decision=decision, path=path)
1651              for receipt in citations:
1652                  if receipt in observed_by_receipt and path not in observed_by_receipt[receipt]:
1653                      omitted.add((receipt, path))
1654      for receipt, path in sorted(omitted):
1655          add('omitted', receipt=receipt, path=path)
1656      overrides = {}
1657      records = list(search_records(files, 'overrides', docs, baseline=baseline))
1658      if records:
1659          register, decision_ids = phase_register(root, tree)
1660      for identifier, row in records:
1661          reason = row['reason']
1662          if decision_ids is not None and str(row.get('decision', '')) not in decision_ids:
1663              if baseline:
1664                  continue
1665              raise SearchFinding(f'override {identifier} needs a decision id in {register}')
1666          for path in row['files']:
1667              add('overridden', path=path)
1668              overrides[path] = f'override {identifier}: {shown(path)}: {shown(reason)}'
1669      return facts, overrides, entries
1820                  if path in files:
1821                      evidence[path] = files[path]
1822          brief_facts, _, _ = search_facts(root, evidence, revision)
1823          brief_facts.update(brief=[{'brief': 'input'}],
1824                             brief_decision=[{'brief': 'input', 'decision': d} for d in decisions],
1825                             allowed=[{'brief': 'input', 'path': p} for p in record_strings(meta, 'files')])
1826          comparison = {'label': 'brief', 'head': brief_facts}
1827          comparison.update(project_search_rules(files, BASE))
1828          code = judge_search(root, [comparison], stdout=diagnostics)
1829          if code:
1830              return code
1831          print('brief sha256:', hashlib.sha256(raw).hexdigest(), file=diagnostics, flush=True)
1832      if args.run:
1833          argv = [raw.decode('utf-8') if word == '{brief}' else word for word in args.run]
1834          return subprocess.run(argv, input=None if '{brief}' in args.run else raw).returncode
1835      return 0
1836  
1837  
1838  def record_search(root: Path, query: str, hits: list[dict], ontology=None) -> str:
1839      """Publish a complete receipt under an independent id for each explicit search."""
1840      receipt = {'query': query,
1841                 'time': datetime.datetime.now(datetime.timezone.utc).isoformat(),
1842                 'head': git(root, 'rev-parse', '--verify', 'HEAD').strip(),
1843                 'modules': sorted(counted_modules(root)), 'hits': hits}
1844      if ontology is not None:
1845          receipt['ontology'] = ontology
1846      return write_record(root, 'receipts', receipt)
1847  
1848  
1849  def write_record(root, kind, record):
1850      identifier = uuid.uuid4().hex
1851      record = dict(record, version=1, id=identifier)
1852      folder = root / BASE / kind
1853      if not folder.resolve().is_relative_to(root.resolve()):
1854          raise ValueError(f'{kind} directory must be inside the project')
1855      folder.mkdir(parents=True, exist_ok=True)
1856      target = folder / (identifier + '.json')
1857      temporary = target.with_suffix('.tmp')
1858      try:
1859          with temporary.open('x', encoding='utf-8') as stream:
1885      for hit in external:
1886          hit['text'] += ' ' + ' '.join(e.get('does', '') + ' ' + e.get('verbs', '')
1887                                       for e in entries if hit['id'] in values(e, 'external'))
1888      words = tokens(query).difference(exclude_terms)
1889      ranked = []
1890      for hit in hits + external + modules:
1891          hit['matched'] = sorted(words.intersection(SPLIT.get(hit['text']) or tokens(hit['text'])))
1892          overlap = len(hit['matched'])
1893          if overlap:
1894              ranked.append((overlap, hit))
1895              if hit['kind'] == 'module':
1896                  found = []
1897                  for symbol in hit['symbols']:
1898                      symbol = {**symbol, 'matched': sorted(words.intersection(tokens(symbol['text'])))}
1899                      if symbol['matched']:
1900                          found.append(symbol)
1901                  hit['symbols'] = sorted(found, key=lambda s: (-len(s['matched']), s['line']))
1902      order = {'subsystem': 0, 'component': 1, 'external': 2, 'module': 3}
1903      # On a tie a retired component comes after the others: the first hit is the one to call.
1904      ranked.sort(key=lambda pair: (-pair[0], order[pair[1]['kind']], pair[1].get('retired', False), pair[1]['id']))
1905      return [h for _, h in ranked[:None if limit is None else max(0, limit)]]
1906  
1907  
1908  def ontology_search(root: Path, path: str, query: str, entries: list[dict], limit: int):
1909      """Look up exact IDs in current reviewed assertions and show their source provenance."""
1910      relative = Path(path)
1911      if relative.is_absolute() or '..' in relative.parts or relative == Path('.'):
1912          raise SearchInputError("expected a project-relative ontology snapshot path")
1913      raw = view_file(root, None, path)
1914      if raw is None:
1915          raise SearchInputError("ontology snapshot must be a regular project-relative file")
1916      data = search_json(path, raw)
1917      revision = git(root, 'rev-parse', '--verify', 'HEAD').strip()
1918      tree = git(root, 'rev-parse', '--verify', 'HEAD^{tree}').strip()
1919      if (not isinstance(data, dict) or data.get('format') != 'devtools-ontology/1'
1920              or data.get('revision') != revision or data.get('tree') != tree
1921              or git(root, 'status', '--porcelain', '--untracked-files=no')):
1922          raise SearchInputError("ontology snapshot does not match the clean current Git view")
1923  
1924      available = {entry['id']: entry for entry in entries if not subsystem(entry) and not is_retired(entry)}
1925      requested = query.strip().casefold()
1926      ranked = {}
1927      supported = {}
1928      source_bytes = {}
1929  
1930      def offer(component, authority, summary, mapping):
1931          score = (component.casefold() == requested, authority)
1932          hit = {'kind': 'component', 'id': component, 'summary': summary, 'matched': [query]}
1933          supported.setdefault(component, {})[mapping] = summary
1934          if component not in ranked or score > ranked[component][0]:
1935              ranked[component] = (score, hit)
1936  
1937      try:
1938          rows = data['mappings']
1939          inventory = data['inventory']
1940          if not isinstance(rows, dict) or not isinstance(inventory, dict):
1941              raise ValueError("expected mapping and census objects")
1942          unknown = sum(row['disposition'] in ('unresolved', 'unsupported') for row in inventory.values())
1943          stale = sum(row['state'] == 'stale' for row in rows.values())
1944          if any(row['state'] not in ('active', 'stale', 'withdrawn') for row in rows.values()):
1945              raise ValueError("invalid mapping state")
1946          for identifier, row in sorted(rows.items()):
1947              if row['state'] != 'active':
1948                  continue
1949              mapping = row['mapping']
1950              for field in ('ruling', 'author', 'reviewer', 'responsibility', 'assertion', 'review_sha256'):
1951                  if not isinstance(mapping[field], str) or not mapping[field].strip():
1952                      raise ValueError(f"invalid reviewed mapping field: {field}")
1953              if (not re.fullmatch(r'[0-9a-f]{64}', mapping['review_sha256'])
1954                      or mapping['author'].strip() == mapping['reviewer'].strip()
1955                      or not mapping['evidence']):
1956                  raise ValueError("mapping has no independent ruling and source evidence")
1957              spans = []
1958              for loc in mapping['evidence']:
1959                  filename = loc['path']
1960                  if filename not in source_bytes:
1961                      blob = view_file(root, tree, filename)
1962                      source_bytes[filename] = (hashlib.sha256(blob).hexdigest(), len(blob.splitlines())) if blob else None
1963                  item = source_bytes[filename]
1964                  if (not item or item[0] != loc['sha256'] or type(loc['start']) is not int
1965                          or type(loc['end']) is not int or not 1 <= loc['start'] <= loc['end'] <= item[1]):
1966                      raise ValueError(f"reviewed source locator is stale: {filename}")
1967                  spans.append(f'{shown(filename)}:{loc["start"]}-{loc["end"]}')
1968              locations = ', '.join(spans)
1969              relation = mapping['relation']
1970              names = mapping['components']
1971              if ((relation, len(names)) not in {('owns', 1), ('delegates', 2)}
1972                      or len(set(names)) != len(names) or any(name not in available for name in names)):
1973                  raise ValueError("reviewed mapping has invalid component endpoints")
1974              subject = names[0]
1975              target = f' -> {names[1]}' if relation == 'delegates' else ''
1976              summary = (f'{relation} {subject}{target}: {mapping["assertion"]} '
1977                         f'[{locations}; ruling {mapping["ruling"]}]')
1978              identifiers = {identifier, mapping['responsibility'], *names}
1979              if requested not in {name.casefold() for name in identifiers}:
1980                  continue
1981              for position, component in enumerate(names):
1982                  alias = f'delegate target: {summary}' if position == 1 else summary
1983                  offer(component, 3 if relation == 'owns' else 2 - position, alias, identifier)
1984      except (AttributeError, IndexError, KeyError, TypeError, ValueError) as exc:
1985          raise SearchInputError(f'invalid ontology snapshot: {exc}') from exc
1986  
1987      ordered = sorted(ranked.values(), key=lambda item: (
1988          *(-value for value in item[0]), item[1]['id'],
1989      ))[:max(0, limit)]
1990      hits = [hit for _, hit in ordered]
1991      selected = {hit['id'] for hit in hits}
1992      relations = [f'additional reviewed assertion: {component}: {summary}'
1993                   for component in sorted(selected)
1994                   for summary in supported.get(component, {}).values()
1995                   if summary != ranked[component][1]['summary']]
1996      try:
1997          observed = data['structure']['evidence']
1998          for key, label, field in (('component_uses', 'imports', 'imports'), ('component_runs', 'loads', 'loads')):
1999              for edge in observed.get(key, []):
2000                  caller, callee = edge['caller'], edge['callee']
2001                  if caller in selected and callee in selected and edge[field]:
2002                      sources = json.dumps(edge[field], ensure_ascii=True)
2003                      relations.append(f'observed {label}: {caller} -> {callee} [{sources}]')
2004      except (AttributeError, KeyError, TypeError) as exc:
2005          raise SearchInputError(f'invalid ontology structural evidence: {exc}') from exc
2006      binding = {'path': Path(path).as_posix(), 'sha256': hashlib.sha256(raw).hexdigest(),
2007                 'mappings': sorted({key for component in selected for key in supported.get(component, {})})}
2008      return hits, binding, sorted(set(relations)), (
2009          f'ontology coverage: {unknown} unsupported or unresolved paths, {stale} stale mappings'
2010      )
2011  
2012  
2013  def coverage_line(root: Path, entries: list[dict]) -> str:
2014      unassigned, total = coverage(root, entries)
2015      _, versions = recorded_external(root)
2016      external = ', '.join(f'{k} {v}' for k, v in versions.items()) or 'none'
2017      return f'coverage: {total - len(unassigned)}/{total} {counted_dirs()} modules assigned to components; external: {external}'
2018  
2019  
2020  def generated_paths(root: Path) -> set[str]:
2021      return {p.relative_to(root).as_posix() for folder in ('modules', 'external')
2022              for p in (root / BASE / folder).glob('*.md')}
2023  
2024  
2025  def external_skips(root: Path) -> dict[str, str]:
2026      """Explain recorded inventories that cannot be reproduced by this installation."""
2027      config = external_config(root)
2028      _, versions = recorded_external(root)
2029      skipped = {}
2030      for name in sorted(config.keys() & versions.keys()):
2031          try:
2032              installed = metadata.version(name)
2033          except metadata.PackageNotFoundError:
2034              installed = None
2035          if installed != versions[name]:
2036              relative = f'external/{name}.md'
2037              skipped[BASE + relative] = (
2038                  f'skipped {relative}: installed {installed or "none"} != recorded {versions[name]}')
2039      return skipped
2040  
2041  
2042  def generated_bytes(text: str) -> bytes:
2043      """A generated file's text as it is written and checked: UTF-8, with a module name that is not UTF-8 (held as
2044      os.fsdecode spells it) written with a backslash escape in place of the byte, as the output prints it."""
2045      return text.encode('utf-8', errors='backslashreplace')
2046  
2047  
2048  def stale_files(root: Path, files: dict[str, str] | None = None) -> list[str]:
2049      """Return sorted stale or missing index paths without writing or printing."""
2050      if files is None:
2051          files, _ = build_index(root)
2052      stale = generated_paths(root) - files.keys()
2053      different = [name for name, text in files.items()
2054                   if not (root / name).is_file() or (root / name).read_bytes() != generated_bytes(text)]
2055      return sorted((set(different) | stale) - external_skips(root).keys())
3044      reach.add_argument('--revision')
3045      reach.add_argument('--scenario', type=Path)
3046      reach.add_argument('--argv-json')
3047      reach.add_argument('--explain-limits', action='store_true', help='report the budget and cause of a typed limit')
3048      reach.add_argument('--gnd-python', default=sys.executable)
3049      commands.add_parser('write')
3050      commands.add_parser('init')
3051      find = commands.add_parser('search')
3052      find.add_argument('words', nargs='+')
3053      find.add_argument('--record', action='store_true', help='write a search receipt under the index')
3054      find.add_argument('--limit', type=int, default=5)
3055      find.add_argument('--explain', action='store_true', help='show the query words each hit matched')
3056      find.add_argument('--ontology', metavar='PATH', help='look up an exact ID in a current ontology snapshot')
3057      find.add_argument('--no-cache', action='store_true', help='the same as --no-cache before the command')
3058      decide = commands.add_parser('decision', help='record a reuse decision for named files')
3059      decide.add_argument('--file', action='append', required=True)
3060      decide.add_argument('--receipt', action='append', required=True)
3061      decide.add_argument('--action', choices=('reuse', 'adapt', 'new'), required=True)
3062      decide.add_argument('--reason', required=True)
3063      brief = commands.add_parser('brief', help='write or check a coder brief')
3064      command = brief.add_mutually_exclusive_group(required=True)
3065      command.add_argument('--check', dest='brief_check', type=Path)
3066      command.add_argument('--write', type=Path)
3067      brief.add_argument('--decision', action='append')
3068      brief.add_argument('--file', action='append')
3069      brief.add_argument('--run', nargs=argparse.REMAINDER, help='give the checked bytes to this command')
3070      stats = commands.add_parser('stats')
3071      stats.add_argument('--write-baseline', action='store_true')
3072      stubs = commands.add_parser('draft')
3073      stubs.add_argument('--only', default='', help='only modules whose path starts with this')
3074      stubs.add_argument('--by-importers', action='store_true', help='most-imported modules first')
3143              identifier = write_record(args.root, 'decisions', {'action': args.action, 'reason': args.reason,
3144                                        'files': search_file_paths(args.root, args.file), 'receipts': args.receipt})
3145              print('decision:', identifier)
3146              return 0
3147          if args.command == 'brief':
3148              return check_search_brief(args.root, args)
3149          if args.command == 'search':
3150              if args.ontology is not None:
3151                  if args.limit < 1:
3152                      raise SearchInputError('ontology search requires a positive hit limit')
3153                  query = ' '.join(args.words)
3154                  entries = read_components(args.root)
3155                  hits, binding, relations, ontology_coverage = ontology_search(args.root, args.ontology, query, entries, args.limit)
3156                  for hit in hits:
3157                      reason = f' [{", ".join(hit["matched"])}]' if args.explain else ''
3158                      print(f'component {hit["id"]}{reason}: {hit["summary"]}')
3159                  for relation in relations:
3160                      print(relation)
3161                  if not hits:
3162                      print('ontology abstains: no supported component matched')
3163                  print(ontology_coverage)
3164                  if args.record:
3165                      displayed = [{'kind': hit['kind'], 'id': hit['id']} for hit in hits]
3166                      print('receipt:', record_search(args.root, query, displayed, binding))
3167                  return 0
3168              hits = search(args.root, ' '.join(args.words), None, cache=not args.no_cache)
3169              displayed = []
3170              budget = 7000
3171              total = len(tokens(' '.join(args.words)))
3172  
3173              def why(hit):
```

## tests/test_ontology_snapshot.py
Blob SHA-256 42b22dcbe41b3101b135de6cfc80604e632bdf80ebf3547d304066313f109625 at 11abff45b7b2be8e5ff886ac672278b2542102fe.

```text
   1  import hashlib
   2  import json
   3  import shlex
   4  from pathlib import Path
   5  import subprocess
   6  import sys
   7  
   8  
   9  CLI = Path(__file__).resolve().parents[1] / "devtools/ontology_snapshot.py"
  10  
  11  
  12  def git(root, *args):
  13      return subprocess.check_output(["git", "-C", str(root), *args], text=True).strip()
  14  
  15  
  16  def test_mutations_and_atomic_refusal(tmp_path):
  17      root = tmp_path / "repo"
  18      root.mkdir()
  19      git(root, "init", "-q")
  20      git(root, "config", "user.email", "test@example.org")
  21      git(root, "config", "user.name", "test")
  22      src = root / "src"
  23      src.mkdir()
  24      original = src / "original.py"
  25      original.write_text("def original():\n    return 1\n")
  26      (src / "opaque.rs").write_text("fn external() {}\n")
  27      mapping = {
  28          "id": "m1", "assertion": "Own the original operation",
  29          "components": ["sample.owner"], "relation": "owns",
  30          "responsibility": "original.operation", "author": "author",
  31          "reviewer": "reviewer", "ruling": "review-1",
  32          "evidence": [{"path": "src/original.py", "start": 1, "end": 2,
  33                        "sha256": hashlib.sha256(original.read_bytes()).hexdigest()}],
  34      }
  35      review = tmp_path / "review.md"
  36      review.write_text("Public fixture: two independently issued review rulings.\n")
  37      mapping["review_sha256"] = hashlib.sha256(review.read_bytes()).hexdigest()
  38      facts, mappings, output = [tmp_path / name for name in ("facts.json", "mappings.json", "snapshot.json")]
  39  
  40      def commit(paths):
  41          git(root, "add", "-A")
  42          git(root, "commit", "-qm", "fixture revision")
  43          payload = {"format": "devtools-facts/1", "revision": git(root, "rev-parse", "HEAD"), "facts": {
  44              "component_is_listed": [{"component": "sample.owner"}],
  45              "component_has_module": [{"component": "sample.owner", "path": path} for path in paths],
  46          }}
  47          facts.write_text(json.dumps(payload))
  48  
  49      def run(*options, code=0):
  50          result = subprocess.run(
  51              [sys.executable, str(CLI), "--root", str(root), "--facts", str(facts), "--mappings",
  52               str(mappings), "--review", str(review), "--source", "src", "--output", str(output), *options],
  53              capture_output=True, text=True,
  54          )
  55          assert result.returncode == code, result.stderr
  56          return json.loads(output.read_bytes()) if output.exists() else None
  57  
  58      commit(["src/original.py"])
  59      mappings.write_text(json.dumps([mapping]))
  60      for invalid in ({**mapping, "id": 7}, {
  61          **mapping,
  62          "evidence": [{"path": "src/opaque.rs", "start": 1, "end": 1,
  63                        "sha256": hashlib.sha256((src / "opaque.rs").read_bytes()).hexdigest()}],
  64      }):
  65          mappings.write_text(json.dumps([invalid]))
  66          run(code=2)
  67      mappings.write_text(json.dumps([mapping]))
  68      initial = run()
  69      assert initial["mappings"]["m1"]["state"] == "active"
  70      assert initial["inventory"]["src/opaque.rs"]["disposition"] == "unsupported"
  71      initial_bytes = output.read_bytes()
  72      run(code=2)
  73      assert output.read_bytes() == initial_bytes
  74      run("--previous", str(output))
  75      assert output.read_bytes() == initial_bytes
  76  
  77      original_facts = facts.read_bytes()
  78      omitted = json.loads(original_facts)
  79      omitted["facts"]["component_has_module"] = []
  80      facts.write_text(json.dumps(omitted))
  81      run("--previous", str(output), "--require-current", code=2)
  82      assert output.read_bytes() == initial_bytes
  83      facts.write_bytes(original_facts)
  84  
  85      added = src / "unknown.py"
  86      added.write_text("X = 1\n")
  87      commit(["src/original.py"])
  88      run("--previous", str(output), "--require-current", code=2)
  89      after_add = run("--previous", str(output))
  90      assert after_add["inventory"]["src/unknown.py"]["disposition"] == "unresolved"
  91      assert after_add["mappings"] == initial["mappings"]
  92  
  93      renamed = src / "renamed.py"
  94      original.rename(renamed)
  95      commit(["src/renamed.py"])
  96      before_rename = output.read_bytes()
  97      run("--previous", str(output), "--require-current", code=2)
  98      assert output.read_bytes() == before_rename
  99      after_rename = run("--previous", str(output))
 100      assert after_rename["mappings"]["m1"]["state"] == "stale"
 101      assert after_rename["history"] == [initial["mappings"]["m1"]]
 102      assert "src/original.py" not in after_rename["inventory"]
 103      stale_bytes = output.read_bytes()
 104      mappings.write_text("[]")
 105      run("--previous", str(output), "--require-current", code=2)
 106      assert output.read_bytes() == stale_bytes
 107  
 108      renewed = {**mapping, "evidence": [{**mapping["evidence"][0], "path": "src/renamed.py"}]}
 109      mappings.write_text(json.dumps([renewed]))
 110      before_unreviewed = output.read_bytes()
 111      run("--previous", str(output), code=2)
 112      assert output.read_bytes() == before_unreviewed
 113  
 114      renewed["ruling"] = "review-2"
 115      mappings.write_text(json.dumps([renewed]))
 116      assert run("--previous", str(output))["mappings"]["m1"]["state"] == "active"
 117      bad = {**renewed, "id": "dangling", "components": ["missing.owner"]}
 118      mappings.write_text(json.dumps([renewed, bad]))
 119      run("--previous", str(output), code=2)
 120      rollback = {**renewed, "ruling": mapping["ruling"]}
 121      mappings.write_text(json.dumps([rollback]))
 122      run("--previous", str(output), code=2)
 123      mappings.write_text(json.dumps([renewed]))
 124  
 125      (src / "nested").mkdir()
 126      moved = src / "nested" / "renamed.py"
 127      renamed.rename(moved)
 128      commit(["src/nested/renamed.py"])
 129      assert run("--previous", str(output))["mappings"]["m1"]["state"] == "stale"
 130  
 131      moved.unlink()
 132      commit([])
 133      assert run("--previous", str(output))["mappings"]["m1"]["state"] == "stale"
 134      before_refusal = output.read_bytes()
 135      bad = {**mapping, "id": "dangling", "components": ["missing.owner"]}
 136      mappings.write_text(json.dumps([renewed, bad]))
 137      run("--previous", str(output), code=2)
 138      assert output.read_bytes() == before_refusal
 139  
 140      mappings.write_text(json.dumps([renewed]))
 141      facts.unlink()
 142      run("--previous", str(output), code=2)
 143      assert output.read_bytes() == before_refusal
 144  
 145  
 146  def test_staged_and_range_maintenance_use_only_the_selected_view(tmp_path):
 147      root = tmp_path / "project"
 148      root.mkdir()
 149      git(root, "init", "-q")
 150      git(root, "config", "user.email", "test@example.org")
 151      git(root, "config", "user.name", "test")
 152      (root / "src").mkdir()
 153      source = root / "src/scan.py"
 154      source.write_text("def scan():\n    return 1\n")
 155      review = root / "review.md"
 156      review.write_text("Independent review 1\n")
 157      mapping = {
 158          "id": "scan", "assertion": "Own source scans", "relation": "owns",
 159          "responsibility": "scan.source", "components": ["sample.scans"],
 160          "author": "author", "reviewer": "reviewer", "ruling": "review-1",
 161          "review_sha256": hashlib.sha256(review.read_bytes()).hexdigest(),
 162          "evidence": [{"path": "src/scan.py", "start": 1, "end": 2,
 163                        "sha256": hashlib.sha256(source.read_bytes()).hexdigest()}],
 164      }
 165      mappings = root / "mappings.json"
 166      mappings.write_text(json.dumps([mapping]))
 167      git(root, "add", "-A")
 168      git(root, "commit", "-qm", "reviewed source")
 169      base = git(root, "rev-parse", "HEAD")
 170      exporter = tmp_path / "exporter.py"
 171      exporter.write_text(
 172          "import json, pathlib, subprocess, sys\n"
 173          "assert sys.argv[1:3] == ['--root', str(pathlib.Path.cwd())]\n"
 174          "head = subprocess.check_output(['git', 'rev-parse', 'HEAD'], text=True).strip()\n"
 175          "print(json.dumps({'format': 'devtools-facts/1', 'revision': head, 'facts': {"
 176          "'component_is_listed': [{'component': 'sample.scans'}], "
 177          "'component_has_module': [{'component': 'sample.scans', 'path': p.as_posix()} "
 178          "for p in pathlib.Path('src').glob('*.py')]}}))\n"
 179      )
 180      baseline = tmp_path / "verified.json"
 181      command = [sys.executable, str(CLI), "--root", str(root), "--source", "src",
 182                 "--exporter", str(exporter)]
 183  
 184      def run(*args, expected=0, reason=None):
 185          proc = subprocess.run([*command, *map(str, args)], text=True, capture_output=True)
 186          assert proc.returncode == expected, proc.stderr
 187          if reason:
 188              assert reason in proc.stderr
 189          return proc.stdout
 190  
 191      run("--mappings", mappings, "--review", review, "--output", baseline, "--require-current")
 192      original = baseline.read_bytes()
 193      state = root / ".git/dvt-ontology"
 194      state.mkdir()
 195      stored = state / f"snapshot-{hashlib.sha256(original).hexdigest()}.json"
 196      stored.write_bytes(original)
 197      receipt = root / "consultation.json"
 198      receipt.write_text(json.dumps({"version": 1, "head": base, "hits": [], "query": "scan.source",
 199                                     "ontology": {"sha256": hashlib.sha256(original).hexdigest()}}))
 200      options = ("--mappings", mappings.name, "--review", review.name,
 201                 "--consultation", receipt.name, "--previous", stored, "--check-only")
 202      config = root / ".devtools/commit-checks.settings.json"
 203      config.parent.mkdir()
 204      hook_command = [sys.executable, str(CLI), "--root", ".", "--source", "src",
 205                      "--exporter", str(exporter), *map(str, options), "--hook-view"]
 206      config.write_text(json.dumps({"commands": {"ontology maintenance": hook_command}}))
 207      checker = CLI.parent.parent / "skills/commit-checks/scripts/check.py"
 208  
 209      def hook(*flags, expected=0):
 210          proc = subprocess.run([sys.executable, str(checker), "--root", str(root), *flags],
 211                                text=True, capture_output=True)
 212          assert proc.returncode == expected, proc.stdout + proc.stderr
 213          assert f"ontology maintenance exited {expected}" in proc.stdout
 214  
 215      git(root, "add", receipt.name, config.relative_to(root))
 216      git(root, "mv", "src/scan.py", "src/moved.py")
 217      moved = root / "src/moved.py"
 218      mapping["evidence"][0]["path"] = "src/moved.py"
 219      mappings.write_text(json.dumps([mapping]))
 220      run("--staged", *options, expected=2, reason="stale reviewed mappings")
 221      hook("--staged", expected=2)
 222      git(root, "add", mappings.name)
 223      verified = json.loads(run("--staged", *options))
 224      stored.write_bytes(b"changed")
 225      run("--staged", *options, expected=2, reason="invalid content-addressed prior")
 226      stored.write_bytes(original)
 227      assert verified["tree"] == git(root, "write-tree")
 228      assert verified["view"] == "staged" and verified["base"] == base
 229      run("--hook-view", *options, expected=2, reason="commit check's selected view")
 230      broken = json.loads(receipt.read_bytes())
 231      broken["ontology"] = None
 232      receipt.write_text(json.dumps(broken))
 233      git(root, "add", receipt.name)
 234      run("--staged", *options, expected=2, reason="different ontology snapshot")
 235      broken["ontology"] = {"sha256": hashlib.sha256(original).hexdigest()}
 236      receipt.write_text(json.dumps(broken))
 237      git(root, "add", receipt.name)
 238      hook("--staged")
 239      moved.write_text("def scan():\n    return 2\n")
 240      assert json.loads(run("--staged", *options)) == verified
 241      git(root, "add", "src/moved.py")
 242      refreshed_digest = hashlib.sha256(moved.read_bytes()).hexdigest()
 243      mapping["evidence"][0]["sha256"] = refreshed_digest
 244      mapping["ruling"] = "review-2"
 245      mappings.write_text(json.dumps([mapping]))
 246      git(root, "add", mappings.name)
 247      run("--staged", *options, expected=2)
 248      reviewed = {key: value for key, value in mapping.items() if key != "review_sha256"}
 249      binding = (json.dumps(reviewed, sort_keys=True, ensure_ascii=True, indent=2) + "\n").encode()
 250      review.write_text(json.dumps({"format": "devtools-ontology-review/1",
 251                                    "mapping_sha256": hashlib.sha256(binding).hexdigest(),
 252                                    "author": "author", "reviewer": "reviewer",
 253                                    "ruling": "review-2", "disposition": "accepted"}))
 254      mapping["review_sha256"] = hashlib.sha256(review.read_bytes()).hexdigest()
 255      mappings.write_text(json.dumps([mapping]))
 256      git(root, "add", mappings.name, review.name)
 257      assert json.loads(run("--staged", *options))["tree"] == git(root, "write-tree")
 258      hooks = root / ".git/hooks"
 259      pre_commit = hooks / "pre-commit"
 260      pre_commit.write_text("#!/bin/sh\nexec " + shlex.join(
 261          [sys.executable, str(checker), "--root", str(root), "--staged"]
 262      ) + "\n")
 263      pre_commit.chmod(0o755)
 264      staged_tree = git(root, "write-tree")
 265      git(root, "commit", "-qam", "re-reviewed")
 266      assert git(root, "rev-parse", "HEAD^{tree}") == staged_tree
 267      cumulative = json.loads(run("--range-base", base, *options))
 268      assert cumulative["revision"] == git(root, "rev-parse", "HEAD")
 269      assert cumulative["view"] == "range" and cumulative["base"] == base
 270      hook("--range", f"{base}..HEAD")
 271      assert cumulative["tree"] == git(root, "rev-parse", "HEAD^{tree}")
 272      assert baseline.read_bytes() == original
 273  
 274      updated = tmp_path / "updated.json"
 275      run("--range-base", base, *options[:-1], "--output", updated)
 276      refreshed = json.loads(updated.read_bytes())
 277      assert refreshed["mappings"]["scan"]["state"] == "active"
 278  
 279      def issued_review(candidate, name):
 280          file = root / name
 281          payload = (json.dumps(candidate, sort_keys=True, ensure_ascii=True, indent=2) + "\n").encode()
 282          file.write_text(json.dumps({
 283              "format": "devtools-ontology-review/1",
 284              "mapping_sha256": hashlib.sha256(payload).hexdigest(),
 285              "author": candidate["author"], "reviewer": candidate["reviewer"],
 286              "ruling": candidate["ruling"], "disposition": candidate.get("disposition", "accepted"),
 287          }))
 288          return {**candidate, "review_sha256": hashlib.sha256(file.read_bytes()).hexdigest()}
 289  
 290      preserved = {key: value for key, value in mapping.items() if key != "review_sha256"}
 291      withdrawal = {**preserved, "disposition": "withdrawn", "ruling": "review-3"}
 292      retained = issued_review({**preserved, "id": "keep", "responsibility": "scan.inventory",
 293                                "ruling": "review-4"}, "keep-review.json")
 294      receipt.write_text(json.dumps({
 295          "version": 1, "head": refreshed["revision"], "hits": [], "query": "scan.source",
 296          "ontology": {"sha256": hashlib.sha256(updated.read_bytes()).hexdigest()},
 297      }))
 298      bad = issued_review({**withdrawal, "assertion": "Changed while withdrawing"}, "withdraw-review.json")
 299      mappings.write_text(json.dumps([bad, retained]))
 300      git(root, "add", receipt.name, mappings.name, "withdraw-review.json", "keep-review.json")
 301      withdraw_args = ("--staged", "--check-only", "--mappings", mappings.name,
 302                       "--consultation", receipt.name, "--previous", updated,
 303                       "--review", "withdraw-review.json", "--review", "keep-review.json")
 304      run(*withdraw_args, expected=2, reason="withdrawal must preserve the preceding assertion")
 305      good = issued_review(withdrawal, "withdraw-review.json")
 306      mappings.write_text(json.dumps([good, retained]))
 307      git(root, "add", mappings.name, "withdraw-review.json")
 308      assert json.loads(run(*withdraw_args))["view"] == "staged"
 309      assert updated.read_bytes() == (json.dumps(refreshed, sort_keys=True, ensure_ascii=True, indent=2) + "\n").encode()
```

## tests/test_tools.py
Blob SHA-256 aa364eea206d15fd4cd87f535d91aac4f9074c7ce7e0a59aa5090d4a93737a02 at 11abff45b7b2be8e5ff886ac672278b2542102fe.

```text
5021  def test_ontology_search_receipt_and_stale_evidence(project):
5022      import hashlib
5023  
5024      index_settings(project, require_search=True)
5025      catalogue = project / "docs/components/COMPONENTS.md"
5026      catalogue.write_text(
5027          "# Widget\n\n"
5028          "### widget.scan\n- does: Enumerate source entries.\n- verbs: enumerate entries\n"
5029          "- status: canonical\n- modules: src/widget/__init__.py\n\n"
5030          "### widget.job\n- does: Create a queued render.\n- verbs: start render\n"
5031          "- status: canonical\n- modules: src/widget/job.py\n"
5032      )
5033      source = project / "src/widget/job.py"
5034      source.write_text("def queue_render():\n    pass\n")
5035      commit(project)
5036      head = git_in(project, "rev-parse", "HEAD")
5037      tree = git_in(project, "rev-parse", "HEAD^{tree}")
5038      file = project / "snapshot.json"
5039      data = {
5040          "format": "devtools-ontology/1", "revision": head, "tree": tree,
5041          "inventory": {"support.rs": {"disposition": "unsupported"}},
5042          "structure": {"evidence": {}},
5043          "mappings": {"r1": {"state": "active", "mapping": {
5044              "responsibility": "dispatch.inventory", "relation": "delegates",
5045              "assertion": "Dispatch inventory enumeration to the scanner.",
5046              "components": ["widget.job", "widget.scan"], "ruling": "review-1",
5047              "author": "fixture author", "reviewer": "fixture reviewer", "review_sha256": "1" * 64,
5048              "evidence": [{"path": "src/widget/job.py", "start": 1, "end": 2,
5049                            "sha256": hashlib.sha256(source.read_bytes()).hexdigest()}],
5050          }}},
5051      }
5052      file.write_text(json.dumps(data))
5053      result = run_index(project, "search", "--ontology", file.name, "--record", "dispatch.inventory")
5054      assert result.returncode == 0, result.stderr
5055      assert "component widget.job" in result.stdout and "component widget.scan" in result.stdout
5056      assert "delegates widget.job -> widget.scan" in result.stdout
5057      assert "1 unsupported or unresolved paths" in result.stdout
5058      enhanced = result.stdout.split("receipt: ")[-1].strip()
5059      receipt_dir = project / "docs/components/receipts"
5060      binding = json.loads((receipt_dir / f"{enhanced}.json").read_text())["ontology"]
5061      assert binding["path"] == file.name and binding["mappings"] == ["r1"]
5062  
5063      result = run_index(project, "search", "--record", "enumerate entries")
5064      assert result.returncode == 0, result.stderr
5065      legacy = result.stdout.split("receipt: ")[-1].strip()
5066      assert "ontology" not in json.loads((receipt_dir / f"{legacy}.json").read_text())
5067      before = run_index(project, "facts", "--search")
5068      assert before.returncode == 0, before.stderr
5069      eligible = json.loads(before.stdout)["comparisons"][0]["head"]["eligible"]
5070      assert {"receipt": enhanced} in eligible and {"receipt": legacy} in eligible
5071  
5072      data["mappings"]["r1"]["state"] = "stale"
5073      file.write_text(json.dumps(data))
5074      result = run_index(project, "search", "--ontology", file.name, "dispatch.inventory")
5075      assert result.returncode == 0, result.stderr
5076      assert "ontology abstains" in result.stdout and "1 stale mappings" in result.stdout
5077      after = run_index(project, "facts", "--search")
5078      assert after.returncode == 0, after.stderr
5079      assert json.loads(after.stdout)["comparisons"][0]["head"]["eligible"] == [{"receipt": legacy}]
5080      data["mappings"]["r1"]["state"] = "active"
5081      file.write_text(json.dumps(data))
5082      source.write_text("def unrelated():\n    pass\n")
5083      changed = run_index(project, "facts", "--search")
5084      assert changed.returncode == 0, changed.stderr
5085      assert json.loads(changed.stdout)["comparisons"][0]["head"]["eligible"] == [{"receipt": legacy}]
5086      result = run_index(project, "search", "--ontology", file.name, "dispatch.inventory")
5087      assert result.returncode == 2 and "clean current Git view" in result.stderr
```

## .planning/milestones/architecture-ontology/notes/phase-2-reconciliation.md
Blob SHA-256 7a4516ef72ca7d253657107d78591a3a3b12f53a110d10dfc41cdae55ba337c4 at 11abff45b7b2be8e5ff886ac672278b2542102fe.

```text
   1  # Phase 2 snapshot reconciliation
   2  
   3  The owner directed us to bypass the mutation-key appointment and freeze. The focused mutation fixture is implementation-authored, and its results carry that limit. The public mapping decisions remain independently reviewed as recorded in the pilot.
   4  
   5  The prototype consumes the existing module fact export and a list of reviewed typed assertions. It reads the census from the committed Git tree independently of the export. It retains the structural fact payload with its digest, exposes unindexed Python paths as unresolved and marks other selected files unsupported. Use a clean checkout for the fact revision, with the export produced from those same bytes.
   6  
   7  ## Replay the public fixture
   8  
   9  From the implementation checkout, set REFERENCE to a clean detached checkout at 314499028d906e3ef41633959ef3b7af95fc7f5d. Run the adapter with the already retained export.
  10  
  11  ```sh
  12  pilot=.planning/milestones/architecture-ontology/notes/pilot
  13  python3 devtools/ontology_snapshot.py --root "$REFERENCE" \
  14    --facts "$pilot/facts.json" --mappings "$pilot/reviewed-mappings.json" \
  15    --review "$pilot/public-mapping-review-r1/dispositions.md" \
  16    --source devtools --source skills --source docs/assets/shots/components.png \
  17    --output snapshot.json
  18  ```
  19  
  20  Rerun with `--previous snapshot.json --output replay.json` and compare the two files with `cmp snapshot.json replay.json`. Both invocations and comparison exited 0. An independent Git listing matched all 1,311 census paths. The snapshot showed 23 indexed, 89 unsupported and 1,199 outside-scope paths, and four active reviewed mappings. The output SHA-256 was cee3f1958443ffb8850f48c5c104e3cf226776c3821b438a31482eb7dee63acb.
  21  
  22  For mutation refresh, generate facts for the new committed revision. Keep the same mapping ID and issue a new reviewed ruling when moving a source locator. Until then, a previously accepted assertion with missing support remains stale. Refusals preserve the previous file. The CLI uses a temporary file and atomic replacement to publish a completed snapshot. Use `--require-current` when writing a verified snapshot so stale mappings refuse publication. Without this flag, the snapshot is a reconciliation report that may contain stale rows.
  23  
  24  This phase exercises committed-tree reconciliation. Staged and ranged refresh, authenticated maintainer authorization, and workflow admission belong to later phases. Use a single writer for each snapshot path.
  25  
  26  ## Live exporter mutation replay
  27  
  28  A disposable clone at the public fixture revision exercised the existing component exporter after each committed edit. At each revision the exporter and adapter exited 0. The recorded assertion states matched the planned outcomes.
  29  
  30  | Git edit | Census paths | Active | Stale | Historical |
  31  |---|---:|---|---|---:|
  32  | Original and unchanged rerun | 1,311 | M1, M2, R1, R2 | None | 0 |
  33  | Add indexed module to release | 1,312 | M1, M2, R1, R2 | None | 0 |
  34  | Rename the release evidence file | 1,312 | M1, R1 | M2, R2 | 2 |
  35  | Move the renamed release evidence file | 1,312 | M1, R1 | M2, R2 | 2 |
  36  | Delete the moved release evidence file | 1,311 | M1, R1 | M2, R2 | 2 |
  37  
  38  Each mutation updated the fixture catalogue's ownership and retained the authored mappings. The focused CLI tests exercise changed-locator review, absent exporter output, endpoint refusal, omitted fact ownership and atomic preservation of the previous verified output. The live replay used only the already public fixture. No sealed Phase 3 labels were accessed.
  39  
  40  
  41  ## Replay after review fixes
  42  
  43  Both snapshot invocations and the unchanged comparison exited 0. The following Git commits and SHA-256 values identify the public live mutation replay. The starting Git census was also checked with git ls-files. Both facts export and reconciliation exited 0 at all five revisions.
  44  
  45  | Case | Commit | Snapshot SHA-256 |
  46  |---|---|---|
  47  | Original | 314499028d906e3ef41633959ef3b7af95fc7f5d | cee3f1958443ffb8850f48c5c104e3cf226776c3821b438a31482eb7dee63acb |
  48  | Add | 33318cec56c6e439cfd6eb1846126978cff3b5eb | 7b2554f3aec1b37cae5d6d6d41b5f6cb565733199e412cff48a6ec7b13ab6038 |
  49  | Rename | 4ec2c3cbe581e3abd5c9d3fcabdfd37227554ea9 | 223a833895239772f756468c57513735ddee8fd25fba10c3819465d267cbd5d6 |
  50  | Move | 1d20f6b94419aa55f6783b10a70b2b4d79255d76 | d205505cec4efb6817d5b32fc22d3392a5997759f03f164df94f569ffd4f986a |
  51  | Delete | 1c281c35f3281436e25245a13127faaef69efb81 | 8367d5fa1c79f3e83a15179788ac558a4b5776d50f96ae4b124de927e20b897b |
  52  
  53  The mutation revisions and their full snapshots are retained locally outside the repository. The tests exercise a standalone comparable Git fixture. The Fable round requested changes. Its 13 findings and the post-review verification dispositions are under reviews/phase-2-r1. One reviewer is one reviewer. The repaired bytes were checked locally.
```

## .planning/milestones/architecture-ontology/notes/phase-3-spec.md
Blob SHA-256 b64fa08b02caf7772a9bb95fece91dc280d295d937718cc4b4455802525e20de at 11abff45b7b2be8e5ff886ac672278b2542102fe.

```text
   1  # Phase 3 retrieval and adjudication draft
   2  
   3  This draft uses the canonical architecture ontology plan, amendment A1, the Phase 1 reserve receipt and the Phase 2 committed-tree reconciliation prototype. Phase 2 completion is the implementation prerequisite.
   4  
   5  ## Obligations and interface
   6  
   7  - Accept the existing component search query. When a verified snapshot is configured and matches the requested view, expose candidates from active reviewed responsibilities and typed relations. Keep the existing query path available to callers that have no snapshot.
   8  - Rank exact stable IDs and reviewed aliases ahead of term matches. De-duplicate component endpoints with deterministic ordering. Attach source locators and the exact assertion/ruling to each ontology hit. Show each endpoint's responsibility separately when reporting delegation.
   9  - An ontology query with no supported match abstains. Stale mappings and unresolved inputs provide coverage diagnostics. Surface same-name ambiguity and retain ownership and relation as separate evidence. Any comparison with the existing endpoint projection follows the Phase 1 convention.
  10  - Use the existing reuse decision receipt. Bind a consulted snapshot digest and referenced mapping IDs when the enhanced path is used. Verify that old receipts remain readable and that changing the snapshot invalidates only the corresponding enhanced evidence.
  11  - Build vocabulary from the public catalogue and source-grounded reviewed assertions. Freeze the vocabulary and search implementation before the custodian runs the reserve queries. No sealed input is required to implement this draft.
  12  
  13  ## Verification
  14  
  15  Test exact ID, alias, collision, ordered relation, unknown coverage, abstention, stale exclusion, deterministic tie behavior and old receipt reading on public development inputs. Verify retained evidence against the exact snapshot used by the query. Gate C requires the owner-approved frozen reserve and the separate blinded decision reader. Report ownership top one and top three, related endpoints and typed explanations, unsupported abstention, and paired decisions. The reserve baseline is 9/12 ownership top-three hits. Reaching the plan threshold requires at least 11/12 and retaining every baseline hit. Phase 4 depends on a Gate C result or the plan's express miss disposition.
  16  
  17  ## Reuse and design boundaries
  18  
  19  Extend existing search and receipt entry points. Keep responsibility and component IDs stable and preserve the component index as authority on membership. Retain provenance, unknowns and the existing ruling boundary for semantic equivalence. Use focused script tests and rebuild/release if delivery changes. Keep shared behavior project-neutral, the public captures sourced from actual runs, Claude Code and Codex delivery in sync, and update the existing component documentation with user-visible changes.
  20  
  21  ## Delegated approval
  22  
  23  2026-12-08, auto=true under the owner's milestone continuation and “go on” instruction. Phase 2 closed in aa22b23. Approved scope is a local optional ontology search path, compatible reuse receipts and a public fixture run before sealed evaluation. The default comparator retains its output and ranking. Existing review and custodian boundaries still apply. Include only catalogue declarations and current input-bound mapping/edge evidence. When no reviewed assertion matches, a labelled catalogue declaration can support discovery without being treated as a semantic equivalence ruling. The implementation and vocabulary are frozen before any reserve evaluation. Working public tests cover exact and descriptive queries, directional evidence, ordering, abstention, stale evidence and legacy receipts.
  24  
  25  ## Frozen candidate
  26  
  27  2026-12-08, before the first reserve evaluation. The digest manifest is pilot/phase-3-candidate.sha256. Its SHA-256 is b16c77d5d406348234de2971735cd72d8aabc4c4a328935d8511df15ca247072. It pins the delivered CLI, release marker, catalogue bytes and Phase 2 public snapshot. The catalogue is from 314499028d906e3ef41633959ef3b7af95fc7f5d. Release 0.1.77 was built locally.
  28  
  29  Pre-freeze checks reproduced the review's direction and receipt concerns on public inputs. After repair, 28 focused tests passed and 307 were deselected. The default search path remained available. The custodian receives the exact frozen candidate and returns aggregate results only.
  30  
  31  ## Owner-approved fallback
  32  
  33  Amendment A2 supersedes only the Phase 3 completion criteria described above. Ship explicit lookup for exact reviewed responsibility IDs, assertion IDs or component IDs, with source locators and snapshot-bound receipts. Continue using the original component search for free-text discovery. Retain the initial frozen candidate and aggregate miss. Exercise the replacement on public inputs without rerunning the reserve.
```
