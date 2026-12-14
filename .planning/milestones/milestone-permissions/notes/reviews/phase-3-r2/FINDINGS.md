# Phase 3 · First completed independent review

Gemini 4 Neon High, through Antigravity, requested changes. See the [reproduction and convergence ledger](../../phase-3-review-ruling.md). The review covered the entire canonical diff and the spec. The tool truncated the trailing whole-file context. The reviewer could not run tests or see the measurement implementation. Local inspection confirmed that routing setup always supplies its companion when it applies. Rounds use the exact bytes listed in the brief.

| Id | Finding | Reproduced | Class | Disposition | Repaired at | Notes |
|---|---|---|---|---|---|---|
| F1 | Sibling Codex pairs are mistaken for local producers | yes | blocking | fixed | 57c8eda76c10939b95a8d394a8077984c73e2cb8 | test_f1_codex_sibling_pair_is_local_to_its_own_checkout covers duplicate and missing results. A main pair still needs all inheritors. |
| F2 | Literal valid POSIX commands rejected on spelling | yes | blocking | fixed | 57c8eda76c10939b95a8d394a8077984c73e2cb8 | test_f2_literal_arguments_keep_exact_old_spelling exercises older spellings. The paired shell-token and flag tests retain the refusal cases. |
| F3 | Verified unrelated synchronous groups block changes | yes | hardening | fixed | 57c8eda76c10939b95a8d394a8077984c73e2cb8 | test_f3_attested_synchronous_groups_keep_exact_bytes covers matcher, timeout and literal commands. Adjacent cases reject hidden capture and unsupported groups. |
| F4 | Journal parent refusal gives no specific remedy | yes | hardening | fixed | 57c8eda76c10939b95a8d394a8077984c73e2cb8 | test_f4_nonprivate_journal_parent_has_a_separate_diagnostic covers private mode. A grant alone cannot make that parent usable by the capture writer. |

The reviewer confirmed the distinct signature, impact preimages, locked refresh, grant preservation, symmetric probes and synthetic test boundary. Retain the stated limits on external writers, preimage restoration, client discovery and native firing.
