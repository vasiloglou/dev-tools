---
milestone: architecture-ontology
station: phase-5
skill: dvtm:process-phase
scope: phase-5
date: 2026-12-09
gates:
  - command: "python -m pytest -p no:cacheprovider tests/test_ontology_admission.py tests/test_ontology_snapshot.py tests/test_own_index.py tests/test_python_safety_workflow.py tests/test_reach_gate.py -q"
    exit: 0
  - command: "python devtools/build_plugins.py --check"
    exit: 0
  - command: "python plugins/dvtm/skills/components/scripts/components_index.py changed --base b3764f7 --strict"
    exit: 0
  - command: "coders check --base b3764f7 --pending MESSAGE_FILE"
    exit: 0
evidence:
  - path: .devtools/components/COMPONENTS.md
    sha256: 63786e56dc238c4b17f2bee661d2e4c6bfcbbe0ca788cc41d05991324d44d69e
  - path: .devtools/components/decisions/121362e0757b4e74b7d97f4731b4d333.json
    sha256: 78d19546ec5ad3b54d58ba72092a5e06b3e91209d42a8cbcb8324d9055f166c2
  - path: .devtools/components/decisions/c43511f2c94d4822b71451c07e755fb8.json
    sha256: e87e8bf2a8ca9006c88a86ba9feb125c74f910dfa946b8a196e237d880074500
  - path: .devtools/components/modules/_root.md
    sha256: 1660e0f489b7e949f78447a91a5aeb450bea7d1291921f9d2619e6cce15ffbe8
  - path: .devtools/components/modules/skills.md
    sha256: 06efb06ee1b74fb53cb0fb0334da0d2c6b8349f5118e20b1cae428021c2d380b
  - path: .devtools/components/receipts/d237bea0659946ce9c93292f9cc7b7b5.json
    sha256: fe86257bc72b559f1a9b83e41ed967d381e46eaa5c5c498a6fd70e5c4fb84c96
  - path: .planning/milestones/architecture-ontology/notes/architecture-ontology-plan.md
    sha256: 444960e28b7373143d67355a0407445a2fbdb4f8fdd79ae5a57e9a379370d73a
  - path: .planning/milestones/architecture-ontology/notes/phase-5-evidence.md
    sha256: fac0df8d33bdfd56d93d009033d7431e059b9ab6f907c2aa6f405ff7ade99b96
  - path: .planning/milestones/architecture-ontology/notes/phase-5-spec.md
    sha256: 9e6ff5e2808d67433676534c7e9e916037dbadc06369644a8bd0608af206c277
  - path: .planning/milestones/architecture-ontology/notes/reviews/phase-5-r1/BRIEF.md
    sha256: 7a26af68cded69137c754792d3b51da6aaa5987d106153b061c5d3639b1551d8
  - path: .planning/milestones/architecture-ontology/notes/reviews/phase-5-r1/FINDINGS.md
    sha256: 442c8662bbacdc69d16eeea992bbb7749651c28a30a4e958322182a5de1bdc28
  - path: .planning/milestones/architecture-ontology/notes/reviews/phase-5-r1/census.json
    sha256: 67bfd48d1fd1d8f1a0336d4e4d7bd374fdf9114c222af65b95d9208c53a7ea4e
  - path: .planning/milestones/architecture-ontology/notes/reviews/phase-5-r1/populated-result.json
    sha256: 6bfeb43efc8aedb3fc75ef0c5a261a3e2cdbeba6aa9bc466d9bb1c41f59d053d
  - path: .planning/milestones/architecture-ontology/notes/reviews/phase-5-r1/post-review-result.json
    sha256: 0a26570dca005f7fa196272dfd46fd6729609ee723b6d144826c0d028e1e3acb
  - path: .planning/milestones/architecture-ontology/notes/reviews/phase-5-r1/proposals.json
    sha256: ed28d0230af171437f6194880efe4677dc6d8d59ca0ceecaa4b8f77b933ffe35
  - path: .planning/milestones/architecture-ontology/notes/reviews/phase-5-r1/review.md
    sha256: dd41f6d4482fd97fa7109a2d294b7891124c977afa2cc187d8ecf17ff27e7436
  - path: .planning/milestones/architecture-ontology/notes/reviews/phase-5-r1/run.json
    sha256: 8ac73005e21059a7523afb6ab0848d19aea73e937fcd474ecfa17dc6ce7cce50
  - path: devtools/PLUGIN_VERSION
    sha256: 108452aa646dfc41908750cdc94bf670fee3e0491c38d37f5c97afd2c05805cf
  - path: devtools/ontology_snapshot.py
    sha256: 9a5cf7ce6b946629e6f289b5e214756fbc6bbc9715d191448448e8b08bed2cdb
  - path: examples/phase-project.devtools.toml
    sha256: 50a6b4c009eda9294941cced4c7b4fd37b94bf98b322d1aeb9c44f7492ca22d3
  - path: plugins/dvtm/.claude-plugin/plugin.json
    sha256: ed41dd7c437b3e5e2ac7dc27965a258fe78150f3d4748150e6cce27510abd76f
  - path: plugins/dvtm/skills/commit-checks/references/phase_tool.sha256
    sha256: b70169b83188a997749766d747009db76061c37f28f8dc0d3003fc93991d9e11
  - path: plugins/dvtm/skills/components/scripts/ontology_admission.py
    sha256: 1011b45cb72f46ff20e90d481e983fdde870ae885a1fc727df2da881ffb54dcc
  - path: plugins/dvtm/skills/components/scripts/ontology_snapshot.py
    sha256: 8bfc328794734b51ac75be968f1a7c9e141917612aadea484ba2f1e9be0be0eb
  - path: plugins/dvtm/skills/process-milestone/SKILL.md
    sha256: 996b16a58ff48e86471092a50a1a328d12655fe5d8b26163125236c8be3a47ff
  - path: plugins/dvtm/skills/process-phase/SKILL.md
    sha256: b304f15611d8bc2f2872f45958a37c58074ee565c6faa240a8b51ac95551a740
  - path: plugins/dvtm/skills/start-milestone/SKILL.md
    sha256: 166fd8da342198f48bac030c9fac2587166b045422792bbdd9188a2f668eac4d
  - path: plugins/dvtp/.claude-plugin/plugin.json
    sha256: 376bba8b30abf6166001786ba7375ebc2cf9b8fda476686a494a4d659ecba76c
  - path: plugins/dvtp/skills/commit-checks/references/phase_tool.sha256
    sha256: b70169b83188a997749766d747009db76061c37f28f8dc0d3003fc93991d9e11
  - path: plugins/dvtp/skills/components/scripts/ontology_admission.py
    sha256: 1011b45cb72f46ff20e90d481e983fdde870ae885a1fc727df2da881ffb54dcc
  - path: plugins/dvtp/skills/components/scripts/ontology_snapshot.py
    sha256: 8bfc328794734b51ac75be968f1a7c9e141917612aadea484ba2f1e9be0be0eb
  - path: plugins/dvtp/skills/process-phase/SKILL.md
    sha256: 9509effadf00c91f9f6c562782ed3119a12753456c2cf17044efdc0c067ce90e
  - path: plugins/dvtp/skills/process-phase/scripts/phase_tool.py
    sha256: fe24202f56f4403189fb12b7ce5b26024d09d9eac0265dfc8ab7f0f8ae46e870
  - path: skills/components/scripts/ontology_admission.py
    sha256: 1011b45cb72f46ff20e90d481e983fdde870ae885a1fc727df2da881ffb54dcc
  - path: skills/components/scripts/ontology_snapshot.py
    sha256: 8bfc328794734b51ac75be968f1a7c9e141917612aadea484ba2f1e9be0be0eb
  - path: skills/milestone/process-milestone/SKILL.md
    sha256: 18ae9d00205f0e82aeb2afd638b80482788723983a5287078a61858a23d6aa9b
  - path: skills/milestone/process-phase/SKILL.md
    sha256: 44bef47dda705eead254eb323682ce12096b05deb7f4741c0379bfbbcf92f908
  - path: skills/milestone/start-milestone/SKILL.md
    sha256: 5293ecbbe379379e23c7f35bcfffb083953eb6972f751894ef445bd5f1135c28
  - path: skills/phase/process-phase/SKILL.md
    sha256: 2392ef9274f20ae93e1e89ab90cc865a7e1898dcac8dc50602d069b44b32cda9
  - path: skills/phase/process-phase/scripts/phase_tool.py
    sha256: fe24202f56f4403189fb12b7ce5b26024d09d9eac0265dfc8ab7f0f8ae46e870
  - path: tests/test_ontology_admission.py
    sha256: 0888edc33678b75acf3eb78d36e6d70861cef984b3870491789da0d61d251734
  - path: tests/test_ontology_snapshot.py
    sha256: 42b22dcbe41b3101b135de6cfc80604e632bdf80ebf3547d304066313f109625
  - path: tests/test_own_index.py
    sha256: 859358de55a3c6d0798034c641f92d06f4eb688fa930451fbfe6e4d9606491fe
  - path: tests/test_reach_gate.py
    sha256: db2b999958457e1ec0317d0546bf6f1b0dfe3232a307d8961feccc5cc9570c3d
---

# Claim

The owner accepted the verified subset of Gate E for local closure under amendment A4.

## Gate output

    35 passed in 189.64s (0:03:09)
    check: 1 commit(s) checked after b3764f7, 0 refused

The generated plugin and strict component checks exited 0. The independent Fable review returned CHANGES_REQUESTED on its exact packet. The [findings ledger](notes/reviews/phase-5-r1/FINDINGS.md) records repairs and residuals. Fable accepted all 17 public fixture mappings. The subsequent replay reverified the same snapshot over 23 regular sources and one excluded alias. Five warm checks took 0.516–0.590 seconds.

## Owner ruling and residuals

On 2026-12-09 the owner replied “both” to the proposal to accept the documented Gate E gaps and close the phases locally, and to publish the guide for live verification. The merge stayed on hold. A4 records this scope and preserves the original predicates and results.

The qualifying cold census, valid end-to-end timing, active human time, full entry and delivery matrix, mixed-source repair, planning-publication interruption and unresolved review hardening remain residuals in [Phase 5 evidence](notes/phase-5-evidence.md).

## Boundary

The local checks cover the recorded fixture inputs. Gate E's original measure and rollout readiness remain unproven.

## Open questions

- The milestone's post-deployment verification remains open.

## Refactoring review

Shared the existing reconciliation and selected-checkout implementation across the two plugin copies, synced delivery and the development command. Reused the phase tool's registration lock for serialized planning transitions.
