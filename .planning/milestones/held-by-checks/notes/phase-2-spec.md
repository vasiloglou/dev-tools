# Phase 2 · A hand-off inventory travels as data

Status: delegated spec ruling on 2026-11-29. The gate note identifies the exact bytes and corpus.

## Provenance

Issue 40, milestone plan sections 0–10, plan gate 001, and phase 1 record 002.
Base 1ce90b8 is the merge of PR 56. The three plan reviews covered earlier plan
revisions. This spec has its own review. The owner requested phase 2 with auto=true
on 2026-11-29. A commit, push and pull request still need the owner's word.

## Obligations and verification

| Source | Observable result | Control |
|---|---|---|
| P2.1, P2.3, O40.1 | Every selected git path, kind and count survives a clone. Read NUL-separated bytes. The display remains UTF-8. | Compare rows to git output across generated names, whitespace, Unicode and non-UTF-8 bytes on supporting filesystems. |
| P2.2, O40.2 | Editing the display has no effect on the inventory or readiness. A note edit invalidates a prior extraction. | Change the rendered listing with an intact companion and compare four report fields. |
| P2.4, D11, D12, OC.2 | Absent, invalid, stale or unbound inventory always withholds readiness. Legacy notes supply a remaining count only when explicitly stated. | Delete, corrupt and replace companion bytes. Compare legacy notes that differ in display. |
| P2.5, S0.6 | An older reader sees a missing carried path and tolerates a missing key alone. | Run the actual plugins-v0.1.9 reader on fresh clones of notes with three and thirty entries. |
| P2.6, OC.3 | Dirty file names are individual paths. | Git status with untracked newline and renamed files. |
| P2.7, D20 | Takeover exits 0 when reporting missing files. | Normal CLI and JSON. No override. |
| P2.8, D23 | A missing checker, missing GND or unsupported report produces one explanation. The four readiness fields match a working GND run. | Same clone for each configuration, including Python 3.9 for the receiver. |
| P2.9, D24 | Verified prose supplies waivers and job descriptions. Three shipped rules have positive and negative examples. | Real extraction and verification, followed by a one-character edit. |
| P2.10 | Level 3 check reports a missing or unverified extraction; write still succeeds. | Check severity and exit independently of write. |
| P2.11 | A different document, missing sidecar or incompatible projection cannot contribute prose facts. A fresh clone can regenerate the projection. | Verify the document identity as well as its bytes. Rebuild the bundle from the shipped model. |
| P2.12, D22, D26 | Hand-off rules work through the public checker with diagnostics, disjunction and negation. | Run the command and examples with GND v0.5.2. Unknown report versions remain errors. |
| Section 9 | Focused hand-off tests, whole suite, rebuilt plugins and strict index exit 0. Scratch clone has 30 missing paths and zero unlisted. One is waived only with verified prose. | Run real commands, including without GND, plus the changed-index gate. Local CI is due before push. |
| O40.3–5, OO.4–5, OC.4, K3, K16 | Preserve the two compatibility directions, the uncertainty of prose extraction and the handoff.notes reread. | Retain prior filename cases. Reread the catalog entry. Pin GND across CI and the delivered workflow. |

## Standing rules and goal

S0.1 preserves the transfer commands and exit codes. The named report additions and
legacy inventory refusal implement D11–12 and D23–24. S0.2 keeps the receiver on
stdlib and git, with optional tools invoked by argument vector. S0.3 requires red
evidence for the new contract. S0.4 assigns issue 40 to the owner's merge. S0.5
makes the report advisory. S0.6 tests both reader generations. S0.7 assigns path
identity to the inventory writer and JSON parser. S0.8 assigns constraint judgments
to the rule file and prose gathering to GND extraction.

The project's seven rules apply: the changed scripts have focused tests; rebuild
both plugins and raise their version once; issue 40 motivates the wording;
shared skills describe portable behavior; both assistants read the same skill;
site captures come from actual runs; update the hand-off and rules pages.
No change to remote copying, enforcement at commits, or the other phases' receipts.

## Design and reuse

| Capability | Index searches | Decision |
|---|---|---|
| Inventory and receiving checkout | handoff inventory / ignored paths | Adapt ignored_inventory, snapshot, write_note and takeover in handoff.py. Keep _size and snapshot's existing selection of eligible paths. |
| Rule evaluation | rules population / guarded constraints | Reuse rules_check.py model, judge, findings and example_sets. Add a hand-off population input and examples independent of the phase tool. |
| Document binding | GND extraction contract at v0.5.2 | Run extract and verify. Check document identity before accepting the verifier's result. |

1. Keep the branch note at its existing path for older readers. Sibling files share its
   stem: `<branch>.inventory.json`, `<branch>.population.json`, and
   `<branch>.population.extraction.json`. Name the exact files when staging or removing
   a hand-off. Keep the verifier's relative paths in the same directory.
2. Bind the inventory in the snapshot before the commits and file listings. Use a
   single JSON metadata line with the note's commit, the fixed companion basename
   and SHA-256. Read the file selected by the branch, never follow a filename selected
   by rendered text. Reject absent, ambiguous or malformed metadata. Keep the legacy
   ignored-rest line for old readers. Compatibility counts come from an explicit old
   count, independently of missing ordinary paths.
3. File format is GND population v2. The counted relation is
   `listed(path,kind,files)`. Its wire path is canonical percent-encoded filesystem bytes
   with unreserved characters and slash left literal. Thus `"runs/a%20b"` represents
   one path with a space, while a literal percent is encoded as `%25`. Keep path strings
   in reports in their existing filesystem form. Kind is carry, large or key. Count is a
   nonnegative integer. Read and validate the whole inventory before reporting any rows.
   Ports that cannot represent a path report it missing. Refuse duplicate paths and
   unsafe components. Write both artifacts through temporary siblings and replace the
   note last; a partial or interleaved write can withhold readiness and a retry repairs it.
4. The optional checker consumes the inventory, observed paths and counts, and only
   verified prose. `check --handoff POPULATION` and `test --handoff` target hand-off
   rules. Reuse the existing CLI command paths and the GND population/model builders.
   Default rules: each listed path is present or waived, a listed folder has its
   expected count, and each waiver refers to a listed path. Return remedies and
   undecided rules. Keep machine readiness independent of this report.
5. The shipped prose model describes waived paths and running jobs (host, folder).
   A receiver verifies the current note and its digest, recreates the projection in a
   temporary directory, and invokes GND verification. Only bound and accepted facts
   can add a waiver or job. Default to a minor finding for unverified level 3 prose.
   Use the configured checker from the trusted installation, with a missing checker
   reported on projects that only installed hand-off. Python 3.9 continues to handle
   the inventory without GND.
6. Approximate scope: 200 lines in handoff.py, 100 in rules_check.py, model and rule
   data, 250 test lines, the two skills, site pages, CI pins and generated files.
   Check rendered output before changing captures. Ground runtime counts in the record.

## Gate decisions and boundaries

D1 co-locates companions with the note because GND's relative sidecar paths prohibit
parent traversal. D2 chooses a reversible byte encoding on every platform. D3 chooses
the two prose relations and a minor missing-extraction finding. D4 pins the latest
remote tag, v0.5.2, tested with an isolated Python 3.11 install including synth.
D5 defers Q7's extraction fidelity study to the close sweep. Digest verification
establishes binding only. D6 uses the read-only Codex spec round named in the plan. Codex also drives this phase. A different harness is required for the independent diff review. Additional paid API budget is zero.

Implementability sweep: a hand-off without GND can validate JSON, hash exact bytes
and compare path presence. Directory counts and waivers are advisory. A different
document can have the same bytes, so name binding is independently observable. The
old reader expects its existing Markdown layout; add metadata outside its path list.
On filesystems that reject non-UTF-8 names the byte codec remains testable with raw
bytes, and Linux supplies the filesystem round trip. Select the gates listed above
and affected rules, plugin, pin and sync tests. Compare the immutable older reader
using Git objects. Leave distant index cleanup and the other issue-sweep residuals
for the milestone close.

## Spec review dispositions and exact interfaces

The Codex reviewer requested changes. These amendments follow round
`phase-2-spec-r1`. Its opinion applies to the earlier bytes.

- **F1.** Ship the extraction model `handoff.orm.json` beside the hand-off skill's
  references. From both installations run `gnd extract handoff.orm.json --out DIR`
  and `gnd verify handoff.orm.json ABS_POPULATION --artifacts DIR --format json`
  with the model directory as working directory. The basename is part of GND's
  population header. Assert the same result from two different installation roots.
- **F2.** Write UTF-8/LF. Include directory-local Git attributes for hand-off Markdown
  and JSON so a receiving checkout with `core.autocrlf=true` gets the same bytes.
  Preserve unrelated user attributes. If effective attributes are incompatible,
  explain which setting prevents transport of exactly the written bytes. Verify
  the actual bytes of the note; never silently normalize a changed source document.
- **F3.** Gate: `rules_check.py test --handoff --require`. Require the IDs
  `listed_present_or_waived`, `folder_count_matches`, and `waiver_names_listed`.
  For each, require a judged violation and a judged, nonvacuous positive example.
  Missing GND, an unknown schema version, absent ID, missing verdict, wrong verdict
  or incomplete example set gives a nonzero exit. Keep the original examples command
  for components and plans. Test the no-phase-tool installation.
- **F4.** Run display-dependent cases against the frozen 0.1.9 reader. For legacy
  inputs use companions and metadata genuinely absent. For a new note, changing
  the rendered listing with the companion intact preserves all four fields.
  The older reader uses its own ordinary readiness and key-file policy.
- **F5.** The prose model uses literal human-readable paths. Convert a verified
  waiver to the wire representation exactly once when joining. Keep space and
  literal percent spellings distinct in the same receiver test. Jobs contain
  `host` and `folder` as strings and have no effect on readiness.
- **F6.** On a supporting filesystem put a non-UTF-8 byte in a visible entry
  among the first 25. Assert public write exits 0, the note decodes as UTF-8 and
  the population path decodes back to exactly the bytes git reported.

The writer, reader and optional checker meet at these interfaces:

| Surface | Contract |
|---|---|
| `inventory_population(entries: list[dict]) -> dict` | Returns the GND v2 document in phase-2-corpus/inventory.json. Inventory validation requires exact header semantics and a valid row for every path. Serialize as deterministic UTF-8 JSON in inventory order. Bind the exact bytes emitted. |
| Snapshot metadata | Before the commit list, one line starting with `<!-- handoff-inventory: ` followed by a JSON object with `head`, `name`, `sha256` and a closing comment marker. `name` matches the basename derived from the branch note. |
| `read_inventory(path: Path, snapshot: str) -> tuple[list[dict], str, str]` | Returns validated rows, recorded commit and an explanation on failure. Empty authentic inventory is distinguishable from failure. |
| Receiver JSON | `unlisted_ignored` is null for unknown count, a nonnegative integer otherwise. Invalid inventory always makes ready false, even with an explicit old count of zero. `waived_ignored` contains missing listed paths supported by accepted prose. `running_jobs` contains verified prose job rows. Preserve the existing head, doctor, next action and missing-key behavior. |
| `rules_check.py check --handoff FILE --format json` | Receive the population from a temporary file; prepare a model from the shipped hand-off vocabulary and rule data. Return structured findings, with remedies. Missing tools/report failure are distinct from judged violations. |
| `handoff.py takeover` | Invoke the installed checker by argument vector. Never obtain executable names or commands from a hand-off note. With missing optional tools report the reason and use the standard-library receipt checks. |

### Executable approval instrument

`phase-2-corpus/inventory.json` fixes the public population structure.
`phase-2-corpus/cases.json` fixes the normal, missing, legacy and verified-waiver
answers. `python3 .planning/milestones/held-by-checks/notes/phase-2-corpus/check.py`
exercises the public write and takeover commands across a real clone. The focused
suite also covers the legacy and extraction rows. The corpus ran against 1ce90b8
and exited 1 at `write must create topic.inventory.json`. The existing hand-off
suite on those same bytes exited 0, 115 passed. Commit the approved red corpus
before implementation as required by the executable instrument.

## Implementation findings after the spec gate

The original spec approved at the delegated owner gate is in commit `a6df0b8`.
The following observations came from the implementation and review.

- The repository's own index test found a fifth unread script call. Resolving the
  installed checker through its explicit sibling path let the index identify
  the edge from `handoff.notes` to `components.rules`.
- A clean clone with automatic CRLF conversion preserved the writer's bytes.
  Higher-priority Git attributes can still override the directory's settings.
  The writer checks effective attributes before replacing either artifact.
- The strict-output Linux trial required two representations of a non-UTF-8
  filename. Git and rsync receive filesystem bytes. Human-readable output
  escapes undecodable bytes. JSON paths round-trip through the receiver.
- Claude's diff review exposed a dependency between the optional rule judgment
  and verified prose. D24 binds the prose to the note. Successful verification
  now supplies waivers and jobs even when the separate rule checker is absent.
- A private temporary directory permits atomic replacement while respecting the
  checkout's umask for new files and existing permissions on a refresh.
