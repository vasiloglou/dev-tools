# Phase 1 diff review · Gemini · 2026-12-16

**Changes requested.** Three blocking findings remain open against `e0d49acf`. The [review](review.md) is verbatim, SHA-256 `2333385d1fbf4a6d38dab0242e290d689500ae3dc376972b4e94aa27c7bd6e06`. One reviewer is one reviewer. Gemini inspected text. The driver checked the examples separately on beast-3. No implementation repairs or phase completion are claimed.

| Id | Finding | Reproduced | Class | Disposition | Repaired at | Notes |
|---|---|---|---|---|---|---|
| F1 | A forward ref change can publish eligibility using an earlier host observation. | yes | blocking | open | — | A single advance from the parent to the DuckDB close yielded eligible on retry. Refreshed capacity yielded wait. Spec §6 requires a new observation. |
| F2 | Numeric fallback overrides the effective first phase. | yes | blocking | open | — | The new topic failed with plan-order. Its existing counterpart exited 0. A phase-2 starting output input failed with invalid-base. Resolve the phase-1 wording against the effective-order rule before repair. |
| F3 | An equivalent live path can miss a write conflict. | yes | blocking | open | — | The canonical path blocked the phase. Prefixing the same host path with ./ restored eligibility. Malformed live data should withhold eligibility. |
| F4 | The native completion reader misses valid four-digit record numbers. | no | hardening | rejected | — | The native contract requires exactly three digits. Its inventory refused 1000 before the slice. The broader ordinary proof matcher does not change that contract. |

## Reproduction on the reviewed bytes

The driver used Python 3.11.18 and disposable Git histories on beast-3 at `e0d49acf85a52e278652d358f85bc8e880d1b2e5`. The inline checks imported the committed Story fixture from tests/test_process_roadmap.py and invoked the public main entry with Codex and the fixture observer. No suite was rerun.

* **F1** — Start with Story.early(), no active workers and one free slot. Point the DuckDB topic at the parent of its close. The control waited for duckdb. In the verification callback advance that ref once to the close. Confirmed the callback saw both tips in order and the final ref stayed at the close. The same live sample produced `eligible,wait,wait` and `next=check-authority`. Supplying zero free slots produced `1:capacity` and `next=wait-capacity`. All three previews exited 0. This demonstrates stale eligibility. No worker actually ran.
* **F2** — Put phase-2 before phase-1 in the first milestone’s base plan, retaining phases 3 and 4. Mark the absent topic new. Preview exited 2 with `error plan-order`. Creating its topic at the identical base yielded exit 0. Separately put phase-2 first in rule-backends and move its DuckDB base edge to phase-2. Preview exited 2 with `error invalid-base`. The reference says first phase. The spec also says phase 1 in its schema description. The new-topic result stands independently of that ambiguity. Gemini’s related path observation has no separate reproduced example.
* **F3** — With the stable early history and one free slot, supply `.gnd-planning/milestones/rule-backends/notes/busy.md` as the only live path. The result said `next=wait-path`. Supply the identical string prefixed by `./` and the result said `next=check-authority`. Both exited 0. The observer is trusted but the live-state reader accepts both forms as current.
* **F4** — Called Milestone.inventory on a disposable first-parent history with `999-phase-1.md`, then added `1000-phase-1.md`. The first returned the record. The second raised BAD_RECORD. See plugins/dvtm/skills/process-phase/scripts/milestone_state.py lines 23 and 793–819. The slice in roadmap.py follows native inventory validation.

Gemini also mentioned fenced Markdown outside its numbered findings. A direct plan_order probe with a real phase 1 heading and a fenced phase 9 heading returned phase-1, phase-9, close. The example shows a parsing ambiguity. The intended treatment of fenced declarations and record markers remains to be checked. No further defect is assumed.

## Coverage and delivery

The reviewer confirmed the structural manifest checks, ancestry and digest checks, input links, read-only guards and paired plugin wiring by inspection. It could not run CI or inspect unchanged companion implementations. The findings above distinguish that limit from the independent reproductions.

* [Round 1](../phase-1-r1/FINDINGS.md) retained the complete 69-path patch and reported truncation. [Round 2](../phase-1-r2/run.json) and [round 3](../phase-1-r3/run.json) returned no usable verdict. All attempts targeted the same commit.
* The compact [patch](diff.patch) used the released review helper’s Git diff function and brief renderer. It contains every changed source, documentation, test, inventory, manifest and rendered skill entry. Eight other installed files have identical Git bytes and modes to the included sources. The driver checked all eight. Project evidence and index changes remain in the full patch. The compact packet includes the approved spec and answers. The review quotes the final three fields of the last answer.
* This run used the released dvtm 0.2.45 helper in the foreground with a process-local adjustment to the Antigravity command’s print timeout from 8 to 22 minutes. No installation or saved settings changed. The third and fourth user messages differed only in the path of the identical patch. The helper retained the sandbox, disabled tools, high effort, observed Gemini model, digest and terminal verdict checks. See [run metadata](run.json). The review status remains open pending disposition of F1–F3.
