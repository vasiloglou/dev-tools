# Phase 1 review findings

Gemini 4 Neon requested changes on 3bf218ec. See [reproduction](../../phase-1/repair-red.md) and the [original failure cases](../../phase-1/repair-red.patch). The initial dispositions are in 93d1d1bf. The tests and product repairs are in 4a4905e8.

| Id | Finding | Reproduced | Class | Disposition | Repaired at | Notes |
|---|---|---|---|---|---|---|
| F1 | Pin appended to a project with an unterminated last line | yes | blocking | fixed | 4a4905e8 | test_mvp_first_pin_separator. Admit the separator needed for the new pin. Preserve every existing byte. |
| F2 | Prose, marker prefixes and Markdown links mistaken for declarations | yes | blocking | fixed | 4a4905e8 | test_mvp_first_marker_text and test_mvp_first_pin_prose. Legal plans and pinned projects could be refused. Check the physical line containing the pin. |
| F3 | Historical dependency could remain after its approval dropped it | no | hardening | rejected | — | test_mvp_first_amendment_keeps_dependencies produced BAD_APPROVAL for the proposed intermediate approval. Restoring the original dependency and digest admitted the amended core. The dependency rule was unchanged. |
| F4 | Reviewer saw a truncated packet | yes | completeness | fixed | 4a4905e8 | The reviewer identified the last visible section. The repair brief starts with r2-context.md, including the omitted spec, tests and amendment rule. The reviewer's report determines actual visibility. No change to the transport. |

The review found the ordered prefix, exact command, chain check, close selection and checkpoint guidance in the visible material. It could not check all tests or the full amendment reader. One reviewer is one reviewer.

| Round | Seats | Per-seat counts | Self-inflicted / total | Blocking / total | Severity ceiling | Verdicts |
|---|---|---|---|---|---|---|
| 1 | Gemini 4 Neon | 4 | No prior repair | 2/4 | Blocking incorrect behavior | CHANGES_REQUESTED |

One initial round and one focused repair round were authorized. The initial findings were one quarter completeness. No ratio or same-seat trend can be inferred from the first round. The repair round exhausts the phase budget.
