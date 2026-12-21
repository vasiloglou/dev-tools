# Phase 1 planning checks

The [spec](../../notes/phase-1-spec.md) at `0844835e19c96d045c3ea91db627250ca6b54671` awaits the owner gate. These checks cover the proposal only. The [current CLI refusal](README.md) remains the baseline.

## Measurements on beast-3

The released dvtm 0.2.103 reader ran from the isolated checkout. Both commands exited 0 with ok true. Setup recognized the approved plan. Git diff --check against origin/main exited 0.

~~~sh
"$P/bin/dvt-python" "$P/skills/process-phase/scripts/phase_tool.py" status --planning --milestone parallel-roadmap-phases --phase phase-1 --format json
"$P/bin/dvt-python" "$P/skills/process-phase/scripts/phase_tool.py" milestone setup --name parallel-roadmap-phases --phase phase-1 --harness codex --format json
~~~

Initial plan A is `a2378ad1c580aeb466348247b3098bbfc4c28576`. Approved plan B is `f58bd1a4d1c7134a478816e8beeb1560f06cc90d`. The worktree retains B. A is the previous distinct draft for the plan and its Phase 1 section. Phase 2 and the new spec have no earlier distinct bytes.

| Subject | Revision | Words | SHA-256 |
|---|---|---:|---|
| Plan | A | 2381 | 79f36075e421405e40b981549e183cf1c30ab3bdd8553ba2a94680b088ab62a5 |
| Plan | B | 3196 | bde1c3bd43e3687da647b87128bdf0b5a1491a0879a1561a1746aaa67c617862 |
| Phase 1 | A | 65 | 1ef4c279d4666104511823448208b2284a8ebaee45007f7563f1e248bcdd5176 |
| Phase 1 | B | 73 | df85b240bb1ecf924098c24b9c8371b144c6e18491fb1207ff6c9c0ae3200a9d |
| Phase 2 | A and B | 105 | 0b8d44fe08e5e9d05a19ee256b6116bbe7759951b489661b122d559a716aad60 |
| Spec | 0844835e | 3353 | 263a87847a49faaf92c760c122c8143d741eaaa6be5d84ed5aa77c56383dc593 |

The only growth warnings concern the whole plan against A. The [review ledger](../../notes/reviews/plan-r1/FINDINGS.md) explains the 34.2% increase. The spec has ten counted gate rows and two obligations, O1 and O6. No transfers, early producers, deferrals, missing inputs or outside scope appeared.

## Implementability

- The generated workflow guard and the command’s delivery check both need the explicit phase route. Keeping NAME on its existing route lets P14 and P16 exercise both paths.
- The installed reader yields all six dependency lists. Original tokens remain available before normalization for P10–P13. P01 needs no live host. A supplies proof, scopes and slots for P02–P09. P15 can move the ref in the observer. P17 can withhold trusted facts. P18 starts from a usable offer so every changed decision has a visible consequence.
- The planning comparison checked local prose links, ordered P01–P18 pairs and all six recorded and waiting lists against the reader. The first link scan misread Python indexing as Markdown. Limiting it to prose corrected the scan. The comparison detected removal of 17.2 from 17.3’s expected wait list in memory.
- The reader bound the measurement to digest `1763722ebcb23a6c5849e7fdaabcd34d7371f822031828233fc0412a73011437`. Adding one byte to the reported observation in memory yielded BAD_PREMISE. Both controls ran without changing the committed examples.

The proposed implementation checks, including offline model delivery and the independent diff review, remain outstanding.
