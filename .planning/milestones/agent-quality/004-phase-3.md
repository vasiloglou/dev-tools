---
milestone: agent-quality
station: "phase-3"
skill: "n/a -- repository development, not a run of a project workflow skill"
scope: phase-3
date: 2026-11-29
gates:
  - command: "python3 plugins/dvt-milestone/skills/coders/scripts/coders_tool.py check --base 43a691d --pending /private/tmp/agent-quality-phase3-record.msg"
    exit: 0
    output: "check: 3 commit(s) checked after 43a691d, 0 refused"
  - command: "python3 devtools/build_plugins.py --check"
    exit: 0
    output: ""
  - command: "python3 plugins/dvt-milestone/skills/components/scripts/components_index.py --check --strict"
    exit: 0
    output: ""
  - command: "python3 plugins/dvt-milestone/skills/components/scripts/components_index.py changed --base 43a691d --strict"
    exit: 0
    output: "changed against 43a691d (43a691d): 39 file(s) differ; 0 to fix, 0 warning(s), 1 to reread, 1 of them subsystem(s)"
  - command: "uv run --no-project --with pytest python -m pytest tests/test_coders.py -q"
    exit: 0
    output: "77 passed in 23.99s"
  - command: "uv run --no-project --with pytest python -m pytest tests -q"
    exit: 0
    output: "686 passed, 3 skipped in 260.35s (0:04:20)"
  - command: "python3 <milestone-plugin>/skills/coders/scripts/coders_tool.py versions --driver codex --due"
    exit: 3
    output: "reviewer\tclaude\t\u2014\topus\tbuilt-in\t2.1.322\t2.1.332\t\u2014\tnpm install -g @anthropic-ai/claude-code@latest"
  - command: "python3 <milestone-plugin>/skills/coders/scripts/coders_tool.py versions --driver codex --answered keep"
    exit: 0
    output: ""
  - command: "python3 <milestone-plugin>/skills/coders/scripts/coders_tool.py versions --driver codex --due"
    exit: 0
    output: ""
slow_gate:
  command: "uv run --no-project --with pytest python -m pytest tests -q"
  exit: 0
  output: "686 passed, 3 skipped in 260.35s (0:04:20)"
evidence:
  - path: .devtools/components/COMPONENTS.md
    sha256: db8bfe3a1384568048ed31cdecfd5a8349fd629ceff488f1e722dfe3f3c8e322
  - path: .devtools/components/modules/skills.md
    sha256: e85fb7e352d10d704b42a6985ea1ec5023d0b5319147944db7432800a59d15aa
  - path: .gitignore
    sha256: 92067b1b59d30669a43da649ec7e6b147aa702951df18556eee355788e49ef66
  - path: .planning/milestones/agent-quality/README.md
    sha256: 782eb58e6d8d4329e873e63089e3ac226aa7a479000a78499d9bbbf37e810ea7
  - path: .planning/milestones/agent-quality/notes/phase-3-gate.md
    sha256: 4af61184b343fe6f8e31cd9abdb8c57c728a000b28f2f89d225233bfe3293860
  - path: .planning/milestones/agent-quality/notes/phase-3-spec.md
    sha256: 0f63aecbd64ae876162f81f8f1952492e862526c2fdaabbbc9528dd4b36a5701
  - path: .planning/milestones/agent-quality/notes/reviews/phase-3-r1/BRIEF.md
    sha256: 79c6292ec47ddb4031af425be49b50acf82d5ce8e4843d0ffd0d55a9d3786a24
  - path: .planning/milestones/agent-quality/notes/reviews/phase-3-r1/FINDINGS.md
    sha256: 87a0134cd55843aabfa3673c6584d26dd77e2dd6c048f02da9b761511baaa2db
  - path: .planning/milestones/agent-quality/notes/reviews/phase-3-r1/brief.json
    sha256: cf1cd979a8589ec143e952efd5675ed1f3f5774dbf7d74b21ec089f17a2ccc2c
  - path: .planning/milestones/agent-quality/notes/reviews/phase-3-r1/diff.patch
    sha256: ad8d072df98cbe765d94ba9525169c57f6d6c724a784ee32ef117d7aaccbe47c
  - path: .planning/milestones/agent-quality/notes/reviews/phase-3-r1/review.md
    sha256: 4f3294decfba3d21e8ff927bc3ef683a66f38e221263fc2914aeba1e81b80a39
  - path: .planning/milestones/agent-quality/notes/reviews/phase-3-r1/run.json
    sha256: a7b56eb6966d758df8f510266392bf59142a84cc688c1a646619bf7819623c97
  - path: README.md
    sha256: 34a5359d314a3fa1b1c35d9458447f0d662ba8950a2043ac0f2046fa255928b0
  - path: devtools/PLUGIN_VERSION
    sha256: 0a6c8dc4148eed841498d2c2be544947a62f8f50c381b2e64bcd7ce40461cf34
  - path: docs/coders.html
    sha256: 9ce8877de564555373bceac27e87ac4727cd8ca7997e466c0f09f7fd15d2a478
  - path: examples/milestone-project.devtools.toml
    sha256: fd19fc664b923c2138b5f9f76a0a9d09d1836af5084e535c675412ea43654145
  - path: examples/phase-project.devtools.toml
    sha256: 23b4b2321c1098a94cb7576492770f5965a8e016dfa7ea65e991f5d4b65f0524
  - path: plugins/dvt-milestone/.claude-plugin/plugin.json
    sha256: aa1f6bff76841382b5a07d04225beae43661add14b5a0c1db3a9a0f81200dd74
  - path: plugins/dvt-milestone/skills/coders/SKILL.md
    sha256: e040b9eff0433c1a85d1ab42aa7e1947699863e669dd524b75aa468061811043
  - path: plugins/dvt-milestone/skills/coders/scripts/coders_tool.py
    sha256: 1b3cd984afc6d0ccc1b937bc693c603bf42f2a62d8e8314096672fdc67e24a12
  - path: plugins/dvt-milestone/skills/process-milestone/SKILL.md
    sha256: a18f9669a55c03172d06ab0517d1c63bc290ed0b87abd9dde42dca623f2fdb10
  - path: plugins/dvt-milestone/skills/process-phase/SKILL.md
    sha256: f1f2eeac0a64b8d1536ec46bdb02c1cd8eafa6d1976f1e584d7095b5f6a3931d
  - path: plugins/dvt-milestone/skills/process-phase/scripts/review_tool.py
    sha256: 3255c7be40312a1f536c17dec93fcf58ea54cdebac5f4f0caa1066aa6104dda6
  - path: plugins/dvt-milestone/skills/start-milestone/SKILL.md
    sha256: 881b9c014c454396325184ac156e94f6e20ddecfe8d904907996a2352a70e2f7
  - path: plugins/dvt-phase/.claude-plugin/plugin.json
    sha256: 1221d6c216fe0f18410acf8919f1c4be2ec3b3de790ea151dbcd32176f85dae5
  - path: plugins/dvt-phase/skills/coders/SKILL.md
    sha256: 81aefc4f79d70311e6ac66e3d5dfa9c4ab258dda52bcaca997ce7a2b189df781
  - path: plugins/dvt-phase/skills/coders/scripts/coders_tool.py
    sha256: 1b3cd984afc6d0ccc1b937bc693c603bf42f2a62d8e8314096672fdc67e24a12
  - path: plugins/dvt-phase/skills/process-phase/SKILL.md
    sha256: fa5e7f66e624b268c0157feacdc0966dc8661e89537c3c04abca9ca5694b7ef0
  - path: plugins/dvt-phase/skills/process-phase/scripts/coder_pool.py
    sha256: 4003b9af7b718130d5cd9e49ee3d8c81b4538a96d378af29b711243aa2f88b9c
  - path: skills/coders/SKILL.md
    sha256: 8bdd2d7d88638bc0ec78df8213843fee112e2ec10898e114acdde1a9c4e7f3ed
  - path: skills/coders/scripts/coders_tool.py
    sha256: 1b3cd984afc6d0ccc1b937bc693c603bf42f2a62d8e8314096672fdc67e24a12
  - path: skills/milestone/process-milestone/SKILL.md
    sha256: 81391143a9b498fa4d0753792f3f377bcabe2f1edb4756018efba3abc7563fbe
  - path: skills/milestone/process-phase/SKILL.md
    sha256: 890d650e0c404a56cba2414bba0665b9cd76ef57715bf908f0e60ce3df096251
  - path: skills/milestone/process-phase/scripts/review_tool.py
    sha256: 3255c7be40312a1f536c17dec93fcf58ea54cdebac5f4f0caa1066aa6104dda6
  - path: skills/milestone/start-milestone/SKILL.md
    sha256: 35f064eb8afa4e2e08a294e9afe96cbe68f0518e4bd187c690f41279740dac0a
  - path: skills/phase/process-phase/SKILL.md
    sha256: d35e0dce9717b4c72780652c41dbf5ae7b63b61f99569749a2c2bc64b0d862ae
  - path: skills/phase/process-phase/scripts/coder_pool.py
    sha256: 4003b9af7b718130d5cd9e49ee3d8c81b4538a96d378af29b711243aa2f88b9c
  - path: tests/coders_corpus/versions.json
    sha256: e8dafb2e0834b768ec5b8f8d4d81c383a66ef52af96cf6218ce6742e1a1d68ea
  - path: tests/test_coders.py
    sha256: c30f6a65f08e849a24263e6bc6af509d7c13b72d59f03e4d1a471c2ee0b8646b
---

# Claim

The versions command shows the driving tool and the configured coder and reviewer roles available in a project's layout. It asks about a missing or due local answer, records an answer atomically, and returns silently during the fresh interval. The delegated ruling and corpus digests are in notes/phase-3-gate.md. Record 002 supplied the shared attribution tool. Record 003 is the stacked branch base. Before implementation the cadence corpus exited 1 because versions was absent (6d10dd5).

## What shipped

The pool adds the configured-coder list to JSON without changing its text renderer. The milestone review helper exposes the reviewer selection as data. The standalone coders tool reads both helpers as processes, limits CLI probes to version display and registry reads, and presents each role's model source separately. Both plugins carry 0.1.12. The examples document the ignore entry. The four workflow introductions share the due/answered protocol.

The real cadence check ran the installed agents' version flags and read package versions from npm in a disposable Git checkout without an answer stamp. Its keep answer belongs only to the fixture. The three commands, outputs and exits are included below. No coding agent session or update was launched by those probes.

## Refactoring review

The reviewer row reuses the review helper's real reviewer selection. The pool retains its existing TOML merge and renderer. The standalone tool manages a separate atomic answer file and probes each tool once for all roles. The phase-status subsystem's advisory reread concerned the pool. Its existing track-cap consumer still uses the same key and its flow stays as documented.

## Boundary and open questions

Installed and latest CLI versions are observations at probe time. Model ids come from project configuration or marked defaults. The registry can return unknown. Several checkouts can be due before anyone records an answer; the date records the last answer rather than reserving a prompt. The gate tests ordinary and linked worktrees. Q5's provider model discovery remains with the close sweep.

## Independent review

One reviewer is one reviewer. The phase-3-r1 opinion was CHANGES_REQUESTED. Five findings were reproduced, four fixed and one rejected for a bare-repository ownership reason demonstrated with a real linked checkout. Three regression fixtures failed before repair and exited 0 afterward. Commit 3642585 carries the generated finding trailers. The advertised version timeout was tested with a slow fake registry; no production provider session was started by the suite. The independent opinion covers the initial diff, and the repaired files have later regression evidence.


## Gate output (verbatim)

Measured at `3642585fd049da39421966188f135287b5227b28` with the record commit pending.

```text
$ python3 plugins/dvt-milestone/skills/coders/scripts/coders_tool.py check --base 43a691d --pending /private/tmp/agent-quality-phase3-record.msg
check: 3 commit(s) checked after 43a691d, 0 refused
exit 0
```

```text
$ python3 devtools/build_plugins.py --check

exit 0
```

```text
$ python3 plugins/dvt-milestone/skills/components/scripts/components_index.py --check --strict

exit 0
```

```text
$ python3 plugins/dvt-milestone/skills/components/scripts/components_index.py changed --base 43a691d --strict
reread: subsystem.phase_status (entry not edited): its members changed: phase.coder_pool
changed against 43a691d (43a691d): 39 file(s) differ; 0 to fix, 0 warning(s), 1 to reread, 1 of them subsystem(s)
exit 0
```

```text
$ uv run --no-project --with pytest python -m pytest tests/test_coders.py -q
........................................................................ [ 93%]
.....                                                                    [100%]
77 passed in 23.99s
exit 0
```

```text
$ uv run --no-project --with pytest python -m pytest tests -q
........................................................................ [ 10%]
........................................................................ [ 20%]
........................................................................ [ 31%]
........................................................................ [ 41%]
........................................................................ [ 52%]
........................................................................ [ 62%]
........................................................................ [ 73%]
........................................................................ [ 83%]
............................................................s.ss........ [ 94%]
.........................................                                [100%]
686 passed, 3 skipped in 260.35s (0:04:20)
exit 0
```

```text
$ python3 <milestone-plugin>/skills/coders/scripts/coders_tool.py versions --driver codex --due
role	tool	selection	model	model_source	installed	latest	last_answered	update_command
driver	codex	—	—	session	0.172.0	0.172.0	—	npm install -g @openai/codex@latest
reviewer	claude	—	opus	built-in	2.1.322	2.1.332	—	npm install -g @anthropic-ai/claude-code@latest
exit 3
```

```text
$ python3 <milestone-plugin>/skills/coders/scripts/coders_tool.py versions --driver codex --answered keep

exit 0
```

```text
$ python3 <milestone-plugin>/skills/coders/scripts/coders_tool.py versions --driver codex --due

exit 0
```
