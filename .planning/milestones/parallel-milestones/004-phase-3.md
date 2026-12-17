---
milestone: parallel-milestones
station: phase-3
skill: "n/a -- repository development"
scope: phase-3
date: 2026-12-17
gates:
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_process_roadmap.py --tb=short -q -k refresh_unique_successor -x"
    exit: 1
    output: "1 failed, 255 deselected in 4.67s"
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_process_roadmap.py --tb=short -q -k \"refresh_unique or refresh_installed or refresh_base or refresh_amended or refresh_final or refresh_stale_admission or (refresh_rejects and fork)\""
    exit: 0
    output: "8 passed, 249 deselected in 90.81s (0:01:30)"
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_process_roadmap.py --tb=short -q -k refresh_r1"
    exit: 1
    output: "2 failed, 1 passed, 257 deselected in 6.83s"
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_process_roadmap.py --tb=short -q -k \"refresh_r1 or refresh_unique\""
    exit: 0
    output: "5 passed, 255 deselected in 19.63s"
  - command: "uv run --no-project --python 3.11 python devtools/build_plugins.py --check"
    exit: 0
slow_cadence:
  command: "uv run --no-project --python 3.11 --with pytest python -m pytest tests -q"
  trigger: "CI when the numbered milestone close record reaches main"
  reason: "Focused tests and parity cover each increment."
evidence:
  - path: .planning/milestones/parallel-milestones/evidence/phase-3/entry.md
    sha256: c67781a1e0d520c73f9eb0af850790cc8257a9baf5c61de6a129f067842f35dd
  - path: .planning/milestones/parallel-milestones/evidence/phase-3/final-cost.json
    sha256: eafc743ba345d758b77684d700674c13216ab9cec639b3abca8bdba3163a2df2
  - path: .planning/milestones/parallel-milestones/evidence/phase-3/reach-start.json
    sha256: 2b43739fae41631916de084cc20b77c6f15199ed37bb3b33412c5c82c441ed40
  - path: .planning/milestones/parallel-milestones/evidence/phase-3/readiness.json
    sha256: d9578b733e93050a8e319e66780492602649cb36a9bf438a85f792462b8e14a6
  - path: .planning/milestones/parallel-milestones/notes/auto-intake.md
    sha256: a7db1ffce02ad2cba976665a143348dc7f4ddeebc1cdf2e03b1ac40a0a7c6ea1
  - path: .planning/milestones/parallel-milestones/notes/parallel-milestones-plan.md
    sha256: 90c7db935b365558ba15f147d73f696660a46c49bd14641bbb7234432bbd5973
  - path: .planning/milestones/parallel-milestones/notes/phase-3-answers/README.md
    sha256: a4a79da9dede511e7b59b2d7b8617ff5b5915079d396c138d2368e3cf460a369
  - path: .planning/milestones/parallel-milestones/notes/phase-3-corpus/README.md
    sha256: 0b1eddf3677a34c6e5b41660d30ea55fe0fdb2342adfcd646566b213140dddf2
  - path: .planning/milestones/parallel-milestones/notes/phase-3-gate.md
    sha256: fd87a6bf72675ef15e704ccbc84d9f95bd29e6c2588a13b1c91c8df8f17d9d6c
  - path: .planning/milestones/parallel-milestones/notes/phase-3-spec.md
    sha256: 546c81afd17c39f42c711b9da7e29e864333a4c3448bd9cabe8d4110dc9738bf
  - path: .planning/milestones/parallel-milestones/notes/reviews/phase-3-r1/BRIEF.md
    sha256: 1927adecb19f16732a4f8379b21f2f34a1e8617e8430c9eb80e4b7061b9bb0ed
  - path: .planning/milestones/parallel-milestones/notes/reviews/phase-3-r1/FINDINGS.md
    sha256: 9a1258e2f59b7971a8547ad99036760ed5c7e4078191196a05a7093eb483a892
  - path: .planning/milestones/parallel-milestones/notes/reviews/phase-3-r1/brief.json
    sha256: 1452da8454c755508b2854b1d5a209e88cc26fe9fd379243ad8b636ca8e99d04
  - path: .planning/milestones/parallel-milestones/notes/reviews/phase-3-r1/diff.patch
    sha256: b87ff8df8d689f3ed454fc348574b64cce35daa274d6c634f72ddb57a5cb9e6b
  - path: .planning/milestones/parallel-milestones/notes/reviews/phase-3-r1/review.md
    sha256: 5920493329188776b20623100b374daf84daa705ab7b9df913974fcd1a112074
  - path: .planning/milestones/parallel-milestones/notes/reviews/phase-3-r1/run.json
    sha256: 8fbbf48db5e9255075ed84b1ead35266efcfacb5e9555c57c2963508ab585a5f
---

# Claim

G3 exercised O6 and the changed-input cases for O8 on this Mac. The delegated ruling at aa57ab6e bound the spec and fixtures before 01029718. The owner narrowed CI during fixture preparation. See auto-intake.md.

## What shipped

59fe6a6d replays exact successor pins and evidence and advises active workers. An edit alone cannot replace a proof. Even an unchanged output must bind its current inputs. The active-worker fixture tested missed steering, two consumers and an independent control. Both plugin installations exercised the ordinary successor chain.

Gemini phase-3-r1 reviewed 95cb097e through 59fe6a6d. F1 and F2 reproduced on the original product before 08b9a983 checked merged close ancestry and earlier numbered bytes. Review status exited 0 with two findings and no problems. One reviewer is one reviewer. The repairs have no independent opinion.

The private controller consumed five reservations including one qualification. Completed usage checks exited 0 with 1, 43, 33, 7 and 13 observations. One Gemini attempt. The supervisor applied the measured edits and regenerated builds, catalog pins and index. The first implementation commit attempt stopped at the index reread requirement. Rereading the paired catalog and release pins and recording their coverage cleared the hook.

## Gate output (verbatim)

~~~text
8 passed, 249 deselected in 90.81s (0:01:30)
2 failed, 1 passed, 257 deselected in 6.83s
5 passed, 255 deselected in 19.63s
~~~

## Refactoring review

Keep unique_record separate from successor. One checks all appearances of the same name and the other checks authority between different names. Reuse existing admission and receipt checks. The host owns delivery. No additional abstraction or edit.

## Boundary -- what this result did NOT establish

No live provider trial, completed takeover, full parity or reach replay, broad suite or publication. The earlier beast-3 range ended at aa57ab6e. The original and applicable approval 546c81afd17c39f42c711b9da7e29e864333a4c3448bd9cabe8d4110dc9738bf from aa57ab6e to 08b9a983 yielded source 601/4500 (0.134), tests 724/1500 (0.483), fixtures 2/280 (0.007) and generated 438/3400 (0.129). The existing reader and in-test histories reduced source and generated growth. See final-cost.json.

## Refuted premises

A successor can meet a close on a separate branch. An earlier approval can occur outside the path history returned by Git. The r1 cases above cover both.

## Open questions

- Phase 4 · How does takeover distinguish a live operation from an unacknowledged launch?
- Close · Which event released milestone 31 and what held phase 3?
- Close · Which revisions, workers and effects were reconciled after interruption?
- Close · Which provider and client combinations have live evidence and which have offline evidence only?
