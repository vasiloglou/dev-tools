---
milestone: agent-context-selection
station: phase-1
skill: "n/a -- repository development under dvtm:process-phase"
scope: phase-1
date: 2026-12-11
gates:
  - command: "ontology_admission.py --root . start --kind phase --target agent-context-selection/phase-01"
    exit: 0
  - command: "install.py --phase-readiness --root . --target origin/main"
    exit: 0
  - command: "reach_gate.py begin --target origin/main --state .planning/milestones/agent-context-selection/notes/phase-1/reach-start.json"
    exit: 0
  - command: "usage_capture.py arm --repo . --journal <private> --milestone agent-context-selection --phase phase-1"
    exit: 0
  - command: "usage_capture.py check --repo . --journal <private> --milestone agent-context-selection --phase phase-1 --harness codex --session <private> --completed <private>"
    exit: 1
  - command: "usage_capture.py check --repo . --journal <private> --milestone agent-context-selection --phase phase-1 --harness codex --session <private> --completed <private>"
    exit: 1
  - command: "usage_capture.py check --repo . --journal <private> --milestone agent-context-selection --phase phase-1 --harness codex --session <private> --runs"
    exit: 0
  - command: "usage_capture.py check --repo . --journal <private> --milestone agent-context-selection --phase phase-1 --harness codex --session <private>"
    exit: 0
  - command: "usage_capture.py check --repo . --journal <private> --milestone agent-context-selection --phase phase-1 --harness codex --session <private> --completed <private>"
    exit: 0
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_agent_context.py -q"
    exit: 0
    output: "75 passed in 0.39s"
  - command: "uv run --no-project --python 3.11 python devtools/build_plugins.py --check"
    exit: 0
  - command: "uv run --no-project --python 3.11 python plugins/dvtm/skills/components/scripts/components_index.py --check --strict"
    exit: 0
  - command: "uv run --no-project --python 3.11 python plugins/dvtm/skills/components/scripts/components_index.py changed --base origin/main"
    exit: 0
  - command: "uv run --no-project --python 3.11 python skills/commit-checks/scripts/check.py --staged"
    exit: 0
  - command: "reach_gate.py phase --target origin/main --state .planning/milestones/agent-context-selection/notes/phase-1/reach-start.json --output .planning/milestones/agent-context-selection/notes/phase-1/reach-report.json --summary"
    exit: 0
  - command: "review_tool.py status .planning/milestones/agent-context-selection/notes/reviews/phase-1-r5"
    exit: 0
  - command: "coders_tool.py check --base e8a4932409eeb6e0971d8014c8cceaa118018bbf --pending <message>"
    exit: 0
slow_cadence:
  command: "uv run --no-project --python 3.11 --with pytest python -m pytest tests -q"
  trigger: "Main CI at milestone close or explicit owner request"
  reason: "Direct and impacted controls selected for this phase. No historical replay."
evidence:
  - path: .devtools/components/decisions/eaf563b8666d440e9dcd77383f563bbd.json
    sha256: 4a79aad5813b3ebb202b8dd3bdc52c9f25570057f7d05682abc3e42e4fbaf3bb
  - path: .devtools/components/receipts/21580962de7a48a8bc52fe393fa64196.json
    sha256: 7b4d632acabbdf19b9620a24cb613ff58541c1d7317359d9aa784139b7dfc647
  - path: .devtools/components/receipts/3c693eacf18240c58730fce97da2fe20.json
    sha256: c95b42d4d37c9288f232f44bf80cd5507923c7f6ed6ea0c89d85a95445766859
  - path: .devtools/components/receipts/42b8274350564108b26ccc00983cad29.json
    sha256: ef3de62cc9efb354e8995bea104d9009bd0e0228abddc3b6f00f5ceb3ba51143
  - path: .devtools/components/receipts/6d391101393d4d95baec4a09c0d042ff.json
    sha256: c49cb5b69dd0f28cf7532f1d887bbd986cb8f526221197886f59e09515ea842e
  - path: .devtools/components/receipts/7e5db1688d4a4f5a9e576b5b3771b143.json
    sha256: 22329a2704f76b929ee91beddb1c1aeabea8817a7795b4a1f93dbdd38c527aca
  - path: .devtools/components/receipts/f5faa5cf15384dad87df513bec3c4183.json
    sha256: 3c4409b3277808e5959e81463c4e338741b402de4e961c19fa5ed718268fe8be
  - path: .planning/milestones/agent-context-selection/notes/auto-intake.md
    sha256: 2f91e6feb1e9ba1b590bd492a95bf99c879ef6f07a2cb94bb5d9d6fd89e92a71
  - path: .planning/milestones/agent-context-selection/notes/phase-1-gate.md
    sha256: 15210afc81969015ac393e985dccef435f5e7cc042feccc37cb01eb26feb7818
  - path: .planning/milestones/agent-context-selection/notes/phase-1-spec.md
    sha256: a7ac2369361f2d14cfb0d9e7ba9c19e8885bedd6a792eba98529219f89fab6f6
  - path: .planning/milestones/agent-context-selection/notes/phase-1/admission.json
    sha256: bbf7e55b4a03d7ebdb16323caf349f728e4da76a6dd4e5ccf9aa93e449f967ad
  - path: .planning/milestones/agent-context-selection/notes/phase-1/capture.md
    sha256: 7bb039aaf4128fff13a70ca8140abb04c16152bc70adcb1155859630375575b6
  - path: .planning/milestones/agent-context-selection/notes/phase-1/reach-report.json
    sha256: 33b4d9f486a80c2baa81ccacfea40aa7d46a7c93fcec94f317fa5522c08b5f95
  - path: .planning/milestones/agent-context-selection/notes/phase-1/reach-start.json
    sha256: 516efa1c043e9e472884e70f6bfbceb67e0afe9c4faf715df6b887d4c83061e5
  - path: .planning/milestones/agent-context-selection/notes/phase-1/readiness.json
    sha256: 69b2bbcb1a14c62d629a96fff4120c839d9a434d56f784bedfd47a9f3eecc7e2
  - path: .planning/milestones/agent-context-selection/notes/reviews/phase-1-r1/BRIEF.md
    sha256: 16d0d614709a432ce31168e5b33cec725729bd92f894865e5e1e9df7e6c4b27b
  - path: .planning/milestones/agent-context-selection/notes/reviews/phase-1-r1/FINDINGS.md
    sha256: 6a422e10c8ea86d2785173c45555c5992f788837db959c57783c57b62fd0de99
  - path: .planning/milestones/agent-context-selection/notes/reviews/phase-1-r1/brief.json
    sha256: 9dac9faff82257a18d1ae6dc220025acf59da8c695f0eb564819e96bb8d8d1bc
  - path: .planning/milestones/agent-context-selection/notes/reviews/phase-1-r1/diff.patch
    sha256: 8e5017b6c2850d804201c84157093136cf0b68fadcdc486ca8aec902f010e0b0
  - path: .planning/milestones/agent-context-selection/notes/reviews/phase-1-r1/run.json
    sha256: 5fa7511cf36c9e54ed42a14408a28e0582ad7a8e32f0e20f19b16edacb419bc7
  - path: .planning/milestones/agent-context-selection/notes/reviews/phase-1-r2/BRIEF.md
    sha256: 211f59d36aa9facc541cf70fc7bc47eee0db8432aa4daefa69579affc69859bd
  - path: .planning/milestones/agent-context-selection/notes/reviews/phase-1-r2/FINDINGS.md
    sha256: aee02fb5c9d77acfd630c96c677a138230255a25565405b1963d62f5b587d279
  - path: .planning/milestones/agent-context-selection/notes/reviews/phase-1-r2/brief.json
    sha256: b7b8f8b55fd6b4e11c5447db2f3d5e682165ddaa2d50280a2a6d799ec168ac09
  - path: .planning/milestones/agent-context-selection/notes/reviews/phase-1-r2/diff.patch
    sha256: 8e5017b6c2850d804201c84157093136cf0b68fadcdc486ca8aec902f010e0b0
  - path: .planning/milestones/agent-context-selection/notes/reviews/phase-1-r2/run.json
    sha256: 1704c967e65107a6e869375a3967c1745f15b75e965dfd23779af7bac077e3b1
  - path: .planning/milestones/agent-context-selection/notes/reviews/phase-1-r3/BRIEF.md
    sha256: 73f61128a91823a318d8e409a88c79336e598a23a2404b7411547899650f8029
  - path: .planning/milestones/agent-context-selection/notes/reviews/phase-1-r3/FINDINGS.md
    sha256: 46ad62d41703ea142bfdc4d3f828f539658c46d8f5f6efc19b945e70c37bf0f3
  - path: .planning/milestones/agent-context-selection/notes/reviews/phase-1-r3/brief.json
    sha256: 9e362218329f5c7be8552bd96ebe8ba1329414aea18b937c4faa673b21fae970
  - path: .planning/milestones/agent-context-selection/notes/reviews/phase-1-r3/diff.patch
    sha256: 8e5017b6c2850d804201c84157093136cf0b68fadcdc486ca8aec902f010e0b0
  - path: .planning/milestones/agent-context-selection/notes/reviews/phase-1-r3/review.md
    sha256: 465ec919b3eea1df2552401d72d36f39cc568b84b1920f301be70d9d7f1e9bc1
  - path: .planning/milestones/agent-context-selection/notes/reviews/phase-1-r3/run.json
    sha256: e0cd6bb0457782bde2b4da5859572ae616852659a91989722e1723117742ef8c
  - path: .planning/milestones/agent-context-selection/notes/reviews/phase-1-r4/BRIEF.md
    sha256: 7db9f0893b0c05a0c85debcacf5ff2d1188ccbbc89ca13ea2b43245f4ad95671
  - path: .planning/milestones/agent-context-selection/notes/reviews/phase-1-r4/FINDINGS.md
    sha256: f5cef1c602e8879109e05ae34e833e9544ff3670da02eed272807e92ccc78b72
  - path: .planning/milestones/agent-context-selection/notes/reviews/phase-1-r4/brief.json
    sha256: ce5d40173e653da9fb71f7d9b8b5cca1861e34a20550bf583dc63861265bbda3
  - path: .planning/milestones/agent-context-selection/notes/reviews/phase-1-r4/diff.patch
    sha256: 8e5017b6c2850d804201c84157093136cf0b68fadcdc486ca8aec902f010e0b0
  - path: .planning/milestones/agent-context-selection/notes/reviews/phase-1-r4/run.json
    sha256: 23e4fd2294444d41413eecb13fb73ce1aa9e3008cc8da89de477aceef74b6b61
  - path: .planning/milestones/agent-context-selection/notes/reviews/phase-1-r5/BRIEF.md
    sha256: 5bd3e26617741630e0a1f4dc041374c572e393d84715a6dd867549aa652870e8
  - path: .planning/milestones/agent-context-selection/notes/reviews/phase-1-r5/FINDINGS.md
    sha256: cbda01078636d9fdbe07ea02bcdd7d2aa2c6d46e9b4b36d9bfa90e4b5293a47c
  - path: .planning/milestones/agent-context-selection/notes/reviews/phase-1-r5/brief.json
    sha256: 7d157909af78925f1ed415aeb1ed00882fe438cacd209befe4bcbcc17da4c2f1
  - path: .planning/milestones/agent-context-selection/notes/reviews/phase-1-r5/diff.patch
    sha256: 8e5017b6c2850d804201c84157093136cf0b68fadcdc486ca8aec902f010e0b0
  - path: .planning/milestones/agent-context-selection/notes/reviews/phase-1-r5/review.md
    sha256: d77913393cfc8c03d16efedb7afe6e113fc2230826ff6641c168b115100735c2
  - path: .planning/milestones/agent-context-selection/notes/reviews/phase-1-r5/run.json
    sha256: f207ee6d90d1b574ca442b0afc06fc14092311aef52a84a32a841bafe69fa2e3
  - path: tests/fixtures/agent_context/README.md
    sha256: aa80f5fba019300b6e917241197d066c13fe07151676d4df176840307e864059
  - path: tests/fixtures/agent_context/interface/evidence/approval.txt
    sha256: 08c1ab66c136eaf685665d78a973b2ffb8f40b428d395a9f1493e555f7442990
  - path: tests/fixtures/agent_context/interface/evidence/cache-finding.txt
    sha256: d97c1ba1a6436e77a53754214bb4e7b30a4521cad9b8a3a9d29df35a051c0cfe
  - path: tests/fixtures/agent_context/interface/evidence/decode-claim.txt
    sha256: c55003b283b16df6af3a1fd0f3047c71960b1f5cca8fbfbe85d7e9a566cceebe
  - path: tests/fixtures/agent_context/interface/evidence/decode-gate.txt
    sha256: bc6f9f577fdfc26320a0458028371d5dfdbe3fc112a134f87494a4d07a033e7e
  - path: tests/fixtures/agent_context/interface/evidence/goal.txt
    sha256: 1d64a6fe6b5a30de63f83e57693aecf45af6ff866108c2d9733c89c6ac102934
  - path: tests/fixtures/agent_context/interface/evidence/legacy-failure.txt
    sha256: 4395dcff61e074f4ffc2c20e3f99ba79262aeb851b26c220c4f8cf301283a0c3
  - path: tests/fixtures/agent_context/interface/evidence/replay-finished.txt
    sha256: ae6dcd4226e6e03baa25ba3fffc9e8a6a950093f0aa988b62a170bec5df200f7
  - path: tests/fixtures/agent_context/interface/evidence/replay-started.txt
    sha256: c77732f0f9d19a37fd689688de2df38359abc1f39972ab8758bbf25ea9189378
  - path: tests/fixtures/agent_context/interface/evidence/resume.txt
    sha256: 16348412acc91be9991f912c9a946ab6e550005df21189ebcfca46346ba703ff
  - path: tests/fixtures/agent_context/interface/evidence/retry-failure.txt
    sha256: 40aa3d8e6bc2b476d2a413cf04fff11571b63f5c82738bb9c4710bbb09bfbbe4
  - path: tests/fixtures/agent_context/interface/evidence/schema-v1.txt
    sha256: 0a8da8a5379d3fd33a8ffb335960b8eb9c0d92d1594aff9b6872bd24a2da164b
  - path: tests/fixtures/agent_context/interface/evidence/schema-v2.txt
    sha256: 65a2ba05f4d0bd8d1caee828dc6dcc2ea881d867bdd6f8945ca3524d533e3b9e
  - path: tests/fixtures/agent_context/interface/evidence/worker-v3.txt
    sha256: 237916445024e680e17f80aa81c55a83ce90017e6da2ba9aaf0db915ae76d05b
  - path: tests/fixtures/agent_context/interface/full.json
    sha256: 6572a224c33582bfc397b0bfcf6d62ce7a521e77cae9fe8669c02aaf535e716a
  - path: tests/fixtures/agent_context/interface/selected.json
    sha256: 94a3430d582f3bfc1428562a45605ffd614da2731cc1e8f489c9110dac2d9eb4
  - path: tests/fixtures/agent_context/interface/source.json
    sha256: d1b0f6c747f21e4c28b44bfea0ce7b71fd4fc402ce6f9827fbd6bb28f132e8b9
  - path: tests/fixtures/agent_context/progress/evidence/approval.txt
    sha256: dea451be75b7e2b176a441e53b87041a4af64915697741f385407cb962c36640
  - path: tests/fixtures/agent_context/progress/evidence/credit-checkpoint.txt
    sha256: 445545119cb583c64967691d8ab4aa42426840844db22340a937380c7ac0edb0
  - path: tests/fixtures/agent_context/progress/evidence/credit-r3.txt
    sha256: b3d8f59d032755a0b45c244df461fd0122448a7123da1816f1f31632db64d448
  - path: tests/fixtures/agent_context/progress/evidence/goal.txt
    sha256: 6db6d3b6376afe9f54093e857eb6d92fb39961118504dbe4218d2f61a13835e3
  - path: tests/fixtures/agent_context/progress/evidence/invoice-health.txt
    sha256: 5071e041596df1f097a00390ca93903c9ca8629ff88dc98a5ece010b6d0d790c
  - path: tests/fixtures/agent_context/progress/evidence/invoice-r1.txt
    sha256: 348746c798dcd729e65ed164bf97a43622df99800279df15dce3b80df1c35037
  - path: tests/fixtures/agent_context/progress/evidence/invoice-unattributed.txt
    sha256: 0b0237311c53c3f02d184a24a7f0535c8d16501e49924283d5325ec5ae1e8564
  - path: tests/fixtures/agent_context/progress/evidence/reconcile.txt
    sha256: ba48cd78d5b42d8acc7625f823cac475efbc0ed0f246b4dc308346990ca6d0d0
  - path: tests/fixtures/agent_context/progress/evidence/replay-checkpoint.txt
    sha256: 4971743f35502d539e31130e405b4c7d1b295c5e1836a1ffa51e55a1acda145a
  - path: tests/fixtures/agent_context/progress/evidence/replay-job.txt
    sha256: 792a18a6be813d58f56b5eae14fc5aa49116268f3b62e3ed67ef8753e49d48cc
  - path: tests/fixtures/agent_context/progress/evidence/replay-queued.txt
    sha256: 204a7e81eecacedbcc9aef20e92316944caf75415f52c0ef45da701cd8344dc9
  - path: tests/fixtures/agent_context/progress/evidence/replay-running.txt
    sha256: 87e6c0e98de77860006abd506d83d94204322691f4e3e659102a99d2c842fd2b
  - path: tests/fixtures/agent_context/progress/evidence/resume.txt
    sha256: 05775213487d0dea62a60e07840e7cb8ef3698c1c14377c683377474ea20ea42
  - path: tests/fixtures/agent_context/progress/full.json
    sha256: 8e76d3b11fd781abfbce2daf399fc6488a34d5676b46d041c733110838e32713
  - path: tests/fixtures/agent_context/progress/selected.json
    sha256: 8681512f13048ee36830197f1d10495f132d6376681239cbe2d1da480c43c285
  - path: tests/fixtures/agent_context/progress/source.json
    sha256: 60fca1d840719f647356c4a467c2ff0da94f657823bcb3f9aa47265d3549cc0a
  - path: tests/test_agent_context.py
    sha256: beb0ad7797e9c4d0080ed05e7abf1a1b3705c29ea59b29b5000fcebf5d4bf765
---

# C1 · A loss detector for hand-offs

## What shipped

Two synthetic histories each contain thirteen evidence objects. Progress omits two superseded statuses and interface omits one. All 23 mandatory entries remain visible, including the earlier revision, and all 26 references remain checked. The scorer binds the independent mandatory lists, current maps and canonical source hashes outside worker input. The loader checks JSON and file boundaries. The result is 421 test lines versus 250–380 estimated and 170 fixture lines versus 150–300. The extra test lines cover filesystem controls and restoration. No product lines changed.

## Criteria and review

The focused suite exercised both clean views, restoration, each omission, each stale substitution and each missing reference and backing object. It also covered edited and rehashed rulings, invalid predecessors, cross-scope links, wrong bytes, path and shape refusals, and combined diagnostic order. The initial missing-scorer assertion exited 1 (1 failed in 0.10s). A disposable variant losing the missing-goal check exited 1 (1 failed in 0.08s). The completed driver reported 75 passed in 0.90s. The independent local replay is below.

The first two Gemini CLI attempts exited 1. The third attempt had no input packet despite CLI exit 0 and the fourth rejected its stream envelope with exit 1. None provided review evidence. Antigravity CLI phase-1-r5 exited 0 with APPROVE. The adapter checked exact inputs twice, CLI model, no tool steps and the end marker. The reviewer checked identity and revision constraints, negative controls, order and matching evidence references by reading. It could not run code or recompute digests. The release status check exited 0 on this round.

## Refactoring review

None needed. Loader, pure scoring and data-driven assertions have distinct inputs. The key stays independent of any selector. Combining these with product code would compromise the independent check. The reviewer also found no structural refactor necessary.

## Boundary

One reviewer is one reviewer. No live trial, routing, production selection, site behavior, owner authority or workflow gate changed. Private capture counts apply only to the observed implementation turn. Two rejected launches made no edits. Staging and reachability found no search findings or missing obligations. No prior historical suite claim is inherited.

## Open questions

C2 must require both predecessor and successor to be informational. Exercise ambiguous successors and mixed path spellings in pilot coverage. The C3 budget and external route remain pending.

## Gate output (verbatim)

    WARN `--no-project` was provided, but no project was found
    ........................................................................ [ 96%]
    ...                                                                      [100%]
    75 passed in 0.39s

    check: 1 commit(s) checked after e8a4932409eeb6e0971d8014c8cceaa118018bbf, 0 refused

    {"hook": {"state": "managed", "detail": "active", "fix": ""}, "checks": {"index": {"configured": true, "installed": true}, "project_rules": {"configured": false, "installed": true}}, "reachability": {"state": "enabled", "source": "fa7dc5308443bc88264c4c340465f0d3b8dc01c7", "detail": "reachability: enabled in fa7dc5308443bc88264c4c340465f0d3b8dc01c7"}}

    {"action": "start", "id": "956248a78940571d2fb81d6732e59264ae0e067d202d947bd81a81113fe3dbff", "kind": "phase", "receipt_sha256": "3da2a1bc44bb311d3cbd6606a8a1816d758080eb09626fcbaca9d625b904e15e", "status": "admitted", "target": "agent-context-selection/phase-01"}

The released dvtm 0.1.91 scripts use bin/dvt-python. See the cited reach report for local and cumulative results. Private identifiers are redacted. Capture gaps are separate from the completed driver observation.
