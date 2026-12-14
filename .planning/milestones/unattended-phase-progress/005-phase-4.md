---
milestone: unattended-phase-progress
station: "phase-4"
skill: "n/a -- repository development, not a run of a project workflow skill"
scope: phase-4
date: 2026-12-14
gates:
  - command: "$P/bin/dvt-python $P/skills/components/scripts/ontology_admission.py --root . start --kind phase --target unattended-phase-progress/phase-04"
    exit: 0
    output: "{\"action\": \"start\", \"grace\": {\"owner\": \"vasiloglou\", \"reason\": \"Owner disabled component ownership approvals for dev-tools. See issue #126.\", \"valid_until\": \"9999-12-31\"}, \"id\": \"0b38ea437935d913e602c45c948e9c957e097042ce40a1872fe262a72f425e46\", \"kind\": \"phase\", \"policy_sha256\": \"5b69cd882a75a86f606107052b3d7d3f14d4230d45e31fcf73cc0f796c12383e\", \"receipt_sha256\": \"2e0211ab406c5cf0e2081df9561cf54dc54b2234c9740e5691dfc41ad22c11e6\", \"status\": \"admitted\", \"target\": \"unattended-phase-progress/phase-04\"}"
  - command: "$P/bin/dvt-python $P/skills/workflow-routing/scripts/setup.py resolve --project . --harness codex --requested milestone"
    exit: 0
    output: "milestone"
  - command: "$P/bin/dvt-python $P/skills/components/scripts/ontology_admission.py --root . start --kind phase --target unattended-phase-progress/phase-04"
    exit: 0
    output: "{\"action\": \"start\", \"current_grace\": {\"owner\": \"vasiloglou\", \"reason\": \"Owner disabled component ownership approvals for dev-tools. See issue #126.\", \"valid_until\": \"9999-12-31\"}, \"current_receipt_sha256\": \"2e0211ab406c5cf0e2081df9561cf54dc54b2234c9740e5691dfc41ad22c11e6\", \"grace\": {\"owner\": \"vasiloglou\", \"reason\": \"Owner disabled component ownership approvals for dev-tools. See issue #126.\", \"valid_until\": \"9999-12-31\"}, \"id\": \"0b38ea437935d913e602c45c948e9c957e097042ce40a1872fe262a72f425e46\", \"kind\": \"phase\", \"policy_sha256\": \"5b69cd882a75a86f606107052b3d7d3f14d4230d45e31fcf73cc0f796c12383e\", \"receipt_sha256\": \"2e0211ab406c5cf0e2081df9561cf54dc54b2234c9740e5691dfc41ad22c11e6\", \"reuse\": true, \"status\": \"admitted\", \"target\": \"unattended-phase-progress/phase-04\"}"
  - command: "$P/bin/dvt-python $P/skills/commit-checks/scripts/install.py --phase-readiness --root . --target origin/main"
    exit: 0
    output: "{\"hook\": {\"state\": \"managed\", \"detail\": \"active\", \"fix\": \"\"}, \"checks\": {\"index\": {\"configured\": true, \"installed\": true}, \"project_rules\": {\"configured\": false, \"installed\": true}}, \"reachability\": {\"state\": \"enabled\", \"source\": \"f1b498de7c8d80d83f45ecbb13eaf9a70c10c516\", \"detail\": \"reachability: enabled in f1b498de7c8d80d83f45ecbb13eaf9a70c10c516\"}}"
  - command: "$P/bin/dvt-python $P/skills/commit-checks/scripts/reach_gate.py begin --target origin/main --state .planning/milestones/unattended-phase-progress/notes/phase-4-REACH-START.json"
    exit: 0
    output: "{\"base\": \"f1b498de7c8d80d83f45ecbb13eaf9a70c10c516\", \"start\": \"8669bcc37bca7fff7d428915c0fbd899218e034e\", \"target\": \"origin/main\", \"target_sha\": \"f1b498de7c8d80d83f45ecbb13eaf9a70c10c516\", \"version\": 1}"
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_usage_journey.py -q --tb=line"
    exit: 1
    output: "118 failed in 1.66s"
  - command: "HTMLParser local references on the four changed pages"
    exit: 0
    output: "unresolved 0"
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_usage_capture.py -q"
    exit: 0
    output: "145 passed in 108.02s (0:01:48)"
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_tools.py -k verified_native -q"
    exit: 0
    output: "26 passed, 599 deselected in 390.84s (0:06:30)"
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_plugin_parity.py -q"
    exit: 0
    output: "129 passed in 496.79s (0:08:16)"
  - command: "bash devtools/ci_local.sh parity"
    exit: 0
    output: "plugin parity: 8 solo, 12 dual, 177 paths, 43 executable pairs, 0 skipped, sha256=b08bb9f8e84b38992b36b5b3685730a36ec413fb722dd43080889c8eda627274"
  - command: "uv run --no-project --python 3.11 python devtools/build_plugins.py --check"
    exit: 0
    output: "WARN `--no-project` was provided, but no project was found"
  - command: "uv run --no-project --python 3.11 python devtools/build_plugins.py --check --parity-base \"$(git merge-base origin/main HEAD)\""
    exit: 0
    output: "WARN `--no-project` was provided, but no project was found"
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_ci_local.py tests/test_release_plugins.py -k parity_behavior -q"
    exit: 0
    output: "24 passed, 47 deselected in 208.85s (0:03:28)"
  - command: "uv run --no-project --python 3.11 python plugins/dvtm/skills/components/scripts/components_index.py --check --strict"
    exit: 0
    output: "WARN `--no-project` was provided, but no project was found"
  - command: "uv run --no-project --python 3.11 python skills/commit-checks/scripts/check.py --staged"
    exit: 0
    output: "skip: phase branch checker not installed"
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_usage_controller.py -q"
    exit: 0
    output: "128 passed in 173.58s (0:02:53)"
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_usage_progress.py -q"
    exit: 0
    output: "103 passed in 173.34s (0:02:53)"
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_usage_journey.py -q"
    exit: 0
    output: "118 passed in 6.48s"
  - command: "$P/bin/dvt-python $P/skills/commit-checks/scripts/reach_gate.py phase --target origin/main --state .planning/milestones/unattended-phase-progress/notes/phase-4-REACH-START.json --summary --output <private>/reach4.json"
    exit: 1
    output: "enforced local: 0 obligations, 0 missing"
  - command: "uv run --no-project --python 3.11 python skills/commit-checks/scripts/check.py --staged"
    exit: 0
    output: "skip: phase branch checker not installed"
  - command: "$P/bin/dvt-python $P/skills/commit-checks/scripts/reach_gate.py phase --target origin/main --state .planning/milestones/unattended-phase-progress/notes/phase-4-REACH-START.json --summary --output <private>/reach4.json"
    exit: 0
    output: "enforced local: 0 obligations, 0 missing"
  - command: "$P/bin/dvt-python $P/skills/components/scripts/components_index.py changed --base 8669bcc37bca7fff7d428915c0fbd899218e034e --strict"
    exit: 0
    output: "changed against 8669bcc37bca7fff7d428915c0fbd899218e034e (8669bcc): 37 file(s) differ; 0 to fix, 0 warning(s), 0 to reread"
  - command: "$P/bin/dvt-python $P/skills/coders/scripts/usage_capture.py arm --journal <private> --repo <target> --milestone unattended-phase-progress --phase phase-4"
    exit: 0
    output: "arm exited 0"
  - command: "$P/bin/dvt-python $P/skills/coders/scripts/usage_capture.py check --journal <private> --repo <target> --milestone unattended-phase-progress --phase phase-4 --harness codex --session <driver>"
    exit: 0
    output: "entry exited 0"
  - command: "$P/bin/dvt-python $P/skills/coders/scripts/usage_capture.py check --journal <private> --repo <target> --milestone unattended-phase-progress --phase phase-4 --harness codex --session <driver> --completed <entry>"
    exit: 0
    output: "completion exited 0 observations 13 tokens {'fresh_input': {'known': 34578, 'unknown_rows': 0}, 'cache_read': {'known': 583552, 'unknown_rows': 0}, 'cache_write': {'known': 0, 'unknown_rows': 0}, 'output': {'known': 5832, 'unknown_rows': 0}, 'reasoning_output': {'known': 353, 'unknown_rows': 0}} issues {}"
  - command: "$P/bin/dvt-python $P/skills/coders/scripts/usage_capture.py arm --journal <private> --repo <target> --milestone unattended-phase-progress --phase phase-4"
    exit: 0
    output: "arm exited 0"
  - command: "$P/bin/dvt-python $P/skills/coders/scripts/usage_capture.py check --journal <private> --repo <target> --milestone unattended-phase-progress --phase phase-4 --harness codex --session <driver>"
    exit: 0
    output: "entry exited 0"
  - command: "$P/bin/dvt-python $P/skills/coders/scripts/usage_capture.py check --journal <private> --repo <target> --milestone unattended-phase-progress --phase phase-4 --harness codex --session <driver> --completed <entry>"
    exit: 0
    output: "completion exited 0 observations 19 tokens {'fresh_input': {'known': 49580, 'unknown_rows': 0}, 'cache_read': {'known': 977536, 'unknown_rows': 0}, 'cache_write': {'known': 0, 'unknown_rows': 0}, 'output': {'known': 5704, 'unknown_rows': 0}, 'reasoning_output': {'known': 431, 'unknown_rows': 0}} issues {}"
  - command: "python -I -B <private>/journey.py dvtp install"
    exit: 0
    output: "dvtp {\"event\": \"authorized-target\", \"root\": \"B\", \"exit\": 0}"
  - command: "python -I -B <private>/journey.py dvtp controls"
    exit: 1
    output: "FileNotFoundError: [Errno 2] No such file or directory: '<private>/terminal.json'"
  - command: "python -I -B <private>/journey.py dvtm install"
    exit: 0
    output: "dvtm {\"event\": \"authorized-target\", \"root\": \"B\", \"exit\": 0}"
  - command: "python -I -B <private>/journey.py dvtm controls"
    exit: 0
    output: "dvtm {\"event\": \"controls-complete\"}"
  - command: "python -I -B <private>/journey.py dvtm milestone"
    exit: 0
    output: "dvtm {\"event\": \"walk-completed\", \"scope\": \"milestone\"}"
  - command: "python -I -B <private>/journey.py dvtm roadmap"
    exit: 0
    output: "dvtm {\"event\": \"exhausted-denied\", \"exit\": 1, \"launches\": 0, \"reason\": \"Controller launch cap reached.\"}"
  - command: "python -I -B <private>/journey.py dvtm report"
    exit: 0
    output: "dvtm verified 6 turns, one settled gap, four reviews and observed native roadmap close"
  - command: "python -I -B <private>/journey-requalified.py dvtp preflight"
    exit: 0
    output: "dvtp {\"event\": \"authorized-target\", \"root\": \"B\", \"exit\": 0}"
  - command: "python -I -B <private>/journey-requalified.py dvtp controls"
    exit: 0
    output: "dvtp {\"event\": \"controls-complete\"}"
  - command: "python -I -B <private>/journey-requalified.py dvtp milestone"
    exit: 1
    output: "usage_controller.Blocked: Progress pending at implementation. Reconcile the checkpoint and current authority."
  - command: "python -I -B <private>/journey-final.py dvtp preflight"
    exit: 0
    output: "dvtp {\"event\": \"authorized-target\", \"root\": \"B\", \"exit\": 0}"
  - command: "python -I -B <private>/journey-final.py dvtp controls"
    exit: 0
    output: "dvtp {\"event\": \"controls-complete\"}"
  - command: "python -I -B <private>/journey-final.py dvtp milestone"
    exit: 1
    output: "TypeError: 'PosixPath' object is not subscriptable"
  - command: "python -I -B <private>/journey-final.py dvtp milestone"
    exit: 0
    output: "dvtp {\"event\": \"walk-completed\", \"scope\": \"milestone\"}"
  - command: "python -I -B <private>/journey-final.py dvtp roadmap"
    exit: 0
    output: "dvtp {\"event\": \"exhausted-denied\", \"exit\": 1, \"launches\": 0, \"reason\": \"Controller launch cap reached.\"}"
  - command: "python -I -B <private>/journey-final.py dvtp report"
    exit: 0
    output: "dvtp verified 6 turns, one settled gap, four reviews and observed native roadmap close"
  - command: "python3 -I -B notes/phase-4-corpus/replay.py evidence/phase-4/dvtm.json evidence/phase-4/dvtp-initial-refusal.json"
    exit: 1
    output: "Check both redacted reports against the phase 4 trial card and retry."
  - command: "python3 -I -B notes/phase-4-corpus/replay.py evidence/phase-4/dvtm.json evidence/phase-4/dvtp.json"
    exit: 0
    output: "Public reports are consistent. The supervisor must verify the private observations."
  - command: "python -I -B <private>/denial4.py dvtm"
    exit: 0
    output: "dvtm capture=True Renew current authority for admission. callbacks=1 effects=0 launches=0 charges=0 unchanged=true\ndvtm capture=False Renew current authority for admission. callbacks=1 effects=0 launches=0 charges=0 unchanged=true"
  - command: "python -I -B <private>/denial4.py dvtp"
    exit: 0
    output: "dvtp capture=True Renew current authority for admission. callbacks=1 effects=0 launches=0 charges=0 unchanged=true\ndvtp capture=False Renew current authority for admission. callbacks=1 effects=0 launches=0 charges=0 unchanged=true"
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_usage_journey.py -q"
    exit: 0
    output: "WARN `--no-project` was provided, but no project was found\n........................................................................ [ 61%]\n..............................................                           [100%]\n118 passed in 2.09s"
  - command: "$P/bin/dvt-python $P/skills/process-phase/scripts/review_tool.py run .planning/milestones/unattended-phase-progress/notes/reviews/phase-4-r1 --reviewer agy --wait"
    exit: 0
    output: "VERDICT: CHANGES_REQUESTED"
  - command: "$P/bin/dvt-python $P/skills/coders/scripts/coders_tool.py check --base 8669bcc37bca7fff7d428915c0fbd899218e034e --pending <message>"
    exit: 0
    output: "check: 3 commit(s) checked after 8669bcc37bca7fff7d428915c0fbd899218e034e, 0 refused"
slow_cadence:
  command: "uv run --no-project --python 3.11 --with pytest python -m pytest tests -q"
  trigger: "CI when the numbered close record reaches main"
  reason: "Focused gates cover changed behavior during each phase."
evidence:
  - path: .devtools/components/COMPONENTS.md
    sha256: 413252aced47555940d60d751fcd20b9e531f826ce457102574154ec685ce8d4
  - path: .devtools/components/decisions/0f5011ffbfde4404af81374a2d39f4d4.json
    sha256: af40af613d0735debb79a8447c46d6bd4c2eb1b2feb4fe79b999bedadff86592
  - path: .devtools/components/decisions/22374a0c35d747ce91281709b2d8561e.json
    sha256: 0306188de4d231b6ae3632cd927e734b4dad6141113ee591621224a20869b332
  - path: .devtools/components/decisions/292f1a16e0c6414db97904e209093b81.json
    sha256: 0405a3657cffc99646fee040a46c0922b0137dbcd3946b15bdffc6c9d4fc440e
  - path: .devtools/components/decisions/b2968fcc9b514b13a4494c93e517670b.json
    sha256: 4d993255f7525ac275d6d590b531ba781c03dafb831c4df132e67b89274fa0a7
  - path: .devtools/components/receipts/03313c8282ea40c0819a7ce33620019e.json
    sha256: f4149fd0f72cbdbc7d01070db0e94bffc874e5cc99add4ab975ea6d17b548048
  - path: .devtools/components/receipts/28114dd28ca74a129f5d23591a9d0f84.json
    sha256: f54fd98562c91da2bd03682b52a0f6009161742db37fab4f3321d445b3808b61
  - path: .devtools/components/receipts/2abc7f7ac15a4f6b90a27d66f15bdd11.json
    sha256: 2996b7849c86b22281594795910d68cb026326d24a6fb2bf8cba63a6ba972eb6
  - path: .devtools/components/receipts/571c6c10403c4aabba3b24881b21f6f0.json
    sha256: ba12c785e3e9a35c635e41584c16af44e14b2395dffaa8263c2db12adc2d6ad9
  - path: .devtools/components/receipts/68b8b08cb024414481b6479d00215bd6.json
    sha256: 1155e48c4b3fd1f522ed91766ffcb19dd01dbb7e461766174ec43029999001fe
  - path: .devtools/components/receipts/88b70f2a21fe4c3c8919fd20aa79f247.json
    sha256: bb6bad5d5976911ad6c49cd6a2afdf46115f4490ae60602bab01325f2afe6a09
  - path: .devtools/components/receipts/8fcc5aabf0e9401283b94da78c2eca91.json
    sha256: 9d3b57fb683e43b4896762742f50c0b6e23134d118c0291dadf962f69d82ee6c
  - path: .devtools/components/receipts/d5fb1c9bc63b4134a76e464346929fb7.json
    sha256: 4b7f64025b356e5ed824048e851c707641f47110b335bfca456609992dc4fd6a
  - path: .devtools/reach-evidence.json
    sha256: 7ea3c9200b34ba4e0e6528dc6f9b514f080fe72c6798a22cb5b0a26d952a3418
  - path: .planning/milestones/unattended-phase-progress/001-plan.md
    sha256: a251633a53ea360c4c08bd88794344f3feb4bacabc6917453714b10bdd0a0d43
  - path: .planning/milestones/unattended-phase-progress/evidence/phase-4/admission.json
    sha256: 7f0f3e75af53e758aaa6dc26d0ced94e27c53249e94ee5b4340a7f5af457417f
  - path: .planning/milestones/unattended-phase-progress/evidence/phase-4/authority-denials.json
    sha256: ead216c232615aef527ca135704475b0dbdef328c022f06bd6d04d7920550ce8
  - path: .planning/milestones/unattended-phase-progress/evidence/phase-4/dvtm-events.jsonl
    sha256: 5b431ee87c178ef1c2e5b41fdafa1159bcd2d09248355753105d9bcb5d51424f
  - path: .planning/milestones/unattended-phase-progress/evidence/phase-4/dvtm.json
    sha256: c2eda15363f92c3e1437a05be4935a51a0cf1438bd5c84eaeae01f00842e3c73
  - path: .planning/milestones/unattended-phase-progress/evidence/phase-4/dvtp-events.jsonl
    sha256: 509e134c7ee5f5aa1d3eea20e2c24805877dcc216a8e8695b25bf0ad7b3ea253
  - path: .planning/milestones/unattended-phase-progress/evidence/phase-4/dvtp-initial-refusal.json
    sha256: bb953b2e66225eda83ec000d56a96dec1006ba6709489f430beffdc30fb8f0c0
  - path: .planning/milestones/unattended-phase-progress/evidence/phase-4/dvtp-plan-events.jsonl
    sha256: ea4fa7d4c85d34207b605f4bd9c4be072c8304932dcf40a870adacd182547fd3
  - path: .planning/milestones/unattended-phase-progress/evidence/phase-4/dvtp-pre-edit-refusal.json
    sha256: 6964a5d52ded2802f245668ea206cba3cc8cd7d1a00c20586a46f435f3ee453a
  - path: .planning/milestones/unattended-phase-progress/evidence/phase-4/dvtp.json
    sha256: a027d4e6e4ccbc187848258adf0ffa4fc527d5d15ccdf59fdf75f3a4988a9c3e
  - path: .planning/milestones/unattended-phase-progress/evidence/phase-4/gates.md
    sha256: d31d1cefa00038bb075aaf2262503187d175715df7616d2aa10807bc79e2bef4
  - path: .planning/milestones/unattended-phase-progress/evidence/phase-4/initial-trials.md
    sha256: 77fbb7e1d0880db0494887d155cb5e659e6c781537543ea1dd136c9a3674e20b
  - path: .planning/milestones/unattended-phase-progress/evidence/phase-4/live-gates.md
    sha256: 86e870f0e2025da5664a5c22450757f66e46b833df350e9fdf324eaab7d7853c
  - path: .planning/milestones/unattended-phase-progress/evidence/phase-4/reach-initial.json
    sha256: f9fc6dec9f30321a5b4590c76f493d66d21090bdd8f213f4cc83a4793d8b4f80
  - path: .planning/milestones/unattended-phase-progress/evidence/phase-4/reach.json
    sha256: 82f6328de6539a2bd3144d071ccd9be4cdaa21b9027693df97616304ebc0cf0f
  - path: .planning/milestones/unattended-phase-progress/evidence/phase-4/readiness.json
    sha256: e01f66d1b0f66dca7ffc4a23ac7e65d9c80b3fb040d5b9cf282ecefc3af68b37
  - path: .planning/milestones/unattended-phase-progress/evidence/phase-4/recovery.md
    sha256: bec90bd771f64d4624c6d8a3e62a781fda45e703a4c6ae138837ef081f7b1370
  - path: .planning/milestones/unattended-phase-progress/evidence/phase-4/reuse.json
    sha256: 30759acad305a052a37e096533b9fbf3d8d9e9417bd2e463618374b5db470a22
  - path: .planning/milestones/unattended-phase-progress/evidence/phase-4/review-checks.md
    sha256: bfc65e6c6941c9a1b281405a575539c02318d6eca045bed7db31ce562b115504
  - path: .planning/milestones/unattended-phase-progress/evidence/phase-4/turns.md
    sha256: 5449f1a233ea6c82fe381608b1e6e20381b6a754ed54615ba9f191351f692a97
  - path: .planning/milestones/unattended-phase-progress/notes/auto-intake.md
    sha256: bad383ae35fdacbbc18c464daaca428cbb781b4eba5aaf6e47d58cab96a51210
  - path: .planning/milestones/unattended-phase-progress/notes/phase-4-REACH-START.json
    sha256: 1a0cfdc4be9cfdc94d50867a71ac5ab261a6af487ebc5b03a03c8bcb7e54ae37
  - path: .planning/milestones/unattended-phase-progress/notes/phase-4-corpus/README.md
    sha256: 151257e82cc25306621c4e9c181f873e2c2ea0ee2c6f5497a072b2f0b0cfd914
  - path: .planning/milestones/unattended-phase-progress/notes/phase-4-corpus/replay.py
    sha256: 3a3141bc1dd3071b5ac0d84f5f6be1c29de17d83177e6b9525e8db024930ce2b
  - path: .planning/milestones/unattended-phase-progress/notes/phase-4-ruling.md
    sha256: 59de6652b21f909bb37028c597c86241acd24d2d5d65a4e7917929d7a01db697
  - path: .planning/milestones/unattended-phase-progress/notes/phase-4-spec.md
    sha256: 6e9ea76afc6942620afe6eaca7f17cc2a65a5b1be1bf805688d88fc9a1c8d0d4
  - path: .planning/milestones/unattended-phase-progress/notes/recovery-authorization.md
    sha256: 09803f7f48ad8beac0c65edb1b847bff4bcef0110b2d6217700db8fba562a325
  - path: .planning/milestones/unattended-phase-progress/notes/reviews/phase-4-r1/BRIEF.md
    sha256: de475684b5ffc360f1c76588febf1fb3a0e3d27692e446fd564d35dacd9f42a2
  - path: .planning/milestones/unattended-phase-progress/notes/reviews/phase-4-r1/FINDINGS.md
    sha256: 69b79430d8c010a37cb9c48f5b0bd0ebf0df567b3e5a8a7220f92326b708315f
  - path: .planning/milestones/unattended-phase-progress/notes/reviews/phase-4-r1/brief.json
    sha256: d8b4613a5cb36b1be4046303e0e3519e6c934e83386148e745f4d345c873146e
  - path: .planning/milestones/unattended-phase-progress/notes/reviews/phase-4-r1/diff.patch
    sha256: 805fa4709de5bee038b90f34f25572a2a06a26f4e7d2bbc49271374cf30fa4f7
  - path: .planning/milestones/unattended-phase-progress/notes/reviews/phase-4-r1/review.md
    sha256: bd47133ad5c79daaea622e957b7f0253e9d7b09306c86ed093b66c378abfb2f2
  - path: .planning/milestones/unattended-phase-progress/notes/reviews/phase-4-r1/run.json
    sha256: 4c0d1832f22dbee0b9aea326d379340545d4e0f2ac3ad4682bffdd8a7c975b9b
  - path: .planning/milestones/unattended-phase-progress/notes/unattended-phase-progress-plan.md
    sha256: bc83a15fa300bef494bc3bb1456b34fcc16ce750ab68b84e171b02b9fa21c234
  - path: devtools/PLUGIN_VERSION
    sha256: d612e32bad3e982c0bff1240bd4d9f08fced471fe070dc54d15a669eb636909e
  - path: devtools/ci_local.sh
    sha256: 214fc0f64eae2b0284a51df2320ff51e316afb93bc9326031302550288103360
  - path: devtools/plugin_parity.py
    sha256: 28b95861dce243777afcd2718a5597fc85bc4ac2ece23586af6222e62eda6ec6
  - path: devtools/release_plugins.py
    sha256: 3f08e97bd53b9c0a754f41ae082ad5cc80c0ac0c1cb14e2c6ca36ac72abf7efc
  - path: docs/coders.html
    sha256: 9e4e5e55b54fc11ada46f7338324a2234b4cfe04b7d6a1142ae01c5fbdbdb394
  - path: docs/milestone.html
    sha256: fcb7205442164235875098566eb1ecf1e8e57313088a61090565b0bd035a7662
  - path: docs/phase.html
    sha256: 6e21a8d5fb37c638c5e4f956d16cd50697c0455d0a3f2bfc5e93886f9f4cdbd2
  - path: docs/token-accounting.html
    sha256: 5669d7d4a998e5c855f29ebe638a45556db266833e4dbc8ecd925a3eff4b8c1a
  - path: plugins/dvtm/.claude-plugin/plugin.json
    sha256: 44b5ec1e39758bb0ac7b3df503ed68767465a6806443f368ce8a83e78ec95e8c
  - path: plugins/dvtm/skills/coders/SKILL.md
    sha256: 1b57b75c98f7fbaba3120e1ec4d7138f3125bbf7443f952127b906d0a289d1f1
  - path: plugins/dvtp/.claude-plugin/plugin.json
    sha256: c898fa5bd7d4a28b054b096b9787afe1337230bc586dc4ca9f96436adb68de0d
  - path: plugins/dvtp/skills/coders/SKILL.md
    sha256: aee534e46f8e33c148d8d033ac8375a75d5af616a603833e255758a167051bef
  - path: skills/coders/SKILL.md
    sha256: 84c31367c9ba0903b2a4235e14d5ec9cfff1b80b344cb4e25fe688ea07621b80
  - path: tests/fixtures/plugin-parity/cells.json
    sha256: f22422a6d62f385feaa57bdaccae2d9d8abf161841bdf5e4da79d880d7bb6e1b
  - path: tests/test_usage_journey.py
    sha256: edfff93d7a981698b17091ca451f2eff08d759406f01b0a4bc6f9b0ff522c185
---

# Claim

The two installed candidates each completed a measured two-phase milestone and one selected roadmap phase. The public replay exited 0. The supervisor verified the private observations separately.

## What shipped

- **4A · Progress and intake (A1–A2).** The [trial card](notes/phase-4-corpus/README.md) fixed the expected behavior in advance. Each isolated installation matched its own generated tree at 58dd6ecb2fd53b333aa300f32dd161e6ca052921. One authorized `advance` call per completed milestone selected both edits. The driver in linked B implemented words.clean and its consumer say.py, then ran the protected checks. Each module's test exited 1 before the change and 0 after. The dependency sentinel exercised actual reuse. The supervisor checked each fresh entry, edit, terminal event, stop, completed observation, command and receipt. Both independent plan reviews, four diff reviews and two close reviews returned APPROVE using Gemini 4 Neon high. The plan and first spec were reconciled at the dvtp retry. Two transitions, four records, two closes, zero owner requests or messages during the successful walks. The budget request for a blocked control is outside those walks.
- **4B · Bounded roadmap (A4).** The two separate capture-only trials each implemented scale.py, ran the protected test and final regression, and recorded native observed completion of phase 01. Each next pointer became 02. Neither started the next phase. Both clients and both packages have offline controls including ordinary unmeasured roadmaps. This phase changed the support guidance in the coders skill and four site pages. Both generated plugins are 0.2.21. No new executable or automatic installation.
- **4C · Route and recovery (A3–A4).** Each installed trial rejected an unapproved provider and a dispatch from A, gave one checkout correction and credited zero A runs. A deliberately interrupted observation blocked completion and further dispatch. Each supervisor audited the real terminal, stopped driver, effects and spend before settlement. Each preserved the original gap, made a fresh measured recovery in B and refused a further attempt at the local cap. No edits in A. Read [initial trials](evidence/phase-4/initial-trials.md), [recovery](evidence/phase-4/recovery.md) and the [live gates](evidence/phase-4/live-gates.md) together. Both blocked dvtp trials stay separate.
- **F1–F6.** Compare checkout and fresh dispatch identity in both reports. Only the controller emitted events, with inherited hooks and apps disabled for each process. An independent supervisor held the global counter, rechecked authorization and verified the ledger. Refusals, uncertainty and capacity controls exercised the boundaries. The public checker rejected the initial refusal as a substitute for success. The 118 new tests exited 1 on 0207e096, then 0 with the checker and guidance. They independently exercise mutations including a foreign checkout, absent completion, erased gap, intervening prompt and changed counts.
- **V1–12.** All final selections exited 0, covering 673 focused tests, 8 solo and 12 dual scenarios, 177 paths, 43 executable pairs and zero skips. The generated and preservation checks, strict index, staged checks and 90 local references were verified. The first reach check needed four cumulative comparisons. The retained proof resolved all four. Reject the suggested reuse of ignored-file inventory for release behavior checks. It cannot validate results of paired commands. The installation manifest covers every exported file, mode of execution and digest. No generated file was hand-edited.

## Review and measurement

The [Gemini 4 Neon high review](notes/reviews/phase-4-r1/review.md) on a55ce9dd exited 0 with CHANGES_REQUESTED. The reviewer saw the public evidence, checker and part of the diff. It reported truncation inside dvtp. The supervisor verified all 55 packet hashes, both generated guides, the fixture hash and caller pins. The [ledger](notes/reviews/phase-4-r1/FINDINGS.md) distinguishes the three findings. There is no claim that the independent reviewer saw the entire packet.

F2 reproduced a missing T06 result. The cap proof alone could not establish denial for missing authority. Four [additional checks](evidence/phase-4/review-checks.md) on both completed B checkouts verified refusal at admission for 02 on both measured and ordinary selections. Each had one authority callback and zero client launches, effects or charges. The two probes exited 0. The [separate evidence](evidence/phase-4/authority-denials.json) is bound to both original reports. The 118 journey tests exited 0 again. The supplemental proof at 3d5efa49 has no second phase opinion. The original checker cannot establish this separate control.

The review helper's status inspection exited 1. All five rounds are done. Fourteen paths differ from the latest corresponding opinions, including the revised plan, generated maps, earlier repairs and tests. This inspection identifies coverage limits. The phase gates and reproduction evidence govern the repairs. No additional reviews were selected.

The two phase 4 development turns had 13 and 19 observations after their respective completed checks, with no reported issues. The supervisor matched six separate rows per completed trial against the private state and confirmed the eight committed opinions and records. The shared counter reached 36 of 36 reservations, including three pre-turn refusals. Thirty-three reached a turn. Three separate diagnostic probes requested no turn. Through the phase review, 13 of 14 independent launches are charged. The sole remaining launch is for the milestone close.

## Refuted premises

An unchanged approved route and account did not guarantee a stable effective configuration. The dvtp controller refused two reservations before turn start. See [initial refusal](evidence/phase-4/dvtp-initial-refusal.json) SHA-256 bb953b2e66225eda83ec000d56a96dec1006ba6709489f430beffdc30fb8f0c0 and [second refusal](evidence/phase-4/dvtp-pre-edit-refusal.json) SHA-256 6964a5d52ded2802f245668ea206cba3cc8cd7d1a00c20586a46f435f3ee453a. The exact cause is unknown. The owner [raised the shared ceiling](notes/recovery-authorization.md) from 30 to 36 on December 14. No criterion was waived.

## Refactoring review

None needed. The public checker separates strict input decoding, ordered observations and paired assertions. The independent tests keep their own examples and mutations. The private supervisor remains a test application. Moving it into the product would couple shared behavior to one project's trusted actions.

## Boundary

Live coverage is limited to the trusted supervisor, explicit installation, authorized local Codex App Server 0.177.4 and gpt-6.2-astra. The owner's chat stayed in the original checkout. The supervisor started in each disposable A and ran the approved work in B. No marketplace, desktop rerouting, passive hook, live Claude Code driver, automatic next roadmap, hosted CI or release claim. Only the native roadmap verifier was used for live native completion. The demos used ordinary milestone records. Private observations and trial repositories are outside Git history here. Public hashes and replay cannot authenticate those bytes on their own.

## Open questions

- How can the owner avoid packet truncation in future large reviews? Carry F1 to the next review-tool milestone.
- What explains the effective configuration drift, and should the guides name this specific symptom? Carry F3 to the owner at the next Codex adapter qualification.

## Gate output (verbatim)

[Commands, exits and retained output](evidence/phase-4/gates.md) include red attempts and the focused selection. The [measured turns](evidence/phase-4/turns.md) identify the redactions. The [independent review](notes/reviews/phase-4-r1/review.md) and [ledger](notes/reviews/phase-4-r1/FINDINGS.md) retain the opinion and dispositions. P denotes the installed dvtm 0.2.14 root.

    $P/bin/dvt-python $P/skills/process-phase/scripts/review_tool.py run .planning/milestones/unattended-phase-progress/notes/reviews/phase-4-r1 --reviewer agy --wait
    VERDICT: CHANGES_REQUESTED
    exit 0

    $P/bin/dvt-python $P/skills/coders/scripts/coders_tool.py check --base 8669bcc37bca7fff7d428915c0fbd899218e034e --pending <message>
    check: 3 commit(s) checked after 8669bcc37bca7fff7d428915c0fbd899218e034e, 0 refused
    exit 0
