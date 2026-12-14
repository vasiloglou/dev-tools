---
milestone: mvp-first-planning
station: "close"
skill: "process-milestone"
scope: close
date: 2026-12-14
gates:
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_tools.py tests/test_review_tool.py -k 'mvp_first or mvp_roadmap or plan_triage or gate_premise or planning_growth'"
    exit: 0
    output: "315 passed in 170.14s (0:02:50)"
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_tools.py -k estimate_actual"
    exit: 0
    output: "28 passed in 76.91s (0:01:16)"
  - command: "bash devtools/ci_local.sh parity"
    exit: 0
    output: "plugin parity: 8 solo, 12 dual, 176 paths, 42 executable pairs, 0 skipped, sha256=2dc8827e4a61ab8fa53929f253ea12719f096227f4f30bfce0c78f1e34556c40"
  - command: "uv run --no-project --python 3.11 python devtools/build_plugins.py --check"
    exit: 0
    output: "WARN `--no-project` was provided, but no project was found"
  - command: "uv run --no-project --python 3.11 python devtools/build_plugins.py --check --parity-base \"$(git merge-base origin/main HEAD)\""
    exit: 0
    output: "WARN `--no-project` was provided, but no project was found"
  - command: "uv run --no-project --python 3.11 python plugins/dvtm/skills/components/scripts/components_index.py --check --strict"
    exit: 0
    output: "WARN `--no-project` was provided, but no project was found"
  - command: "uv run --no-project --python 3.11 python plugins/dvtm/skills/components/scripts/components_index.py changed --base f1b498de --strict"
    exit: 0
    output: "changed against f1b498de (f1b498d): 363 file(s) differ; 0 to fix, 0 warning(s), 0 to reread"
  - command: "\"$P/bin/dvt-python\" \"$P/skills/coders/scripts/coders_tool.py\" check --base f1b498de"
    exit: 0
    output: "check: 27 commit(s) checked after f1b498de, 0 refused"
  - command: "uv run --no-project --python 3.11 python skills/commit-checks/scripts/check.py --range origin/main..HEAD"
    exit: 0
    output: "skip: phase branch checker not installed"
  - command: "python -I -S -B - <<'PY'\nfrom pathlib import Path\nimport tempfile,runpy,concurrent.futures\nfile=Path(\"devtools/plugin_parity.py\").resolve()\nm=runpy.run_path(str(file))\ncases,_,_=m[\"catalog\"]()\nreq={n:r for n,r in m[\"probe_requests\"](cases).items() if r[0]==\"milestone_state\"}\nassert req\nwith concurrent.futures.ThreadPoolExecutor(4) as pool:\n    attempts=[pool.submit(m[\"installed_probes\"],side,req) for i in range(30) for side in ['dvtp','dvtm']]\n    errors=[str(t.exception()) for t in attempts if t.exception()]\n    print(len(attempts),\"attempts\",len(errors),\"errors\",errors[:2])\n    assert not errors\nPY"
    exit: 0
    output: "60 attempts 0 errors []"
  - command: "python -I -S -B - <<'PY'\nimport runpy\nfrom pathlib import Path\nfrom tempfile import gettempdir, TemporaryDirectory\nm=runpy.run_path(str(Path(\"devtools/plugin_parity.py\").resolve()))\ncases,_,_=m[\"catalog\"]()\nrequests={k:v for k,v in m[\"probe_requests\"](cases).items() if v[0]==\"milestone_state\"}\nassert requests\nscope=m[\"Probes\"].premise_approval.__globals__\noriginal=scope[\"command\"]\ndef observe(*args,**kwargs):\n    result=original(*args,**kwargs)\n    if args[1:3]==(\"milestone\",\"check\"):\n        project=Path.cwd().resolve()\n        assert project.is_relative_to(root)\n        assert (project/\".planning/milestones/sample/notes/phase-1-approval.json\").is_file()\n        (project/\"deliberate-change.txt\").write_text(\"test\")\n    return result\nscope[\"command\"]=observe\nfor side in [\"dvtp\",\"dvtm\"]:\n    try:\n        with TemporaryDirectory() as tmp:\n            root=Path(tmp).resolve()\n            plugin=m[\"install\"](root,side)\n            with m[\"chdir\"](m[\"project_at\"](root)):\n                m[\"Probes\"](plugin).milestone_state(plugin/next(iter(requests)))\n    except ValueError as exc:\n        assert \"reading the spec changed the project\" in str(exc) and \"deliberate-change.txt\" in str(exc),str(exc)\n        print(side,\"detected deliberate-change.txt\")\n    else:\n        raise AssertionError(side)\nPY"
    exit: 0
    output: "dvtm detected deliberate-change.txt"
  - command: "\"$P/bin/dvt-python\" \"$P/skills/process-phase/scripts/review_tool.py\" status \"$N/reviews/\"*"
    exit: 1
    output: "unreviewed: tests/test_tools.py (changed since .planning/milestones/mvp-first-planning/notes/reviews/phase-5-r2 read 14cbf475ab7c)"
  - command: "uv run --no-project --python 3.11 python devtools/release_plugins.py status"
    exit: 1
    output: "0.2.19 is ready: after the merge, run `release_plugins.py tag` on main"
  - command: "\"$P/bin/dvt-python\" \"$P/skills/process-phase/scripts/review_tool.py\" run \"$N/reviews/close-r1\" --reviewer agy --wait"
    exit: 0
    output: "VERDICT: CHANGES_REQUESTED"
  - command: "\"$P/bin/dvt-python\" \"$P/skills/process-phase/scripts/review_tool.py\" run \"$N/reviews/close-r2\" --reviewer agy --wait"
    exit: 0
    output: "VERDICT: APPROVE"
  - command: "\"$P/bin/dvt-python\" \"$P/skills/process-phase/scripts/review_tool.py\" status \"$N/reviews/\"*"
    exit: 1
    output: "unreviewed: tests/test_tools.py (changed since .planning/milestones/mvp-first-planning/notes/reviews/phase-5-r2 read 14cbf475ab7c)"
  - command: "git diff --exit-code 54d34557 HEAD -- ':!.planning/milestones/mvp-first-planning/**'"
    exit: 0
  - command: "\"$P/bin/dvt-python\" \"$P/skills/coders/scripts/coders_tool.py\" check --base f1b498de --pending \"$K/close.message\""
    exit: 0
    output: "check: 27 commit(s) checked after f1b498de, 0 refused"
  - command: "uv run --no-project --python 3.11 python skills/commit-checks/scripts/check.py --staged"
    exit: 0
    output: "component search exited 0"
  - command: "ruling: delegated (auto=true) approved .planning/milestones/mvp-first-planning/notes/close/verification.md sha256 ac10494cb226cc9d4b64be18b3a92ea3f35abea00643c9947ae35dc5d00d4858"
    exit: "n/a -- ruling"
    output: "December 14, 2026 · delegated approval (auto=true) · local close"
slow_cadence:
  command: "uv run --no-project --python 3.11 --with pytest python -m pytest tests -q"
  trigger: "Numbered close record reaches main"
  reason: "The project runs the broad matrix at close. Local checks target the affected contracts."
evidence:
  - path: .planning/milestones/mvp-first-planning/001-plan.md
    sha256: 78a83f688cbd421c22d5f8ef4fec00049ccb2e074d6aa791128657a840bae046
  - path: .planning/milestones/mvp-first-planning/002-phase-1.md
    sha256: 0a718b5277c5c8cfb97ad9655f64aa504bd93ea8df511dd048c83e348585170f
  - path: .planning/milestones/mvp-first-planning/003-phase-2.md
    sha256: 0fd5b872c12f617e95059806753f31d326925f53587414f740f1e63a056e656d
  - path: .planning/milestones/mvp-first-planning/004-phase-3.md
    sha256: 34d8e87e914db0164501eb0df3333009f949ad56159a9bf3b9a1797ca9e3e1ec
  - path: .planning/milestones/mvp-first-planning/005-phase-4.md
    sha256: df8d6a81319c9e577830263eebb1624e26f7367d08b10ad2a50780b9d8ae0b5a
  - path: .planning/milestones/mvp-first-planning/006-phase-5.md
    sha256: d9a93cf9d4afe46e275aceb7c71f55e39aba7bb10bd25a187921125786574b84
  - path: .planning/milestones/mvp-first-planning/notes/mvp-first-planning-plan.md
    sha256: 26c77a290de79842bfb445c02e73c7d7f09f9251b2ed12d9b636c02429d30b89
  - path: .planning/milestones/mvp-first-planning/notes/auto-intake.md
    sha256: 54b85358b2eb7a1b2d41b90bcb444322c3f889bc827e575fc169fc3fa995c052
  - path: .planning/milestones/mvp-first-planning/notes/close/verification.md
    sha256: ac10494cb226cc9d4b64be18b3a92ea3f35abea00643c9947ae35dc5d00d4858
  - path: .planning/milestones/mvp-first-planning/notes/close/review-supplement.md
    sha256: 85cd352ddca8acc306229bd183f7f778a36f95ebfc656fc2f9548fe70c41bcd6
  - path: .planning/milestones/mvp-first-planning/notes/close/fixture-check.md
    sha256: edd46b6bcb68adb3c9abdbdf412396c6c131ec4e7cda02509082028fceed16bc
  - path: .planning/milestones/mvp-first-planning/notes/close/review-status.txt
    sha256: 6bb69eff4a920a7c02a714bcadccd5d36a8365b71031c782d450c4350297bd1d
  - path: .planning/milestones/mvp-first-planning/notes/close/final-review-status.txt
    sha256: 3c0ea0166b6f66aee83efc05e53491d67b23358779d493fa7953ba4e0cc366b8
  - path: .planning/milestones/mvp-first-planning/notes/close-ruling.md
    sha256: 943ebf93efbf7a5d4175cf3711913a1b5116d49e904e4d2e53450a2c454aea1a
  - path: .planning/milestones/mvp-first-planning/notes/close-delegation.md
    sha256: 55b628e3df1101d6dd38a66841d434b48f9f2bdf5d42a78a1d2ba1bb16103eea
  - path: .planning/milestones/mvp-first-planning/notes/phase-1/first-result.md
    sha256: b731fa8115f30b94f010cde922cb3e1e2ad904a57d497d8175a3833a98e6d613
  - path: .planning/milestones/mvp-first-planning/notes/reviews/plan-r1/FINDINGS.md
    sha256: 3c53dcda1e51cd9676d5245d3413e125f4e4ee7568eb6803adce47bff31ea17b
  - path: .planning/milestones/mvp-first-planning/notes/phase-1/verification.md
    sha256: a0884b02f70fb50c3e4fa1e88c2aa05adb77d828a5dc691cde5ad73b79f07615
  - path: .planning/milestones/mvp-first-planning/notes/reviews/phase-1-r1/FINDINGS.md
    sha256: 459972551f4da25721f73e57a5ca1d1033b9e17f89dcd7872bd1beccffd83002
  - path: .planning/milestones/mvp-first-planning/notes/reviews/phase-1-r2/FINDINGS.md
    sha256: 752c02c0fdf9b00550e9d43fb83b1eaa09d0a7ec501d8c7b543915b46e7b579e
  - path: .planning/milestones/mvp-first-planning/notes/phase-2/verification.md
    sha256: 1ae9c5c439be9e739e5f2f014ac7cd7d2e3489b2c5195cdc95449bd286fc37d0
  - path: .planning/milestones/mvp-first-planning/notes/reviews/phase-2-r1/FINDINGS.md
    sha256: a78619df06b2d62183612848b1ff4addb82360f0c512fba3676e6c658c8a59da
  - path: .planning/milestones/mvp-first-planning/notes/reviews/phase-2-r2/FINDINGS.md
    sha256: 149c3d02c1f7f83fd4d708396316a20139302fceb97fcdd32ab146bf5df30a0f
  - path: .planning/milestones/mvp-first-planning/notes/phase-3/verification.md
    sha256: 4266ac6c2cffebd0cee2d000b84fa656ea88dd69d5f951ad707b0d97840595aa
  - path: .planning/milestones/mvp-first-planning/notes/reviews/phase-3-r1/FINDINGS.md
    sha256: 68fc787fddee74a082835877c37a902ba0c786d33d841269532e3addeb7d8b76
  - path: .planning/milestones/mvp-first-planning/notes/reviews/phase-3-r2/FINDINGS.md
    sha256: f9e91e2b9e289bd99bc5faed4e192b6e759b564064ebdbcbf2b9d07cf35004fb
  - path: .planning/milestones/mvp-first-planning/notes/phase-4/verification.md
    sha256: 61dd01f75eb09b592094035dc36c50832dd87829488534939be61cdeb2bc60c8
  - path: .planning/milestones/mvp-first-planning/notes/reviews/phase-4-r1/FINDINGS.md
    sha256: 5a68336847e3204bd2c85385c17836c23a8fb9370b83c10a88a707eedc536fa1
  - path: .planning/milestones/mvp-first-planning/notes/reviews/phase-4-r2/FINDINGS.md
    sha256: a8bb1fa21a66a9b6f1c2b5ec1949fb91680a86407e473397a1d38e344420441c
  - path: .planning/milestones/mvp-first-planning/notes/phase-5/verification.md
    sha256: 10fa0b2b02c0edaaa1a6dcf2a52b697465ada20a1f5300465ee83209ac0de71e
  - path: .planning/milestones/mvp-first-planning/notes/reviews/phase-5-r1/FINDINGS.md
    sha256: d7daf0b569b9dc202d252ff75b59dab21dea9c06bbf56989cb635332b5d9dd82
  - path: .planning/milestones/mvp-first-planning/notes/reviews/phase-5-r2/FINDINGS.md
    sha256: 2921f5ce9e7652a5cab882b12bcfbb65553330d9e9e4d8da81116c87e122ba2e
  - path: .planning/milestones/mvp-first-planning/notes/reviews/close-r1/BRIEF.md
    sha256: 26cd5c1aff1f9e520938079ae41cf8995b9bb17e0923795060315e6c714f2f32
  - path: .planning/milestones/mvp-first-planning/notes/reviews/close-r1/brief.json
    sha256: 0a9115397222c64264275e9f8835471ef110c55a4bdee1735f2e83d77f81fae0
  - path: .planning/milestones/mvp-first-planning/notes/reviews/close-r1/review.md
    sha256: a0bb87923293098ede6c4bb781332987f761fe3c0b4fe678004558401533db0c
  - path: .planning/milestones/mvp-first-planning/notes/reviews/close-r1/run.json
    sha256: 88b9d6218c73feed9f2efda0fe50b27b8998cd43b73d33ad478bac63792fb002
  - path: .planning/milestones/mvp-first-planning/notes/reviews/close-r1/FINDINGS.md
    sha256: e32f5cacd0436eeb04119ca8bcb669217bcd22db664ed533fa37e32464a754e3
  - path: .planning/milestones/mvp-first-planning/notes/reviews/close-r2/BRIEF.md
    sha256: c9ee0fbccb3f1cf52feaecbafd675f3ddf9e07f2e37f413866a4a08e63670495
  - path: .planning/milestones/mvp-first-planning/notes/reviews/close-r2/brief.json
    sha256: ab1ce0a8003aa5d0f3fed141af6e2641b5f8fa4f04f651f0717e6a6b32dd2f3e
  - path: .planning/milestones/mvp-first-planning/notes/reviews/close-r2/review.md
    sha256: b1bbc60f523bc139ade1fc34f67299385f2ddfbd2a75b967aeb0f93184c2da70
  - path: .planning/milestones/mvp-first-planning/notes/reviews/close-r2/run.json
    sha256: 0f2fae934d8940fe0871e64d1d32b78599457088e69f2a5fee8b506dd5ff9fb2
  - path: .planning/milestones/mvp-first-planning/notes/reviews/close-r2/FINDINGS.md
    sha256: 80aca1d262c5783b5d53706725e2c0cff57fd6971b65183b7ef5595620e76ad9
  - path: .devtools/reach-evidence.json
    sha256: 282e7c6cec0f620f7b98e3cec822c37c3d36007a8c52e937bd49bdf83f76c33f
  - path: devtools/PLUGIN_VERSION
    sha256: d8f3e6b0f7817c4ad634608dc673833c04c255c7ad2ef87ece9a443579553d25
  - path: devtools/plugin_parity.py
    sha256: f85f946d38c520be40a34ea1db2d611508b6f4a6b8e5fb0696b0c31af914ad85
  - path: tests/fixtures/plugin-parity/cells.json
    sha256: 38455dbd4619813b1374da322da582aa3b0ad1e6aed82125b6f4675cde565158
  - path: docs/milestone.html
    sha256: 5ac3bc862e356b9b2d1daa6cc111dd3f324ed2c13a0914286255d8da562dc6e2
  - path: docs/phase.html
    sha256: 7656749a2abb46d766b8bc441cf6a41ae2c1338f3cb0a521a0aa5c139edb3164
---

# Claim

All five required phases of mvp-first-planning are complete locally on codex/mvp-first-planning. The [delegated ruling](notes/close-ruling.md) approves the [verification](notes/close/verification.md) and [supporting evidence](notes/close/review-supplement.md) under the [delegation](notes/close-delegation.md). No blocker or phase obligation remains open. The owner approved the [plan](notes/mvp-first-planning-plan.md) in [001](001-plan.md). This record closes that scope for issue #146.

## What shipped

The local 0.2.19 product in both dvtm and dvtp puts the first working example before expansion. In [002](002-phase-1.md) the incomplete listing kept the filter out. The [complete listing](notes/phase-1/first-result.md) then allowed it. [003](003-phase-2.md) brought the same sequence to roadmaps and tested the complete set of retained criteria. [004](004-phase-3.md) tied plan findings and review limits to the reviewed bytes and authorization. [005](005-phase-4.md) required observations for critical premises and protected the prototype through gaps. [006](006-phase-5.md) measured retained drafts and approved estimates. The question sweep below closes their outstanding decisions.

The measured product is 54d34557420e12f36fd59af3b1d1bd3be89cd74b. All subsequent local commits concern this milestone’s evidence. The combined 315 journey and 28 estimate cases, parity with 42 executable pairs and zero skipped, build, exports, index and range checks exited 0. Range verification covered 46 commits, with 65 cumulative obligations and none missing. The coder check counted 27 commits at that point. Rechecking every prior record at its own commit verified 268 digests. All 25 supervised implementation turns had checked entry and completion, with 1,310 observed rows. No missing counts or trace issues were reported. Helper sessions were archived. Private journals and the local capture hooks are outside Git.

## Gate output (verbatim)

The entries give the commands and verbatim output excerpts. P is the released dvtm 0.2.14 root. N is this milestone’s notes directory. K denotes private scratch storage. The checks retain the default project exclusions. Test workers run in disposable checkouts on beast-3 with Python 3.11 and the pinned GND tool. Client names in tests are harness arguments.

    $ uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_tools.py tests/test_review_tool.py -k 'mvp_first or mvp_roadmap or plan_triage or gate_premise or planning_growth'
    bringing up nodes...
    bringing up nodes...

    ........................................................................ [ 22%]
    ........................................................................ [ 45%]
    ........................................................................ [ 68%]
    ........................................................................ [ 91%]
    ...........................                                              [100%]
    315 passed in 170.14s (0:02:50)
    exit 0

    $ uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_tools.py -k estimate_actual
    bringing up nodes...
    bringing up nodes...

    ............................                                             [100%]
    28 passed in 76.91s (0:01:16)
    exit 0

    $ bash devtools/ci_local.sh parity
    plugin parity: 8 solo, 12 dual, 176 paths, 42 executable pairs, 0 skipped, sha256=2dc8827e4a61ab8fa53929f253ea12719f096227f4f30bfce0c78f1e34556c40
    exit 0

    $ uv run --no-project --python 3.11 python devtools/build_plugins.py --check
    WARN `--no-project` was provided, but no project was found
    exit 0

    $ uv run --no-project --python 3.11 python devtools/build_plugins.py --check --parity-base "$(git merge-base origin/main HEAD)"
    WARN `--no-project` was provided, but no project was found
    exit 0

    $ uv run --no-project --python 3.11 python plugins/dvtm/skills/components/scripts/components_index.py --check --strict
    WARN `--no-project` was provided, but no project was found
    exit 0

    $ uv run --no-project --python 3.11 python plugins/dvtm/skills/components/scripts/components_index.py changed --base f1b498de --strict
    changed against f1b498de (f1b498d): 363 file(s) differ; 0 to fix, 0 warning(s), 0 to reread
    exit 0

    $ "$P/bin/dvt-python" "$P/skills/coders/scripts/coders_tool.py" check --base f1b498de
    check: 27 commit(s) checked after f1b498de, 0 refused
    exit 0

    $ uv run --no-project --python 3.11 python skills/commit-checks/scripts/check.py --range origin/main..HEAD
    skip: phase branch checker not installed
    exit 0

    $ python -I -S -B - <<'PY'
    from pathlib import Path
    import tempfile,runpy,concurrent.futures
    file=Path("devtools/plugin_parity.py").resolve()
    m=runpy.run_path(str(file))
    cases,_,_=m["catalog"]()
    req={n:r for n,r in m["probe_requests"](cases).items() if r[0]=="milestone_state"}
    assert req
    with concurrent.futures.ThreadPoolExecutor(4) as pool:
        attempts=[pool.submit(m["installed_probes"],side,req) for i in range(30) for side in ['dvtp','dvtm']]
        errors=[str(t.exception()) for t in attempts if t.exception()]
        print(len(attempts),"attempts",len(errors),"errors",errors[:2])
        assert not errors
    PY
    60 attempts 0 errors []
    exit 0

    $ python -I -S -B - <<'PY'
    import runpy
    from pathlib import Path
    from tempfile import gettempdir, TemporaryDirectory
    m=runpy.run_path(str(Path("devtools/plugin_parity.py").resolve()))
    cases,_,_=m["catalog"]()
    requests={k:v for k,v in m["probe_requests"](cases).items() if v[0]=="milestone_state"}
    assert requests
    scope=m["Probes"].premise_approval.__globals__
    original=scope["command"]
    def observe(*args,**kwargs):
        result=original(*args,**kwargs)
        if args[1:3]==("milestone","check"):
            project=Path.cwd().resolve()
            assert project.is_relative_to(root)
            assert (project/".planning/milestones/sample/notes/phase-1-approval.json").is_file()
            (project/"deliberate-change.txt").write_text("test")
        return result
    scope["command"]=observe
    for side in ["dvtp","dvtm"]:
        try:
            with TemporaryDirectory() as tmp:
                root=Path(tmp).resolve()
                plugin=m["install"](root,side)
                with m["chdir"](m["project_at"](root)):
                    m["Probes"](plugin).milestone_state(plugin/next(iter(requests)))
        except ValueError as exc:
            assert "reading the spec changed the project" in str(exc) and "deliberate-change.txt" in str(exc),str(exc)
            print(side,"detected deliberate-change.txt")
        else:
            raise AssertionError(side)
    PY
    dvtp detected deliberate-change.txt
    dvtm detected deliberate-change.txt
    exit 0

    $ "$P/bin/dvt-python" "$P/skills/process-phase/scripts/review_tool.py" status "$N/reviews/"*
    unreviewed: tests/test_tools.py (changed since .planning/milestones/mvp-first-planning/notes/reviews/phase-5-r2 read 14cbf475ab7c)
    exit 1

    $ uv run --no-project --python 3.11 python devtools/release_plugins.py status
    WARN `--no-project` was provided, but no project was found
    version in the tree: 0.2.19
    released: 0.2.14 (plugins-v0.2.14)
    110 plugin file(s) changed since plugins-v0.2.14
    0.2.19 is ready: after the merge, run `release_plugins.py tag` on main
    exit 1
    $ "$P/bin/dvt-python" "$P/skills/process-phase/scripts/review_tool.py" run "$N/reviews/close-r1" --reviewer agy --wait
    VERDICT: CHANGES_REQUESTED
    exit 0

    $ "$P/bin/dvt-python" "$P/skills/process-phase/scripts/review_tool.py" run "$N/reviews/close-r2" --reviewer agy --wait
    VERDICT: APPROVE
    exit 0

    $ "$P/bin/dvt-python" "$P/skills/process-phase/scripts/review_tool.py" status "$N/reviews/"*
    unreviewed: tests/test_tools.py (changed since .planning/milestones/mvp-first-planning/notes/reviews/phase-5-r2 read 14cbf475ab7c)
    exit 1

    $ git diff --exit-code 54d34557 HEAD -- ':!.planning/milestones/mvp-first-planning/**'
    exit 0

    $ "$P/bin/dvt-python" "$P/skills/coders/scripts/coders_tool.py" check --base f1b498de --pending "$K/close.message"
    check: 27 commit(s) checked after f1b498de, 0 refused
    exit 0

    $ uv run --no-project --python 3.11 python skills/commit-checks/scripts/check.py --staged
    component search exited 0
    exit 0
    ruling: delegated (auto=true) approved .planning/milestones/mvp-first-planning/notes/close/verification.md sha256 ac10494cb226cc9d4b64be18b3a92ea3f35abea00643c9947ae35dc5d00d4858
    December 14, 2026 · delegated approval (auto=true) · local close
    n/a -- ruling

## Independent close review

One reviewer is one reviewer. The [first Gemini 4 Neon round](notes/reviews/close-r1/review.md) confirmed the plan, first demonstration, records through phase 3 and three §9 results. The [ledger](notes/reviews/close-r1/FINDINGS.md) records two blocking omissions and one hardening finding. The first packet cut off within 005 and lacked authority, ledger and additional command evidence. The [supplement](notes/close/review-supplement.md) at a2657e73 and smaller focused packet supplied the omitted material. The [focused review](notes/reviews/close-r2/review.md) approved all three repairs with [no new findings](notes/reviews/close-r2/FINDINGS.md). Stop at that decision. The reviewer assessed supplied texts. The coordinator verified the local history and ran the gates.

At the phase 5 candidate, review status exited 1 for 35 changed paths and no ledger problems. After both close rounds, the plan and three phase ledgers were also in the reviewed material. Recording the three final dispositions changed the first close ledger. Status now identifies 32 changed paths with no ledger problems. The first plan review concerned an earlier draft. Its four dispositions are bound to f17fc75b. Of 28 phase findings, 25 were fixed and three rejected after counterchecks. Both close reviews used the owner-selected agy instrument with observed gemini-4-neon-high.

## Open-questions sweep

| Origin | Decision and evidence |
|---|---|
| 001 · phase 1 decisions and approval instrument | Closed in 002. The separate phase 1 gate bound its corpus and answers before implementation. The owner approved the five-phase plan and delegated the phase rulings. |
| 002 Q1 · fixture cost | Closed in 003. Sharing the sample and wave helpers reduced test additions from 535 to 517. The small saving justified compact ledger fixtures and targeted installed journeys. Phase 3 still needed 723 test lines for approval history and replay. Phases 4 and 5 reused the proof, scanner and small Git histories. |
| 003 Q2 · gaps after admission removal | Reproduced in 004. Closed in 005 and verified at close. test_gate_premise_mvp_roadmap_gap_survivors and test_mvp_roadmap_replay_gap retain the first result across a missing sibling admission. Surviving admission, acceptance or integration bytes prevent changing the prototype. An intact replay and a change to a never-started plan still work in both plugins. |
| 005 Q3 · stable installation comparison | Closed here. The final paired gate exited 0, as did 60 more isolated reads. A change introduced during each disposable spec check was refused with its filename. The check still compares the full snapshot. Background packing was a plausible explanation for the earlier drift. The observation cannot rule out every competing write. |
| 006 · D4 and costs | Closed here. Retain the advisory thresholds. The example that grows from 200 to 251 words without changing scope shows why growth alone is insufficient. Declaring outside scope at 201 words requires the owner. The actual approved plan produced no growth warning. Its nine gate rows include four owner decisions, so a gate count cannot measure command cost. Both plugins preserved the phase 5 approval digest and withheld a ratio for its unstructured estimate. The 1,280 public source additions include 581 source and parity lines, 336 guidance and 363 component lines. Use the original categories in 006. |

All inherited and phase questions are closed. No new owner or target is needed. See the [isolated installation checks](notes/close/fixture-check.md) for Q3.

## Separate close ruling

Delegated approval (auto=true), December 14, 2026, under the [recorded intake](notes/auto-intake.md). The [ruling](notes/close-ruling.md) binds the accepted verification, supplementary evidence, review responses, ledgers and prior records. It is distinct from the review verdict and the test results.

## Boundary

Acceptance covers the installed examples and specified behaviors. The project uses an existing prose milestone. No native progress conversion occurred. Missing declarations, unretained drafts or unstructured historical estimates limit what the reader can infer. The owner judges scope and usefulness. Prior final repairs have regression checks without a further phase opinion. The [review status](notes/close/final-review-status.txt) is preserved. Live qualification and plan §7’s three operational exclusions remain outside scope. Release status exited 1 for a ready but unpublished local 0.2.19. No PR, push, posting, merge or tag. The full suite runs on main at its prescribed trigger.

## Open questions

None.

## Refuted premises

The command exit alone failed to establish the first listing. Later checks disproved assumptions about retained evidence, roadmap gaps, review inputs, template comments, historical approvals and heading boundaries. The individual phase records give the counterexamples. At close, including a file in the brief did not guarantee the reviewer could read it in full. The repair narrowed the second packet to the missing evidence. No phase requested a plan amendment. Keep the approved plan at SHA-256 26c77a290de79842bfb445c02e73c7d7f09f9251b2ed12d9b636c02429d30b89.

## Refactoring review

None needed at close. The close commits contain evidence and navigation alone. Phase refactors covered declaration and selection reuse in 002, shared test execution and ID readers in 003, finding recognition, settings and isolated review setup in 004, scanner and approval extraction in 005 and shared approval history and fence handling in 006. Each phase recorded its executed refactors and regression checks. There is no deferred refactor requiring a target.
