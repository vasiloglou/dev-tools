<!-- Edited to replace private review directory paths with <scratch>. The original digest is in run.json. -->
**Findings**
No concrete high-impact failures found under legal serial coordinator inputs.

**Verified**
- Authority & recipient scope ([dependency_routing_pilot.py](file://<scratch>/tests/dependency_routing_pilot.py#L34-L93)): contracts snapshot `consumers` as `frozenset`, forbid `producer` as consumer/assignee, enforce unique active `(worker, contract)` and immutable/non-reactivatable assignment IDs, and restrict dispatch/`receive`/`verify`/`integrate` to active declared or confirmed assignments. `suggest` reads `component_uses`/`component_runs` `caller`/`callee` edges without mutating authority.
- Publication, recovery & stale integration ([dependency_routing_pilot.py](file://<scratch>/tests/dependency_routing_pilot.py#L114-L180)): `publish` validates producer, predecessor, digest/path uniqueness, and bytes before mutating state; exact retries are no-ops; `steer` receives `notice.copy()`; `receive` never rolls back state; `integrate` requires matching current `digest`, per-assignment `verify` on that digest (cleared on assignment changes), and fresh artifact check.
- Matchers checked (standing check):
  - `_identifier` (L31): tried `""`, `"  "`, `1`, `"ü"`, `"Claude Code"`.
  - `_artifact` path checks (`is_absolute`, `".." in relative.parts`, `"\\" in locator`, `PureWindowsPath.drive`, `resolve(strict=True) == path`, L95–L105): tried `"./output/v1.json"`, `"output/a..b.json"`, `"output/ü file.json"`, `"../x"`, `"C:x"`, `"a\\b"`, symlinks; style/edge-case only: `Path(item.locator) == Path(locator)` (L133) would not catch `"OUTPUT/v1.json"` vs `"output/v1.json"` on a case-insensitive POSIX filesystem if the driver overwrote a preserved file.
  - `re.fullmatch(r"[0-9a-f]{64}", digest)` (L118): tried uppercase, 63-char, trailing `"\n"`, Arabic-Indic digits `"٠"*64`.
- Doc example ([PILOT.md](file://<scratch>/tests/fixtures/dependency_routing/PILOT.md#L47-L71)) and tests ([test_dependency_routing.py](file://<scratch>/tests/test_dependency_routing.py#L746-L993)) align with the pilot contract.

**Could not check**
- Live pytest execution, fixture files on disk, and repository index/reachability checks (packet-only review, no tools).

VERDICT: APPROVE
