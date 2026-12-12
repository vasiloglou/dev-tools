---
milestone: gnd-application-skill
station: "phase-2"
skill: "n/a -- repository development, not a run of a project workflow skill"
scope: phase-2
date: 2026-12-11
gates:
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_plugins.py tests/test_sync.py -q -rs"
    exit: 0
    output: "191 passed in 50.42s"
  - command: "python -m pytest tests/test_gnd_application.py tests/test_plugins.py tests/test_sync.py -q -rs (configured Python 3.11)"
    exit: 0
    output: "226 passed in 54.07s"
  - command: "python evidence/replay.py <fresh-output-directory> in a clean archive of the badge trial at 571c60a9"
    exit: 0
    output: "26 commands matched expected exits; requirement sets match"
  - command: "gnd review panel request.json --out panel-run --reviewer-timeout 660 --overall-timeout 900 --max-output-bytes 1048576"
    exit: 0
    output: "{\"advisory\":true,\"attempted_reviewer_ids\":[\"claude\",\"codex\",\"qwen\",\"gemini\",\"kimi\",\"glm\"],\"command\":\"review panel\",\"gnd_version\":\"0.7.1\",\"outcome\":\"quorum-established\",\"quorum_met\":true,\"request_kind\":\"spec-results-delta\",\"request_sha256\":\"37f11003683ae5f4ae65f237602175c5ca1b36f7a63bf8acc362d93d8911c9c6\",\"required_successes\":3,\"reviewed_artifacts_unchanged\":true,\"reviewer_effort\":\"xhigh\",\"reviewer_statuses\":[{\"reviewer_id\":\"claude\",\"status\":\"nonzero\"},{\"reviewer_id\":\"codex\",\"status\":\"success\"},{\"reviewer_id\":\"qwen\",\"status\":\"success\"},{\"reviewer_id\":\"gemini\",\"status\":\"success\"},{\"reviewer_id\":\"kimi\",\"status\":\"success\"},{\"reviewer_id\":\"glm\",\"status\":\"success\"}],\"run_directory\":\"panel-run\",\"run_sha256\":\"5f855afe26a8886cfded9d837aa6cff64afde1ba3ca501cc365d101e9b289769\",\"schema_version\":1,\"successful_reviewer_ids\":[\"codex\",\"qwen\",\"gemini\",\"kimi\",\"glm\"],\"tool\":\"gnd\"}"
  - command: "gnd review finalize panel-run synthesis.json --out PANEL-REVIEW.md"
    exit: 0
    output: "quorum-established; 2 agreed groups and 7 divergent concerns"
  - command: "python devtools/build_plugins.py --check"
    exit: 0
    output: ""
  - command: "python plugins/dvtm/skills/components/scripts/components_index.py --check --strict"
    exit: 0
    output: ""
  - command: "python plugins/dvtm/skills/components/scripts/ontology_admission.py --root . start --kind milestone --target ci-ownership-check"
    exit: 0
    output: "{\"action\": \"start\", \"current_receipt_sha256\": \"5b3ec3172351c11784f5498bce18d2b5a55b8e522a40e45532848c9f3a1a4ac8\", \"id\": \"da0fe7740a942981c2f7051ca0bb8584524855f23d9d730606c0bead03fe2faf\", \"kind\": \"milestone\", \"receipt_sha256\": \"bb740c3193f2bfacf6d11fc974d872d9abd3c99f6307217a1a7a64e3d6fe27fd\", \"reuse\": true, \"status\": \"admitted\", \"target\": \"ci-ownership-check\"}"
  - command: "reach_gate.py phase --target origin/main --state .planning/milestones/gnd-application-skill/notes/phase-2/reach-start.json --output .planning/milestones/gnd-application-skill/notes/phase-2/reach-report.json --summary"
    exit: 0
    output: "enforced cumulative: 0 obligations, 0 missing\nenforced local: 0 obligations, 0 missing"
  - command: "check.py --staged"
    exit: 0
    output: "component index exited 0; component search exited 0"
  - command: "check.py --range origin/main..571c60a9"
    exit: 0
    output: "component index exited 0; component search exited 0"
  - command: "usage_capture.py check --repo . --milestone gnd-application-skill --phase phase-2 --harness codex --session <session> [--completed <run>]"
    exit: 0
    output: "Four entry/completed checks exited 0; observations 26, 15, 26, 14."
slow_cadence:
  command: "uv run --no-project --with pytest python -m pytest tests -q"
  trigger: "Milestone close and close-record CI on main"
  reason: "The milestone close owns the full-suite selection. These phase gates cover new packaging, actual consumer execution, and the reviewed fault controls."
evidence:
  - path: .planning/milestones/gnd-application-skill/notes/phase-2-spec.md
    sha256: 40e7de0fcb5518709ee45f7e72a2b483f2ad23fb4866700126fb69ec67e49dbd
  - path: .planning/milestones/gnd-application-skill/notes/phase-2/spec-ruling.md
    sha256: daafd4eb5c2c179827a84b7072dc6cdd36d5c2db0919dd2ed04e96380c082c73
  - path: .planning/milestones/gnd-application-skill/notes/phase-2/badge-plan.md
    sha256: 33d5de30673f820167bfb45a4851b043007d7390d5aeae3bc1f451d63d866818
  - path: .planning/milestones/gnd-application-skill/notes/phase-2/verification.md
    sha256: ad7c6cf68787a0f309621bf53fec829f658de8a68bd4d042861e71d785930bff
  - path: .planning/milestones/gnd-application-skill/notes/phase-2/readiness.json
    sha256: 551f959a985ef43cdb4afd5d393cb80d3d2a19d48f904f8425ea7300f6e4124f
  - path: .planning/milestones/gnd-application-skill/notes/phase-2/reach-report.json
    sha256: 19ad3368fae81e39a9d063928b844ae4388752c0e452e9061cb5cda28d7722be
  - path: .planning/milestones/gnd-application-skill/notes/phase-2/reach-start.json
    sha256: 19cdc7b2a776a6e808f53331820fef59d82160a1c62c934f8c5ebb686ab57373
  - path: .planning/milestones/gnd-application-skill/notes/phase-2/trial/app/fixtures/malformed.json
    sha256: 8d2c14734cf583ecb4b580265a602cf9452232c148567728906adbbfae01088c
  - path: .planning/milestones/gnd-application-skill/notes/phase-2/trial/app/fixtures/native.json
    sha256: 48dd261c0621a0d0d8db4af49f217604ec098b9922f33655a31277fbe9df9424
  - path: .planning/milestones/gnd-application-skill/notes/phase-2/trial/app/fixtures/off.json
    sha256: 37517e5f3dc66819f61f5a7bb8ace1921282415f10551d2defa5c3eb0985b570
  - path: .planning/milestones/gnd-application-skill/notes/phase-2/trial/app/fixtures/on.json
    sha256: 0a6862a374c0cce802a8231e456c0ed14b861f08e628de1d2cad84d444c0e638
  - path: .planning/milestones/gnd-application-skill/notes/phase-2/trial/app/fixtures/unenrolled.json
    sha256: 2bca6a706df646ca6664e6e02078a0397f3c4d01b1cd0868e1ef38fa52133d6f
  - path: .planning/milestones/gnd-application-skill/notes/phase-2/trial/app/model.orm.yaml
    sha256: 1ff3649bc46306b3d8f44f46c361561c5b59afa338c01c61b5ba358070ca8eeb
  - path: .planning/milestones/gnd-application-skill/notes/phase-2/trial/app/service/.gnd-codegen.json
    sha256: 851564bc034db8dd505cf10548a4456fce2bb9b87f3376cb7c5203f9dd124db1
  - path: .planning/milestones/gnd-application-skill/notes/phase-2/trial/app/service/SKILL.md
    sha256: 893928151ba3b7894212c5d86f49c98c1bc0a549184bbedf1a5658705a4e7c10
  - path: .planning/milestones/gnd-application-skill/notes/phase-2/trial/app/service/__pycache__/badge.cpython-311.pyc
    sha256: bad0bbc9e5dae05c84595f7c98fb59d184ae9d529d12285978be99813cead196
  - path: .planning/milestones/gnd-application-skill/notes/phase-2/trial/app/service/__pycache__/roster.cpython-311.pyc
    sha256: e09f6efdfb20ca0cb3f4904e9ec0f025b43a6ee4b03d41915c248694353d57c9
  - path: .planning/milestones/gnd-application-skill/notes/phase-2/trial/app/service/architecture.contract.yaml
    sha256: 4f959251b9f1258293d5b116a5656c1157bf9a0099bcc7c7aed6fda199f68a65
  - path: .planning/milestones/gnd-application-skill/notes/phase-2/trial/app/service/artifacts/model.applicable.json
    sha256: ef57af2fb0e9d5819b2fd4d55cbed0a70b84b572fbfb6b4e6bd9414ce9708ed7
  - path: .planning/milestones/gnd-application-skill/notes/phase-2/trial/app/service/artifacts/model.artifacts.json
    sha256: a4ce3bf9905ae282cb317be63dda9645b02127b3b600362bd989a78b976248f0
  - path: .planning/milestones/gnd-application-skill/notes/phase-2/trial/app/service/artifacts/model.projection.schema.json
    sha256: a6094b5b924d7ded6568c094a8ffe9a7fc66e3bdb6cde426c5246e970b3523eb
  - path: .planning/milestones/gnd-application-skill/notes/phase-2/trial/app/service/artifacts/model.verbalization.txt
    sha256: ee3898a8b7b066a09a1a71fefcdb905bfdcd0fccf1433999078190827ad0105d
  - path: .planning/milestones/gnd-application-skill/notes/phase-2/trial/app/service/badge.py
    sha256: f93f1862b9c7aa11e1d9e8188f4da5762f2a0157ad8b49546e98f45f468a69ef
  - path: .planning/milestones/gnd-application-skill/notes/phase-2/trial/app/service/model/__init__.py
    sha256: 5682562a866104dbd78aae391b11aab2324795cd9dd359daa0f211667d9945be
  - path: .planning/milestones/gnd-application-skill/notes/phase-2/trial/app/service/model/tools.py
    sha256: 36dfb8a7eae923dc0996e0f26846e832b09ddbcc8a81ddec9a9406f4f321e522
  - path: .planning/milestones/gnd-application-skill/notes/phase-2/trial/app/service/pyproject.toml
    sha256: 817d7f0ecd1d799028b9f818b20fb463ab69040a98081f04326afab890ab0f9f
  - path: .planning/milestones/gnd-application-skill/notes/phase-2/trial/app/service/references/gnd-model-notes.md
    sha256: 03dd905ce20f8b5113c60a7668dd811ed714b23d1de8a25883c5109a0c57f625
  - path: .planning/milestones/gnd-application-skill/notes/phase-2/trial/app/service/roster.py
    sha256: 023b43d268500da660dcad35a83e8ab0b3f7e52253af7b0abfd466192e28bd4a
  - path: .planning/milestones/gnd-application-skill/notes/phase-2/trial/app/service/test_architecture_smoke_entry.py
    sha256: b7497b3b7de0a04c781be88610305b34ae40a81202ce897a5c2b5b630537f6ed
  - path: .planning/milestones/gnd-application-skill/notes/phase-2/trial/badge-plan.md
    sha256: 33d5de30673f820167bfb45a4851b043007d7390d5aeae3bc1f451d63d866818
  - path: .planning/milestones/gnd-application-skill/notes/phase-2/trial/evidence/README.md
    sha256: f369c9b1840376668c2f6a848fecd8ef6e8be9b7aee6379aad9923e2053fc444
  - path: .planning/milestones/gnd-application-skill/notes/phase-2/trial/evidence/approved.md
    sha256: 33d5de30673f820167bfb45a4851b043007d7390d5aeae3bc1f451d63d866818
  - path: .planning/milestones/gnd-application-skill/notes/phase-2/trial/evidence/conformance.json
    sha256: 56c26fccf92e567b5cd86eaa92405f2852d7d7854c4193835610e890755fea24
  - path: .planning/milestones/gnd-application-skill/notes/phase-2/trial/evidence/control/capabilities.json
    sha256: a41b57040a45a06b82ead1aac8ed65aca04e9cfc67192b296a74631a2b5e9afc
  - path: .planning/milestones/gnd-application-skill/notes/phase-2/trial/evidence/control/contract.md
    sha256: efb990a3028cb340bcbcc2bd712ff68a4dafad7e55f99645c2062a796727ceb8
  - path: .planning/milestones/gnd-application-skill/notes/phase-2/trial/evidence/control/evaluate.py
    sha256: aa25f3975503293b233677e0ab135f5d16e285bbfbe21fc4acf6279dab654157
  - path: .planning/milestones/gnd-application-skill/notes/phase-2/trial/evidence/control/extension.json
    sha256: 6e55fb7d6475569d15341f53dcaeca3131ef6e4a590019c78b3e170bada74416
  - path: .planning/milestones/gnd-application-skill/notes/phase-2/trial/evidence/control/extension.md
    sha256: 61fff4c301bec7afc4ca86a705b6748d2fdb8fec1ffa82dc725409a10b23a97a
  - path: .planning/milestones/gnd-application-skill/notes/phase-2/trial/evidence/control/membership.json
    sha256: 59b5857a3e7644d44019e0646f6ef8122a02d7b68a06b08b50d5bb8fb461ae04
  - path: .planning/milestones/gnd-application-skill/notes/phase-2/trial/evidence/expectations.md
    sha256: 5d3942be2557d28c76c99226d5cff2d3fae5cec5a0146eda39bdcc06f217cfca
  - path: .planning/milestones/gnd-application-skill/notes/phase-2/trial/evidence/initial-conformance.json
    sha256: 60addbb08aa0edc3093a0be12b5765b9c4532a0dd8de7740a28bdfcd62d92151
  - path: .planning/milestones/gnd-application-skill/notes/phase-2/trial/evidence/initial-population.json
    sha256: dd9a44c87cf240c80f6d631366e7923f192902aa38adb8b3f24b9df8505c9b44
  - path: .planning/milestones/gnd-application-skill/notes/phase-2/trial/evidence/replay.py
    sha256: 606ecba525e3dd0e634458d34f4abd13b4a63e13ba8585decdd4ca2c73a1b129
  - path: .planning/milestones/gnd-application-skill/notes/phase-2/trial/evidence/requirements.md
    sha256: d4f861ebf3506b4bb3ebc9e76641bdb0f16bd7d7ee361ae266c72839637af9e5
  - path: .planning/milestones/gnd-application-skill/notes/phase-2/trial/evidence/results/U1.command.json
    sha256: 843a0875df7692b063216901f45f63c8d44cda379ebeab567cbbea6a4edb4ab2
  - path: .planning/milestones/gnd-application-skill/notes/phase-2/trial/evidence/results/U1.stderr
    sha256: e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855
  - path: .planning/milestones/gnd-application-skill/notes/phase-2/trial/evidence/results/U1.stdout
    sha256: d86da507e3aaf73c64bfaf164e69443f0a2093db2d3b55755e361dbe5258bcda
  - path: .planning/milestones/gnd-application-skill/notes/phase-2/trial/evidence/results/admit.command.json
    sha256: 9c7c2325b7ac14e6a8689fe273440096588030f5a2d3efe58c9857fa7fae1b2c
  - path: .planning/milestones/gnd-application-skill/notes/phase-2/trial/evidence/results/admit.stderr
    sha256: bae27d2468977f0e88f4e847446cc9d1a0ca271f3fa9902b91534d3bbcc76217
  - path: .planning/milestones/gnd-application-skill/notes/phase-2/trial/evidence/results/admit.stdout
    sha256: c2a8bc01f5b0d9217edd44c7df02d35dd79f85481b7a22c27ccf9a9148ae30c1
  - path: .planning/milestones/gnd-application-skill/notes/phase-2/trial/evidence/results/bound-membership.command.json
    sha256: b1ef930ee922a7583606e121384ee7f62a3d9fc889f5ef53d069c41119ad0ed0
  - path: .planning/milestones/gnd-application-skill/notes/phase-2/trial/evidence/results/bound-membership.stderr
    sha256: e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855
  - path: .planning/milestones/gnd-application-skill/notes/phase-2/trial/evidence/results/bound-membership.stdout
    sha256: d21edfeef7531fc280ce8adb076106fd55bbf0a472fade646c08a462232fd15c
  - path: .planning/milestones/gnd-application-skill/notes/phase-2/trial/evidence/results/factory-error.command.json
    sha256: b6d53dfd4e7c71039c4743e9958009c258ea4219b9238d181eb03ed56bc89850
  - path: .planning/milestones/gnd-application-skill/notes/phase-2/trial/evidence/results/factory-error.stderr
    sha256: 58011945dc4b36adab705e92f710da8b2c9dadae22d16d78393eb6614bc961c3
  - path: .planning/milestones/gnd-application-skill/notes/phase-2/trial/evidence/results/factory-error.stdout
    sha256: e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855
  - path: .planning/milestones/gnd-application-skill/notes/phase-2/trial/evidence/results/factory-exit.command.json
    sha256: 38d495b44b576d1749c0fa2b466944ad9d63effef8e472378c6f53cdc7404ddc
  - path: .planning/milestones/gnd-application-skill/notes/phase-2/trial/evidence/results/factory-exit.stderr
    sha256: 9a350fb48bde8bab5a96215deeb0ca01bb853cd898267ddd4a5e063efb2e1c1f
  - path: .planning/milestones/gnd-application-skill/notes/phase-2/trial/evidence/results/factory-exit.stdout
    sha256: e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855
  - path: .planning/milestones/gnd-application-skill/notes/phase-2/trial/evidence/results/finished-conformance.command.json
    sha256: bbf86f37c1dd449916ec4d798c8b373ff4dfe5b0375cf9da9d06e61dd5454ecf
  - path: .planning/milestones/gnd-application-skill/notes/phase-2/trial/evidence/results/finished-conformance.stderr
    sha256: e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855
  - path: .planning/milestones/gnd-application-skill/notes/phase-2/trial/evidence/results/finished-conformance.stdout
    sha256: 56c26fccf92e567b5cd86eaa92405f2852d7d7854c4193835610e890755fea24
  - path: .planning/milestones/gnd-application-skill/notes/phase-2/trial/evidence/results/generate.command.json
    sha256: 619088435115e83c01b570877f4a33ebbef8134c18ebf81a2188a5b8a078c181
  - path: .planning/milestones/gnd-application-skill/notes/phase-2/trial/evidence/results/generate.stderr
    sha256: e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855
  - path: .planning/milestones/gnd-application-skill/notes/phase-2/trial/evidence/results/generate.stdout
    sha256: c052bdf99a9d8dac87aa8db3ecb8b5bbc5f811a393782c6fb342ed3851b77908
  - path: .planning/milestones/gnd-application-skill/notes/phase-2/trial/evidence/results/help.command.json
    sha256: f55fe0c94ff59d67292ced0defb958990c876214412ea1528bd863f15f965f78
  - path: .planning/milestones/gnd-application-skill/notes/phase-2/trial/evidence/results/help.stderr
    sha256: e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855
  - path: .planning/milestones/gnd-application-skill/notes/phase-2/trial/evidence/results/help.stdout
    sha256: e8441afb1f225b2558e5feffc3d36ea9910219e7835c35a68488f0a7d03048c8
  - path: .planning/milestones/gnd-application-skill/notes/phase-2/trial/evidence/results/initial-conformance.command.json
    sha256: 47210b7b5b9d828af54ad2f58fbd30356f01eb53ded1c488257e649e7eede58d
  - path: .planning/milestones/gnd-application-skill/notes/phase-2/trial/evidence/results/initial-conformance.stderr
    sha256: e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855
  - path: .planning/milestones/gnd-application-skill/notes/phase-2/trial/evidence/results/initial-conformance.stdout
    sha256: 60addbb08aa0edc3093a0be12b5765b9c4532a0dd8de7740a28bdfcd62d92151
  - path: .planning/milestones/gnd-application-skill/notes/phase-2/trial/evidence/results/integer.command.json
    sha256: 904e3de6c761b424f5a2c0e0c4bdb06857380fef533b5185fc13b8763299806b
  - path: .planning/milestones/gnd-application-skill/notes/phase-2/trial/evidence/results/integer.stderr
    sha256: ea014a3ef7da441cf2a805ae7e61bf5d9d42f7909d8392b2a4a6a5c500f555a8
  - path: .planning/milestones/gnd-application-skill/notes/phase-2/trial/evidence/results/integer.stdout
    sha256: e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855
  - path: .planning/milestones/gnd-application-skill/notes/phase-2/trial/evidence/results/invalid-arguments.command.json
    sha256: 3b9df995e3c41109794fa1139e853416b67c1c933da3626cf808fd7090b92b6e
  - path: .planning/milestones/gnd-application-skill/notes/phase-2/trial/evidence/results/invalid-arguments.stderr
    sha256: b71415b9dd5f755ec99abf2717b97b84353275e4df00b437b02e992b0f94b2f6
  - path: .planning/milestones/gnd-application-skill/notes/phase-2/trial/evidence/results/invalid-arguments.stdout
    sha256: e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855
  - path: .planning/milestones/gnd-application-skill/notes/phase-2/trial/evidence/results/malformed-roster.command.json
    sha256: 3f4055a0bdced3b728f017b3b634c77420b022483883b6b7a7482f849b9a5c72
  - path: .planning/milestones/gnd-application-skill/notes/phase-2/trial/evidence/results/malformed-roster.stderr
    sha256: abe038c8ed6475a098e3bf75f918c503f462051351165e3798ddd7e9ee726fee
  - path: .planning/milestones/gnd-application-skill/notes/phase-2/trial/evidence/results/malformed-roster.stdout
    sha256: e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855
  - path: .planning/milestones/gnd-application-skill/notes/phase-2/trial/evidence/results/manifest.json
    sha256: 851564bc034db8dd505cf10548a4456fce2bb9b87f3376cb7c5203f9dd124db1
  - path: .planning/milestones/gnd-application-skill/notes/phase-2/trial/evidence/results/missing-person.command.json
    sha256: 2e0543e549ccfd47a061a773686f845fe5162beb72a32e0da685ff70ebe31240
  - path: .planning/milestones/gnd-application-skill/notes/phase-2/trial/evidence/results/missing-person.stderr
    sha256: 7df9bb6d73ec1c00ee950b0184bbbf2c6d3d630b8e7c2b477e835721bb9ac211
  - path: .planning/milestones/gnd-application-skill/notes/phase-2/trial/evidence/results/missing-person.stdout
    sha256: e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855
  - path: .planning/milestones/gnd-application-skill/notes/phase-2/trial/evidence/results/missing-provider.command.json
    sha256: d10591eaa8efdc531fd5e71d469ce45e50c221a9910581d4f7a85fda8e7a370e
  - path: .planning/milestones/gnd-application-skill/notes/phase-2/trial/evidence/results/missing-provider.stderr
    sha256: 8ed81208845e012c43313a26e6f8d5d4354393e327729d39a643ca0f1da0b3c8
  - path: .planning/milestones/gnd-application-skill/notes/phase-2/trial/evidence/results/missing-provider.stdout
    sha256: e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855
  - path: .planning/milestones/gnd-application-skill/notes/phase-2/trial/evidence/results/missing-source.command.json
    sha256: 8c6a2db9d688eb29a2803e066642924267ec7a3eb047afb95a65acd98c47ba6c
  - path: .planning/milestones/gnd-application-skill/notes/phase-2/trial/evidence/results/missing-source.stderr
    sha256: 49419c772b6a9cd64c34fb86aa964ef93911e11687631f42ac29e83e704a1ee5
  - path: .planning/milestones/gnd-application-skill/notes/phase-2/trial/evidence/results/missing-source.stdout
    sha256: e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855
  - path: .planning/milestones/gnd-application-skill/notes/phase-2/trial/evidence/results/native-denial.command.json
    sha256: 9e91127108c8b3b6a738980031c3b7ba2b709de3743491464c4c70bf1cb625b0
  - path: .planning/milestones/gnd-application-skill/notes/phase-2/trial/evidence/results/native-denial.stderr
    sha256: e496e280d9eab9bcae37a1c4f9fea81f3365e7b3aef96c749ff28443f3a7fa66
  - path: .planning/milestones/gnd-application-skill/notes/phase-2/trial/evidence/results/native-denial.stdout
    sha256: e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855
  - path: .planning/milestones/gnd-application-skill/notes/phase-2/trial/evidence/results/noisy-admit.command.json
    sha256: e58393ce467f8be405ba9bf5fab01e7953d0495aecbf26cdd380acd694285772
  - path: .planning/milestones/gnd-application-skill/notes/phase-2/trial/evidence/results/noisy-admit.stderr
    sha256: 3e0f27475c2a8709b26a30a851ef28376d6f95fb07fece917bba9abab9ae2aa6
  - path: .planning/milestones/gnd-application-skill/notes/phase-2/trial/evidence/results/noisy-admit.stdout
    sha256: c2a8bc01f5b0d9217edd44c7df02d35dd79f85481b7a22c27ccf9a9148ae30c1
  - path: .planning/milestones/gnd-application-skill/notes/phase-2/trial/evidence/results/noisy-denial.command.json
    sha256: 6e9f8a7c42e71cfd64bed76e48ec88caff798f2042104a73c13ea82d74172f77
  - path: .planning/milestones/gnd-application-skill/notes/phase-2/trial/evidence/results/noisy-denial.stderr
    sha256: 9d1a26f160596d9d2b6768194fac92846f68018e3b701f4419eb4c2ba2d994db
  - path: .planning/milestones/gnd-application-skill/notes/phase-2/trial/evidence/results/noisy-denial.stdout
    sha256: e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855
  - path: .planning/milestones/gnd-application-skill/notes/phase-2/trial/evidence/results/pin.command.json
    sha256: 6414b44d660b42d09e510780c6c08f627731c729a5baa6f84db52a5ac475fa60
  - path: .planning/milestones/gnd-application-skill/notes/phase-2/trial/evidence/results/pin.stderr
    sha256: e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855
  - path: .planning/milestones/gnd-application-skill/notes/phase-2/trial/evidence/results/pin.stdout
    sha256: 81e3dc7dae581df3aa5afe0f4ffffc4a379976b8ae287d12815abf59223b079e
  - path: .planning/milestones/gnd-application-skill/notes/phase-2/trial/evidence/results/population.command.json
    sha256: 6cb7130934870a1da9b6dbfe03bc98de36e3219c41084e1822a4cdf5672c403d
  - path: .planning/milestones/gnd-application-skill/notes/phase-2/trial/evidence/results/population.stderr
    sha256: e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855
  - path: .planning/milestones/gnd-application-skill/notes/phase-2/trial/evidence/results/population.stdout
    sha256: dd9a44c87cf240c80f6d631366e7923f192902aa38adb8b3f24b9df8505c9b44
  - path: .planning/milestones/gnd-application-skill/notes/phase-2/trial/evidence/results/provider-exit.command.json
    sha256: 2abf5d74d2f140edada9360fe86ae871463083383baa9ceb8c35f8ecee106d8e
  - path: .planning/milestones/gnd-application-skill/notes/phase-2/trial/evidence/results/provider-exit.stderr
    sha256: cdb66cf400b4bc4f98b4ffc7c471baa017fcdd83323b9af0f524309d6e8b18bb
  - path: .planning/milestones/gnd-application-skill/notes/phase-2/trial/evidence/results/provider-exit.stdout
    sha256: e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855
  - path: .planning/milestones/gnd-application-skill/notes/phase-2/trial/evidence/results/provider-interrupt.command.json
    sha256: 83c2c99bf9c052478877b386971423869af73f72328b96539f76a1911f379089
  - path: .planning/milestones/gnd-application-skill/notes/phase-2/trial/evidence/results/provider-interrupt.stderr
    sha256: a3eabcead1e7d806ad5228ed078c37d4c471332557187a726c825d9c20c3e75a
  - path: .planning/milestones/gnd-application-skill/notes/phase-2/trial/evidence/results/provider-interrupt.stdout
    sha256: e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855
  - path: .planning/milestones/gnd-application-skill/notes/phase-2/trial/evidence/results/restored.command.json
    sha256: 9c7c2325b7ac14e6a8689fe273440096588030f5a2d3efe58c9857fa7fae1b2c
  - path: .planning/milestones/gnd-application-skill/notes/phase-2/trial/evidence/results/restored.stderr
    sha256: bae27d2468977f0e88f4e847446cc9d1a0ca271f3fa9902b91534d3bbcc76217
  - path: .planning/milestones/gnd-application-skill/notes/phase-2/trial/evidence/results/restored.stdout
    sha256: c2a8bc01f5b0d9217edd44c7df02d35dd79f85481b7a22c27ccf9a9148ae30c1
  - path: .planning/milestones/gnd-application-skill/notes/phase-2/trial/evidence/results/roster-denial.command.json
    sha256: 3b78f9e05e171975a30adce365dabcdbdad309f5deeb654485a1b244b3b6961c
  - path: .planning/milestones/gnd-application-skill/notes/phase-2/trial/evidence/results/roster-denial.stderr
    sha256: de76d47c93d080fd3f99079ba52680006a5ab4abf6e108f6e16617df46f05ede
  - path: .planning/milestones/gnd-application-skill/notes/phase-2/trial/evidence/results/roster-denial.stdout
    sha256: e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855
  - path: .planning/milestones/gnd-application-skill/notes/phase-2/trial/evidence/results/unreadable.command.json
    sha256: 0711936d550555af4174f82e1b3b25036307751ec09cac5b78b4255ed41b52e6
  - path: .planning/milestones/gnd-application-skill/notes/phase-2/trial/evidence/results/unreadable.stderr
    sha256: 3cbfc9f2c9b0d94e6f6e1b71fd464fdd122100a83a11f5301d0261e1bea501fb
  - path: .planning/milestones/gnd-application-skill/notes/phase-2/trial/evidence/results/unreadable.stdout
    sha256: e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855
  - path: .planning/milestones/gnd-application-skill/notes/phase-2/trial/evidence/results/validate.command.json
    sha256: 508210afe0fe9a61b774b6d387455efefb1c2400b85c2b1f2e241774ff4e2003
  - path: .planning/milestones/gnd-application-skill/notes/phase-2/trial/evidence/results/validate.stderr
    sha256: e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855
  - path: .planning/milestones/gnd-application-skill/notes/phase-2/trial/evidence/results/validate.stdout
    sha256: cd6490ba69710277e02e3bc832908bb89668e350c94dc6b89983f8ee766d6b47
  - path: .planning/milestones/gnd-application-skill/notes/reviews/phase-2-gnd-panel/FINDINGS.md
    sha256: 254eab2dafffdfb2304524486d0327f205bb7b2674a51506c8b659ea02eabf1c
  - path: .planning/milestones/gnd-application-skill/notes/reviews/phase-2-gnd-panel/PANEL-REVIEW.md
    sha256: 2fa23d518b2d5c4821c8e68b13ac74691d8261d992259acf5a1bd6f67a6cde65
  - path: .planning/milestones/gnd-application-skill/notes/reviews/phase-2-gnd-panel/delta.md
    sha256: 2887945d3b8d28da0006d000cac34309f31a5e5661638947faf7c4ecfdb6d1f6
  - path: .planning/milestones/gnd-application-skill/notes/reviews/phase-2-gnd-panel/panel-summary.json
    sha256: 8e806a3c3529bf343f37745f42f4b180fe1dea1833487c424c8a466af83faf93
  - path: .planning/milestones/gnd-application-skill/notes/reviews/phase-2-gnd-panel/request.json
    sha256: 87821a580c04591d69a1f621ba136c08bdc61b3fd3d91a2bc9d1694ade26602a
  - path: .planning/milestones/gnd-application-skill/notes/reviews/phase-2-gnd-panel/results.md
    sha256: 655437b6d51cce594a0840735bd37d0706795fac2cf9a3585a1a62aa280e1862
  - path: .planning/milestones/gnd-application-skill/notes/reviews/phase-2-gnd-panel/run.json
    sha256: 5f855afe26a8886cfded9d837aa6cff64afde1ba3ca501cc365d101e9b289769
  - path: .planning/milestones/gnd-application-skill/notes/reviews/phase-2-gnd-panel/spec.md
    sha256: 26aa7cfa457df08a29cd9b5a68e9e530bc23de5725b50d01927229a91630ec40
  - path: .planning/milestones/gnd-application-skill/notes/reviews/phase-2-gnd-panel/synthesis.json
    sha256: 113b90e68bcd092e1c69b0c5ae63e8b14e156a22337052e4c38e1870210d5f4a
  - path: skills/gnd-application/SKILL.md
    sha256: fe0269a7b6a67505d0951e45e33100cbcaaa76de6a4620c65a154eb96471d4e9
  - path: plugins/dvtm/skills/gnd-application/SKILL.md
    sha256: 1c99182376a02c56a043aafdc60345f4898aace722d6ed2554a6b35bd7d3d2de
  - path: plugins/dvtp/skills/gnd-application/SKILL.md
    sha256: b544072210f6df46890e65e41667913d728cf512ee24c5efcd8a3a615a2b9a28
  - path: plugins/dvtm/.claude-plugin/plugin.json
    sha256: 840f6072cd928279e9ecb3dca403509c725706d143beb1d381bd58c58e078c1f
  - path: plugins/dvtp/.claude-plugin/plugin.json
    sha256: d9cf75da2a4205e193da4d8290ab1e19eaec4805fb031f9e21a3fc3482143ca9
  - path: devtools/PLUGIN_VERSION
    sha256: fa4d41cfe3c4259a2b12c4198a0d6406a70a6d45ff5e76e055968e83a48c8594
  - path: devtools/build_plugins.py
    sha256: 38f5073e05b84af010f3c9997b2e706de41d962cf84d143ad9cfdee7994e9155
  - path: examples/milestone-project.devtools.toml
    sha256: 1814d283ebb8ae71827cde907142deffc75164c3d5289a46102c70ab13e53579
  - path: examples/phase-project.devtools.toml
    sha256: 1710df8839d8261b734bb3477ac1764bfee21a996bdbd2afa94d556f2563a350
  - path: tests/test_plugins.py
    sha256: 4ca27e89a6261bf359e3caa61b11b88417aa6308f9b9ee7ab69cf266253f599c
  - path: tests/test_sync.py
    sha256: 1f10799554883b7cad8023ca44579f5d20264e446fe88ee9c895958a27c819f4
  - path: README.md
    sha256: 2747c43b4ee12b061595943187498160ed02ab7f9460ae456fcf5f74a262f2b8
  - path: docs/adopt.html
    sha256: e2cef764dff958f1052cdbffca227443a5ef623c12e4c2c10b3faf3cd8e6c18d
  - path: docs/index.html
    sha256: 329d33316b3bc52d6ddf3808dfbcd9dad4e1b64f6b277ae8f697564177766518
  - path: .devtools/ontology/reviews/plugins.build.json
    sha256: 0c9265d64e6afb2b00900e585586577cdae7aa065a5e9df0efc081a3de417fd7
  - path: .devtools/ontology/mappings.json
    sha256: 675e04789e80da0feb8de6542d7f7b04e544a0e3039a23ab92fd1e062a44ffae
---

# Installed GND application skill and independent badge trial

The opt-in gnd-application skill ships in both plugin distributions and both example sync configurations. The two installed plugin copies add their distribution-specific installation note to the same canonical guidance. On a new badge-entry plan, the independent consumer produced a GND model, generated application, evidence of bound roster lookups, and a requirement-by-requirement verdict. The independent replay matched all 26 expected command exits.

## What shipped and why

Issue 113 asked for a workflow for new GND applications that uses native behavior first and binds nameable project computations where needed. The observed direct-call refusal, hypothetical post on a violation, missing versus false observation and direct stdout leak account for the wording in skills/gnd-application/SKILL.md. The skill asks for an approved plan, an empty destination, a pinned GND revision and explicit sources for host observations. It reuses GND modeling, code generation, conformance and transition verification. The builder and sync examples handle packaging. The final canonical skill is 129 lines against the 80–150 line estimate. The badge adapter is 164 lines, its replay driver is 196 lines and the tracked trial contains 114 files including each command and both output streams.

## Measured criteria

- P2.1. The consumer used a fresh local cache installation and an empty app directory, given the pinned tool, installed instructions, badge plan and evidence path. It generated and ran a badge application without author coaching. The independent generation trial preceded the later fault-injection repairs. A second clean U1 consumer used the installed instructions with only the extension and membership contract. The fresh archive replay at 571c60a9 reran the standalone control, manifest generation, model validation, both conformance checks and the public entry point.
- P2.2. The approved plan and report each have exactly B1–B5 and U1. An enrolled person on the roster was admitted. Changing the roster alone denied and then restored entry. An unenrolled but rostered person was denied on the native precondition. These came from GND verdicts. Missing, unavailable and invalid observations were retained separately. The initially empty, covered entry relation was verified. U1 was unresolved because the service requires a bound String and returns Boolean. The unsupported query exited 1 and the supported counterfactual exited 0. The supported plan is complete and the extended plan is incomplete.
- P2.3. The distribution cases first failed on the baseline and then verified both plugin copies and both sync configurations. Generated bytes, strict component index, reachability, staged checks and range checks exited 0. The owner approved the plugins.build assertion after the source changed. The CI admission command exited 0 on the committed ruling. The local release counter was bumped to 0.1.91 above the observed 0.1.90 tag.

The four measured phase 2 driver turns recorded successful entry and completion checks. Observations were 26 for authoring, 15 for the independent badge trial, 26 for the CLI repair and 14 for the independent U1 repair. Only the newly created worktree-scoped phase sessions supplied capture evidence. Private identifiers are elided in the command above.

## Review and findings

Five of six GND reviewers returned valid responses for 87b3a39e, meeting the owner’s quorum of three. The independent panel examined a selected packet. Two reported blockers did not reproduce in the pinned Git tree. Its test module compiled without error, and the full trial archive contained the fixtures and replayed successfully. The U1 import dependency did reproduce and was repaired at 571c60a9. Factory handling and noisy providers were verified in 82da231d. The panel did not read these later bytes. The revised standalone trial, counterfactual and clean-copy replay are the regression evidence for the repairs. See the findings ledger for the disposition of all eleven concerns.

## Refactoring review

None needed in the shared builder, sync tool or GND runtime. The requirements changed only the existing registries and instructions. The two demonstration hosts have different input models and output contracts; with just two independent examples and no shared downstream runtime dependency, the phase leaves the implementation with each consumer. The standalone capability check intentionally has no import from the badge app.

## Boundaries, refuted premises and open questions

The original U1 signature check depended on the supported app and could not run alone. The corrected control derives compatibility from declared inputs and outputs and verifies the opposite result for a supported query. The phase does not establish unbound enumeration, a native engine callback, live roster integration, a registry installation or platform-wide CI. The one-candidate operating boundary for previous provider isolation continued to matter for the second application's synchronous CLI. Neither finding widened the approved scope. The milestone close owns the broad-suite evidence, remaining question sweep and separate panel ruling. No phase acceptance blocker is carried.
