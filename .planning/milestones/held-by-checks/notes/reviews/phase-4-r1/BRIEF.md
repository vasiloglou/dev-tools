# Review brief: a phase's diff

You are an independent reviewer, working in a different tool from the one that produced
this work. Nothing here asks you to agree with it. Answer from the files themselves, not
from any summary of them, including this brief's.

## The question

Review phase 4 against P4.1–P4.19 and its approved spec. Prioritize trial evidence, GND ownership and its no-GND fallback, checkout and upgrade compatibility, receipt scope, probe evidence, Git paths, rule semantics, concurrency and behavior reported to adopters. Use source inspection and benign inputs. Report small, individually identified findings. No live launches or external actions.

## The change under review

The work from `a2d6389` to the working tree at `f14177423a68`. Its diff is `.planning/milestones/held-by-checks/notes/reviews/phase-4-r1/diff.patch`.

## What to read

Paths are relative to the repository root, the directory you start in. Before you rely
on a file, check its SHA-256 (`shasum -a 256 <path>`); if one differs, say so first in
your answer: you are not reading the bytes this brief names.

| File | SHA-256 |
|---|---|
| `.planning/milestones/held-by-checks/notes/reviews/phase-4-r1/diff.patch` | `51184c8bf4f2b4913c850a84e6d4182fa620cc85993ea18661171a3990681fce` |
| `.devtools/components/COMPONENTS.md` | `1000d6ccdefd391a29821402a32ec9915d2564742306a98d8c895a7c49db8cbb` |
| `.devtools/components/graph.md` | `6d6daba1eae9e73560aed8cc52d2f94e1f664a73937fd7d4a27cbf4d5cdf2100` |
| `.devtools/components/modules/skills.md` | `72b14a9bc5a86f38347586cc8ec003bd913fb351b0aee9305311445f7e4b2595` |
| `.devtools/project.md` | `5c003d4a2095ca4b33825bc5ff6fade5b79fbf9895e23906b14fdf89478f9625` |
| `.github/workflows/gates.yml` | `ac6027d8c45b30ecd8ce6d094c8a27eb08b05164bc08e278d7a75df1b3fbeb96` |
| `.planning/milestones/held-by-checks/README.md` | `c1f67d866788ad3206971f0758fcdeb19d5b4b8426173262fcdb54ac60e06251` |
| `.planning/milestones/held-by-checks/notes/phase-4-corpus/check.py` | `2bdda6a80a4bdc15ae887dbec77713a03c52df4e16ff13fcf42b978da160fc7c` |
| `.planning/milestones/held-by-checks/notes/phase-4-spec-gate.md` | `a50ca96f5c4f38a7bce4b982d3222433635da3bacc5122b12d4e47a8912f0470` |
| `.planning/milestones/held-by-checks/notes/phase-4-spec.md` | `d49eb9e92a0b067e4faa1510e7a4ddba6b3c085c72ce9062877b94a62d703e45` |
| `devtools/PLUGIN_VERSION` | `976e7492a0ab4e0e742f1c8af5c345fde0d450bfb22c01b0e40c4cf80a42cd10` |
| `devtools/ci_local.sh` | `2d20f4323b21541763db116760fd4342901fbc0645fea2ee13d6e3102389a34f` |
| `docs/phase.html` | `831e90ce0fe0495f32d5be42a32be2dccc28550e1e77c396ef904e13982dc62f` |
| `examples/phase-project.devtools.toml` | `7488b543e936572a7294ee92b43c010d2367d7dcf7e18db9e38f70508ffad43b` |
| `plugins/dvt-milestone/.claude-plugin/plugin.json` | `5d5da980e2acce9d9e43a4612afe91dcb9dbdcd28e2a914298348fb133165bb5` |
| `plugins/dvt-milestone/skills/components/references/phase-trial-rules.json` | `06eab37a306380429c8fe3f346543618296157a0b3b5c9b72eaf6b6283a69ca6` |
| `plugins/dvt-milestone/skills/components/scripts/rules_check.py` | `692b82880f9a2503f2a615377046bcd87cb0e1879e24078e8b9901d96e8e56af` |
| `plugins/dvt-phase/.claude-plugin/plugin.json` | `3bd73433f78632c10e466d6522f05b7c7248d128ebae22b80a03c267886a7657` |
| `plugins/dvt-phase/skills/components/references/phase-trial-rules.json` | `06eab37a306380429c8fe3f346543618296157a0b3b5c9b72eaf6b6283a69ca6` |
| `plugins/dvt-phase/skills/components/scripts/rules_check.py` | `692b82880f9a2503f2a615377046bcd87cb0e1879e24078e8b9901d96e8e56af` |
| `plugins/dvt-phase/skills/process-phase/SKILL.md` | `e093280ae6a96647d8e9e3762a3ac4ae4690626153863de5284d73c077569329` |
| `plugins/dvt-phase/skills/process-phase/references/discuss.md` | `d5d82463f91090ede0ef5feb9d5a74d37090113220c581ac7e684edb3b91aeb2` |
| `plugins/dvt-phase/skills/process-phase/references/implement.md` | `8cf16ee9271bdd8e27f401a945277d5c3d162dc378869f49ef74a1dffef7c82c` |
| `plugins/dvt-phase/skills/process-phase/references/trials.md` | `cf414ea10e0693884f6284891e7c43fbf80b68a769847c3d46918dae64ee1d4a` |
| `plugins/dvt-phase/skills/process-phase/references/verify.md` | `065ce70fa17d226311512199fa326fb8fe4364d07a47102a7165131a33d5027d` |
| `plugins/dvt-phase/skills/process-phase/scripts/phase_tool.py` | `b685a4ff511cb43314ee00e8c3c002ae02a07ff8c611cba196b8a527a7c53428` |
| `plugins/dvt-phase/skills/process-phase/templates/CONTEXT.md` | `b160128f6f74fd47b2cc904e0daf0a4eaa3cdec264f52f69398da52daed064ab` |
| `plugins/dvt-phase/skills/process-phase/templates/PROVE.md` | `707f337bfea44800c0ddc68fbfafc924618db402d7687b1201992f9071d8cbd7` |
| `skills/adopt-devtools/SKILL.md` | `318c5a8b70368c3940e0eb530d6a15db06dcb2c7095ea36b02e85f2466d20f57` |
| `skills/components/references/phase-trial-rules.json` | `06eab37a306380429c8fe3f346543618296157a0b3b5c9b72eaf6b6283a69ca6` |
| `skills/components/scripts/rules_check.py` | `692b82880f9a2503f2a615377046bcd87cb0e1879e24078e8b9901d96e8e56af` |
| `skills/phase/process-phase/SKILL.md` | `daf01c9ff99d27b37c36d9d937a5a92e1c41809ddcf3da3cddeb9d559f76c9ca` |
| `skills/phase/process-phase/references/discuss.md` | `eabcd8fbc933a892b374593a0b3698a7d053b97644337811ae3064d022008182` |
| `skills/phase/process-phase/references/implement.md` | `24e4dcb9e95cfc5c5959b416ed3fa3d03bb35534db2faca9a4ad29d24c8e263c` |
| `skills/phase/process-phase/references/trials.md` | `83f56273815e2e3b897062ee797cc090c2551ab16736b1122be2cb5b6b206a28` |
| `skills/phase/process-phase/references/verify.md` | `2342354230e663eb6fa069f8afc08d85aad7f6fe222142e0e3b7a130b70946ff` |
| `skills/phase/process-phase/scripts/phase_tool.py` | `b685a4ff511cb43314ee00e8c3c002ae02a07ff8c611cba196b8a527a7c53428` |
| `skills/phase/process-phase/templates/CONTEXT.md` | `b160128f6f74fd47b2cc904e0daf0a4eaa3cdec264f52f69398da52daed064ab` |
| `skills/phase/process-phase/templates/PROVE.md` | `707f337bfea44800c0ddc68fbfafc924618db402d7687b1201992f9071d8cbd7` |
| `tests/test_ci_local.py` | `a17b9039d4a0abac01c2a5872765920d21f580ada8f00419c0b99ebc7570d1d5` |
| `tests/test_own_index.py` | `c47dd856c875fa820346d442d941450588eabb801e1227832bda01b813c74c04` |
| `tests/test_phase_rehearsal.py` | `defd91475d975ea336627e36a5621dbf7ee2d2acccbd2a61109f69a4336acb18` |
| `tests/test_phase_trial_rules.py` | `bdcb6e9c735785011818f5f24474e2f50ec735b814436eb1a08fda57d0917b31` |
| `tests/test_phase_trials.py` | `f5c624164988f1801f0f8b6fea434e2611acdb561b7cc49025dc0aed64bf9316` |
| `tests/test_tools.py` | `740947efbb51a5318dd21e94913e6f8fd0fb3815778a40674aa6e8cde847faaf` |
| `.planning/milestones/held-by-checks/notes/held-by-checks-plan.md` | `7e1a2de5d1af2487d3e133b5904e09718c62c0eda0f7159064a18ce594c97723` |

You may read anything else in the repository that helps you answer.

## A standing check: code fitted to its examples

Whatever the question above, also look in the code this change adds or changes for a
solution that handles the examples in its tests and fixtures, and not the whole class of
input it is given:

- a regular expression, string split, slice or index over structured text (JSON, YAML,
  TOML, source code, paths, command lines) that a parser or an existing reader in this
  repository already reads;
- a pattern over output this project renders itself (a report, a table, a log line), where
  the code could have been handed the data instead;
- a pattern fitted to the fixtures: it matches every committed example and fails on a
  legal input with other whitespace, quoting, casing, nesting, Unicode or a line break;
- a branch on one literal name, file or message, added to make one case pass;
- a second matcher for something an existing helper already does.

A regular expression is not a finding in itself: one that states the whole grammar of a
flat token (an identifier, a version number, a hex digest) is the right tool. For each
suspect, build a legal input that the tests and fixtures lack and run the code on it.
Report a finding only with that input: what the code returned and what it should have
returned. A suspicion with no breaking input is style: label it so. In your list of what
you checked, name each matcher you tried and the input you tried it with.

## Rules

- Read only. Do not edit, create, stage, commit, push or post anything.
- Do not open `.env` files, keys, tokens, `auth.json` or any other credential file, and do
  not print environment variables. If you need one, name it and go on without it.
- A finding names its file and line and the consequence someone would observe. Run what
  you can to show it; where you only read, say so.

## What to return

1. Findings, each with an id (F1, F2, ...), file and line, what is wrong, the observable
   consequence, and how to reproduce it. A finding with no observable consequence is
   style: label it so.
2. What you checked and found true.
3. What you could not check, and why.
4. A last line: `VERDICT: APPROVE` or `VERDICT: CHANGES_REQUESTED`.
