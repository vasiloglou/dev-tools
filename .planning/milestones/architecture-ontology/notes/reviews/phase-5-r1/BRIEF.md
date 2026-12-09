Perform the authorized independent Phase 5 review. Inspect the admission implementation and public tests against the supplied spec. Report actionable findings with source anchors, a reproduction, and APPROVE or CHANGES_REQUESTED. Distinguish gaps in mechanical fixture evidence from implementation defects.

Separately, rule on the public populated-rehearsal mapping proposals against their pinned source excerpts below. These are public fixture claims, separate from the implementation disposition. For each exact proposal mark ACCEPT or REJECT, cite a source line and give a short reason. A claim can be accepted only if the given interval supports its specific responsibility and the asserted component corresponds to the file. The fixture operator may record accepted rulings under a synthetic local trust policy. If you cannot support a proposal as written, do not authorize it. Return a machine-readable JSON object named fixture_rulings mapping exact IDs to objects with disposition, line, and reason. This packet excludes sealed fixtures, private results and credentials.

## Phase spec
# Phase 5 admission design draft

Phase 4 closure is the implementation prerequisite. This draft does not authorize entry or change Gate E.

## Entry surfaces

- Invoke one shared check before workflow writes in the milestone planner, direct milestone phase, milestone coordinator, and dvtp setup, init, and phase-advance entry points. Keep orchestration and direct starts on the same admission implementation.
- Guard pre-existing resumed phase state at its first governed transition. Existing state is evidence of an earlier start, not proof of a current ontology.
- Deliver the same bootstrap, status, repair and cancellation behavior through both plugins and synced projects. Detect missing or incompatible prior artifacts locally and preserve the pending request.

## Verification design

Bind the accepted snapshot, catalogue and effective scope to a repository identity, immutable Git source inputs and tool/contract identity. Derive the census from tracked Git inputs separately from the exporter. Refuse omissions, incomplete governed component coverage, stale reviews or source evidence, and an empty accepted model over populated source. Bind review authority to an owner-controlled identity policy independent of the mapping author. Reconciliation from Phase 4 remains the source of mapping and locator verification.

Make publication and the requested transition atomic under a per-repository start lock. Continue a recorded pending request only when its original action and target match. Check for the persisted end state before resuming an interrupted request. Recovery and cancellation must not create start artifacts. A verified receipt is rechecked against current input identities before starting.

Freeze the Gate E fixture table before implementation. Exercise both delivery modes, historical upgrades, independent census and reviewer absence, interrupted and concurrent runs, a cold populated bootstrap and a zero-source bootstrap, plus the required warm and incremental timings. Use the existing component delivery and Git selected-view infrastructure. Do not infer admission from the mechanical Gate D fixture result.

## Delegated scope and frozen fixture key

2026-12-08. Owner directed continuation after accepting the Gate D residuals. Auto=true applies. Phase 4 base b3764f7. Approval scope is implemented admission, recovery, distribution, start wiring and focused verification. Publication remains separate.

| Fixture | Census and starting condition | Invocation coverage | Expected | Starts |
|---|---|---|---|---:|
| E1 | Governed Python module with reviewed ownership, no receipt | New milestone, direct and orchestrated starts, manual and auto, plugin and synced | Build and verify, then admit | 1 per operation ID |
| E2 | Same inputs, current receipt | All E1 entry shapes | Same receipt, idempotent duplicate | 1 total for a duplicate |
| E3 | Tracked out-of-scope or unowned file, missing signature, wrong reviewer, or stale source | New start in each delivery and mode | Pending, previous good state retained | 0 |
| E4 | True zero-source census under explicit exclusions | New start in both delivery modes | Verified zero-source receipt | 1 |
| E5 | Mixed and non-Python-only source | New start and repair | Accept only with complete reviewed manual coverage | 1 after verification |
| E6 | Cancellation, repeat, interruption before start publication and after publication | Status, cancel, explicit resume | Recover same operation, cancel pending or admit once | 0 or 1 |
| E7 | New installation or tool identity change, foreign receipt and stale input | Existing current and pending starts | Rebuild or preserve pending, never rely on foreign or stale proof | 0 until verified |
| E8 | Populated fresh and upgraded adopters | First admission, then 5 warm checks and incremental repair | Observe required source coverage, timing and owner budget | 1 after verification |

The repository-local verifier consumes a committed owner policy and peer review signatures over the policy and mapping-ruling bytes. A role is authorized only for its listed author identities and independent harness or human identity. The Git-tracked source inventory is classified independently of the structural exporter. Receipts and requests live in a writable local Git administration directory. State changes are serialized. Project files are untouched while pending. Existing bare legacy phase tools remain available to unconfigured callers under the explicit pre-upgrade transition contract. Delivered new-start skills invoke the shared admission command before writing start artifacts. A configured bare phase tool uses the same command.

Phase records, production runtime timing and the rollout gate use the commands and coverage actually observed, including any gaps. New scripts require focused adopter tests, synced and plugin copies, strict index evidence, an independent review, and the existing doc site.

## Public fixture proposals
{"assertion": "Execute selected cleanup rows", "author": "phase5-implementation", "components": ["cleanup.scan"], "evidence": [{"end": 1605, "path": "skills/disk-cleanup/scripts/disk_cleanup.py", "sha256": "8e66c6895e4224c3a283b4c5c729306f49939c539a80e89b0ec513b22aa0879d", "start": 1588}], "id": "cleanup.scan", "relation": "owns", "responsibility": "cleanup.scan.remove_rows", "reviewer": "fable-fixture-reviewer", "ruling": "fixture-cleanup.scan"}
1588: def remove_rows(machine: Machine, settings: dict, plan: dict, ids: "list[str]", reviewed: "set[str]", *,
1589:                 yes: bool, probe=None, free=None, clean_seconds: float = CLEAN_SECONDS) -> "list[dict]":
1590:     """One result per named id, in the order named: would remove, removed, removed in part or
1591:     refused, with the reason. Without ``yes`` nothing is changed. ``probe`` (None: keep the machine's
1592:     answer) reads liveness again before each row is judged."""
1593:     rows_by_id = {row["id"]: row for row in plan["rows"]}
1594:     results, handled = [], set()
1595:     for row_id in ids:
1596:         if row_id in handled:
1597:             continue
1598:         handled.add(row_id)
1599:         row = rows_by_id[row_id]
1600:         listed = row.get("members")
1601:         # the size the removal reaches: a history row's old sessions, not all of them (phase-2-r1 F10)
1602:         reached = sum(m["bytes"] for m in listed) if isinstance(listed, list) else row["bytes"]
1603:         result = {"id": row_id, "kind": row["kind"], "path": row["path"], "bytes": reached,
1604:                   "result": "refused", "reason": ""}
1605:         results.append(result)

{"assertion": "Parse recorded coder attribution trailers", "author": "phase5-implementation", "components": ["coders.attribution"], "evidence": [{"end": 109, "path": "skills/coders/scripts/coders_tool.py", "sha256": "76914c48aaa2a044c2e918a1ac5c698b3031cea4099bc9d7217160ad459bc9f8", "start": 92}], "id": "coders.attribution", "relation": "owns", "responsibility": "coders.attribution.parse_trailer", "reviewer": "fable-fixture-reviewer", "ruling": "fixture-coders.attribution"}
92: def parse_trailer(value: str, tools) -> dict:
93:     if not value:
94:         raise Refused("empty Coded-By value")
95:     parts = value.split("; ")
96:     if any(";" in part for part in parts):
97:         raise Refused("attribute separator must be semicolon and space")
98:     name = parts[0]
99:     tool, _, model = name.partition("/")
100:     parsed = dict(tool=tool, model=None, effort=None, cli=None)
101:     if tool == "human":
102:         if value != "human":
103:             raise Refused("human takes no model or attributes")
104:         return parsed
105:     if not re.fullmatch(TOOL, tool) or tool not in tools:
106:         raise Refused("unknown tool")
107:     if not re.fullmatch(MODEL, model):
108:         raise Refused("missing or invalid model")
109:     parsed["model"] = model

{"assertion": "Run configured checks on a selected Git view", "author": "phase5-implementation", "components": ["commits.check"], "evidence": [{"end": 218, "path": "skills/commit-checks/scripts/check.py", "sha256": "870703f38119086515c068cbefef4d810ddbd1ed9c10c648d94f293320476f74", "start": 201}], "id": "commits.check", "relation": "owns", "responsibility": "commits.check.check_view", "reviewer": "fable-fixture-reviewer", "ruling": "fixture-commits.check"}
201: def check_view(root, env, parent, paths, staged, sha, merge):
202:     scripts, selected, settings, config, required, gnd = requirements(root)
203:     ready = readiness(root, required, gnd, env)
204:     status = 0
205:     if required and not ready["ok"]:
206:         print(f"required GND check could not run: {ready['detail']}\n{ready['fix']}")
207:         status = 2
208:     index, rules, phase = (scripts[k] for k in (INDEX, RULES, PHASE))
209:     docs_dir = settings[INDEX].get("docs_dir", "docs/components")
210:     catalog = inside(root, str(Path(docs_dir) / "COMPONENTS.md"))
211:     planning = Path(settings[PHASE].get("planning_dir", ".planning"))
212:     state = inside(root, str(planning / "STATE.md"))
213:     search = settings[INDEX].get("require_search", False)
214:     if index.is_file():
215:         if not catalog.is_file():
216:             print("component catalog missing from the judged tree; stage the catalog and its generated pages")
217:             print("changed files:", ", ".join(sorted(paths)))
218:             status = max(status, 1)

{"assertion": "Deliver commit-check support files", "author": "phase5-implementation", "components": ["commits.install"], "evidence": [{"end": 97, "path": "skills/commit-checks/scripts/install.py", "sha256": "d4550a62295b2d4ac1fba859ea269fdcbcf86add496aefbb92080061715f26b1", "start": 81}], "id": "commits.install", "relation": "owns", "responsibility": "commits.install.deliver", "reviewer": "fable-fixture-reviewer", "ruling": "fixture-commits.install"}
81: def deliver(unit, adoption):
82:     if unit == UNIT:
83:         return
84:     sources = delivery_sources(UNIT, adoption)
85:     if unit.exists():
86:         for name, src in sources.items():
87:             dest = unit / name
88:             if dest.resolve() != dest or not dest.is_file() or dest.read_bytes() != src.read_bytes():
89:                 raise ValueError(f"{dest} differs from the delivered file; update the unit before installing")
90:         return
91:     unit.parent.mkdir(parents=True, exist_ok=True)
92:     with tempfile.TemporaryDirectory(dir=unit.parent) as temp:
93:         staged = Path(temp) / "unit"
94:         for name, src in sources.items():
95:             (staged / name).parent.mkdir(parents=True, exist_ok=True)
96:             shutil.copy2(src, staged / name)
97:         staged.rename(unit)

{"assertion": "Dispatch the component index CLI", "author": "phase5-implementation", "components": ["components.index"], "evidence": [{"end": 2731, "path": "skills/components/scripts/components_index.py", "sha256": "5c7a38214e3d8fa59644f6ee9faafbc7fbf521f41bf4cbb591301106fca114e7", "start": 2714}], "id": "components.index", "relation": "owns", "responsibility": "components.index.main", "reviewer": "fable-fixture-reviewer", "ruling": "fixture-components.index"}
2714: def main(argv: list[str] | None = None) -> int:
2715:     parser = argparse.ArgumentParser(description=__doc__)
2716:     parser.add_argument('--root', type=Path)
2717:     parser.add_argument('--check', action='store_true')
2718:     parser.add_argument('--strict', action='store_true', help='with --check: also fail on a module with no component')
2719:     parser.add_argument('--no-cache', dest='fresh', action='store_true',
2720:                         help='parse every source file, ignoring what earlier runs kept')
2721:     commands = parser.add_subparsers(dest='command')
2722:     reach = commands.add_parser('reach', help='query Python dependency paths using GND')
2723:     reach.add_argument('mode', choices=('forward', 'reverse', 'candidates'))
2724:     for flag in ('source-dir', 'entry', 'console', 'script'):
2725:         reach.add_argument('--' + flag, action='append', default=[])
2726:     reach.add_argument('--profile', default='selected')
2727:     reach.add_argument('--context', type=Path)
2728:     reach.add_argument('--target')
2729:     reach.add_argument('--gnd-python', default=sys.executable)
2730:     commands.add_parser('write')
2731:     commands.add_parser('init')

{"assertion": "Enumerate source files for Python reachability", "author": "phase5-implementation", "components": ["components.reach"], "evidence": [{"end": 44, "path": "skills/components/scripts/python_reach.py", "sha256": "6ac35e862e48ac213cb8d4db58ff986301a99ac5b76c0c10d36e764d41050bfa", "start": 34}], "id": "components.reach", "relation": "owns", "responsibility": "components.reach.sources", "reviewer": "fable-fixture-reviewer", "ruling": "fixture-components.reach"}
34: def sources(root, dirs):
35:     data = {}
36:     for directory in dirs:
37:         base = root / directory
38:         if not base.is_dir():
39:             raise ValueError(f"missing source directory: {directory}")
40:         for path in sorted(base.rglob("*.py")):
41:             if not path.resolve().is_relative_to(root):
42:                 raise ValueError(f"source escapes checkout: {path}")
43:             data[path.relative_to(root)] = path.read_bytes()
44:     return data

{"assertion": "Parse an architectural area pair", "author": "phase5-implementation", "components": ["components.rules"], "evidence": [{"end": 1176, "path": "skills/components/scripts/rules_check.py", "sha256": "6aa2d0e91d72bbc1fd6d7f086bbf38efdd36d8584816adf56264b8254126f4f6", "start": 1167}], "id": "components.rules", "relation": "owns", "responsibility": "components.rules.area_pair", "reviewer": "fable-fixture-reviewer", "ruling": "fixture-components.rules"}
1167: def area_pair(constraint: dict) -> tuple | None:
1168:     """(source area, target area) of a forbidden pair GND proposes: a use from the one never reaches the other."""
1169:     try:
1170:         atoms, target = constraint['antecedent'], constraint['consequent']['absence']
1171:         source = next(atom['bind']['area'] for atom in atoms if atom['fact_type'] == 'component_in_area')
1172:         if target['fact_type'] != 'component_in_area' or target['bind']['area'] == source:
1173:             return None  # a use inside one area is not a layer
1174:         return source, target['bind']['area']
1175:     except (KeyError, TypeError, StopIteration):
1176:         return None

{"assertion": "Read the recorded hand-off inventory", "author": "phase5-implementation", "components": ["handoff.notes"], "evidence": [{"end": 1156, "path": "skills/dev-handoff/scripts/handoff.py", "sha256": "93d9f3b9effd6654384ebcdf0856b3c888f9b11ee806254b38e1ce4c4282e1d5", "start": 1139}], "id": "handoff.notes", "relation": "owns", "responsibility": "handoff.notes.read_inventory", "reviewer": "fable-fixture-reviewer", "ruling": "fixture-handoff.notes"}
1139: def read_inventory(path: Path, snapshot: str) -> tuple[list[dict], str, str]:
1140:     """Return a fully validated inventory, recorded commit, and any reason it is unavailable."""
1141:     records = [line for line in snapshot.split("\n") if line.startswith(META_PREFIX)]
1142:     if len(records) != 1:
1143:         return [], "", "the note needs one bound inventory; run handoff.py write on the leaving checkout"
1144:     try:
1145:         line = records[0]
1146:         if line.endswith("\r"):
1147:             raise ValueError("CRLF conversion in the note; check Git eol attributes")
1148:         if not line.endswith(" -->"):
1149:             raise ValueError("invalid inventory metadata line")
1150:         meta = json.loads(line[len(META_PREFIX):-4])
1151:         companion = path.with_suffix(".inventory.json")
1152:         if not isinstance(meta, dict) or meta.get("name") != companion.name:
1153:             raise ValueError("inventory filename differs")
1154:         if companion.is_symlink() or not companion.is_file():
1155:             raise ValueError("inventory companion is missing or not a regular file")
1156:         head = meta.get("head")

{"assertion": "Convert a GSD project to the development workflow", "author": "phase5-implementation", "components": ["migrate.from_gsd"], "evidence": [{"end": 1181, "path": "devtools/from_gsd.py", "sha256": "cf725430f91439fda385e595c6513cb71773315162218b124abe017e709ba781", "start": 1164}], "id": "migrate.from_gsd", "relation": "owns", "responsibility": "migrate.from_gsd.convert", "reviewer": "fable-fixture-reviewer", "ruling": "fixture-migrate.from_gsd"}
1164: def convert(model: dict, owner: str = "", base: str = "", release: str = "", tool: str = "",
1165:             dry_run: bool = False, root_plan: bool = False, ignored_plan: bool = False) -> dict:
1166:     if not TEMPLATES.is_dir():
1167:         raise Stop("%s is missing: run this script from a whole dev-tools checkout" % TEMPLATES)
1168:     planning, project, folder = model["planning"], model["project"], model["planning_dir"]
1169:     plans = model["plans"]
1170:     if model["other_plans"] and not plans["here"] and not root_plan:
1171:         raise Stop("GSD keeps %d workstream(s) under %s/workstreams/%s, and this command moves one plan. Run "
1172:                    "'survey' to see them. Then pass --root-plan to move the root plan and leave the workstreams as "
1173:                    "history, or --planning-dir %s/workstreams/<name> to move one of them"
1174:                    % (len(model["other_plans"]), folder,
1175:                       " and names '%s' as the one in use" % plans["active"] if plans["active"] else "", folder))
1176:     if model["ignored"] and not ignored_plan:
1177:         raise Stop("git ignores %s/, so nothing the move writes could be committed. Take the folder out of "
1178:                    ".gitignore and commit it first, or pass --ignored-plan to move it as it is" % folder)
1179:     base = base or model["base"][0]
1180:     if not base:
1181:         raise Stop("the project's base branch cannot be told (no origin/HEAD, and no branch named main, master or "

{"assertion": "Resolve the eligible coder pool for a request", "author": "phase5-implementation", "components": ["phase.coder_pool"], "evidence": [{"end": 447, "path": "skills/phase/process-phase/scripts/coder_pool.py", "sha256": "7d22c78fb0d6c9ff4d876efb07ba8d8752d8ebcf50b505610e13ec393a6f678d", "start": 430}], "id": "phase.coder_pool", "relation": "owns", "responsibility": "phase.coder_pool.resolve", "reviewer": "fable-fixture-reviewer", "ruling": "fixture-phase.coder_pool"}
430: def resolve(config: dict, installed: dict) -> dict:
431:     """The coder pool and its parallel limits, with what was dropped or replaced as warnings."""
432:     warnings = []
433:     roles = table(config, "roles")
434:     implementer = roles.get("implementer")
435:     candidates = roles.get("coders", [implementer] if implementer else DEFAULT_CODERS)
436:     if not isinstance(candidates, list) or not all(isinstance(name, str) for name in candidates):
437:         raise SystemExit("coder pool configuration: roles.coders must be a list of tool names")
438:     configured = []
439:     pool = []
440:     available = False
441:     for candidate in dict.fromkeys(candidates):
442:         name, slash, model = candidate.partition("/")
443:         if name not in KNOWN_TOOLS:
444:             warnings.append("coders: %s is not one of %s, dropped" % (candidate, ", ".join(KNOWN_TOOLS)))
445:             continue
446:         # Explicit model selectors must fit the model field of a Coded-By trailer.
447:         if slash and not re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9._:/-]*", model):

{"assertion": "Run project checks for the Codex phase gate", "author": "phase5-implementation", "components": ["phase.codex_gate"], "evidence": [{"end": 132, "path": "skills/phase/process-phase/scripts/codex_gate.py", "sha256": "b76100bba5d96943fbb8df8f8437914a449bfc0a825c1790c928ccfca516faf9", "start": 115}], "id": "phase.codex_gate", "relation": "owns", "responsibility": "phase.codex_gate.run_project_checks", "reviewer": "fable-fixture-reviewer", "ruling": "fixture-phase.codex_gate"}
115: def run_project_checks(root, revision, commands, log, scope_code):
116:     outcomes = [f"scope exited {scope_code}"]
117:     codes = [scope_code]
118:     # A checker's optional cache and Python import cache must not alter the round under review.
119:     with tempfile.TemporaryDirectory() as cache:
120:         env = dict(git_environment(), XDG_CACHE_HOME=cache, PYTHONDONTWRITEBYTECODE="1")
121:         for label, argv in commands:
122:             script, *args = argv
123:             done = subprocess.run([sys.executable, str(script), *args], cwd=root, env=env, capture_output=True)
124:             output = os.fsdecode(done.stdout + done.stderr).rstrip()
125:             if done.returncode and output:
126:                 print(output)
127:             skip = next((line for line in output.splitlines() if line.startswith("skip:")), "")
128:             outcome = f"{label} exited {done.returncode}"
129:             outcomes.append(outcome + (f" ({skip})" if skip else ""))
130:             codes.append(done.returncode if done.returncode >= 0 else 1)
131:     summary = f"round checks against {revision} | " + " | ".join(outcomes)
132:     print(summary)

{"assertion": "Initialize phase planning artifacts", "author": "phase5-implementation", "components": ["phase.state"], "evidence": [{"end": 675, "path": "skills/phase/process-phase/scripts/phase_tool.py", "sha256": "78d203e6ae6752717a5403cc746254e7fab1c1fdd186dfee2836484aa50220ee", "start": 658}], "id": "phase.state", "relation": "owns", "responsibility": "phase.state.cmd_init", "reviewer": "fable-fixture-reviewer", "ruling": "fixture-phase.state"}
658: def cmd_init(pl: Planning, args) -> dict:
659:     pl.require()
660:     nn = norm_phase(args.phase)
661:     phase = pl.phase(nn) or {}
662:     pdir = pl.ensure_phase_dir(nn)
663:     subs = {"{{PHASE}}": nn, "{{TITLE}}": phase.get("title", "Phase " + nn),
664:             "{{SLUG}}": phase.get("slug", "phase"),
665:             "{{TRIAL_HOME}}": rel(pl.root, pdir / (nn + "-EVIDENCE") / "trials")}
666:     created = []
667:     for template, target in [("CONTEXT.md", "CONTEXT.md"), ("DISCUSSION-LOG.md", "DISCUSSION-LOG.md"),
668:                              ("TESTS.md", "TESTS.md"),
669:                              ("DEFERRED.md", "DEFERRED.md")]:
670:         src = TEMPLATES_DIR / template
671:         dest = pdir / ("%s-%s" % (nn, target))
672:         if dest.exists():
673:             continue
674:         if src.is_file():
675:             text = src.read_text(encoding="utf-8")

{"assertion": "Select tests by phase during pytest collection", "author": "phase5-implementation", "components": ["phase.test_selection"], "evidence": [{"end": 60, "path": "skills/phase/pytest/phase_selection.py", "sha256": "fb3aa9072b96e0f994059f99a031ef9593374ba57db30926b39850cfb2303e8b", "start": 43}], "id": "phase.test_selection", "relation": "owns", "responsibility": "phase.test_selection.pytest_collection_modifyitems", "reviewer": "fable-fixture-reviewer", "ruling": "fixture-phase.test_selection"}
43: def pytest_collection_modifyitems(config, items):
44:     root = Path(str(config.rootdir))
45:     acceptance = (root / config.getini("phase_acceptance_dir")).resolve().as_posix().rstrip("/")
46:     package = re.compile(re.escape(acceptance) + r"/p(\d{2,}(?:_\d+)*)_")
47:     wanted = phase_id(config.getoption("--phase")) if config.getoption("--phase") else None
48:     done = completed_phases(root / config.getini("phase_planning_dir"))
49:     named = [Path(str(config.invocation_params.dir), arg.split("::")[0]).resolve().as_posix()
50:              for arg in config.args]
51:     named = [path for path in named if path.startswith(acceptance + "/")]
52:     keep, drop = [], []
53:     for item in items:
54:         path = Path(str(item.fspath)).as_posix()
55:         match = package.match(path)
56:         phase = match.group(1).replace("_", ".") if match else None
57:         if phase and phase.count(".") > 3:
58:             raise pytest.UsageError("acceptance package exceeds four phase segments: %s" % match.group(0))
59:         if any(path == given or path.startswith(given + "/") for given in named):
60:             selected = True

{"assertion": "Build the generated plugin trees", "author": "phase5-implementation", "components": ["plugins.build"], "evidence": [{"end": 226, "path": "devtools/build_plugins.py", "sha256": "02ee8cf2d441014718a2bee6bc44de6b8b1ec91e3e24bfa73c3e56191c7886ce", "start": 209}], "id": "plugins.build", "relation": "owns", "responsibility": "plugins.build.build", "reviewer": "fable-fixture-reviewer", "ruling": "fixture-plugins.build"}
209: def build() -> dict[Path, bytes]:
210:     hits: dict[str, int] = {}
211:     out: dict[Path, bytes] = {}
212:     for name, spec in PLUGINS.items():
213:         for dest, data in build_plugin(name, spec, hits).items():
214:             out[OUT / name / dest] = data
215:     every = REWRITES + [rule for spec in PLUGINS.values() for rule in spec["rewrites"]]
216:     unused = [pattern for pattern, _ in every if not hits.get(pattern)]
217:     if unused:
218:         raise SystemExit("rewrites that matched nothing (update REWRITES):\n  " + "\n  ".join(unused))
219:     marketplace = {
220:         "name": MARKETPLACE_NAME,
221:         "owner": OWNER,
222:         "description": "The dev-tools development-process skills as Claude Code plugins. Install one workflow.",
223:         "plugins": [{"name": name, "source": f"./plugins/{name}", "description": spec["description"],
224:                      "category": "development", "keywords": spec["keywords"]} for name, spec in PLUGINS.items()],
225:     }
226:     out[MARKETPLACE] = (json.dumps(marketplace, indent=2) + "\n").encode("utf-8")

{"assertion": "Advance the plugin version", "author": "phase5-implementation", "components": ["plugins.release"], "evidence": [{"end": 143, "path": "devtools/release_plugins.py", "sha256": "54448b8665cd5876366e95373016b030be26f77efecfc1f3e3a24801ae1bb83b", "start": 135}], "id": "plugins.release", "relation": "owns", "responsibility": "plugins.release.cmd_bump", "reviewer": "fable-fixture-reviewer", "ruling": "fixture-plugins.release"}
135: def cmd_bump(args) -> int:
136:     current = build_plugins.version()
137:     tags = released()
138:     floor = max(parse(current), tags[-1][0] if tags else (0, 0, 0))
139:     new = next_version(".".join(map(str, floor)), args.part)
140:     build_plugins.VERSION_FILE.write_text(new + "\n", encoding="utf-8")
141:     build_plugins.main([])
142:     print(f"plugins: {current} -> {new}; commit devtools/PLUGIN_VERSION and plugins/ with the change")
143:     return 0

{"assertion": "Sanitize a recorded review", "author": "phase5-implementation", "components": ["review.rounds"], "evidence": [{"end": 881, "path": "skills/milestone/process-phase/scripts/review_tool.py", "sha256": "674070ebc9a8b5437520dfc047ebd69d61a4310a0a56a0d4dab749ba9ef299d6", "start": 864}], "id": "review.rounds", "relation": "owns", "responsibility": "review.rounds.cmd_sanitize", "reviewer": "fable-fixture-reviewer", "ruling": "fixture-review.rounds"}
864: def cmd_sanitize(args, settings) -> int:
865:     root = repo_root()
866:     out, _ = load_brief(args.dir)
867:     places = [(str(root), "<repo>"), (str(Path.home()), "<home>")]
868:     for name in ("review.md", "review.log"):
869:         path = out / name
870:         if not path.is_file():
871:             continue
872:         text = path.read_text(encoding="utf-8", errors="replace")
873:         count = 0
874:         for real, placeholder in places:
875:             count += text.count(real)
876:             text = text.replace(real, placeholder)
877:         if not count:
878:             print(f"{name}: nothing to replace")
879:             continue
880:         if name == "review.md":
881:             text = (f"<!-- Edited by review_tool.py sanitize: {count:d} absolute path(s) replaced with <repo> "

{"assertion": "Read project sync configuration", "author": "phase5-implementation", "components": ["sync.copies"], "evidence": [{"end": 131, "path": "devtools/sync.py", "sha256": "6d38a1074a8ba55304d53d93942d0d7b528ae9eeab9aea90edd5d218cf254be5", "start": 114}], "id": "sync.copies", "relation": "owns", "responsibility": "sync.copies.read_config", "reviewer": "fable-fixture-reviewer", "ruling": "fixture-sync.copies"}
114: def read_config(project: Path) -> dict:
115:     config_path = project / CONFIG
116:     if not config_path.is_file():
117:         raise SyncError(f"{config_path} not found")
118:     try:
119:         config = tomllib.loads(config_path.read_text(encoding="utf-8"))
120:     except (OSError, UnicodeDecodeError, tomllib.TOMLDecodeError) as error:
121:         raise SyncError(f"{config_path} cannot be read: {error}")
122:     unknown = sorted(set(config) - {"sync", "after_apply", "declined"})
123:     if unknown:
124:         raise SyncError(f"{config_path}: unknown top-level keys: {unknown}")
125:     entries = config.get("sync", [])
126:     if not isinstance(entries, list) or not all(isinstance(entry, dict) for entry in entries):
127:         raise SyncError(f"{config_path}: sync must be a list of [[sync]] tables")
128:     for entry in entries:
129:         if not all(isinstance(entry.get(key, ""), str) for key in ("source", "dest", "replaces")):
130:             raise SyncError(f"{config_path}: source, dest and replaces in [[sync]] must be strings")
131:         exclude, values, settings = entry.get("exclude", []), entry.get("values", {}), entry.get("settings", {})
## Tracked diff
diff --git a/devtools/ontology_snapshot.py b/devtools/ontology_snapshot.py
index 6f55584..abad624 100644
--- a/devtools/ontology_snapshot.py
+++ b/devtools/ontology_snapshot.py
@@ -1,417 +1,9 @@
-"""Build a review-bound architecture snapshot from component facts and Git."""
+"""Run the delivered ontology snapshot command from a development checkout."""
 
-from __future__ import annotations
-
-import argparse
-import hashlib
-import json
-import os
-from pathlib import Path, PurePosixPath
-import subprocess
-import sys
-from contextlib import contextmanager
-from functools import lru_cache
-from tempfile import NamedTemporaryFile, TemporaryDirectory
-
-
-FORMAT = "devtools-ontology/1"
-
-
-def digest(data: bytes) -> str:
-    return hashlib.sha256(data).hexdigest()
-
-
-def encode(data: object) -> bytes:
-    return (json.dumps(data, sort_keys=True, ensure_ascii=True, indent=2) + "\n").encode()
-
-
-@lru_cache(maxsize=1)
-def git_environment() -> dict[str, str]:
-    local = subprocess.check_output(["git", "rev-parse", "--local-env-vars"], text=True).split()
-    return {key: value for key, value in os.environ.items() if key not in local}
-
-
-def git(root: Path, *args: str, selected_index: bool = False) -> bytes:
-    env = dict(git_environment(), GIT_CONFIG_GLOBAL=os.devnull)
-    if selected_index and "GIT_INDEX_FILE" in os.environ:
-        env["GIT_INDEX_FILE"] = os.environ["GIT_INDEX_FILE"]
-    return subprocess.check_output(["git", "-C", str(root), *args], env=env)
-
-
-def relative_path(value: str) -> PurePosixPath:
-    path = PurePosixPath(value)
-    if not value or path.is_absolute() or ".." in path.parts or str(path) != value:
-        raise ValueError(f"invalid repository path: {value!r}")
-    return path
-
-
-def build_inventory(root: Path, revision: str, prefixes: list[str], owners: dict) -> dict:
-    scope = [relative_path(prefix) for prefix in prefixes]
-    entries = git(root, "ls-tree", "-rz", "--full-tree", revision)
-    inventory = {}
-    matched = set()
-    for entry in entries.rstrip(b"\0").split(b"\0") if entries else ():
-        metadata, name = entry.split(b"\t", 1)
-        mode, _, blob = metadata.decode().split()
-        path = relative_path(os.fsdecode(name))
-        selected = {prefix for prefix in scope if path.is_relative_to(prefix)}
-        matched.update(selected)
-        components = owners.get(str(path), [])
-        row = {"disposition": "outside_scope"}
-        if components:
-            row["components"] = components
-        if selected:
-            row.update(disposition="unsupported", object=blob)
-            if mode in {"100644", "100755"}:
-                raw = git(root, "cat-file", "blob", blob)
-                row["sha256"] = digest(raw)
-                row["lines"] = len(raw.splitlines())
-                if path.suffix == ".py":
-                    row["disposition"] = "indexed" if components else "unresolved"
-                    row["components"] = components
-        inventory[str(path)] = row
-    if set(scope) - matched - {PurePosixPath(".")}:
-        raise ValueError("a source scope prefix has no paths in the selected Git tree")
-    if owners.keys() - inventory.keys():
-        raise ValueError("component facts name paths absent from the selected Git tree")
-    return inventory
-
-
-def mapping_state(mapping: dict, components: set[str], inventory: dict,
-                  reviews: dict[str, bytes]) -> str:
-    for field in ("id", "author", "reviewer", "ruling", "assertion", "responsibility", "review_sha256"):
-        if not isinstance(mapping[field], str) or not mapping[field].strip():
-            raise ValueError(f"mapping {field} must be a nonblank string")
-    if mapping["review_sha256"] not in reviews:
-        raise ValueError("the referenced review artifact is missing or changed")
-    if mapping.get("disposition", "accepted") not in ("accepted", "withdrawn"):
-        raise ValueError("unknown mapping disposition")
-    reviewer = mapping["reviewer"]
-    if reviewer.strip() == mapping["author"].strip():
-        raise ValueError("accepted mappings require a distinct reviewer")
-    names = mapping["components"]
-    if not isinstance(names, list) or not all(isinstance(name, str) and name for name in names):
-        raise ValueError("mapping components must be a list of component IDs")
-    endpoints = set(names)
-    relation = mapping["relation"]
-    if relation == "owns":
-        if len(mapping["components"]) != 1 or not mapping["responsibility"]:
-            raise ValueError("ownership requires one component and a responsibility ID")
-    elif relation != "delegates" or len(mapping["components"]) != 2 or len(endpoints) != 2:
-        raise ValueError("delegation requires two distinct ordered component endpoints")
-    evidence = mapping["evidence"]
-    if not endpoints or not evidence:
-        raise ValueError("accepted mappings require component endpoints and source evidence")
-    current = endpoints <= components
-    for locator in evidence:
-        path = str(relative_path(locator["path"]))
-        start, end = locator["start"], locator["end"]
-        sha256 = locator["sha256"]
-        if not (type(start) is int and type(end) is int and 1 <= start <= end):
-            raise ValueError(f"invalid source locator: {path}")
-        if len(sha256) != 64 or any(digit not in "0123456789abcdef" for digit in sha256):
-            raise ValueError(f"invalid evidence digest: {path}")
-        source = inventory.get(path, {})
-        indexed_owners = set(source.get("components", []))
-        if (source.get("sha256") != sha256 or source.get("disposition") != "indexed"
-                or (indexed_owners and not endpoints & indexed_owners)):
-            current = False
-        elif end > source["lines"]:
-            raise ValueError(f"source locator exceeds file length: {path}")
-    return "active" if current else "stale"
-
-
-def snapshot(root: Path, facts_bytes: bytes, mappings: list, prefixes: list,
-             previous: dict | None, reviews: dict[str, bytes], *, maintenance: bool = False) -> dict:
-    facts = json.loads(facts_bytes)
-    revision = git(root, "rev-parse", "HEAD").decode().strip()
-    if git(root, "status", "--porcelain", "--untracked-files=no"):
-        raise ValueError("selected Git checkout has tracked changes")
-    if facts["format"] != "devtools-facts/1" or facts["revision"] != revision:
-        raise ValueError("component facts must describe the selected HEAD revision")
-
-    rows = facts["facts"]
-    components = {row["component"] for row in rows["component_is_listed"]}
-    owners = {}
-    for row in rows["component_has_module"]:
-        if row["component"] not in components:
-            raise ValueError("component module fact has an unknown endpoint")
-        owners.setdefault(row["path"], set()).add(row["component"])
-    owners = {path: sorted(names) for path, names in owners.items()}
-    inventory = build_inventory(root, revision, prefixes, owners)
-
-    if previous is not None:
-        if not isinstance(previous, dict) or previous.get("format") != FORMAT:
-            raise ValueError("unsupported previous snapshot format")
-        if previous["scope"] != sorted(set(prefixes)):
-            raise ValueError("previous snapshot uses a different scope")
-        prior_revision = previous["revision"]
-        if not isinstance(prior_revision, str) or len(prior_revision) != len(revision) or any(
-            digit not in "0123456789abcdef" for digit in prior_revision
-        ):
-            raise ValueError("invalid previous snapshot revision")
-        git(root, "merge-base", "--is-ancestor", prior_revision, revision)
-    if not isinstance(mappings, list):
-        raise ValueError("mappings must be a list")
-    previous = previous or {"mappings": {}, "history": []}
-    last = previous["mappings"]
-    history = {encode(item): item for item in previous["history"]}
-    accepted = {}
-    moves = renamed_paths(root, previous["revision"], revision) if maintenance and last else {}
-    for mapping in mappings:
-        state = mapping_state(mapping, components, inventory, reviews)
-        identifier = mapping["id"]
-        if identifier in accepted:
-            raise ValueError(f"duplicate mapping ID: {identifier}")
-        prior = last.get(identifier)
-        changed = prior is None or prior["mapping"] != mapping
-        withdrawal = mapping.get("disposition") == "withdrawn"
-        moved = changed and prior is not None and mechanical_move(prior["mapping"], mapping, moves)
-        if changed and not moved:
-            rulings = [item["mapping"] for item in history.values()]
-            if prior:
-                rulings.append(prior["mapping"])
-            if any(item["id"] == identifier and item["ruling"] == mapping["ruling"]
-                   for item in rulings):
-                raise ValueError(f"changed or superseded mapping needs a new review ruling: {identifier}")
-            if maintenance:
-                if prior and prior["mapping"]["review_sha256"] == mapping["review_sha256"]:
-                    raise ValueError(f"semantic change needs a new review artifact: {identifier}")
-                check_mapping_review(mapping, reviews[mapping["review_sha256"]])
-            if state == "stale" and not withdrawal:
-                raise ValueError(f"new mapping has an unknown endpoint or stale evidence: {identifier}")
-        if withdrawal and changed:
-            fields = {"disposition", "reviewer", "ruling", "review_sha256"}
-            old = prior["mapping"] if prior else {}
-            if (not maintenance or not prior or
-                    {key: value for key, value in old.items() if key not in fields} !=
-                    {key: value for key, value in mapping.items() if key not in fields}):
-                raise ValueError(f"withdrawal must preserve the preceding assertion: {identifier}")
-        accepted[identifier] = {"state": "withdrawn" if withdrawal else state, "mapping": mapping}
-    for identifier, row in last.items():
-        if identifier not in accepted:
-            accepted[identifier] = {"state": "stale", "mapping": row["mapping"]}
-        if accepted[identifier] != row:
-            history[encode(row)] = row
-    return {
-        "format": FORMAT,
-        "revision": revision,
-        "tree": git(root, "rev-parse", f"{revision}^{{tree}}").decode().strip(),
-        "facts_sha256": digest(facts_bytes),
-        "scope": sorted(set(prefixes)),
-        "inventory": inventory,
-        "structure": facts,
-        "mappings": accepted,
-        "history": [history[key] for key in sorted(history)],
-    }
-
-
-def check_mapping_review(mapping: dict, raw: bytes) -> None:
-    reviewed = {key: value for key, value in mapping.items() if key != "review_sha256"}
-    expected = {
-        "format": "devtools-ontology-review/1",
-        "mapping_sha256": digest(encode(reviewed)),
-        "author": mapping["author"],
-        "reviewer": mapping["reviewer"],
-        "ruling": mapping["ruling"],
-        "disposition": mapping.get("disposition", "accepted"),
-    }
-    if json.loads(raw) != expected:
-        raise ValueError(f"ruling does not bind the selected mapping: {mapping['id']}")
-
-
-def renamed_paths(root: Path, old: str, new: str) -> dict[str, str]:
-    fields = iter(git(root, "diff", "--name-status", "-z", "-M100%", old, new).split(b"\0")[:-1])
-    moves = {}
-    for status in fields:
-        path = os.fsdecode(next(fields))
-        if status.startswith((b"R", b"C")):
-            target = os.fsdecode(next(fields))
-            if status == b"R100":
-                moves[path] = target
-    return moves
-
-
-def mechanical_move(old: dict, new: dict, moves: dict[str, str]) -> bool:
-    if not moves:
-        return False
-    updated = [{**locator, "path": moves.get(locator["path"], locator["path"])} for locator in old["evidence"]]
-    return old["evidence"] != updated and {**old, "evidence": updated} == new
-
-
-@contextmanager
-def selected_checkout(root: Path, staged: bool, base: str | None):
-    """Materialize a clean, isolated checkout of the staged index or committed tip."""
-    if not staged and base is None:
-        yield root
-        return
-    head = git(root, "rev-parse", "--verify", "HEAD").decode().strip()
-    if base:
-        git(root, "merge-base", "--is-ancestor", base, head)
-    selected_tree = git(root, "write-tree", selected_index=True).decode().strip() if staged else None
-    env = dict(git_environment(), GIT_CONFIG_GLOBAL=os.devnull)
-    with TemporaryDirectory(prefix="ontology-view-") as folder:
-        checkout = Path(folder).resolve()
-        subprocess.run(["git", "clone", "--quiet", "--shared", "--no-checkout", "--",
-                        str(root), str(checkout)], env=env, check=True)
-        revision = head
-        if selected_tree:
-            env.update(GIT_AUTHOR_DATE="2000-01-01T00:00:00Z", GIT_COMMITTER_DATE="2000-01-01T00:00:00Z")
-            revision = subprocess.check_output(
-                ["git", "-C", str(checkout), "-c", "user.name=dev-tools view",
-                 "-c", "user.email=ontology@dev-tools.invalid", "commit-tree", selected_tree,
-                 "-p", head, "-m", "Staged ontology source view"],
-                env=env, text=True,
-            ).strip()
-        subprocess.run(["git", "-C", str(checkout), "-c", f"core.hooksPath={os.devnull}",
-                        "checkout", "--quiet", "--detach", revision], env=env, check=True)
-        yield checkout
-
-
-def view_bytes(root: Path, path: Path) -> bytes:
-    relative = relative_path(path.as_posix())
-    name = root / relative
-    if any(part.is_symlink() for part in (name, *name.parents) if part.is_relative_to(root)):
-        raise ValueError(f"selected view file must not be a symlink: {relative}")
-    return name.read_bytes()
-
-
-def check_consultation(root: Path, data: bytes, prior_bytes: bytes) -> None:
-    row = json.loads(data)
-    head = row.get("head")
-    if (row.get("version") != 1 or not isinstance(head, str) or len(head) not in (40, 64)
-            or any(ch not in "0123456789abcdef" for ch in head)
-            or not isinstance(row.get("hits"), list) or not isinstance(row.get("query"), str)
-            or not row["query"].strip()):
-        raise ValueError("invalid consultation receipt")
-    git(root, "merge-base", "--is-ancestor", head, "HEAD")
-    if "ontology" in row:
-        binding = row["ontology"]
-        prior = json.loads(prior_bytes)
-        if (not isinstance(binding, dict) or binding.get("sha256") != digest(prior_bytes)
-                or prior.get("revision") != head):
-            raise ValueError("consultation refers to a different ontology snapshot")
-
-
-def check_current(result: dict) -> None:
-    states = {row["state"] for row in result["mappings"].values()}
-    if "stale" in states:
-        raise ValueError("stale reviewed mappings prevent verified publication")
-    dispositions = {row["disposition"] for row in result["inventory"].values()}
-    if "unresolved" in dispositions or ("indexed" in dispositions and "active" not in states):
-        raise ValueError("unresolved source or missing mappings prevent verified publication")
-
-
-def publish(path: Path, data: bytes) -> None:
-    stream = NamedTemporaryFile(dir=path.parent, prefix=f".{path.name}.", delete=False)
-    temporary = Path(stream.name)
-    try:
-        with stream:
-            stream.write(data)
-            stream.flush()
-            os.fsync(stream.fileno())
-        temporary.replace(path)
-    finally:
-        temporary.unlink(missing_ok=True)
-
-
-def main() -> None:
-    parser = argparse.ArgumentParser(description=__doc__)
-    parser.add_argument("--root", type=Path, required=True, help="Git checkout for the fact revision")
-    producer = parser.add_mutually_exclusive_group(required=True)
-    producer.add_argument("--facts", type=Path, help="components_index.py facts --modules JSON")
-    producer.add_argument("--exporter", type=Path, help="component index script for the selected Git view")
-    parser.add_argument("--mappings", type=Path, required=True, help="JSON list of reviewed mappings")
-    parser.add_argument("--source", action="append", required=True, help="Git-relative source path or directory")
-    parser.add_argument("--previous", type=Path, help="previous snapshot to reconcile")
-    parser.add_argument("--review", type=Path, action="append", default=[],
-                        help="review artifact referenced by mapping digest")
-    parser.add_argument("--output", type=Path)
-    parser.add_argument("--check-only", action="store_true", help="report the verified view without publishing it")
-    parser.add_argument("--consultation", type=Path, help="repository-relative search receipt for maintenance")
-    views = parser.add_mutually_exclusive_group()
-    views.add_argument("--staged", action="store_true", help="verify the Git index in an isolated checkout")
-    views.add_argument("--hook-view", action="store_true",
-                       help="verify the staged or committed view supplied by commit checks")
-    views.add_argument("--range-base", help="verify the committed tip against a preceding snapshot revision")
-    parser.add_argument("--require-current", action="store_true",
-                        help="refuse publication while any mapping has lost its reviewed evidence")
-    args = parser.parse_args()
-    maintenance = args.staged or args.hook_view or args.range_base is not None
-    if args.check_only == (args.output is not None):
-        parser.error("choose one of --output or --check-only")
-    if args.range_base == "":
-        parser.error("--range-base needs a Git revision")
-    if (args.staged or args.hook_view) and not args.check_only:
-        parser.error("staged and hook views only support --check-only")
-    if maintenance and not all((args.exporter, args.previous, args.consultation)):
-        parser.error("selected-view maintenance requires --exporter, --previous and --consultation")
-
-    try:
-        if args.output and args.output.is_symlink():
-            raise ValueError("snapshot output must not be a symlink")
-        if args.output and args.output.exists() and (
-            args.previous is None or args.previous.resolve() != args.output.resolve()
-        ):
-            raise ValueError("replacing a snapshot requires passing it as --previous")
-        root = args.root.resolve()
-        if args.previous and maintenance and args.previous.resolve().is_relative_to(root):
-            name = args.previous.resolve().relative_to(root).as_posix()
-            header = git(root, "--literal-pathspecs", "ls-tree", "HEAD", "--", name)
-            if not header.startswith((b"100644 blob ", b"100755 blob ")):
-                raise ValueError("an in-repository preceding snapshot must be tracked at HEAD")
-            prior_bytes = git(root, "show", f"HEAD:{name}")
-        else:
-            prior_bytes = args.previous.read_bytes() if args.previous else None
-        previous = json.loads(prior_bytes) if prior_bytes is not None else None
-        staged = args.staged
-        base_arg = args.range_base
-        if args.hook_view:
-            hook_view = os.environ.get("DVT_COMMIT_CHECK_VIEW")
-            hook_tip = os.environ.get("DVT_COMMIT_CHECK_TIP")
-            if hook_view not in ("staged", "range") or hook_tip != git(root, "rev-parse", "HEAD").decode().strip():
-                raise ValueError("hook view requires the commit check's selected view and tip")
-            staged = hook_view == "staged"
-            if not staged:
-                base_arg = previous["revision"]
-        if args.consultation and not maintenance:
-            raise ValueError("--consultation requires a maintenance view")
-        if base_arg:
-            base = git(root, "rev-parse", "--verify", "--end-of-options", base_arg + "^{commit}").decode().strip()
-            if not isinstance(previous, dict) or previous.get("revision") != base:
-                raise ValueError("range base must match the preceding snapshot revision")
-        else:
-            base = None
-        with selected_checkout(root, staged, base) as view:
-            if maintenance:
-                check_consultation(view, view_bytes(view, args.consultation), prior_bytes)
-            if args.facts:
-                facts_bytes = args.facts.read_bytes()
-            else:
-                exporter = args.exporter.resolve()
-                if maintenance and exporter.is_relative_to(root):
-                    exporter = view / exporter.relative_to(root)
-                facts_bytes = subprocess.check_output(
-                    [sys.executable, str(exporter), "--root", str(view), "facts", "--modules"],
-                    cwd=view, env=git_environment(),
-                )
-            read = (lambda path: view_bytes(view, path)) if maintenance else Path.read_bytes
-            reviews = {digest(raw): raw for raw in map(read, args.review)}
-            result = snapshot(view, facts_bytes, json.loads(read(args.mappings)),
-                              args.source, previous, reviews, maintenance=maintenance)
-            if maintenance or args.require_current or args.check_only:
-                check_current(result)
-            data = encode(result)
-            if args.check_only:
-                result_view = "staged" if staged else "range" if base else "committed"
-                print(json.dumps({"view": result_view, "base": previous["revision"] if previous else None,
-                                  "revision": result["revision"], "tree": result["tree"],
-                                  "snapshot_sha256": digest(data)}))
-            else:
-                publish(args.output, data)
-    except (AttributeError, OSError, ValueError, KeyError, TypeError, subprocess.CalledProcessError) as exc:
-        parser.exit(2, f"ontology snapshot: {exc}\n")
+from pathlib import Path
+import runpy
 
 
 if __name__ == "__main__":
-    main()
+    runpy.run_path(str(Path(__file__).resolve().parents[1] /
+                       "skills/components/scripts/ontology_snapshot.py"), run_name="__main__")
diff --git a/skills/milestone/process-milestone/SKILL.md b/skills/milestone/process-milestone/SKILL.md
index ca7a45a..be625c3 100644
--- a/skills/milestone/process-milestone/SKILL.md
+++ b/skills/milestone/process-milestone/SKILL.md
@@ -109,6 +109,12 @@ as blocked and continue independent preparation. In manual mode request the miss
 [review convergence rules](../process-phase/references/review-convergence.md)
 and never relabel one reviewer as a multi-reviewer review.
 
+## Ontology admission
+
+Before writing a new workflow start, run the shared ontology admission command. Use the installed components skill's `scripts/ontology_admission.py`, or the synced copy named in `.devtools-receipt.json`. Run it from the project root as `python3 SCRIPT --root . start --kind KIND --target TARGET`. Supply `--exporter` if the installed component exporter is elsewhere. For a milestone use the milestone ID. For a phase use `MILESTONE/phase-NN` in both the direct and coordinated paths. On exit 3 keep the request pending and perform no start writes. Report the request ID and recovery action. Resume with the same kind and target after repairs. An admitted duplicate supplies the existing start ID. If the planned artifact already exists, continue from it without allocating another. A phase started under an earlier release can retain its recorded state and report the pending ontology when it resumes.
+
+Use the same phase target as the direct phase workflow for each dispatched phase. Check its admission immediately before dispatch.
+
 ## Run the ready phases
 
 Select the first unfinished phase whose hard prerequisites are discharged.
diff --git a/skills/milestone/process-phase/SKILL.md b/skills/milestone/process-phase/SKILL.md
index e35bcac..2e67f9c 100644
--- a/skills/milestone/process-phase/SKILL.md
+++ b/skills/milestone/process-phase/SKILL.md
@@ -143,6 +143,10 @@ A milestone-wide auto instruction persists across its phases until revoked.
 Required plan and close reviews still run under their own protocol. Record their
 delegated owner dispositions separately; this skill remains a phase workflow.
 
+## Ontology admission
+
+Before writing a new workflow start, run the shared ontology admission command. Use the installed components skill's `scripts/ontology_admission.py`, or the synced copy named in `.devtools-receipt.json`. Run it from the project root as `python3 SCRIPT --root . start --kind KIND --target TARGET`. Supply `--exporter` if the installed component exporter is elsewhere. For a milestone use the milestone ID. For a phase use `MILESTONE/phase-NN` in both the direct and coordinated paths. On exit 3 keep the request pending and perform no start writes. Report the request ID and recovery action. Resume with the same kind and target after repairs. An admitted duplicate supplies the existing start ID. If the planned artifact already exists, continue from it without allocating another. A phase started under an earlier release can retain its recorded state and report the pending ontology when it resumes.
+
 ## Step 0 — Harvest the obligations
 
 Before phase work, run the delivered commit-checks inspector with
diff --git a/skills/milestone/start-milestone/SKILL.md b/skills/milestone/start-milestone/SKILL.md
index eba0d4b..d0be1cf 100644
--- a/skills/milestone/start-milestone/SKILL.md
+++ b/skills/milestone/start-milestone/SKILL.md
@@ -22,6 +22,10 @@ directory, read it first. The project owns it; it names the project's review
 instrument, test and gate commands, standing design rules and any
 project-specific record fields, and it governs project-specific matters.
 
+## Ontology admission
+
+Before writing a new workflow start, run the shared ontology admission command. Use the installed components skill's `scripts/ontology_admission.py`, or the synced copy named in `.devtools-receipt.json`. Run it from the project root as `python3 SCRIPT --root . start --kind KIND --target TARGET`. Supply `--exporter` if the installed component exporter is elsewhere. For a milestone use the milestone ID. For a phase use `MILESTONE/phase-NN` in both the direct and coordinated paths. On exit 3 keep the request pending and perform no start writes. Report the request ID and recovery action. Resume with the same kind and target after repairs. An admitted duplicate supplies the existing start ID. If the planned artifact already exists, continue from it without allocating another. A phase started under an earlier release can retain its recorded state and report the pending ontology when it resumes.
+
 ## Resolve the milestone and scope
 
 Accept `start-milestone <milestone>` or “plan the next milestone.” This is
diff --git a/skills/phase/process-phase/SKILL.md b/skills/phase/process-phase/SKILL.md
index d4bce9d..b5561ed 100644
--- a/skills/phase/process-phase/SKILL.md
+++ b/skills/phase/process-phase/SKILL.md
@@ -8,6 +8,10 @@ allowed-tools: Read Grep Glob Edit Write Bash(git status *) Bash(git diff *) Bas
 
 # process-phase
 
+## Ontology admission
+
+Before writing a new workflow start, run the shared ontology admission command. Use the installed components skill's `scripts/ontology_admission.py`, or the synced copy named in `.devtools-receipt.json`. Run it from the project root as `python3 SCRIPT --root . start --kind KIND --target TARGET`. Supply `--exporter` if the installed component exporter is elsewhere. Use a stable target for the exact milestone or phase. On exit 3 keep the request pending and perform no start writes. Report the request ID and recovery action. Resume with the same kind and target after repairs. An admitted duplicate supplies the existing start ID. If the planned artifact already exists, continue from it without allocating another. A phase started under an earlier release can retain its recorded state and report the pending ontology when it resumes.
+
 ## Phase approval
 
 An explicit `auto=true` delegates routine Discuss, Specify (initial test lock),
diff --git a/skills/phase/process-phase/scripts/phase_tool.py b/skills/phase/process-phase/scripts/phase_tool.py
index db35db5..6135694 100644
--- a/skills/phase/process-phase/scripts/phase_tool.py
+++ b/skills/phase/process-phase/scripts/phase_tool.py
@@ -672,6 +672,37 @@ CONTEXT_SKELETON = """# Phase {{PHASE}}: {{TITLE}} - Context
 """
 
 
+def require_ontology_start(pl: Planning, kind: str, target: str) -> None:
+    """Use the shared admission command for repositories with an owner policy."""
+    root = pl.root
+    git_dir = (git(root, "rev-parse", "--absolute-git-dir") or "").strip()
+    governed = PLUGIN or (root / ".devtools/ontology-policy.json").exists() or (
+        git_dir and (Path(git_dir) / "dvt-ontology").is_dir()
+    )
+    if not governed:
+        return
+    phase_tool = Path(__file__).resolve()
+    candidates = (
+        phase_tool.parents[2] / "components/scripts/ontology_admission.py",
+        root / ".claude/skills/components/scripts/ontology_admission.py",
+        root / "scripts/ontology_admission.py",
+        root / "skills/components/scripts/ontology_admission.py",
+    )
+    tool = next((path for path in candidates if path.is_file()), None)
+    if tool is None:
+        raise ToolError("ONTOLOGY_PENDING", "the shared ontology admission script is missing",
+                        "install the components skill", exit_code=3)
+    exporter = tool.with_name("components_index.py")
+    if not exporter.is_file():
+        exporter = root / "scripts/components_index.py"
+    proc = subprocess.run([sys.executable, str(tool), "--root", str(root),
+                           "--exporter", str(exporter), "start", "--kind", kind, "--target", target],
+                          cwd=root, capture_output=True, text=True)
+    if proc.returncode:
+        raise ToolError("ONTOLOGY_PENDING", proc.stdout.strip() or proc.stderr.strip(),
+                        "repair the ontology inputs and retry the same phase", exit_code=3)
+
+
 def cmd_setup(pl: Planning, args) -> dict:
     """Create the planning files a new project needs; never overwrites an existing file."""
     branch = (git(pl.root, "rev-parse", "--abbrev-ref", "HEAD") or "").strip()
@@ -696,6 +727,8 @@ def cmd_setup(pl: Planning, args) -> dict:
                         "devtools/from_gsd.py in the dev-tools checkout (its skills/move-from-gsd/SKILL.md is the guide); "
                         "any other plan is rewritten by hand (references/artifact-formats.md) or moved aside first",
                         1, {"files": foreign})
+    if not (pl.dir / "STATE.md").is_file():
+        require_ontology_start(pl, "milestone", "phase-roadmap")
     created, kept = [], []
     pl.dir.mkdir(parents=True, exist_ok=True)
     for template in sorted(source.iterdir()):
@@ -721,6 +754,8 @@ def cmd_init(pl: Planning, args) -> dict:
     pl.require()
     nn = norm_phase(args.phase)
     phase = pl.phase(nn) or {}
+    if not pl.phase_dir(nn):
+        require_ontology_start(pl, "phase", nn)
     pdir = pl.ensure_phase_dir(nn)
     subs = {"{{PHASE}}": nn, "{{TITLE}}": phase.get("title", "Phase " + nn),
             "{{SLUG}}": phase.get("slug", "phase"),
@@ -3860,6 +3895,8 @@ def cmd_activate(pl: Planning, args) -> dict:
     if any(d not in completed for d in phase["depends_on"]):
         raise ToolError("NOT_ACTIVATABLE", "phase %s has incomplete dependencies" % nn)
     dec = require_dec(pl, args.dec)
+    if norm_phase(state.get("current_phase", "00")) != nn:
+        require_ontology_start(pl, "phase", nn)
     update_frontmatter(pl.dir / "STATE.md", {"current_phase": nn, "phase_status": "not_started",
                                            "active_step": None, "last_activity": today()})
     return {"phase": nn, "dec": dec, "phase_status": "not_started"}
@@ -3990,11 +4027,13 @@ def cmd_complete(pl: Planning, args) -> dict:
     completed = phase_list(state.get("completed_phases", ""))
     if nn not in completed:
         completed.append(nn)
+    completed = sorted(completed, key=phase_key)
+    later = open_phases(pl, completed)
+    if later:
+        require_ontology_start(pl, "phase", later[0])
     updated = []
     if set_roadmap_status(pl, nn, "complete"):
         updated.append(PLANNING + "/ROADMAP.md")
-    completed = sorted(completed, key=phase_key)
-    later = open_phases(pl, completed)
     updates = {"completed_phases": ",".join(completed), "active_step": None, "last_activity": today()}
     updates.update({"current_phase": later[0], "phase_status": "not_started"} if later
                    else {"phase_status": "complete"})

## New source and tests
skills/components/scripts/ontology_admission.py
"""Build and verify a repository's ontology before a governed start."""

from __future__ import annotations

import argparse
from datetime import date, datetime, timezone
import fcntl
import json
import os
from pathlib import Path
import re
import secrets
import subprocess
import sys
from tempfile import TemporaryDirectory

from ontology_snapshot import check_current, check_mapping_review, digest, encode, git, git_environment
from ontology_snapshot import publish, relative_path, snapshot


POLICY = ".devtools/ontology-policy.json"
FORMAT = "devtools-ontology-admission/1"
SIGN_NAMESPACE = "devtools-ontology-review"


class Pending(ValueError):
    """The start has no current verified ontology."""


def object_json(data: bytes) -> dict:
    value = json.loads(data)
    if not isinstance(value, dict):
        raise ValueError("expected an object")
    return value


def tracked_bytes(root: Path, revision: str, name: str) -> bytes:
    path = relative_path(name)
    row = git(root, "--literal-pathspecs", "ls-tree", revision, "--", str(path))
    if not row.startswith((b"100644 blob ", b"100755 blob ")):
        raise Pending(f"expected a tracked regular file: {name}")
    return git(root, "show", f"{revision}:{name}")


def state_dir(root: Path) -> Path:
    name = os.fsdecode(git(root, "rev-parse", "--absolute-git-dir").rstrip(b"\n"))
    result = Path(name) / "dvt-ontology"
    result.mkdir(mode=0o700, exist_ok=True)
    return result


def repository_id(state: Path) -> str:
    path = state / "id"
    if not path.exists():
        publish(path, (secrets.token_hex(32) + "\n").encode())
    return path.read_text().strip()


def selected_scope(root: Path, policy: dict) -> tuple[list[str], set[str], set[str]]:
    prefixes = [relative_path(path) for path in policy["sources"]]
    exclusions = {relative_path(path): reason for path, reason in policy["exclusions"].items()}
    if any(not isinstance(reason, str) or not reason.strip() for reason in exclusions.values()):
        raise Pending("each excluded path needs a scope reason")
    tracked = {os.fsdecode(name) for name in git(root, "ls-files", "--cached", "-z").split(b"\0") if name}
    included = set()
    for name in sorted(tracked):
        path = relative_path(name)
        excluded = any(path.is_relative_to(prefix) for prefix in exclusions)
        in_scope = any(path.is_relative_to(prefix) for prefix in prefixes)
        if excluded == in_scope:
            raise Pending(f"census needs exactly one scope disposition for {name}")
        if in_scope:
            included.add(name)
    untracked = git(root, "ls-files", "--others", "--exclude-standard", "-z").split(b"\0")
    if any(name and any(relative_path(os.fsdecode(name)).is_relative_to(prefix) for prefix in prefixes)
           for name in untracked):
        raise Pending("commit or remove untracked source in the governed scope")
    return [str(prefix) for prefix in prefixes], included, tracked


def verify_review(policy: dict, policy_sha: str, mapping: dict,
                  reviewed: dict[str, tuple[bytes, bytes]], workspace: Path) -> None:
    signer = mapping["reviewer"]
    author = mapping["author"]
    rule = policy["reviewers"].get(signer)
    author_harness = policy["authors"].get(author)
    if (not rule or not author_harness or signer == author or author not in rule["authors"]
            or (rule["harness"] != "human" and rule["harness"] == author_harness)
            or not re.fullmatch(r"[a-zA-Z0-9_.@-]+", signer)):
        raise Pending(f"no independent reviewer authorization for {mapping['id']}")
    today = datetime.now(timezone.utc).date()
    if not date.fromisoformat(rule["approved_on"]) <= today <= date.fromisoformat(rule["valid_until"]):
        raise Pending(f"reviewer authorization is not current: {signer}")
    key = rule["public_key"]
    if not re.fullmatch(r"ssh-ed25519 [A-Za-z0-9+/=]+", key):
        raise Pending("reviewer policy requires a single Ed25519 public key")
    sha = mapping["review_sha256"]
    if sha not in reviewed:
        raise Pending(f"missing signed review artifact for {mapping['id']}")
    raw, signature = reviewed[sha]
    check_mapping_review(mapping, raw)
    # The signature cannot be moved to a policy with different delegated authority.
    message = encode({"format": FORMAT, "policy_sha256": policy_sha,
                      "repository": policy["repository"], "review_sha256": sha})
    allowed = workspace / "allowed_signers"
    allowed.write_text(f"{signer} {key}\n")
    sig = workspace / "signature"
    sig.write_bytes(signature)
    result = subprocess.run(
        ["ssh-keygen", "-Y", "verify", "-f", str(allowed), "-I", signer,
         "-n", SIGN_NAMESPACE, "-s", str(sig)],
        input=message, capture_output=True,
    )
    if result.returncode:
        raise Pending(f"review signature did not verify: {mapping['id']}")


def verify(root: Path, state: Path, exporter: Path, identity: str) -> dict:
    revision = git(root, "rev-parse", "--verify", "HEAD").decode().strip()
    if git(root, "status", "--porcelain", "--untracked-files=no"):
        raise Pending("the selected Git checkout has tracked changes")
    policy_raw = tracked_bytes(root, revision, POLICY)
    policy = object_json(policy_raw)
    policy_sha = digest(policy_raw)
    if policy.get("format") != FORMAT or not isinstance(policy.get("repository"), str) or not policy["repository"]:
        raise Pending("missing or incompatible owner policy")
    today = datetime.now(timezone.utc).date()
    if policy.get("valid_until") and date.fromisoformat(policy["valid_until"]) < today:
        raise Pending("the owner policy has expired")
    prefixes, included, tracked = selected_scope(root, policy)
    script = Path(__file__).resolve()
    release = script.parents[3] / ".claude-plugin/plugin.json" if len(script.parents) > 3 else None
    runtime = {
        "admission": digest(script.read_bytes()),
        "reconciler": digest(script.with_name("ontology_snapshot.py").read_bytes()),
        "exporter": digest(exporter.read_bytes()),
        "python": ".".join(map(str, sys.version_info[:3])),
        "release": digest(release.read_bytes()) if release and release.is_file() else "synced",
    }
    adjacent = exporter.with_suffix(".settings.json")
    exporter_release = exporter.parents[3] / ".claude-plugin/plugin.json" if len(exporter.parents) > 3 else None
    settings = root / ".devtools/components_index.settings.json" if exporter_release and exporter_release.is_file() else adjacent
    if settings.is_file():
        raw = (tracked_bytes(root, revision, settings.relative_to(root).as_posix())
               if settings.is_relative_to(root) else settings.read_bytes())
        runtime["exporter_settings"] = digest(raw)
    inputs = {"format": FORMAT, "repository": identity, "revision": revision,
              "policy_sha256": policy_sha, "runtime": runtime, "review_day": today.isoformat()}
    receipt_path = state / "verified.json"
    if receipt_path.is_file():
        try:
            receipt = object_json(receipt_path.read_bytes())
            recorded = receipt.get("snapshot_sha256", "")
            if receipt.get("inputs") == inputs and isinstance(recorded, str) and re.fullmatch(r"[a-f0-9]{64}", recorded):
                present = state / f"snapshot-{recorded}.json"
                if present.is_file() and digest(present.read_bytes()) == recorded:
                    return receipt
        except (OSError, ValueError):
            pass  # A corrupt receipt has no authority; recompute it from the source view.

    if not included:
        result = {"format": "devtools-ontology/1", "revision": revision,
                  "inventory": {name: {"disposition": "outside_scope"} for name in sorted(tracked)},
                  "mappings": {}, "scope": prefixes}
    else:
        mappings = json.loads(tracked_bytes(root, revision, policy["mappings"]))
        if not isinstance(mappings, list) or not mappings:
            raise Pending("source exists and reviewed mappings are missing")
        facts = subprocess.check_output([sys.executable, str(exporter), "--root", str(root), "facts", "--modules"],
                                        cwd=root, env=git_environment())
        reviewed = {}
        for entry in policy["reviews"]:
            raw = tracked_bytes(root, revision, entry["record"])
            reviewed[digest(raw)] = (raw, tracked_bytes(root, revision, entry["signature"]))
        manual = policy.get("manual_sources", {})
        if not isinstance(manual, dict) or not manual.keys() <= included:
            raise Pending("manual source paths must be included in the independent census")
        with TemporaryDirectory(prefix="ontology-signatures-") as folder:
            for mapping in mappings:
                verify_review(policy, policy_sha, mapping, reviewed, Path(folder))
        active = [row for row in mappings if row.get("disposition", "accepted") == "accepted"]
        witnessed = {(locator["path"], row["components"][0]) for row in active if row["relation"] == "owns"
                     for locator in row["evidence"]}
        if set(manual.items()) - witnessed:
            raise Pending("manual sources need signed evidence for every declared path")
        result = snapshot(root, facts, active, prefixes, None,
                          {sha: data[0] for sha, data in reviewed.items()}, manual=manual)
        check_current(result)
        if set(result["inventory"]) != tracked:
            raise Pending("exported inventory disagrees with the tracked census")
        if any(result["inventory"][path]["disposition"] != "indexed" for path in included):
            raise Pending("governed source lacks reviewed coverage")
        components = {component for path in included for component in result["inventory"][path]["components"]}
        ownership = {row["components"][0] for row in active if row["relation"] == "owns"}
        if components - ownership:
            raise Pending("governed components lack reviewed ownership: " + ", ".join(sorted(components - ownership)))

    data = encode(result)
    receipt = {"inputs": inputs, "snapshot_sha256": digest(data), "source_count": len(included)}
    publish(state / f"snapshot-{receipt['snapshot_sha256']}.json", data)
    publish(receipt_path, encode(receipt))
    return receipt


def operate(root: Path, exporter: Path, action: str, kind: str, target: str) -> tuple[dict, int]:
    if not re.fullmatch(r"[a-zA-Z0-9][a-zA-Z0-9._:/-]{0,199}", target):
        raise ValueError("target must be a stable workflow ID")
    state = state_dir(root)
    with (state / "lock").open("a+b") as lock:
        fcntl.flock(lock, fcntl.LOCK_EX)
        identity = repository_id(state)
        identifier = digest(encode([identity, kind, target]))
        path = state / f"request-{identifier}.json"
        previous = object_json(path.read_bytes()) if path.exists() else {}
        request = dict(id=identifier, kind=kind, target=target)
        if action == "status":
            return (previous if previous else dict(request, status="absent")), 0
        if action == "cancel":
            if previous.get("status") == "admitted":
                return previous, 2
            result = dict(request, status="cancelled")
            publish(path, encode(result))
            return result, 0
        if previous.get("status") == "cancelled" and action != "resume":
            return previous, 3
        try:
            receipt = verify(root, state, exporter, identity)
        except (OSError, ValueError, KeyError, TypeError, subprocess.CalledProcessError) as exc:
            pending = dict(request, status="pending", reason=str(exc),
                           next="repair the owner policy, source or review inputs and resume this target")
            if previous.get("status") != "admitted":
                publish(path, encode(pending))
            return pending, 3
        if previous.get("status") == "admitted":
            return dict(previous, reuse=True, current_receipt_sha256=digest(encode(receipt))), 0
        result = dict(request, status="admitted", receipt_sha256=digest(encode(receipt)))
        publish(path, encode(result))
        return result, 0


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", type=Path, default=Path.cwd())
    parser.add_argument("--exporter", type=Path, default=Path(__file__).with_name("components_index.py"))
    parser.add_argument("action", choices=("start", "resume", "status", "cancel"))
    parser.add_argument("--kind", choices=("milestone", "phase"), required=True)
    parser.add_argument("--target", required=True)
    args = parser.parse_args()
    try:
        result, code = operate(args.root.resolve(), args.exporter.resolve(), args.action, args.kind, args.target)
    except (OSError, ValueError, subprocess.CalledProcessError) as exc:
        print(json.dumps({"status": "error", "reason": str(exc)}))
        raise SystemExit(2) from None
    print(json.dumps(result, sort_keys=True))
    raise SystemExit(code)


if __name__ == "__main__":
    main()


skills/components/scripts/ontology_snapshot.py
"""Build a review-bound architecture snapshot from component facts and Git."""

from __future__ import annotations

import argparse
import hashlib
import json
import os
from pathlib import Path, PurePosixPath
import subprocess
import sys
from contextlib import contextmanager
from functools import lru_cache
from tempfile import NamedTemporaryFile, TemporaryDirectory


FORMAT = "devtools-ontology/1"


def digest(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def encode(data: object) -> bytes:
    return (json.dumps(data, sort_keys=True, ensure_ascii=True, indent=2) + "\n").encode()


@lru_cache(maxsize=1)
def git_environment() -> dict[str, str]:
    local = subprocess.check_output(["git", "rev-parse", "--local-env-vars"], text=True).split()
    return {key: value for key, value in os.environ.items() if key not in local}


def git(root: Path, *args: str, selected_index: bool = False) -> bytes:
    env = dict(git_environment(), GIT_CONFIG_GLOBAL=os.devnull)
    if selected_index and "GIT_INDEX_FILE" in os.environ:
        env["GIT_INDEX_FILE"] = os.environ["GIT_INDEX_FILE"]
    return subprocess.check_output(["git", "-C", str(root), *args], env=env)


def relative_path(value: str) -> PurePosixPath:
    path = PurePosixPath(value)
    if not value or path.is_absolute() or ".." in path.parts or str(path) != value:
        raise ValueError(f"invalid repository path: {value!r}")
    return path


def build_inventory(root: Path, revision: str, prefixes: list[str], owners: dict, manual: dict) -> dict:
    scope = [relative_path(prefix) for prefix in prefixes]
    entries = git(root, "ls-tree", "-rz", "--full-tree", revision)
    inventory = {}
    matched = set()
    for entry in entries.rstrip(b"\0").split(b"\0") if entries else ():
        metadata, name = entry.split(b"\t", 1)
        mode, _, blob = metadata.decode().split()
        path = relative_path(os.fsdecode(name))
        selected = {prefix for prefix in scope if path.is_relative_to(prefix)}
        matched.update(selected)
        components = owners.get(str(path), [])
        row = {"disposition": "outside_scope"}
        if components:
            row["components"] = components
        if selected:
            row.update(disposition="unsupported", object=blob)
            if mode in {"100644", "100755"}:
                raw = git(root, "cat-file", "blob", blob)
                row["sha256"] = digest(raw)
                row["lines"] = len(raw.splitlines())
                if str(path) in manual:
                    row.update(disposition="indexed", coverage="reviewed manual", components=[manual[str(path)]])
                elif path.suffix == ".py":
                    row["disposition"] = "indexed" if components else "unresolved"
                    row["components"] = components
        inventory[str(path)] = row
    if set(scope) - matched - {PurePosixPath(".")}:
        raise ValueError("a source scope prefix has no paths in the selected Git tree")
    if owners.keys() - inventory.keys():
        raise ValueError("component facts name paths absent from the selected Git tree")
    return inventory


def mapping_state(mapping: dict, components: set[str], inventory: dict,
                  reviews: dict[str, bytes]) -> str:
    for field in ("id", "author", "reviewer", "ruling", "assertion", "responsibility", "review_sha256"):
        if not isinstance(mapping[field], str) or not mapping[field].strip():
            raise ValueError(f"mapping {field} must be a nonblank string")
    if mapping["review_sha256"] not in reviews:
        raise ValueError("the referenced review artifact is missing or changed")
    if mapping.get("disposition", "accepted") not in ("accepted", "withdrawn"):
        raise ValueError("unknown mapping disposition")
    reviewer = mapping["reviewer"]
    if reviewer.strip() == mapping["author"].strip():
        raise ValueError("accepted mappings require a distinct reviewer")
    names = mapping["components"]
    if not isinstance(names, list) or not all(isinstance(name, str) and name for name in names):
        raise ValueError("mapping components must be a list of component IDs")
    endpoints = set(names)
    relation = mapping["relation"]
    if relation == "owns":
        if len(mapping["components"]) != 1 or not mapping["responsibility"]:
            raise ValueError("ownership requires one component and a responsibility ID")
    elif relation != "delegates" or len(mapping["components"]) != 2 or len(endpoints) != 2:
        raise ValueError("delegation requires two distinct ordered component endpoints")
    evidence = mapping["evidence"]
    if not endpoints or not evidence:
        raise ValueError("accepted mappings require component endpoints and source evidence")
    current = endpoints <= components
    for locator in evidence:
        path = str(relative_path(locator["path"]))
        start, end = locator["start"], locator["end"]
        sha256 = locator["sha256"]
        if not (type(start) is int and type(end) is int and 1 <= start <= end):
            raise ValueError(f"invalid source locator: {path}")
        if len(sha256) != 64 or any(digit not in "0123456789abcdef" for digit in sha256):
            raise ValueError(f"invalid evidence digest: {path}")
        source = inventory.get(path, {})
        indexed_owners = set(source.get("components", []))
        if (source.get("sha256") != sha256 or source.get("disposition") != "indexed"
                or (indexed_owners and not endpoints & indexed_owners)):
            current = False
        elif end > source["lines"]:
            raise ValueError(f"source locator exceeds file length: {path}")
    return "active" if current else "stale"


def snapshot(root: Path, facts_bytes: bytes, mappings: list, prefixes: list,
             previous: dict | None, reviews: dict[str, bytes], *, maintenance: bool = False,
             manual: dict | None = None) -> dict:
    facts = json.loads(facts_bytes)
    revision = git(root, "rev-parse", "HEAD").decode().strip()
    if git(root, "status", "--porcelain", "--untracked-files=no"):
        raise ValueError("selected Git checkout has tracked changes")
    if facts["format"] != "devtools-facts/1" or facts["revision"] != revision:
        raise ValueError("component facts must describe the selected HEAD revision")

    rows = facts["facts"]
    components = {row["component"] for row in rows["component_is_listed"]}
    owners = {}
    for row in rows["component_has_module"]:
        if row["component"] not in components:
            raise ValueError("component module fact has an unknown endpoint")
        owners.setdefault(row["path"], set()).add(row["component"])
    owners = {path: sorted(names) for path, names in owners.items()}
    inventory = build_inventory(root, revision, prefixes, owners, manual or {})

    if previous is not None:
        if not isinstance(previous, dict) or previous.get("format") != FORMAT:
            raise ValueError("unsupported previous snapshot format")
        if previous["scope"] != sorted(set(prefixes)):
            raise ValueError("previous snapshot uses a different scope")
        prior_revision = previous["revision"]
        if not isinstance(prior_revision, str) or len(prior_revision) != len(revision) or any(
            digit not in "0123456789abcdef" for digit in prior_revision
        ):
            raise ValueError("invalid previous snapshot revision")
        git(root, "merge-base", "--is-ancestor", prior_revision, revision)
    if not isinstance(mappings, list):
        raise ValueError("mappings must be a list")
    previous = previous or {"mappings": {}, "history": []}
    last = previous["mappings"]
    history = {encode(item): item for item in previous["history"]}
    accepted = {}
    moves = renamed_paths(root, previous["revision"], revision) if maintenance and last else {}
    for mapping in mappings:
        state = mapping_state(mapping, components, inventory, reviews)
        identifier = mapping["id"]
        if identifier in accepted:
            raise ValueError(f"duplicate mapping ID: {identifier}")
        prior = last.get(identifier)
        changed = prior is None or prior["mapping"] != mapping
        withdrawal = mapping.get("disposition") == "withdrawn"
        moved = changed and prior is not None and mechanical_move(prior["mapping"], mapping, moves)
        if changed and not moved:
            rulings = [item["mapping"] for item in history.values()]
            if prior:
                rulings.append(prior["mapping"])
            if any(item["id"] == identifier and item["ruling"] == mapping["ruling"]
                   for item in rulings):
                raise ValueError(f"changed or superseded mapping needs a new review ruling: {identifier}")
            if maintenance:
                if prior and prior["mapping"]["review_sha256"] == mapping["review_sha256"]:
                    raise ValueError(f"semantic change needs a new review artifact: {identifier}")
                check_mapping_review(mapping, reviews[mapping["review_sha256"]])
            if state == "stale" and not withdrawal:
                raise ValueError(f"new mapping has an unknown endpoint or stale evidence: {identifier}")
        if withdrawal and changed:
            fields = {"disposition", "reviewer", "ruling", "review_sha256"}
            old = prior["mapping"] if prior else {}
            if (not maintenance or not prior or
                    {key: value for key, value in old.items() if key not in fields} !=
                    {key: value for key, value in mapping.items() if key not in fields}):
                raise ValueError(f"withdrawal must preserve the preceding assertion: {identifier}")
        accepted[identifier] = {"state": "withdrawn" if withdrawal else state, "mapping": mapping}
    for identifier, row in last.items():
        if identifier not in accepted:
            accepted[identifier] = {"state": "stale", "mapping": row["mapping"]}
        if accepted[identifier] != row:
            history[encode(row)] = row
    return {
        "format": FORMAT,
        "revision": revision,
        "tree": git(root, "rev-parse", f"{revision}^{{tree}}").decode().strip(),
        "facts_sha256": digest(facts_bytes),
        "scope": sorted(set(prefixes)),
        "inventory": inventory,
        "structure": facts,
        "mappings": accepted,
        "history": [history[key] for key in sorted(history)],
    }


def check_mapping_review(mapping: dict, raw: bytes) -> None:
    reviewed = {key: value for key, value in mapping.items() if key != "review_sha256"}
    expected = {
        "format": "devtools-ontology-review/1",
        "mapping_sha256": digest(encode(reviewed)),
        "author": mapping["author"],
        "reviewer": mapping["reviewer"],
        "ruling": mapping["ruling"],
        "disposition": mapping.get("disposition", "accepted"),
    }
    if json.loads(raw) != expected:
        raise ValueError(f"ruling does not bind the selected mapping: {mapping['id']}")


def renamed_paths(root: Path, old: str, new: str) -> dict[str, str]:
    fields = iter(git(root, "diff", "--name-status", "-z", "-M100%", old, new).split(b"\0")[:-1])
    moves = {}
    for status in fields:
        path = os.fsdecode(next(fields))
        if status.startswith((b"R", b"C")):
            target = os.fsdecode(next(fields))
            if status == b"R100":
                moves[path] = target
    return moves


def mechanical_move(old: dict, new: dict, moves: dict[str, str]) -> bool:
    if not moves:
        return False
    updated = [{**locator, "path": moves.get(locator["path"], locator["path"])} for locator in old["evidence"]]
    return old["evidence"] != updated and {**old, "evidence": updated} == new


@contextmanager
def selected_checkout(root: Path, staged: bool, base: str | None):
    """Materialize a clean, isolated checkout of the staged index or committed tip."""
    if not staged and base is None:
        yield root
        return
    head = git(root, "rev-parse", "--verify", "HEAD").decode().strip()
    if base:
        git(root, "merge-base", "--is-ancestor", base, head)
    selected_tree = git(root, "write-tree", selected_index=True).decode().strip() if staged else None
    env = dict(git_environment(), GIT_CONFIG_GLOBAL=os.devnull)
    with TemporaryDirectory(prefix="ontology-view-") as folder:
        checkout = Path(folder).resolve()
        subprocess.run(["git", "clone", "--quiet", "--shared", "--no-checkout", "--",
                        str(root), str(checkout)], env=env, check=True)
        revision = head
        if selected_tree:
            env.update(GIT_AUTHOR_DATE="2000-01-01T00:00:00Z", GIT_COMMITTER_DATE="2000-01-01T00:00:00Z")
            revision = subprocess.check_output(
                ["git", "-C", str(checkout), "-c", "user.name=dev-tools view",
                 "-c", "user.email=ontology@dev-tools.invalid", "commit-tree", selected_tree,
                 "-p", head, "-m", "Staged ontology source view"],
                env=env, text=True,
            ).strip()
        subprocess.run(["git", "-C", str(checkout), "-c", f"core.hooksPath={os.devnull}",
                        "checkout", "--quiet", "--detach", revision], env=env, check=True)
        yield checkout


def view_bytes(root: Path, path: Path) -> bytes:
    relative = relative_path(path.as_posix())
    name = root / relative
    if any(part.is_symlink() for part in (name, *name.parents) if part.is_relative_to(root)):
        raise ValueError(f"selected view file must not be a symlink: {relative}")
    return name.read_bytes()


def check_consultation(root: Path, data: bytes, prior_bytes: bytes) -> None:
    row = json.loads(data)
    head = row.get("head")
    if (row.get("version") != 1 or not isinstance(head, str) or len(head) not in (40, 64)
            or any(ch not in "0123456789abcdef" for ch in head)
            or not isinstance(row.get("hits"), list) or not isinstance(row.get("query"), str)
            or not row["query"].strip()):
        raise ValueError("invalid consultation receipt")
    git(root, "merge-base", "--is-ancestor", head, "HEAD")
    if "ontology" in row:
        binding = row["ontology"]
        prior = json.loads(prior_bytes)
        if (not isinstance(binding, dict) or binding.get("sha256") != digest(prior_bytes)
                or prior.get("revision") != head):
            raise ValueError("consultation refers to a different ontology snapshot")


def check_current(result: dict) -> None:
    states = {row["state"] for row in result["mappings"].values()}
    if "stale" in states:
        raise ValueError("stale reviewed mappings prevent verified publication")
    dispositions = {row["disposition"] for row in result["inventory"].values()}
    if "unresolved" in dispositions or ("indexed" in dispositions and "active" not in states):
        raise ValueError("unresolved source or missing mappings prevent verified publication")


def publish(path: Path, data: bytes) -> None:
    stream = NamedTemporaryFile(dir=path.parent, prefix=f".{path.name}.", delete=False)
    temporary = Path(stream.name)
    try:
        with stream:
            stream.write(data)
            stream.flush()
            os.fsync(stream.fileno())
        temporary.replace(path)
    finally:
        temporary.unlink(missing_ok=True)


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", type=Path, required=True, help="Git checkout for the fact revision")
    producer = parser.add_mutually_exclusive_group(required=True)
    producer.add_argument("--facts", type=Path, help="components_index.py facts --modules JSON")
    producer.add_argument("--exporter", type=Path, help="component index script for the selected Git view")
    parser.add_argument("--mappings", type=Path, required=True, help="JSON list of reviewed mappings")
    parser.add_argument("--source", action="append", required=True, help="Git-relative source path or directory")
    parser.add_argument("--previous", type=Path, help="previous snapshot to reconcile")
    parser.add_argument("--review", type=Path, action="append", default=[],
                        help="review artifact referenced by mapping digest")
    parser.add_argument("--output", type=Path)
    parser.add_argument("--check-only", action="store_true", help="report the verified view without publishing it")
    parser.add_argument("--consultation", type=Path, help="repository-relative search receipt for maintenance")
    views = parser.add_mutually_exclusive_group()
    views.add_argument("--staged", action="store_true", help="verify the Git index in an isolated checkout")
    views.add_argument("--hook-view", action="store_true",
                       help="verify the staged or committed view supplied by commit checks")
    views.add_argument("--range-base", help="verify the committed tip against a preceding snapshot revision")
    parser.add_argument("--require-current", action="store_true",
                        help="refuse publication while any mapping has lost its reviewed evidence")
    args = parser.parse_args()
    maintenance = args.staged or args.hook_view or args.range_base is not None
    if args.check_only == (args.output is not None):
        parser.error("choose one of --output or --check-only")
    if args.range_base == "":
        parser.error("--range-base needs a Git revision")
    if (args.staged or args.hook_view) and not args.check_only:
        parser.error("staged and hook views only support --check-only")
    if maintenance and not all((args.exporter, args.previous, args.consultation)):
        parser.error("selected-view maintenance requires --exporter, --previous and --consultation")

    try:
        if args.output and args.output.is_symlink():
            raise ValueError("snapshot output must not be a symlink")
        if args.output and args.output.exists() and (
            args.previous is None or args.previous.resolve() != args.output.resolve()
        ):
            raise ValueError("replacing a snapshot requires passing it as --previous")
        root = args.root.resolve()
        if args.previous and maintenance and args.previous.resolve().is_relative_to(root):
            name = args.previous.resolve().relative_to(root).as_posix()
            header = git(root, "--literal-pathspecs", "ls-tree", "HEAD", "--", name)
            if not header.startswith((b"100644 blob ", b"100755 blob ")):
                raise ValueError("an in-repository preceding snapshot must be tracked at HEAD")
            prior_bytes = git(root, "show", f"HEAD:{name}")
        else:
            prior_bytes = args.previous.read_bytes() if args.previous else None
        previous = json.loads(prior_bytes) if prior_bytes is not None else None
        staged = args.staged
        base_arg = args.range_base
        if args.hook_view:
            hook_view = os.environ.get("DVT_COMMIT_CHECK_VIEW")
            hook_tip = os.environ.get("DVT_COMMIT_CHECK_TIP")
            if hook_view not in ("staged", "range") or hook_tip != git(root, "rev-parse", "HEAD").decode().strip():
                raise ValueError("hook view requires the commit check's selected view and tip")
            staged = hook_view == "staged"
            if not staged:
                base_arg = previous["revision"]
        if args.consultation and not maintenance:
            raise ValueError("--consultation requires a maintenance view")
        if base_arg:
            base = git(root, "rev-parse", "--verify", "--end-of-options", base_arg + "^{commit}").decode().strip()
            if not isinstance(previous, dict) or previous.get("revision") != base:
                raise ValueError("range base must match the preceding snapshot revision")
        else:
            base = None
        with selected_checkout(root, staged, base) as view:
            if maintenance:
                check_consultation(view, view_bytes(view, args.consultation), prior_bytes)
            if args.facts:
                facts_bytes = args.facts.read_bytes()
            else:
                exporter = args.exporter.resolve()
                if maintenance and exporter.is_relative_to(root):
                    exporter = view / exporter.relative_to(root)
                facts_bytes = subprocess.check_output(
                    [sys.executable, str(exporter), "--root", str(view), "facts", "--modules"],
                    cwd=view, env=git_environment(),
                )
            read = (lambda path: view_bytes(view, path)) if maintenance else Path.read_bytes
            reviews = {digest(raw): raw for raw in map(read, args.review)}
            result = snapshot(view, facts_bytes, json.loads(read(args.mappings)),
                              args.source, previous, reviews, maintenance=maintenance)
            if maintenance or args.require_current or args.check_only:
                check_current(result)
            data = encode(result)
            if args.check_only:
                result_view = "staged" if staged else "range" if base else "committed"
                print(json.dumps({"view": result_view, "base": previous["revision"] if previous else None,
                                  "revision": result["revision"], "tree": result["tree"],
                                  "snapshot_sha256": digest(data)}))
            else:
                publish(args.output, data)
    except (AttributeError, OSError, ValueError, KeyError, TypeError, subprocess.CalledProcessError) as exc:
        parser.exit(2, f"ontology snapshot: {exc}\n")


if __name__ == "__main__":
    main()


tests/test_ontology_admission.py
import hashlib
import json
import runpy
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
import shutil
import subprocess
import sys

import pytest


ROOT = Path(__file__).resolve().parents[1]
FORMAT = "devtools-ontology-admission/1"


def encoded(data):
    return (json.dumps(data, indent=2, sort_keys=True, ensure_ascii=True) + "\n").encode()


def sha(data):
    return hashlib.sha256(data).hexdigest()


@pytest.mark.parametrize(("delivery", "source_name"), [("dvtm", "core.py"), ("synced", "core.rs")])
def test_verified_start_is_durable_and_refuses_unreviewed_source(tmp_path, delivery, source_name):
    root = tmp_path / "repo"
    root.mkdir()

    def git(*args):
        return subprocess.check_output(["git", "-C", str(root), *args], text=True).strip()

    def commit():
        git("add", "-A")
        git("-c", "user.name=fixture", "-c", "user.email=fixture@example.invalid", "commit", "-qm", "fixture")

    git("init", "-q")
    src = root / "src"
    docs = root / "docs/components"
    reviews = root / "review"
    config = root / ".devtools"
    for folder in (src, docs, reviews, config):
        folder.mkdir(parents=True)
    source = src / source_name
    source.write_text("def core():\n    return 1\n" if source.suffix == ".py" else "fn core() {}\n")
    name = source.relative_to(root).as_posix()
    settings = {"package_dir": "src", "import_prefix": "sample", "docs_dir": "docs/components"}
    (config / "components_index.settings.json").write_bytes(encoded(settings))
    (docs / "COMPONENTS.md").write_text(
        f"# Fixture\n\n### sample.core\n- does: Own fixture operations.\n"
        f"- verbs: fixture operation\n- status: canonical\n- modules: {name}\n"
    )
    if delivery == "synced":
        tools = root / "scripts"
        tools.mkdir()
        for file in ("components_index.py", "ontology_snapshot.py", "ontology_admission.py"):
            shutil.copyfile(ROOT / "skills/components/scripts" / file, tools / file)
        (tools / "components_index.settings.json").write_bytes(encoded(settings))
    else:
        tools = ROOT / "plugins/dvtm/skills/components/scripts"

    key = tmp_path / "reviewer-key"
    subprocess.run(["ssh-keygen", "-q", "-t", "ed25519", "-N", "", "-f", str(key)], check=True)
    public = " ".join(key.with_suffix(".pub").read_text().split()[:2])
    policy = {"format": FORMAT, "repository": "fixture",
              "sources": ["src"], "exclusions": {".devtools": "policy", "docs": "catalogue",
                                                    "review": "review records", "scripts": "delivery tools"},
              "authors": {"implementer": "codex"},
              "reviewers": {"reviewer": {"authors": ["implementer"], "harness": "claude", "public_key": public,
                                           "approved_on": "2000-01-01", "valid_until": "2099-12-31"}},
              "mappings": "review/mappings.json",
              "reviews": [{"record": "review/ruling.json", "signature": "review/message.sig"}]}
    if source.suffix != ".py":
        policy["manual_sources"] = {name: "sample.core"}
    policy_file = config / "ontology-policy.json"
    policy_file.write_bytes(encoded(policy))
    mapping = {"id": "core", "responsibility": "core.operation", "relation": "owns",
               "assertion": "Own fixture operations", "components": ["sample.core"],
               "author": "implementer", "reviewer": "reviewer", "ruling": "one",
               "evidence": [{"path": name, "start": 1, "end": 1, "sha256": sha(source.read_bytes())}]}
    ruling = encoded({"format": "devtools-ontology-review/1", "mapping_sha256": sha(encoded(mapping)),
                      "author": "implementer", "reviewer": "reviewer", "ruling": "one",
                      "disposition": "accepted"})
    (reviews / "ruling.json").write_bytes(ruling)
    (reviews / "mappings.json").write_bytes(encoded([dict(mapping, review_sha256=sha(ruling))]))
    message = reviews / "message"
    message.write_bytes(encoded({"format": FORMAT, "policy_sha256": sha(policy_file.read_bytes()),
                                 "repository": "fixture", "review_sha256": sha(ruling)}))
    subprocess.run(["ssh-keygen", "-Y", "sign", "-f", str(key), "-n", "devtools-ontology-review", str(message)],
                   capture_output=True, check=True)
    message.unlink()
    state = root / ".git/dvt-ontology"

    def run(action, target, expected=0, kind="phase"):
        args = [sys.executable, str(tools / "ontology_admission.py"), "--root", str(root),
                action, "--kind", kind, "--target", target]
        result = subprocess.run(args, cwd=root, capture_output=True, text=True)
        assert result.returncode == expected, result.stdout + result.stderr
        return json.loads(result.stdout)

    phase_tool = ROOT / "plugins/dvtp/skills/process-phase/scripts/phase_tool.py"

    def phase(*args, expected=0):
        result = subprocess.run([sys.executable, str(phase_tool), "--root", str(root), "--format", "json", *args],
                                cwd=root, capture_output=True, text=True)
        assert result.returncode == expected, result.stdout + result.stderr
        return json.loads(result.stdout)

    signature = reviews / "message.sig"
    valid_signature = signature.read_bytes()
    signature.write_text("invalid signature\n")
    commit()
    pending = run("start", "phase-1", expected=3)
    assert pending["status"] == "pending"
    assert "signature" in pending["reason"]
    assert run("status", "phase-1")["id"] == pending["id"]
    assert not (state / "verified.json").exists()
    denied = phase("setup", "--name", "fixture", expected=3)
    assert denied["error"]["code"] == "ONTOLOGY_PENDING"
    assert not (root / ".planning/STATE.md").exists()
    assert run("cancel", "phase-1")["status"] == "cancelled"
    run("start", "phase-1", expected=3)
    signature.write_bytes(valid_signature)
    commit()
    with ThreadPoolExecutor(max_workers=2) as pool:
        first, second = list(pool.map(lambda _: run("resume", "phase-1"), range(2)))
    assert first["id"] == second["id"] == pending["id"]
    assert sum(result.get("reuse", False) for result in (first, second)) == 1
    assert run("start", "milestone-1", kind="milestone")["receipt_sha256"] == first["receipt_sha256"]
    verified = (state / "verified.json").read_bytes()
    assert json.loads(verified)["source_count"] == 1
    assert phase("setup", "--name", "fixture")["ok"]
    assert (root / ".planning/STATE.md").is_file()
    assert phase("init", "--phase", "1")["ok"]
    assert len(list((root / ".planning/phases").glob("01-*"))) == 1
    assert phase("init", "--phase", "1")["ok"]
    assert len(list((root / ".planning/phases").glob("01-*"))) == 1
    for i in range(5):
        assert run("start", "phase-1")["reuse"]
    omitted = root / "0-omitted.py"
    omitted.write_text("def omitted():\n    pass\n")
    commit()
    result = run("start", "phase-2", expected=3)
    assert "exactly one scope disposition" in result["reason"]
    assert verified == (state / "verified.json").read_bytes()


def test_empty_admission_and_forged_marker(tmp_path, monkeypatch):
    root = tmp_path / "repo"
    root.mkdir()
    subprocess.run(["git", "init", "-q", str(root)], check=True)
    tool = ROOT / "plugins/dvtp/skills/process-phase/scripts/phase_tool.py"
    missing = subprocess.run([sys.executable, str(tool), "--root", str(root), "--format", "json", "setup"],
                             capture_output=True, text=True)
    assert missing.returncode == 3
    assert json.loads(missing.stdout)["error"]["code"] == "ONTOLOGY_PENDING"
    assert not (root / ".planning").exists()
    config = root / ".devtools"
    config.mkdir()
    (config / "ontology-policy.json").write_bytes(encoded({
        "format": FORMAT, "repository": "empty", "sources": [], "exclusions": {".devtools": "owner policy"},
    }))
    subprocess.run(["git", "-C", str(root), "add", "-A"], check=True)
    subprocess.run(["git", "-C", str(root), "-c", "user.name=test", "-c", "user.email=test@example.invalid",
                    "commit", "-qm", "empty census"], check=True)
    state = root / ".git/dvt-ontology"
    state.mkdir(exist_ok=True)
    (state / "verified.json").write_text('{"status":"current"}')
    result = subprocess.run([sys.executable, str(ROOT / "plugins/dvtp/skills/components/scripts/ontology_admission.py"),
                             "--root", str(root), "start", "--kind", "phase", "--target", "1"],
                            capture_output=True, text=True)
    assert result.returncode == 0, result.stdout + result.stderr
    assert json.loads(result.stdout)["status"] == "admitted"
    assert json.loads((state / "verified.json").read_bytes())["source_count"] == 0

    scripts = ROOT / "plugins/dvtp/skills/components/scripts"
    monkeypatch.syspath_prepend(str(scripts))
    module = runpy.run_path(str(scripts / "ontology_admission.py"))
    operate = module["operate"]
    publish = operate.__globals__["publish"]

    def interrupt_before_start(path, data):
        if path.name.startswith("request-"):
            raise InterruptedError("interrupted after verification")
        publish(path, data)

    with monkeypatch.context() as interruption:
        interruption.setitem(operate.__globals__, "publish", interrupt_before_start)
        with pytest.raises(InterruptedError):
            operate(root, scripts / "components_index.py", "start", "phase", "retry")
    original = (state / "verified.json").read_bytes()
    assert operate(root, scripts / "components_index.py", "status", "phase", "retry")[0]["status"] == "absent"
    first, code = operate(root, scripts / "components_index.py", "resume", "phase", "retry")
    repeated, repeated_code = operate(root, scripts / "components_index.py", "resume", "phase", "retry")
    assert code == repeated_code == 0 and repeated["id"] == first["id"] and repeated["reuse"]
    assert (state / "verified.json").read_bytes() == original
