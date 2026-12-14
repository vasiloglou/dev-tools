# Review brief: a phase's diff

You are an independent reviewer, working in a different tool from the one that produced
this work. Nothing here asks you to agree with it. Answer from the files themselves, not
from any summary of them, including this brief's.

## The question

Adversarial C4/C5 review. Check actual plan triage, dispatch, replay and approval. Report concrete important failures concisely. Stay within 450 words and 4 minutes. Mention a boundary. Read only. Do not invoke external tools or other reviewers. Report each finding with a distinct F-number and concrete counterexample. Do not access .codex, credentials or personal files.

## Claims to test

The author claims what follows. For each, try to show where it is false: a claim is
met only if you looked for the case that breaks it and did not find one.

- C1. Both workflows enforce retained history, plan ledger and authorization. Accounted repairs remain usable.
- C2. Measured stops prevent new review dispatch in watcher and panel.

## The change under review

The work from `43dcc37d4adef5c25ed7675eff97edb304ec822e` to the working tree at `6d2c53ea526c`. Its diff is `.planning/milestones/mvp-first-planning/notes/reviews/phase-3-r1/diff.patch`.

## What to read

Paths are relative to the repository root, the directory you start in. Before you rely
on a file, check its SHA-256 (`shasum -a 256 <path>`); if one differs, say so first in
your answer: you are not reading the bytes this brief names.

| File | SHA-256 |
|---|---|
| `.planning/milestones/mvp-first-planning/notes/reviews/phase-3-r1/diff.patch` | `b8e07adb957878c3833543bb610c7cb648e98f3344a03deb438ce78675ba82ba` |
| `.planning/milestones/mvp-first-planning/notes/phase-3-spec.md` | `25ab4f69a9cf321b60eb4fe694b2315073cfe800c9209807fbd70653da2abdff` |
| `skills/milestone/process-milestone/SKILL.md` | `de31d07685a0ce46933df6f9daaca13c107d4af6d8962776e9b3a9659b2553f9` |
| `skills/milestone/process-phase/SKILL.md` | `e39da23d0bb9149ab9b40ba053031dd782e79ef00ff843bff851cb7b314c429f` |
| `skills/milestone/process-phase/references/milestone-record-format.md` | `5fe8997428dccb5b58af96679538c5f0ab69ed82742bce1b3e4bb31820ece396` |
| `skills/milestone/process-phase/references/review-and-record.md` | `49d267ece4adde839600edacc78549f575e3ff17aed7ee6999e31ccae73e555c` |
| `skills/milestone/process-phase/references/review-convergence.md` | `1145bcc84ad556bf5c96e524bf73e7456279db26bc870264f09a7a972d8bc805` |
| `skills/milestone/process-phase/references/review-tool.md` | `988d685fde1ec501e3194a94b63d0d1878cd3279a954cb14c691115e7a0ffd33` |
| `skills/milestone/process-phase/scripts/review_tool.py` | `014cef216c1588cb25cc582520868274bd859db55789fa876d0d05a6aaa2fe88` |
| `skills/milestone/start-milestone/SKILL.md` | `dcad231dc3e16ab6751b9d22fe62bd2b1513a3a46bd10cfad5a522b7637132dc` |
| `skills/phase/process-phase/SKILL.md` | `d4db76958ecb46f15abac5773f991cf74dab7302328ac528aadde54b2dc92e9d` |
| `skills/phase/process-phase/references/plan.md` | `29e8f845fc9e38faf3b24542e588aa1c63d1ad7c08b5f6a688ba5d87ca59fe37` |
| `skills/phase/process-phase/scripts/milestone_state.py` | `ed1b52d981e8cda351ad7f8a5c10fb3b6e5031b688d7daaf654f27ff165da839` |
| `skills/phase/process-phase/scripts/phase_tool.py` | `a05f1d8ad186186890843664106347ab8566006e8a90fade73e2eeec430427c4` |
| `skills/phase/process-phase/scripts/phase_verification.py` | `67f7da9afce46c954829bcb82d07ba144e81ef2f00dbc3ae204574e49c231459` |
| `skills/phase/process-phase/templates/PLAN.md` | `f32c210ef767b265becda3aafa9fd2c79702f31f48172a4effb00bd665ee2c7b` |
| `skills/review-panel/SKILL.md` | `8745615fb884e82fe830b018313969b9eae5220c75b0c1c21361737015dc6bc2` |
| `devtools/PLUGIN_VERSION` | `bb3db68c7005dee2ba048079b9eb034320aaeef59a16196d7b5b3b22f559d2c6` |
| `devtools/ci_local.sh` | `2767659dd463c8f2796903ae824e890fb450d41c5d812f22207d9c79b501f4cf` |
| `devtools/plugin_parity.py` | `1b47d1c76b52ca12047420e134e52d3ea74e28298669fa78f65549d41517ea15` |
| `devtools/release_plugins.py` | `86198330861e0c1fead1e432bc944e0dd43f125514096f620484fdb42d599099` |
| `tests/fixtures/plugin-parity/cells.json` | `788252fa6f7442a6c36f286b85d77c4360857fbd59ebe1b130a822d1cdd3628e` |
| `tests/test_plugin_parity.py` | `13f0b9b310a2fe1d201c966048d2e2ea3e10fc0fb648567be3809f991bcd43d9` |
| `tests/test_plugins.py` | `2a7ae8f57f027f506d09da40ee75a1e26f3cd565f8abd1a13a04e101de44fa9e` |
| `tests/test_review_tool.py` | `6179c2db20af6f5687630b4a03334b2e08efa6ead4df639c71fe1f00fee05f7d` |
| `tests/test_tools.py` | `1e858c680f36be9cc3a140436710ba85c50b90ecc78924b80d964c4037eaa3de` |
| `docs/milestone.html` | `6a2c4f3e9b0edb0c1b24a504e9e402576093caea2dc17ac14d2b997433a5d8f6` |
| `docs/phase.html` | `584ec456d1bab7883bc3afef43fdc642b0068084808701c9776368c3a16770e4` |
| `plugins/dvtm/.claude-plugin/plugin.json` | `78a5d78529940e4f71e8cd1276bc81c1ac89c9fc227ee8ebf22eff21a1aaeb5b` |
| `plugins/dvtm/skills/commit-checks/references/phase_tool.sha256` | `3106680c687044f62e2f71570c1ff2d1f01513aa8c0df986ab22fbb3fd09e2aa` |
| `plugins/dvtm/skills/process-milestone-phase/SKILL.md` | `f01134fe4ab6398fbda4745a2e32e481e28cdd8a590837be65306e8981e80a67` |
| `plugins/dvtm/skills/process-milestone-phase/references/milestone-record-format.md` | `ef17e240adc2e80f69d37a595e3d57d2005980b33052f5db11dafcc54327ed28` |
| `plugins/dvtm/skills/process-milestone-phase/references/review-and-record.md` | `b8b9ce0303d8395bb2c45aacea3fe6b65af94e4f7fb7470dafb289748438c8ca` |
| `plugins/dvtm/skills/process-milestone-phase/references/review-convergence.md` | `1145bcc84ad556bf5c96e524bf73e7456279db26bc870264f09a7a972d8bc805` |
| `plugins/dvtm/skills/process-milestone-phase/references/review-tool.md` | `bfc2f6ef1e3a6cca8ba9899416863834b6e4e96234cef42f28bccf983cdc14c4` |
| `plugins/dvtm/skills/process-milestone-phase/scripts/review_tool.py` | `014cef216c1588cb25cc582520868274bd859db55789fa876d0d05a6aaa2fe88` |
| `plugins/dvtm/skills/process-milestone/SKILL.md` | `cd7ceabcb8d15f25154bcf9e8fcc54f60e133bd2ba07396b04ba823923e87258` |
| `plugins/dvtm/skills/process-phase/references/milestone-record-format.md` | `ef17e240adc2e80f69d37a595e3d57d2005980b33052f5db11dafcc54327ed28` |
| `plugins/dvtm/skills/process-phase/references/plan.md` | `d01eaa084e9928f755ee36e3dc258cc6d26c116e6c2f3a9eeb126b2e58023667` |
| `plugins/dvtm/skills/process-phase/references/review-and-record.md` | `b8b9ce0303d8395bb2c45aacea3fe6b65af94e4f7fb7470dafb289748438c8ca` |
| `plugins/dvtm/skills/process-phase/references/review-convergence.md` | `1145bcc84ad556bf5c96e524bf73e7456279db26bc870264f09a7a972d8bc805` |
| `plugins/dvtm/skills/process-phase/references/review-tool.md` | `bfc2f6ef1e3a6cca8ba9899416863834b6e4e96234cef42f28bccf983cdc14c4` |
| `plugins/dvtm/skills/process-phase/scripts/milestone_state.py` | `ed1b52d981e8cda351ad7f8a5c10fb3b6e5031b688d7daaf654f27ff165da839` |
| `plugins/dvtm/skills/process-phase/scripts/phase_tool.py` | `a05f1d8ad186186890843664106347ab8566006e8a90fade73e2eeec430427c4` |
| `plugins/dvtm/skills/process-phase/scripts/phase_verification.py` | `67f7da9afce46c954829bcb82d07ba144e81ef2f00dbc3ae204574e49c231459` |
| `plugins/dvtm/skills/process-phase/scripts/review_tool.py` | `014cef216c1588cb25cc582520868274bd859db55789fa876d0d05a6aaa2fe88` |
| `plugins/dvtm/skills/process-phase/templates/PLAN.md` | `cec2e7773b266a6954640819236d47bfd3df19d5da07d247328e7736b57b8ef7` |
| `plugins/dvtm/skills/process-roadmap-phase/SKILL.md` | `a3825ce7da1a2be0c61ec0b6ed5a50e4f1868b8b5a768ece2b766df0630be9ac` |
| `plugins/dvtm/skills/process-roadmap-phase/references/plan.md` | `d01eaa084e9928f755ee36e3dc258cc6d26c116e6c2f3a9eeb126b2e58023667` |
| `plugins/dvtm/skills/process-roadmap-phase/scripts/milestone_state.py` | `ed1b52d981e8cda351ad7f8a5c10fb3b6e5031b688d7daaf654f27ff165da839` |
| `plugins/dvtm/skills/process-roadmap-phase/scripts/phase_tool.py` | `a05f1d8ad186186890843664106347ab8566006e8a90fade73e2eeec430427c4` |
| `plugins/dvtm/skills/process-roadmap-phase/scripts/phase_verification.py` | `67f7da9afce46c954829bcb82d07ba144e81ef2f00dbc3ae204574e49c231459` |
| `plugins/dvtm/skills/process-roadmap-phase/templates/PLAN.md` | `cec2e7773b266a6954640819236d47bfd3df19d5da07d247328e7736b57b8ef7` |
| `plugins/dvtm/skills/review-panel/SKILL.md` | `68fe9659cf607bb429a4ab33b4ab44ab1cbb92f076aac2083ce1a488860f80d7` |
| `plugins/dvtm/skills/start-milestone/SKILL.md` | `9ccb089c74fd0b07140c954ecabd7f6b3a6c494e4c0e7f2d38d85612bcadd1db` |
| `plugins/dvtp/.claude-plugin/plugin.json` | `0438d53e2bccad6bc28e90120f18d33b99a8bca5d08197060a75cfcaa67a16b7` |
| `plugins/dvtp/skills/commit-checks/references/phase_tool.sha256` | `3106680c687044f62e2f71570c1ff2d1f01513aa8c0df986ab22fbb3fd09e2aa` |
| `plugins/dvtp/skills/process-milestone-phase/SKILL.md` | `ee0b68475285fcea990b0adc8ce66fdf9884fac1408b5fb8cb15540c70b8b951` |
| `plugins/dvtp/skills/process-milestone-phase/references/milestone-record-format.md` | `ef17e240adc2e80f69d37a595e3d57d2005980b33052f5db11dafcc54327ed28` |
| `plugins/dvtp/skills/process-milestone-phase/references/review-and-record.md` | `b8b9ce0303d8395bb2c45aacea3fe6b65af94e4f7fb7470dafb289748438c8ca` |
| `plugins/dvtp/skills/process-milestone-phase/references/review-convergence.md` | `1145bcc84ad556bf5c96e524bf73e7456279db26bc870264f09a7a972d8bc805` |
| `plugins/dvtp/skills/process-milestone-phase/references/review-tool.md` | `bfc2f6ef1e3a6cca8ba9899416863834b6e4e96234cef42f28bccf983cdc14c4` |
| `plugins/dvtp/skills/process-milestone-phase/scripts/review_tool.py` | `014cef216c1588cb25cc582520868274bd859db55789fa876d0d05a6aaa2fe88` |
| `plugins/dvtp/skills/process-milestone/SKILL.md` | `d2b59d76c3c3491d08ebdcfb1bc4b138a3d6dbd7406842dc40e95a5b1cc13f77` |
| `plugins/dvtp/skills/process-phase/references/milestone-record-format.md` | `ef17e240adc2e80f69d37a595e3d57d2005980b33052f5db11dafcc54327ed28` |
| `plugins/dvtp/skills/process-phase/references/plan.md` | `bc12660e0349c805a6c94015795d002b4d804d3abde207a420f4412bd8262c4c` |
| `plugins/dvtp/skills/process-phase/references/review-and-record.md` | `b8b9ce0303d8395bb2c45aacea3fe6b65af94e4f7fb7470dafb289748438c8ca` |
| `plugins/dvtp/skills/process-phase/references/review-convergence.md` | `1145bcc84ad556bf5c96e524bf73e7456279db26bc870264f09a7a972d8bc805` |
| `plugins/dvtp/skills/process-phase/references/review-tool.md` | `bfc2f6ef1e3a6cca8ba9899416863834b6e4e96234cef42f28bccf983cdc14c4` |
| `plugins/dvtp/skills/process-phase/scripts/milestone_state.py` | `ed1b52d981e8cda351ad7f8a5c10fb3b6e5031b688d7daaf654f27ff165da839` |
| `plugins/dvtp/skills/process-phase/scripts/phase_tool.py` | `a05f1d8ad186186890843664106347ab8566006e8a90fade73e2eeec430427c4` |
| `plugins/dvtp/skills/process-phase/scripts/phase_verification.py` | `67f7da9afce46c954829bcb82d07ba144e81ef2f00dbc3ae204574e49c231459` |
| `plugins/dvtp/skills/process-phase/scripts/review_tool.py` | `014cef216c1588cb25cc582520868274bd859db55789fa876d0d05a6aaa2fe88` |
| `plugins/dvtp/skills/process-phase/templates/PLAN.md` | `cec2e7773b266a6954640819236d47bfd3df19d5da07d247328e7736b57b8ef7` |
| `plugins/dvtp/skills/process-roadmap-phase/SKILL.md` | `b04cfdbc9cac413b0755eda8bc98d0b83f919e0602112181f77a66f88ed4fa10` |
| `plugins/dvtp/skills/process-roadmap-phase/references/plan.md` | `bc12660e0349c805a6c94015795d002b4d804d3abde207a420f4412bd8262c4c` |
| `plugins/dvtp/skills/process-roadmap-phase/scripts/milestone_state.py` | `ed1b52d981e8cda351ad7f8a5c10fb3b6e5031b688d7daaf654f27ff165da839` |
| `plugins/dvtp/skills/process-roadmap-phase/scripts/phase_tool.py` | `a05f1d8ad186186890843664106347ab8566006e8a90fade73e2eeec430427c4` |
| `plugins/dvtp/skills/process-roadmap-phase/scripts/phase_verification.py` | `67f7da9afce46c954829bcb82d07ba144e81ef2f00dbc3ae204574e49c231459` |
| `plugins/dvtp/skills/process-roadmap-phase/templates/PLAN.md` | `cec2e7773b266a6954640819236d47bfd3df19d5da07d247328e7736b57b8ef7` |
| `plugins/dvtp/skills/review-panel/SKILL.md` | `cbf5644dc47c8ac1a293e172f5cc22ac2b1882101ecf9e821cd833565d7316cb` |
| `plugins/dvtp/skills/start-milestone/SKILL.md` | `81b6662b34df2d5976cfeabf77995d7230bc1bbb27dd73c7707cb617b1013782` |
| `.devtools/components/COMPONENTS.md` | `34faed983c233f15bc0a6f77b78dfaceb25a336893d6237a9fcf991cbd410ad6` |
| `.devtools/components/decisions/0acf5aeced8041f4861ac53ba8f0481c.json` | `7768e0ac2910d4c3472ad18cb5c659628a92a56b5e0610bc30efaf907fc99774` |
| `.devtools/components/decisions/5f10cd5ff9e94a4f933740619d7f6914.json` | `15ea5ca41891046e5ebfa751b61c2e4c160e1f560e341aa54e2b168cd9c2d422` |
| `.devtools/components/decisions/e9e795903331482894e7b87d936fe4d1.json` | `5f974b1ec6bff110d381e5ef8dab98153aa056e33821ba6561c758824c23d896` |
| `.devtools/components/modules/_root.md` | `4f36d69d93bb0318c4c52ef763081fe92a270ff4b253de5d48487367ee372064` |
| `.devtools/components/modules/skills.md` | `de1d94cca4be8c7acaaab5ace98202df004b49241bfb9c9a60512965ea16a69b` |
| `.devtools/components/receipts/28a67c56e21f4592a2273d0306e67328.json` | `7aa56f1444e85864cac2026c3125cd47483da0dd16d6b13923993ca45a13a6d9` |
| `.devtools/components/receipts/4f922674d70249c99793fc56b1a004f6.json` | `504675c252bb3374a82d09ae68916ee005051a6332959dde3c356a6a1fc3e7ac` |
| `.devtools/components/receipts/9bd66e12176d43039db1b6729c6845cf.json` | `764ff96f1d8d756f30a1ef3c4e9151c98507ba780b5292004c1e723601f5fbb8` |
| `.devtools/components/receipts/d4edcd43833b4c7cb5247ef122e3ff7a.json` | `28e07a03cbc1578c2890bf60d388e8b2bee0a2e13cb267f507017fadf326a157` |
| `.devtools/components/receipts/df40d5c9ba34405f9c00f7bb156d0dea.json` | `023b139e40b8ba554d1cdcb525b219da6c04d1008fedeafc7f3f7c75c265e458` |
| `.devtools/components/receipts/e444af041e5a495fba59a39f0177f370.json` | `532d1afe75914f91e90d9bfb9945d40073e6c76f150159caadd728a1eaee54b2` |
| `.planning/milestones/mvp-first-planning/notes/phase-3-answers.json` | `7e87fff51d5e5bccf66edecf90a9df41d69f5b7142fc85b54d4ec29a6f5890d5` |
| `.planning/milestones/mvp-first-planning/notes/phase-3-corpus/README.md` | `601697cf75412a1f858718030fbd8a211915f680d9532d41dfc947274fb59a75` |
| `.planning/milestones/mvp-first-planning/notes/phase-3-gate.md` | `191523920ff9d64ff7eda92d51080be832af6baf4f0f0fea459cda478138eba2` |
| `.planning/milestones/mvp-first-planning/notes/phase-3/findings.md` | `08d1c0f8bfb4ad1e734618689a99c396f2f183d542c146cf5a49cf60a7ccd532` |
| `.planning/milestones/mvp-first-planning/notes/phase-3/reach-start.json` | `db83e38eb74d5af5e2f711d87dc41ac003186ff776a44640d03db74eac237e26` |
| `.planning/milestones/mvp-first-planning/notes/phase-3/readiness-initial.json` | `e01f66d1b0f66dca7ffc4a23ac7e65d9c80b3fb040d5b9cf282ecefc3af68b37` |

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
