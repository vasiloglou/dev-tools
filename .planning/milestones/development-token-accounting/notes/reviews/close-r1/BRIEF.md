# Review brief: the milestone close

You are an independent reviewer, working in a different tool from the one that produced
this work. Nothing here asks you to agree with it. Answer from the files themselves, not
from any summary of them, including this brief's.

## The question

Review whether the completed phase records and attached artifacts support C1 through C5 and the disposition of Q6. Independently run ./check-packet using synthetic fixtures. Read only this packet. Private pilot and replay data were not authorized for this review. Consider the reported coverage and remaining boundaries. Give specific reproducible findings or identify an acceptance claim unsupported by the packet.

## Claims to test

The author claims what follows. For each, try to show where it is false: a claim is
met only if you looked for the case that breaks it and did not find one.

- C1. C1 verified source contracts and bounded pilot; C2 replayable historical import; C3 named capture paths; C4 dated rollups and independent priced cases; C5 documented standalone workflow and synchronized release artifacts

## The change under review

The files below, as they stand at `7ebc5319155d`.

## What to read

Paths are relative to the repository root, the directory you start in. Before you rely
on a file, check its SHA-256 (`shasum -a 256 <path>`); if one differs, say so first in
your answer: you are not reading the bytes this brief names.

| File | SHA-256 |
|---|---|
| `.planning/milestones/development-token-accounting/001-plan.md` | `4caf37cd91c636e18d74595f2c71bbadfb5524ba8acd7d57cea2388b6a37e23c` |
| `.planning/milestones/development-token-accounting/002-phase-1.md` | `c87665d37c9d5a363030c6d138dda69dedee82c67e004f1bd29f86931741e2ea` |
| `.planning/milestones/development-token-accounting/003-phase-2.md` | `7803043f29a417fa9681a655798745b8019effe639390018f5460a762ffb565f` |
| `.planning/milestones/development-token-accounting/004-phase-3.md` | `325e4c9078fbd16ad51fabead8f1fb25d8b646c11389637241d47e41620db74c` |
| `.planning/milestones/development-token-accounting/005-phase-4.md` | `d3f739c012581e3a2a8a5690a5fad7f19fb0f358b3ca918ef4757d7c0537cb42` |
| `.planning/milestones/development-token-accounting/notes/close-question-sweep.md` | `bea0515dd250fb62ca7dd7def95a8bf6a4ebf2ca9c1f3bffa5423499fdee827d` |
| `.planning/milestones/development-token-accounting/notes/development-token-accounting-plan.md` | `467bbd9eb1243bfc356497d47dffa406be513ee494d66f91a7f4e0f3cbdd62dc` |
| `.planning/milestones/development-token-accounting/notes/phase-1-corpus/README.md` | `4eabfbdb47c415eaf31867c47812a61c98f2efdd84aab2af4e7616407478cb7a` |
| `.planning/milestones/development-token-accounting/notes/phase-1-corpus/expected.json` | `1386e633d560ad242241a8ea5ff51fd58aa2dab34027524e1b1c145ce259f4ee` |
| `.planning/milestones/development-token-accounting/notes/phase-1-corpus/followup_controls.py` | `acaeda2c2bf352fde50dac366c02b29ebf0a17bf9c761bbdfead0859708ec2d0` |
| `.planning/milestones/development-token-accounting/notes/phase-1-corpus/inputs/claude-buckets.json` | `d79b8b9bc5e4caa33eef80ffa482c99358043661b807a6c8ad7d56f6fcbc66fa` |
| `.planning/milestones/development-token-accounting/notes/phase-1-corpus/inputs/claude-interrupted.json` | `c020458d3384255a5650f5764ef682fc614e847f0139dcc2f850c5e7bfca6308` |
| `.planning/milestones/development-token-accounting/notes/phase-1-corpus/inputs/claude-priced.json` | `2bba3076281fbe005446371156d5dfe4cd2ec738568208ccacb9862ba2a4ec57` |
| `.planning/milestones/development-token-accounting/notes/phase-1-corpus/inputs/claude-repeated.json` | `475ac3018f54978e5fa23c9e8c278075f8e4f043f45c55a0349d21de74c88dae` |
| `.planning/milestones/development-token-accounting/notes/phase-1-corpus/inputs/codex-attribution.json` | `6cce54e1996ca9c8fa1c7a3438222bc83f65468e159cb27bc83a3c4678e08a5b` |
| `.planning/milestones/development-token-accounting/notes/phase-1-corpus/inputs/codex-buckets.json` | `02e308cf9b898661935fe7a969a1c091cab310ab855b859805f0fa218c8c2736` |
| `.planning/milestones/development-token-accounting/notes/phase-1-corpus/inputs/codex-cache-write.json` | `2582b09a6d7fedee446d455934264a77f18252cb47af8b235a5a0fbf8b7bd479` |
| `.planning/milestones/development-token-accounting/notes/phase-1-corpus/inputs/codex-repeated.json` | `7182af45c5cd5a5871c0b795a342527d113a1bd4aad8c8b191b31c09e82ad05d` |
| `.planning/milestones/development-token-accounting/notes/phase-1-corpus/review_controls.py` | `d4cd1a9580a9217930126037736ff95961154f58f60f58488d3e92944bba24f0` |
| `.planning/milestones/development-token-accounting/notes/phase-1-corpus/verify.py` | `00961eaa860c5e9da73a68e12f40e8f5d4c28836960be11f1dddb543ca234b95` |
| `.planning/milestones/development-token-accounting/notes/phase-1-pilot.json` | `9f9d677c689766f3caeb95218c7fe993e0ee90a9a2e95bcc2ccfc4a8717acd7e` |
| `.planning/milestones/development-token-accounting/notes/phase-2-historical-holdout.json` | `e49621b38765a73bc25c454b017fb14499986371de94b58ef439d9a76dfed4fe` |
| `.planning/milestones/development-token-accounting/notes/phase-3-live-evidence.json` | `31a81bb30b7c7049b603d4c16323b30414d0d3214b2c21255d062db743ec4dcf` |
| `.planning/milestones/development-token-accounting/notes/phase-4-report-evidence.json` | `68cdc6d3cb416ab0049167b76a050adf75f20490265868c7a8dcad3b58c58b53` |
| `check-packet` | `edd6c48120735fc29995111145b97311850f95b96c9d40d0c09cf651fd73accb` |
| `devtools/PLUGIN_VERSION` | `ccb09fa5c8658c6e6fdfef90e7baea1ca7a38c53d0e83c1da4666c4ad51a06ea` |
| `docs/coders.html` | `855bf5868f6e914c0b73ae0f71595c0a023193bb5ccf271a57d1bb49aac6b1a6` |
| `examples/token-accounting-api-rates.json` | `b5e54528a9d25eb9bddce50b06cd582c9354845bbad4c522866f7d24d38dba01` |
| `plugins/dvtm/.claude-plugin/plugin.json` | `531af99937496d55d495767f80cb376b843d91c9189584abc1dc5915cbcee70d` |
| `plugins/dvtm/skills/coders/scripts/usage_accounting.py` | `27d698d904bf05ff7012e0572585b378e7fc4c0e11392d2107bbf4f2602b7584` |
| `plugins/dvtp/.claude-plugin/plugin.json` | `861e3caf850f1040eb2c649e787480ae663d33a118194157582ada9a9d88d4ce` |
| `plugins/dvtp/skills/coders/scripts/usage_accounting.py` | `27d698d904bf05ff7012e0572585b378e7fc4c0e11392d2107bbf4f2602b7584` |
| `skills/coders/SKILL.md` | `fcfc8952e26a092fee05cc0af258855cf7d2fb66c7aa08a96543d7ac8bb93ac7` |
| `skills/coders/scripts/usage_accounting.py` | `27d698d904bf05ff7012e0572585b378e7fc4c0e11392d2107bbf4f2602b7584` |
| `skills/coders/scripts/usage_capture.py` | `7693257ae59fd164e7464329f88a9bf3bd714b6046a6fe07b28fe078eed27d5a` |
| `skills/milestone/process-phase/scripts/review_tool.py` | `f5ca6998435a9bd27fad83b84827b5846029d6c5243fb0c82fd3745643dadbb1` |
| `tests/test_usage_capture.py` | `f9ec9668253b1326f4764b46a852c3123bac382ac3bee78889fa1db8ac530151` |
| `tests/test_usage_reporting.py` | `5e8064b7a4a5270b4ce21d43cc061f562f7bdbf0f2110d61ec383eec25be06ab` |

You may read anything else in the repository that helps you answer.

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
