# Spec: stop replaying removals that prove nothing

Status: **approved by the owner on 2026-12-30**, to run as one pull request. See Ruling.
Source: [#320](https://github.com/vasiloglou/dev-tools/issues/320), section 1. Base: `main` at `0aeac973`.

## Outcome

The reach gate launches a program only when the result can say something about the
change. Growth checks stay as strict as they are today.

## Why

These counts come from the 145 distinct reach reports committed under `.planning/`,
joined to `.devtools/reach-evidence.json`. They count launches that the code implies.
They are not timings. 93 obligations had no matching evidence row and are left out of
the launch counts.

| | Today | Share runs only | Share runs and change the removal rule |
|---|---:|---:|---:|
| Replay launches | 4,498 | 1,263 | 56 |
| Evidence rows someone must write | 2,705 | 2,705 | 829 |

- Removals cause 3,722 of the 4,498 launches (83%).
- Of 1,255 distinct removals, the analyzer proved 16 reachable from the configured root.
  A replay ran the old code for 9 of the 1,255.
- `verify` still marks every removal `covered`, whether or not the old code ran
  (`skills/commit-checks/scripts/reach_evidence.py:468`).
- 9,351 of the 9,367 evidence rows run the same command, `build_plugins.py --check`.
  The pull request workflow already runs that command itself (`.github/workflows/gates.yml`).

## Changes

### 1. Share identical runs

Within one `verify` call, run each scenario once per snapshot, entry, scenario, subject
path and subject name. Each obligation still checks its own lines against the result.
A failed run is shared too, so a timeout is paid for once.

The subject stays in the key because the probe records lines for one subject at a time.
Sharing across subjects would mean changing `reach_probe.py`, whose hash is pinned.
After change 2 there is little left to gain from that.

### 2. Ask for removal evidence only when the removed code was reachable

| Case | Today | Proposed |
|---|---|---|
| Removal, analyzer proves the old code reachable | Any successful replay passes | The base replay must run the old code, or the row must acknowledge why it cannot. Base and head outcomes are still checked. |
| Removal, reachability not proved or not analyzable | Needs a row and a replay | Reported as `unexercised`. Does not block. No row needed. |
| Same, but a scenario was supplied | Replay must succeed | Unchanged. Supplied evidence must be true. |
| Growth | Must run a changed line or verify metadata | Unchanged |
| A configured root is replaced or retired | Needs a replay and its outcome | Unchanged |
| The analyzer refuses for an unknown reason | Error | Unchanged |

**What the gate newly accepts:** a removal that the analyzer cannot connect to a
configured root, with no evidence.

**What it newly refuses:** a removal of provably reachable code when no replay ran that
code and nobody acknowledged it. In the history this affects 45 rows in 12 of the 145
reports, all for `devtools/build_plugins.py`.

An acknowledgement is one optional key in an evidence row: `"unexercised": "<reason>"`.
It is a reviewable statement in the diff. It does not count as coverage.

### 3. Report what happened

Each removal obligation gets `outcome`: `exercised`, `acknowledged` or `unexercised`. The
gate's `--summary` line adds the number unexercised. "Unexercised" never means dead code.

## Where the decision lives

GND-first applies. The decision stays in the existing multi-fact model,
`reach_evidence.orm.json`. Its consumer is `verify`.

- Add two facts: `removal` and `acknowledged`.
- Add three ways to be `satisfied`: a removal that is `fallback`, a removal that is
  `bounded`, and a removal with a `witness`, a `disposition`, an `observed` replay and an
  `acknowledged` reason.
- Emit `covered` for a removal only when its old code ran. The three existing rules stay.

Example with a known answer: a reachable helper is deleted, and the replay takes the
branch that never calls it. Today the verdict is accepted. It must become refused.

## Files

| File | Change |
|---|---|
| `skills/commit-checks/scripts/reach_evidence.py` | Shared runs, removal facts, `outcome`. About 40 lines. |
| `skills/commit-checks/scripts/reach_evidence.orm.json` | Two facts, three rules |
| `skills/commit-checks/scripts/reach_gate.py` | One count in the summary line |
| `tests/test_reach_evidence.py` | Cases below |
| `docs/adopt.html` | The evidence paragraph |
| `.devtools/components/`, `plugins/`, version | Regenerated, one patch bump |

`reach_probe.py`, `reach_changes.py` and `phase_tool.py` do not change. No new script,
command, report file or checker. The component index search found no existing cache for
replays. `verify` already caches static queries the same way.

`phase_tool.py:8891` pins an older `reach_gate.py` for an opt-in upgrade path. The file on
`main` already differs from that pin, so this edit breaks nothing new. Fixing or retiring
that path is separate work.

## Proof

Focused tests, on beast-3:

1. Growth with a dependency: two obligations, one launch, both still judged. A replay that
   misses the changed line is still refused.
2. Different scenario, snapshot or subject: separate launches.
3. Reachable removal, old code runs: accepted, `exercised`.
4. Reachable removal, old code does not run: **refused**. With an acknowledgement:
   accepted, `acknowledged`. With an empty reason: refused.
5. Unreachable removal and unanalyzable removal, no row: accepted, `unexercised`, no
   launches.
6. Unreachable removal with a supplied scenario that fails: refused.
7. Root replacement and retirement: existing tests pass unchanged.

`test_old_span_and_controlled_nonhit` asserts today's behavior: it accepts a removal whose
old code never ran. Its assertion must flip. That is the point of the change, and no other
existing assertion should need to change.

**Benchmark.** Re-run one real comparison on beast-3 with the old and new verifier:
`f1b498de7` to `175b8a445`, 140 obligations. The predicted launches are 159 before and 4
after. Evidence IDs include the verifier's hash, so the benchmark maps the old rows to
the new IDs by subject. Run each side three times and report launches and median time.

**Stop rule.** Do not open the pull request if median time falls by less than half, or if
any growth obligation gets a different verdict. Report the result either way.

Gates: `tests/test_reach_evidence.py`, `test_reach_gate.py`, `test_reach_upgrade.py`,
`build_plugins.py --check`, the export check against the merge base,
`devtools/ci_local.sh parity`, and the strict component index check.

## Limits

- The gate runs the verifier from the merge base. This pull request is judged by the old
  rule. The saving starts with branches cut after it merges.
- This saves time and evidence writing. It does not by itself show the 50% cut in
  verification tokens that #320 asks for.
- "Reachable" means reachable from a configured root. dev-tools configures one root, the
  plugin build. A removal elsewhere in the product relies on ordinary tests and review, as
  it effectively does today.
- A project that relies on these replays as its only smoke test loses that. The release
  note must say so.
- The 5.8 MB evidence file is left alone. Old rows are inert, and trimming it is separate.
- The static query for each removal still runs. The benchmark will show what it costs.

## Standing design rules

- **A script change comes with a test:** cases 1 to 7.
- **Plugins rebuilt and released under a new version:** patch bump and `--check`.
- **A wording change says what prompted it:** the adoption page describes the old rule.
- **Shared skills stay general:** the rule uses only the project's configured roots.
- **Both agents read the same file:** one shared script. The parity run covers both plugins.
- **Captures on the site are real output:** no capture changes.
- **The page that describes it is updated too:** `docs/adopt.html`, same pull request.

## Ruling

The owner approved this spec on 2026-12-30: "approve, run it as one pull request".

1. The removal rule in change 2 is approved, including what it newly accepts and refuses.
2. The evidence lane is waived for this change. It runs as one pull request with one
   Gemini review. The merge stays with the owner.

## Result

**Benchmark, passed.** Three runs of each verifier side by side on beast-3, on
`f1b498de7` to `175b8a445`.

| | Old | New |
|---|---:|---:|
| Median time | 114.8 s | 55.1 s (52% less) |
| Replay launches | 159 | 4 |
| Evidence rows supplied | 140 | 123 |

The verdict was the same for all 123 growth obligations. About 44 s of each run is static
analysis, which this change does not touch. That is now most of the remaining time.

**Correction.** This spec said only one existing test would change. Two more in
`tests/test_reach_gate.py` (three cases) deleted code that nothing used and expected a
refusal, which the approved rule now accepts. Their fixtures now delete code the root
calls. Their assertions are unchanged.

**Known blind spot.** "Not proved reachable" includes code that is used in a way the
analyzer cannot follow. An optional import bound at module level is one example, found
while repairing those fixtures. In the history, replays ran the old code of 9 removals.
The analyzer had proved 5 of them reachable. The new rule reports the other kind as
`unexercised` and accepts it. The old rule accepted it too, after any successful replay.

**Review.** Gemini could not launch because of local `agy` settings, so the owner chose
Claude Fable for the one round. It asked for changes. All three findings were reproduced
and repaired, each with a test:

1. A one-line `if x: return 1` counted as exercised when only the condition ran. A line
   that a header shares with its body no longer counts.
2. The model called an obligation satisfied while the gate refused it for a failed supplied
   scenario. The model now needs `unsupplied` or `observed`, so it has three new facts and
   five new rules, not two and three.
3. A missing disposition was reported as code that never ran. The error now names it.
