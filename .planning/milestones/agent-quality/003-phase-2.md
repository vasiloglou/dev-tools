---
milestone: agent-quality
station: "phase-2"
skill: "n/a -- repository development, not a run of a project workflow skill"
scope: phase-2
date: 2026-11-29
gates:
  - command: "python3 plugins/dvt-milestone/skills/coders/scripts/coders_tool.py check --base c2f6fc2 --pending /private/tmp/agent-quality-phase2-record.msg"
    exit: 0
    output: "check: 3 commit(s) checked after c2f6fc2, 0 refused"
  - command: "python3 devtools/build_plugins.py --check"
    exit: 0
    output: ""
  - command: "python3 plugins/dvt-milestone/skills/components/scripts/components_index.py --check --strict"
    exit: 0
    output: ""
  - command: "python3 plugins/dvt-milestone/skills/components/scripts/components_index.py changed --base c2f6fc2 --strict"
    exit: 0
    output: "changed against c2f6fc2 (c2f6fc2): 29 file(s) differ; 0 to fix, 0 warning(s), 0 to reread"
  - command: "python3 plugins/dvt-milestone/skills/coders/scripts/coders_tool.py report --since d878631 --json"
    exit: 0
    output: "{\"since\": \"d878631\", \"by\": \"coder\", \"unknown_standing_lines\": 0, \"repairs\": 2, \"findings\": 3, \"rows\": [{\"group\": \"claude/claude-fable-5-1\", \"inferred\": true, \"lines_written\": 0, \"lines_standing\": 14715, \"repaired_lines\": 0, \"repairs_charged\": 0, \"repairs_made\": 0, \"lines_repaired_by\": 0, \"findings\": 0, \"self_rewrites\": 0, \"other_rewrites\": 0, \"repair_share\": {\"numerator\": 0, \"denominator\": 0, \"rate\": null}}, {\"group\": \"claude/claude-fable-5-2\", \"inferred\": true, \"lines_written\": 0, \"lines_standing\": 8943, \"repaired_lines\": 0, \"repairs_charged\": 0, \"repairs_made\": 0, \"lines_repaired_by\": 0, \"findings\": 0, \"self_rewrites\": 0, \"other_rewrites\": 2, \"repair_share\": {\"numerator\": 0, \"denominator\": 2, \"rate\": 0.0}}, {\"group\": \"claude/claude-opus-5-5\", \"inferred\": true, \"lines_written\": 0, \"lines_standing\": 7824, \"repaired_lines\": 0, \"repairs_charged\": 0, \"repairs_made\": 0, \"lines_repaired_by\": 0, \"findings\": 0, \"self_rewrites\": 0, \"other_rewrites\": 1, \"repair_share\": {\"numerator\": 0, \"denominator\": 1, \"rate\": 0.0}}, {\"group\": \"codex/gpt-6.2-astra\", \"inferred\": false, \"lines_written\": 1467, \"lines_standing\": 1402, \"repaired_lines\": 15, \"repairs_charged\": 2, \"repairs_made\": 2, \"lines_repaired_by\": 15, \"findings\": 3, \"self_rewrites\": 17, \"other_rewrites\": 0, \"repair_share\": {\"numerator\": 15, \"denominator\": 32, \"rate\": 0.46875}}]}"
  - command: "uv run --no-project --with pytest python -m pytest tests/test_coders.py -q"
    exit: 0
    output: "71 passed in 25.43s"
  - command: "uv run --no-project --with pytest python -m pytest tests -q"
    exit: 0
    output: "680 passed, 3 skipped in 254.63s (0:04:14)"
slow_gate:
  command: "uv run --no-project --with pytest python -m pytest tests -q"
  exit: 0
  output: "680 passed, 3 skipped in 254.63s (0:04:14)"
evidence:
  - path: .devtools/components/COMPONENTS.md
    sha256: f651fa5e9e1722bad4ba20b7e6dff4cc716e4dac6aa50b1809db5a27e4aa55fd
  - path: .devtools/components/modules/skills.md
    sha256: 1e9df30d44f39317d86db7f49c44442dc772bda92f5cec94f17a8ec9377c4a82
  - path: .planning/milestones/agent-quality/README.md
    sha256: 20b25abacebe9f1c30177c0872a8ff54c71c40c152adf3687176c3e8684a50b0
  - path: .planning/milestones/agent-quality/notes/phase-2-gate.md
    sha256: d1797e0b4d53b952fba22e95fd8a4dcf5615aaad050c66a04225abb4ffaad08c
  - path: .planning/milestones/agent-quality/notes/phase-2-spec.md
    sha256: 3b41a7147be97dc7f7f849248fdbd5ae4c6169b43ec1aa321f50c50a042887c4
  - path: .planning/milestones/agent-quality/notes/reviews/phase-2-r1/BRIEF.md
    sha256: fd69c5f5d19937b50aec83b05d8125a8cb356810c35bc49e91da3649b4a19999
  - path: .planning/milestones/agent-quality/notes/reviews/phase-2-r1/FINDINGS.md
    sha256: 78995b9b854b7ddb82b511dfcf48d949c52b16a48b802cbc71e2588ba57c8d3a
  - path: .planning/milestones/agent-quality/notes/reviews/phase-2-r1/brief.json
    sha256: 52d103972bf927d87f472a95989269c266e7f324b307c8fbf1a2baad89dcdcc3
  - path: .planning/milestones/agent-quality/notes/reviews/phase-2-r1/diff.patch
    sha256: 9728924e1392fd897aba015762e157af8de967d6846b798de414b58d1b0e1b7d
  - path: .planning/milestones/agent-quality/notes/reviews/phase-2-r1/review.md
    sha256: 622c2a7421ccc035f078edfc47f71291374369cf0d629f6a258faa75d05f7cfe
  - path: .planning/milestones/agent-quality/notes/reviews/phase-2-r1/run.json
    sha256: 5cc4042088d0c18898242cf95d3abc403db46762616a1f031bc8d35d2c04cf3e
  - path: README.md
    sha256: 8ef7ee86d83786cf282636201f25aaefc1dd333bc398479e1494fbb4ecfdd2fd
  - path: devtools/PLUGIN_VERSION
    sha256: 66d60356172ccafdd334fca9bf33243c8409216a733dcde0d66a24fd70ee8132
  - path: docs/coders.html
    sha256: 8d0edd4a7aac0c9d332b9a58619856dd2f5dd7a871108462bf98eb1060e2bdbf
  - path: plugins/dvt-milestone/.claude-plugin/plugin.json
    sha256: bb46b3eb14abae7d59a8d5b2d56254ce1724c987f22227105cfab69ae3ea14cd
  - path: plugins/dvt-milestone/skills/coders/SKILL.md
    sha256: 89c33f6ca05ee351ddd249e831279231c4d7da54b2cbdaafe06d6463b882b9f6
  - path: plugins/dvt-milestone/skills/coders/scripts/coders_tool.py
    sha256: 4f915c1406a2eb6a13ec8e1408d1e24d867995b20b155385b749ae8756c5b0c6
  - path: plugins/dvt-milestone/skills/process-phase/references/review-and-record.md
    sha256: 034ad8ce0d410a47eb3398fa8c18a60cf052416b3caa625120e17bf6e819e14d
  - path: plugins/dvt-phase/.claude-plugin/plugin.json
    sha256: 87d434c80bdf6157dceead3bcb8d40340ab7e05854e6471491889d90dce4ea10
  - path: plugins/dvt-phase/skills/coders/SKILL.md
    sha256: 29eb185a1dbb427aab1a0d1cf16957766d6ff96c3380d722880deaeb115eb432
  - path: plugins/dvt-phase/skills/coders/scripts/coders_tool.py
    sha256: 4f915c1406a2eb6a13ec8e1408d1e24d867995b20b155385b749ae8756c5b0c6
  - path: plugins/dvt-phase/skills/process-phase/references/implement.md
    sha256: 59d2fc331f8d1c941baad826f2331ee48fca25d5cd751cf37946225901769384
  - path: skills/coders/SKILL.md
    sha256: 66250613c9be3fee31a5ff8505603566db635ad5561fb5267aa696d3c90df213
  - path: skills/coders/scripts/coders_tool.py
    sha256: 4f915c1406a2eb6a13ec8e1408d1e24d867995b20b155385b749ae8756c5b0c6
  - path: skills/milestone/process-phase/references/review-and-record.md
    sha256: b927b292fed0b1e010ef4cbabaa5192189a2fe876965c93761476d7af447b632
  - path: skills/phase/process-phase/references/implement.md
    sha256: d286e0bd314b8ba63918ee03b4dedcd0a132c083d3da04d5d43f95b03d839456
  - path: tests/coders_corpus/report-expected.json
    sha256: 94b46af25a1e92c41359667d55d2349e328d7f5bb66ab2225c41e6f66624e717
  - path: tests/coders_corpus/report.md
    sha256: 1a51283458dc399e8c0e02f9215e08b007fc9d954c871499d2a4665e668726a2
  - path: tests/test_coders.py
    sha256: 381f0ff754cc7119a400072c038e0f76141a2da69b7433749617aee6ebd29ac0
---

# Claim

The report charges replaced lines to their previous author and distinguishes repair commits from other rewrites. Phase 2's delegated gate binds the corpus and spec, with Q8 ruled on the first-parent cost of a merge resolution. Record 002 supplies the attribution prerequisite. The red corpus at 19f73a7 exited 1 with two failing cases before implementation.

## What shipped

The standalone script reads Git's own trailers, NUL-framed path changes, historical text-file line counts and zero-context edit ranges. It intersects removed ranges with blame spans to find their earlier writers. Commit events are bounded independently of the current standing-line snapshot. Both workflows have an instruction to stamp a reproduced finding. Both plugins contain the rebuilt tool at 0.1.11. The page includes a four-commit fixture capture.

## Refactoring review

The standing-line reader and the report now share the history-to-coder map and the blame interval reader. Phase 1's fixtures exercised both interfaces again. No new library dependency or cross-script import was introduced.

## Boundary and open questions

The fixing author's subject or trailer determines repair classification. The count of repairs per affected group can exceed the overall repair count when one commit changes several groups. A pure addition charges zero removed lines. A component map describes the current working tree. The merge event uses first-parent ownership on resolution paths. Q8 is resolved for this milestone by the phase 2 gate. Q1's current behaviour is tested; any policy for charging an addition-only repair to a nearby function remains with the close sweep.

## Independent review

One reviewer is one reviewer. Claude Code read the phase diff under the authorized subscription and returned CHANGES_REQUESTED. The three findings were reproduced with four failing controls. The repair commit 686c7e4 carries the corresponding generated Repairs trailers. The focused controls exited 0 on the repaired implementation. Refer to notes/reviews/phase-2-r1/FINDINGS.md for the per-finding dispositions. Review status distinguishes the reviewed bytes from later repairs.

## Open question raised in review

Two unnamed commits group under unknown. A rewrite between them compares equal under the agreed label comparison. Whether to provide an extra “author relationship unknown” measure belongs to the close sweep. A date-shaped branch name remains usable as a fully qualified ref or commit id.


## Gate output (verbatim)

Measured at `686c7e488a266d2807a2f7d6277b1a86ba73a888` with the record commit pending.

```text
$ python3 plugins/dvt-milestone/skills/coders/scripts/coders_tool.py check --base c2f6fc2 --pending /private/tmp/agent-quality-phase2-record.msg
check: 3 commit(s) checked after c2f6fc2, 0 refused
exit 0
```

```text
$ python3 devtools/build_plugins.py --check

exit 0
```

```text
$ python3 plugins/dvt-milestone/skills/components/scripts/components_index.py --check --strict

exit 0
```

```text
$ python3 plugins/dvt-milestone/skills/components/scripts/components_index.py changed --base c2f6fc2 --strict
changed against c2f6fc2 (c2f6fc2): 29 file(s) differ; 0 to fix, 0 warning(s), 0 to reread
exit 0
```

```text
$ python3 plugins/dvt-milestone/skills/coders/scripts/coders_tool.py report --since d878631 --json
{"since": "d878631", "by": "coder", "unknown_standing_lines": 0, "repairs": 2, "findings": 3, "rows": [{"group": "claude/claude-fable-5-1", "inferred": true, "lines_written": 0, "lines_standing": 14715, "repaired_lines": 0, "repairs_charged": 0, "repairs_made": 0, "lines_repaired_by": 0, "findings": 0, "self_rewrites": 0, "other_rewrites": 0, "repair_share": {"numerator": 0, "denominator": 0, "rate": null}}, {"group": "claude/claude-fable-5-2", "inferred": true, "lines_written": 0, "lines_standing": 8943, "repaired_lines": 0, "repairs_charged": 0, "repairs_made": 0, "lines_repaired_by": 0, "findings": 0, "self_rewrites": 0, "other_rewrites": 2, "repair_share": {"numerator": 0, "denominator": 2, "rate": 0.0}}, {"group": "claude/claude-opus-5-5", "inferred": true, "lines_written": 0, "lines_standing": 7824, "repaired_lines": 0, "repairs_charged": 0, "repairs_made": 0, "lines_repaired_by": 0, "findings": 0, "self_rewrites": 0, "other_rewrites": 1, "repair_share": {"numerator": 0, "denominator": 1, "rate": 0.0}}, {"group": "codex/gpt-6.2-astra", "inferred": false, "lines_written": 1467, "lines_standing": 1402, "repaired_lines": 15, "repairs_charged": 2, "repairs_made": 2, "lines_repaired_by": 15, "findings": 3, "self_rewrites": 17, "other_rewrites": 0, "repair_share": {"numerator": 15, "denominator": 32, "rate": 0.46875}}]}
exit 0
```

```text
$ uv run --no-project --with pytest python -m pytest tests/test_coders.py -q
.......................................................................  [100%]
71 passed in 25.43s
exit 0
```

```text
$ uv run --no-project --with pytest python -m pytest tests -q
........................................................................ [ 10%]
........................................................................ [ 21%]
........................................................................ [ 31%]
........................................................................ [ 42%]
........................................................................ [ 52%]
........................................................................ [ 63%]
........................................................................ [ 73%]
........................................................................ [ 84%]
......................................................s.ss.............. [ 94%]
...................................                                      [100%]
680 passed, 3 skipped in 254.63s (0:04:14)
exit 0
```
