# Initial reading of #248

Claude Code read the worktree with the released review helper before the implementation commit. All 37 implementation files matched [the packet](brief.json). Its three then-untracked models were listed individually. The same files landed at `477f98f0398500996cb8f159335d728e5f6f5043`. The answer is [retained verbatim](review.md). The original patch is retained outside Git and can be compared with the diff from `585e0b33` to `477f98f0` excluding the three model additions. The clean review has its own packet in the milestone notes.

| Finding | Class | Reproduction on beast-3 and disposition |
|---|---|---|
| F1 | blocking | Both installed examples rewrote the settings directory and executable. The two installed invocation cases and the sync example now check the actual text. |
| F2 | blocking | A pruned completed ID poisoned an unrelated selection. Validate the closure, keeping a refusal when the same missing heading is required. |
| F3 | blocking | The reader rejected annotations, nested state and task text and harmless headings in history. Use the companion grammar while detecting duplicate declarations. |
| F5 | blocking | The approved-plan path reader rejected fileless checkpoints and glob scopes. Accept checkpoints alongside writes. Reserve the literal parent conservatively and hold an unsafe or unbounded pattern. |
| F6 | blocking | A flat path list was treated as one path per owner. Use unique known scopes, label ambiguous conflicts with a question mark and keep every occupied path blocked. |
| F4 | blocking | The old proof reader rejected the initial commit, a merge landing and the completed side branch. Check ancestry and the actual transition in each case. Keep a hold after reopening, inherited opt-in or an attempt to redate completion. |
| F7 | completeness | An extra rule denial was mislabeled as a capacity limit. Show a model hold and inspect-model. The required fact sets reject a weakened model at load time. The actual preconditions in the model alone drive the decisions. See [the pinned comparison](../model-results.json). |

The command below exited 1 before these repairs with 11 failures and exited 0 with 11 cases afterward. It ran on beast-3 against the installed artifacts rebuilt from the respective sources.

~~~sh
uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_process_roadmap.py::test_selected_phase_review_compat tests/test_plugins.py::test_roadmap_preview_invocations --tb=short
~~~

The history and model command exited 1 before repair with five failures and three successful negative controls. The reader audit rejected a regex in the first compatibility patch. The repaired reader uses the phase companion and string operations. The audit exited 0. All 54 selected cases then exited 0.

~~~sh
uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_process_roadmap.py::test_selected_phase_review_history tests/test_process_roadmap.py::test_selected_phase_model --tb=short
uv run --no-project --python 3.11 python plugins/dvtm/skills/process-phase/scripts/phase_tool.py reader-audit --source skills/milestone/process-roadmap/scripts/roadmap.py --reader read_phase_inputs --consumer phase_eligibility --body-parameter body --format json
uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_process_roadmap.py -k selected_phase --tb=short
~~~
