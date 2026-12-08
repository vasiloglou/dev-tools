Adversarial Phase 2 evidence and code review. The owner explicitly skipped independent mutation-key appointment and freeze. Judge the resulting implementation and public evidence without treating its expectations as independently authored. Scope is committed Git trees, deterministic inventory, typed manual mappings with provenance, invalidation and atomic publication. Try to find legal inputs outside the focused test cases, stale or dangling evidence failures, unsupported census gaps, and snapshot replay defects. Report numbered findings with exact files and lines, concrete consequences, and a test or reproduction idea. No sealed material is in this packet. State what you could verify and give an APPROVE or CHANGES_REQUESTED verdict.

devtools/ontology_snapshot.py SHA-256 1ea6a2b208ac4b0edada71e35d8047454aca61214a12fc29fe59ead52e7541ad
1: """Build a review-bound architecture snapshot from component facts and Git."""
2: 
3: from __future__ import annotations
4: 
5: import argparse
6: import hashlib
7: import json
8: import os
9: from pathlib import Path, PurePosixPath
10: import subprocess
11: from tempfile import NamedTemporaryFile
12: 
13: 
14: FORMAT = "devtools-ontology/1"
15: 
16: 
17: def digest(data: bytes) -> str:
18:     return hashlib.sha256(data).hexdigest()
19: 
20: 
21: def encode(data: object) -> bytes:
22:     return (json.dumps(data, sort_keys=True, ensure_ascii=True, indent=2) + "\n").encode()
23: 
24: 
25: def git(root: Path, *args: str) -> bytes:
26:     return subprocess.check_output(["git", "-C", str(root), *args])
27: 
28: 
29: def relative_path(value: str) -> PurePosixPath:
30:     path = PurePosixPath(value)
31:     if not value or path.is_absolute() or ".." in path.parts or str(path) != value:
32:         raise ValueError(f"invalid repository path: {value!r}")
33:     return path
34: 
35: 
36: def build_inventory(root: Path, revision: str, prefixes: list[str], owners: dict) -> dict:
37:     scope = [relative_path(prefix) for prefix in prefixes]
38:     entries = git(root, "ls-tree", "-rz", "--full-tree", revision)
39:     inventory = {}
40:     matched = set()
41:     for entry in entries.rstrip(b"\0").split(b"\0") if entries else ():
42:         metadata, name = entry.split(b"\t", 1)
43:         mode, _, blob = metadata.decode().split()
44:         path = relative_path(os.fsdecode(name))
45:         selected = {prefix for prefix in scope if path.is_relative_to(prefix)}
46:         matched.update(selected)
47:         row = {"disposition": "outside_scope"}
48:         if selected:
49:             row = {"disposition": "unsupported", "object": blob}
50:             if mode in {"100644", "100755"}:
51:                 raw = git(root, "cat-file", "blob", blob)
52:                 row["sha256"] = digest(raw)
53:                 row["lines"] = len(raw.splitlines())
54:                 if path.suffix == ".py":
55:                     components = owners.get(str(path), [])
56:                     row["disposition"] = "indexed" if components else "unresolved"
57:                     row["components"] = components
58:         inventory[str(path)] = row
59:     if set(scope) - matched - {PurePosixPath(".")}:
60:         raise ValueError("a source scope prefix has no paths in the selected Git tree")
61:     if owners.keys() - inventory.keys():
62:         raise ValueError("component facts name paths absent from the selected Git tree")
63:     return inventory
64: 
65: 
66: def mapping_state(mapping: dict, components: set[str], inventory: dict) -> str:
67:     reviewer = mapping["reviewer"]
68:     if not reviewer or not mapping["author"] or reviewer == mapping["author"]:
69:         raise ValueError("accepted mappings require a distinct reviewer")
70:     if not mapping["id"] or not mapping["ruling"] or not mapping["assertion"]:
71:         raise ValueError("accepted mappings require an ID, ruling and assertion")
72:     endpoints = set(mapping["components"])
73:     relation = mapping["relation"]
74:     if relation == "owns":
75:         if len(mapping["components"]) != 1 or not mapping["responsibility"]:
76:             raise ValueError("ownership requires one component and a responsibility ID")
77:     elif relation != "delegates" or len(mapping["components"]) != 2 or len(endpoints) != 2:
78:         raise ValueError("delegation requires two distinct ordered component endpoints")
79:     evidence = mapping["evidence"]
80:     if not endpoints or not evidence:
81:         raise ValueError("accepted mappings require component endpoints and source evidence")
82:     current = endpoints <= components
83:     for locator in evidence:
84:         path = str(relative_path(locator["path"]))
85:         start, end = locator["start"], locator["end"]
86:         sha256 = locator["sha256"]
87:         if not (type(start) is int and type(end) is int and 1 <= start <= end):
88:             raise ValueError(f"invalid source locator: {path}")
89:         if len(sha256) != 64 or any(digit not in "0123456789abcdef" for digit in sha256):
90:             raise ValueError(f"invalid evidence digest: {path}")
91:         source = inventory.get(path, {})
92:         indexed_owners = set(source.get("components", []))
93:         if (source.get("sha256") != sha256 or source.get("disposition") == "unresolved"
94:                 or (indexed_owners and not endpoints & indexed_owners)):
95:             current = False
96:         elif end > source["lines"]:
97:             raise ValueError(f"source locator exceeds file length: {path}")
98:     return "active" if current else "stale"
99: 
100: 
101: def snapshot(root: Path, facts_bytes: bytes, mappings: list, prefixes: list,
102:              previous: dict | None = None) -> dict:
103:     facts = json.loads(facts_bytes)
104:     revision = git(root, "rev-parse", "HEAD").decode().strip()
105:     if git(root, "status", "--porcelain", "--untracked-files=no"):
106:         raise ValueError("selected Git checkout has tracked changes")
107:     if facts["format"] != "devtools-facts/1" or facts["revision"] != revision:
108:         raise ValueError("component facts must describe the selected HEAD revision")
109: 
110:     rows = facts["facts"]
111:     components = {row["component"] for row in rows["component_is_listed"]}
112:     owners = {}
113:     for row in rows["component_has_module"]:
114:         if row["component"] not in components:
115:             raise ValueError("component module fact has an unknown endpoint")
116:         owners.setdefault(row["path"], set()).add(row["component"])
117:     owners = {path: sorted(names) for path, names in owners.items()}
118:     inventory = build_inventory(root, revision, prefixes, owners)
119: 
120:     if previous is not None and previous.get("format") != FORMAT:
121:         raise ValueError("unsupported previous snapshot format")
122:     previous = previous or {"mappings": {}, "history": []}
123:     last = previous["mappings"]
124:     history = {encode(item): item for item in previous["history"]}
125:     accepted = {}
126:     for mapping in mappings:
127:         identifier = mapping["id"]
128:         if identifier in accepted:
129:             raise ValueError(f"duplicate mapping ID: {identifier}")
130:         state = mapping_state(mapping, components, inventory)
131:         prior = last.get(identifier)
132:         if not prior or prior["mapping"] != mapping:
133:             rulings = [item["mapping"] for item in history.values()]
134:             if prior:
135:                 rulings.append(prior["mapping"])
136:             if any(item["id"] == identifier and item["ruling"] == mapping["ruling"]
137:                    and item != mapping for item in rulings):
138:                 raise ValueError(f"changed mapping needs a new review ruling: {identifier}")
139:             if state == "stale":
140:                 raise ValueError(f"new mapping has an unknown endpoint or stale evidence: {identifier}")
141:         accepted[identifier] = {"state": state, "mapping": mapping}
142:     for identifier, row in last.items():
143:         if accepted.get(identifier) != row:
144:             history[encode(row)] = row
145:     return {
146:         "format": FORMAT,
147:         "revision": revision,
148:         "tree": git(root, "rev-parse", f"{revision}^{{tree}}").decode().strip(),
149:         "facts_sha256": digest(facts_bytes),
150:         "scope": sorted(set(prefixes)),
151:         "inventory": inventory,
152:         "structure": facts,
153:         "mappings": accepted,
154:         "history": [history[key] for key in sorted(history)],
155:     }
156: 
157: 
158: def publish(path: Path, data: bytes) -> None:
159:     stream = NamedTemporaryFile(dir=path.parent, prefix=f".{path.name}.", delete=False)
160:     temporary = Path(stream.name)
161:     try:
162:         with stream:
163:             stream.write(data)
164:         temporary.replace(path)
165:     finally:
166:         temporary.unlink(missing_ok=True)
167: 
168: 
169: def main() -> None:
170:     parser = argparse.ArgumentParser(description=__doc__)
171:     parser.add_argument("--root", type=Path, required=True, help="Git checkout for the fact revision")
172:     parser.add_argument("--facts", type=Path, required=True, help="components_index.py facts --modules JSON")
173:     parser.add_argument("--mappings", type=Path, required=True, help="JSON list of reviewed mappings")
174:     parser.add_argument("--source", action="append", required=True, help="Git-relative source path or directory")
175:     parser.add_argument("--previous", type=Path, help="previous snapshot to reconcile")
176:     parser.add_argument("--output", type=Path, required=True)
177:     parser.add_argument("--require-current", action="store_true",
178:                         help="refuse publication while any mapping has lost its reviewed evidence")
179:     args = parser.parse_args()
180:     try:
181:         previous = json.loads(args.previous.read_bytes()) if args.previous else None
182:         result = snapshot(args.root, args.facts.read_bytes(), json.loads(args.mappings.read_bytes()),
183:                           args.source, previous)
184:         if args.require_current and any(row["state"] == "stale" for row in result["mappings"].values()):
185:             raise ValueError("stale reviewed mappings prevent verified publication")
186:         publish(args.output, encode(result))
187:     except (OSError, ValueError, KeyError, TypeError, subprocess.CalledProcessError) as exc:
188:         parser.exit(2, f"ontology snapshot: {exc}\n")
189: 
190: 
191: if __name__ == "__main__":
192:     main()

tests/test_ontology_snapshot.py SHA-256 ca84c3ff46b31822b545f304f83279308a3e30fd263ef70f6e71b6c6b18556df
1: import hashlib
2: import json
3: from pathlib import Path
4: import subprocess
5: import sys
6: 
7: 
8: CLI = Path(__file__).resolve().parents[1] / "devtools/ontology_snapshot.py"
9: 
10: 
11: def git(root, *args):
12:     return subprocess.check_output(["git", "-C", str(root), *args], text=True).strip()
13: 
14: 
15: def test_mutations_and_atomic_refusal(tmp_path):
16:     root = tmp_path / "repo"
17:     root.mkdir()
18:     git(root, "init", "-q")
19:     git(root, "config", "user.email", "test@example.org")
20:     git(root, "config", "user.name", "test")
21:     src = root / "src"
22:     src.mkdir()
23:     original = src / "original.py"
24:     original.write_text("def original():\n    return 1\n")
25:     (src / "opaque.rs").write_text("fn external() {}\n")
26:     mapping = {
27:         "id": "m1", "assertion": "Own the original operation",
28:         "components": ["sample.owner"], "relation": "owns",
29:         "responsibility": "original.operation", "author": "author",
30:         "reviewer": "reviewer", "ruling": "review-1",
31:         "evidence": [{"path": "src/original.py", "start": 1, "end": 2,
32:                       "sha256": hashlib.sha256(original.read_bytes()).hexdigest()}],
33:     }
34:     facts, mappings, output = [tmp_path / name for name in ("facts.json", "mappings.json", "snapshot.json")]
35: 
36:     def commit(paths):
37:         git(root, "add", "-A")
38:         git(root, "commit", "-qm", "fixture revision")
39:         payload = {"format": "devtools-facts/1", "revision": git(root, "rev-parse", "HEAD"), "facts": {
40:             "component_is_listed": [{"component": "sample.owner"}],
41:             "component_has_module": [{"component": "sample.owner", "path": path} for path in paths],
42:         }}
43:         facts.write_text(json.dumps(payload))
44: 
45:     def run(*options, code=0):
46:         result = subprocess.run(
47:             [sys.executable, str(CLI), "--root", str(root), "--facts", str(facts), "--mappings",
48:              str(mappings), "--source", "src", "--output", str(output), *options],
49:             capture_output=True, text=True,
50:         )
51:         assert result.returncode == code, result.stderr
52:         return json.loads(output.read_bytes())
53: 
54:     commit(["src/original.py"])
55:     mappings.write_text(json.dumps([mapping]))
56:     initial = run()
57:     assert initial["mappings"]["m1"]["state"] == "active"
58:     assert initial["inventory"]["src/opaque.rs"]["disposition"] == "unsupported"
59:     initial_bytes = output.read_bytes()
60:     run("--previous", str(output))
61:     assert output.read_bytes() == initial_bytes
62: 
63:     original_facts = facts.read_bytes()
64:     omitted = json.loads(original_facts)
65:     omitted["facts"]["component_has_module"] = []
66:     facts.write_text(json.dumps(omitted))
67:     run("--previous", str(output), "--require-current", code=2)
68:     assert output.read_bytes() == initial_bytes
69:     facts.write_bytes(original_facts)
70: 
71:     added = src / "unknown.py"
72:     added.write_text("X = 1\n")
73:     commit(["src/original.py"])
74:     after_add = run("--previous", str(output))
75:     assert after_add["inventory"]["src/unknown.py"]["disposition"] == "unresolved"
76:     assert after_add["mappings"] == initial["mappings"]
77: 
78:     renamed = src / "renamed.py"
79:     original.rename(renamed)
80:     commit(["src/renamed.py"])
81:     before_rename = output.read_bytes()
82:     run("--previous", str(output), "--require-current", code=2)
83:     assert output.read_bytes() == before_rename
84:     after_rename = run("--previous", str(output))
85:     assert after_rename["mappings"]["m1"]["state"] == "stale"
86:     assert after_rename["history"] == [initial["mappings"]["m1"]]
87:     assert "src/original.py" not in after_rename["inventory"]
88: 
89:     renewed = {**mapping, "evidence": [{**mapping["evidence"][0], "path": "src/renamed.py"}]}
90:     mappings.write_text(json.dumps([renewed]))
91:     before_unreviewed = output.read_bytes()
92:     run("--previous", str(output), code=2)
93:     assert output.read_bytes() == before_unreviewed
94: 
95:     renewed["ruling"] = "review-2"
96:     mappings.write_text(json.dumps([renewed]))
97:     assert run("--previous", str(output))["mappings"]["m1"]["state"] == "active"
98: 
99:     (src / "nested").mkdir()
100:     moved = src / "nested" / "renamed.py"
101:     renamed.rename(moved)
102:     commit(["src/nested/renamed.py"])
103:     assert run("--previous", str(output))["mappings"]["m1"]["state"] == "stale"
104: 
105:     moved.unlink()
106:     commit([])
107:     assert run("--previous", str(output))["mappings"]["m1"]["state"] == "stale"
108:     before_refusal = output.read_bytes()
109:     bad = {**mapping, "id": "dangling", "components": ["missing.owner"]}
110:     mappings.write_text(json.dumps([renewed, bad]))
111:     run("--previous", str(output), code=2)
112:     assert output.read_bytes() == before_refusal
113: 
114:     mappings.write_text(json.dumps([renewed]))
115:     facts.unlink()
116:     run("--previous", str(output), code=2)
117:     assert output.read_bytes() == before_refusal

.planning/milestones/architecture-ontology/notes/phase-2-reconciliation.md SHA-256 4b2b1aedf845c1a977baf5d86e1ddb35b41cefc76f120ac3889323e8a3f6d968
1: # Phase 2 snapshot reconciliation
2: 
3: The owner directed us to bypass the mutation-key appointment and freeze. The focused mutation fixture is implementation-authored, and its results carry that limit. The public mapping decisions remain independently reviewed as recorded in the pilot.
4: 
5: The prototype consumes the existing module fact export and a list of reviewed typed assertions. It reads the census from the committed Git tree independently of the export. It retains the structural fact payload with its digest, exposes unindexed Python paths as unresolved and marks other selected files unsupported. Use a clean checkout for the fact revision, with the export produced from those same bytes.
6: 
7: ## Replay the public fixture
8: 
9: From the implementation checkout, set REFERENCE to a clean detached checkout at 314499028d906e3ef41633959ef3b7af95fc7f5d. Run the adapter with the already retained export.
10: 
11: ```sh
12: pilot=.planning/milestones/architecture-ontology/notes/pilot
13: python3 devtools/ontology_snapshot.py --root "$REFERENCE" \
14:   --facts "$pilot/facts.json" --mappings "$pilot/reviewed-mappings.json" \
15:   --source devtools --source skills --source docs/assets/shots/components.png \
16:   --output snapshot.json
17: ```
18: 
19: Rerun with `--previous snapshot.json --output replay.json` and compare the two files with `cmp snapshot.json replay.json`. Both invocations and comparison exited 0. An independent Git listing matched all 1,311 census paths. The snapshot showed 23 indexed, 89 unsupported and 1,199 outside-scope paths, and four active reviewed mappings. The output SHA-256 was d31f57aaeb26e19c2966bc6442d30ed8b24fcbbe38def0969205f0464863d394.
20: 
21: For mutation refresh, generate facts for the new committed revision. Keep the same mapping ID and issue a new reviewed ruling when moving a source locator. Until then, a previously accepted assertion with missing support remains stale. Refusals preserve the previous file. The CLI uses a temporary file and atomic replacement to publish a completed snapshot. Use `--require-current` when writing a verified snapshot so stale mappings refuse publication. Without this flag, the snapshot is a reconciliation report that may contain stale rows.
22: 
23: This phase exercises committed-tree reconciliation. Staged and ranged refresh, authenticated maintainer authorization, and workflow admission belong to later phases. Use a single writer for each snapshot path.
24: 
25: ## Live exporter mutation replay
26: 
27: A disposable clone at the public fixture revision exercised the existing component exporter after each committed edit. At each revision the exporter and adapter exited 0. The recorded assertion states matched the planned outcomes.
28: 
29: | Git edit | Census paths | Active | Stale | Historical |
30: |---|---:|---|---|---:|
31: | Original and unchanged rerun | 1,311 | M1, M2, R1, R2 | None | 0 |
32: | Add indexed module to release | 1,312 | M1, M2, R1, R2 | None | 0 |
33: | Rename the release evidence file | 1,312 | M1, R1 | M2, R2 | 2 |
34: | Move the renamed release evidence file | 1,312 | M1, R1 | M2, R2 | 2 |
35: | Delete the moved release evidence file | 1,311 | M1, R1 | M2, R2 | 2 |
36: 
37: Each mutation updated the fixture catalogue's ownership and retained the authored mappings. The focused CLI tests exercise changed-locator review, absent exporter output, endpoint refusal, omitted fact ownership and atomic preservation of the previous verified output. The live replay used only the already public fixture. No sealed Phase 3 labels were accessed.

.planning/milestones/architecture-ontology/notes/pilot/reviewed-mappings.json SHA-256 68d843a4d5755476ee5ee07887f6fa48f21318293063d0d7ab2c9c8122667354
1: [
2:   {
3:     "id": "M1",
4:     "assertion": "sync.copies owns marker-based detection of other planning tools.",
5:     "components": [
6:       "sync.copies"
7:     ],
8:     "author": "Codex implementation session",
9:     "reviewer": "Claude Code 51721763-c49f-4bbb-a81f-f7e5524be13e",
10:     "ruling": "public-mapping-review-r1/M1",
11:     "evidence": [
12:       {
13:         "path": "devtools/sync.py",
14:         "start": 865,
15:         "end": 878,
16:         "sha256": "6d38a1074a8ba55304d53d93942d0d7b528ae9eeab9aea90edd5d218cf254be5"
17:       }
18:     ],
19:     "relation": "owns",
20:     "responsibility": "detect.planning_markers"
21:   },
22:   {
23:     "id": "M2",
24:     "assertion": "plugins.release owns advancing the plugin version.",
25:     "components": [
26:       "plugins.release"
27:     ],
28:     "author": "Codex implementation session",
29:     "reviewer": "Claude Code 51721763-c49f-4bbb-a81f-f7e5524be13e",
30:     "ruling": "public-mapping-review-r1/M2",
31:     "evidence": [
32:       {
33:         "path": "devtools/release_plugins.py",
34:         "start": 135,
35:         "end": 140,
36:         "sha256": "54448b8665cd5876366e95373016b030be26f77efecfc1f3e3a24801ae1bb83b"
37:       }
38:     ],
39:     "relation": "owns",
40:     "responsibility": "advance.plugin_version"
41:   },
42:   {
43:     "id": "R1",
44:     "assertion": "migrate.from_gsd delegates marker-based detection of other planning tools to sync.copies.",
45:     "components": [
46:       "migrate.from_gsd",
47:       "sync.copies"
48:     ],
49:     "author": "Codex implementation session",
50:     "reviewer": "Claude Code 51721763-c49f-4bbb-a81f-f7e5524be13e",
51:     "ruling": "public-mapping-review-r1/R1",
52:     "evidence": [
53:       {
54:         "path": "devtools/from_gsd.py",
55:         "start": 493,
56:         "end": 495,
57:         "sha256": "cf725430f91439fda385e595c6513cb71773315162218b124abe017e709ba781"
58:       },
59:       {
60:         "path": "devtools/sync.py",
61:         "start": 865,
62:         "end": 878,
63:         "sha256": "6d38a1074a8ba55304d53d93942d0d7b528ae9eeab9aea90edd5d218cf254be5"
64:       }
65:     ],
66:     "relation": "delegates"
67:   },
68:   {
69:     "id": "R2",
70:     "assertion": "plugins.release delegates plugin regeneration to plugins.build.",
71:     "components": [
72:       "plugins.release",
73:       "plugins.build"
74:     ],
75:     "author": "Codex implementation session",
76:     "reviewer": "Claude Code 51721763-c49f-4bbb-a81f-f7e5524be13e",
77:     "ruling": "public-mapping-review-r1/R2",
78:     "evidence": [
79:       {
80:         "path": "devtools/release_plugins.py",
81:         "start": 141,
82:         "end": 141,
83:         "sha256": "54448b8665cd5876366e95373016b030be26f77efecfc1f3e3a24801ae1bb83b"
84:       },
85:       {
86:         "path": "devtools/build_plugins.py",
87:         "start": 237,
88:         "end": 262,
89:         "sha256": "02ee8cf2d441014718a2bee6bc44de6b8b1ec91e3e24bfa73c3e56191c7886ce"
90:       }
91:     ],
92:     "relation": "delegates"
93:   }
94: ]

.planning/milestones/architecture-ontology/notes/pilot/public-mapping-review-r1/dispositions.md SHA-256 22001cfaabbf66ae58f9e8ac8582226bc5797945d59874cf58b47d6217c75e07
1: # Public mapping dispositions
2: 
3: 2026-12-07. The owner authorized one fresh Claude Code session for the four public mappings. Claude Fable 5.2 returned its review under session 51721763-c49f-4bbb-a81f-f7e5524be13e. Claude Code reported 76.704 seconds elapsed (1.28 minutes). This is agent review time. The command exited 0. The reviewer received the public packet, pinned excerpts and fact rows in brief.txt, with tools disabled. The independent label and blinded decision sessions remain separate.
4: 
5: | Proposal | Disposition | Effective assertion |
6: |---|---|---|
7: | M1 | Amend | sync.copies owns marker-based detection of other planning tools. |
8: | M2 | Accept | plugins.release owns advancing the plugin version. |
9: | R1 | Amend | migrate.from_gsd delegates marker-based detection of other planning tools to sync.copies. |
10: | R2 | Accept | plugins.release delegates plugin regeneration to plugins.build. |
11: 
12: Codex checked the packet, facts and source-file digests before sending the excerpts. The reviewer assessed those excerpts. Source inspection reproduced the scope correction: from_gsd.py line 645 checks planning files locally, and its wrapper at line 495 delegates the marker scan. A second use at line 919 places the result in the migration output under `elsewhere`; the reviewer's comment on the sole use shown was limited to the brief. The release bump writes the version at release_plugins.py line 140 and calls the build at line 141. The build path computes desired bytes and updates files. The two component_runs rows describe loads. The call sites support the delegation rulings.
13: 
14: The original proposals remain in mapping-review.md. Use the assertions above for the public pilot. The phase 1 sealed baseline is outstanding.
15: 
16: ## Evidence SHA-256
17: 
18: - mapping-review.md — b777424afd8056319de742f1bd3911de0831530ec47c42da0ad3a824690cedbe
19: - brief.txt — e0e6abecec8aad52493d0f7ac034324034255238651e0bbab336feceb301eb6c
20: - review.md — 7553c4f8cdb2221b68d3b94e1a513040d2bb0bc6b2a2a918924fcdfbe58a3a06
21: - run.json — eb34a9c67b50a67e2f1ae45ab8daf16e5642ec7ab3d54335f5d797f150013e4f
