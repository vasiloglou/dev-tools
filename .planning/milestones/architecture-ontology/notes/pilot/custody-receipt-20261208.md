# Phase 1 sealed baseline custody receipt
2026-12-08. Attested by Codex gpt-6.2-astra, delegated source labeller and custodian. Fresh independent label reader Claude Code claude-opus-5-5, session `1535839e-df33-45f7-8514-10733828f679`. Separate generic-function author session `36f88a56-b34e-4db6-821b-f9a19b4cfa6f`, same model. The phase 3 blinded decision session has not started. Vocabulary author and ranking implementer are the excluded implementation chat. No case-level information was returned to it. Both label readers inspected pinned source before seeing retrieval results. The independent reader reported no prior exposure. The custodian had seen the public controls and phase spec. The independent reader saw the complete canonical responsibility census, selected numbered source excerpts and questions, without the original labels or ranking output.

## Source and custody checks

- Commit `314499028d906e3ef41633959ef3b7af95fc7f5d`, detached, tree `c14d3dc5eb7511086921ee6b780a42d74c82a144`. Reference root `/private/tmp/arch-pilot-run/reference`. Input manifest `/private/tmp/arch-pilot-run/notes/pilot/INPUTS.sha256` SHA-256 `d00174e4158c3a7d828bc42f26e1699b5a370a8b45ddf0e3b49211bdac478c4b`. Interpreter Python 3.12.13 with `/opt/homebrew/opt/python@3.12/libexec/bin` first on PATH. Local cache under the private directory. Python bytecode writes disabled.
- 20 cases comprising 12 ownership, four related and four unsupported. Three scored families, four unique scored endpoints. The scored families and endpoints had zero intersections with the frozen public family set, including the queue control and its review machinery. The four unsupported questions shared project terms and requested capabilities absent from the complete canonical census. Manual semantic inspection and exact-text checks against public fixture, index search cases and queue rehearsal found no overlap. Both readers resolved all expected endpoints. A public development control, `pilot.absent_component`, was rejected as missing from the pinned catalogue. Both source readers recorded evidence and reasons. All 20 retained, zero disagreements, 20 adjudicated and zero unresolved.
- Original labels and family key sealed before any searches. Read-only frozen originals and frozen adjudicated key. Restricted mode-0700 directory outside the checkout, files limited to owner access. Same-user filesystem permissions provide procedural separation; they cannot exclude other processes running as that user. Private inputs and outputs remain in temporary local storage pending future candidate freeze; OS cleanup is a retention limitation.
- Two independent baseline implementations of the endpoint projection agreed on 20/20 lists. The second implementation was authored by the same independent Claude reader model from an entirely synthetic example and run locally. No Claude reader manually inspected the actual rankings. The attempted separate fresh projection session was blocked by automatic approval review before transmission. This leaves the literal two-reader ranking-inspection requirement pending owner disposition. Manual external inspection requires explicit authorization to send the fresh Claude projection reader only opaque case identifiers, ordered hit kinds and identifiers, and module-to-component mappings; it requires no questions, source bodies, transcript summaries or answer key.
- Ownership top one 6/12, top three 8/12. Related cases with both endpoints in the top three 1/4. Typed relation explanation unavailable in the comparator. Unsupported cases with empty projection 0/4. Abstention is measured as empty endpoint output. These counts describe this small directional corpus.

## Command exits

Executed from the pinned root using the private working directory for evidence. `question` is the exact JSON string for each opaque case identifier. `BASELINE` and `REPLAY` identify corresponding raw stdout files. stderr was separate.

```sh
test -z "$(git status --porcelain --untracked-files=all)"
shasum -a 256 -c /private/tmp/arch-pilot-run/notes/pilot/INPUTS.sha256
python3 plugins/dvtm/skills/components/scripts/components_index.py search --limit 20 "$question"
cmp "$BASELINE" "$REPLAY"
python3 plugins/dvtm/skills/components/scripts/components_index.py facts --modules
```

Clean checks before each search run and after replay exited 0. Input-digest checks before each run exited 0 for all 27 entries. The two search runs exited 0 for all 40 invocations. All 20 byte comparisons exited 0. Fresh facts export exited 0 and matched the saved inventory structurally. Label packet sent with `claude -p --safe-mode --tools '' --strict-mcp-config --mcp-config '{"mcpServers":{}}' --setting-sources '' --no-session-persistence --session-id "$LABEL_SESSION" --output-format json < label-packet.txt`. Initial sandboxed attempt exited 1 with zero API usage; local-login invocation exited 0. Generic function invocation added `--model claude-opus-5-5`, omitted explicit session id, and read synthetic instructions alone. It exited 0. Elapsed times are wall-clock observations, not human effort. No human labelling or review time measured.

Measured wall time from custody-directory creation to original-label write was 0.39 minutes (excludes earlier public source inspection). Claude label invocation reported 0.42 minutes and generic-projector invocation 0.05 minutes. Both complete search runs including gate and comparison processing from label freeze through replay manifest took approximately 0.07 minutes.

## Frozen and retained evidence

- questions.json  `a5c8a5ec056a25d6e6f896a29070da858b4e86ab83a449bcc4593b36a436739e`
- families.json  `b937421166c4f0701df176d2465b8d1868866eadad3dd89c19c31bf4a68ee302`
- source-original.json  `29647b2e431b56f99128f612206b866bb7efd300939b3e4c6fd9de69646fbd9d`
- reader-original.json  `b4f57f9e38b52ab4c7695d5a9acb4f5cf96a14905999dc9676c07160b0d701dd`
- adjudicated.json  `429d0b80ab6e401b107803c1f4464a7823076154bfc999eff597a760c7edae18`
- freeze.sha256  `2d8ac509a1a2e2853e048960ef9f5dd9bbafee511b69ad365198ed71dd439ffc`
- access-log.txt  `2776ff65276eac654a9aea0bc40528f4ca1b8a466e7147d14cbc2a437d2c9857`
- baseline.sha256  `9db19d660b9e9aded03bb168817b85fee880c497dc6c474300784313d9f1b8bb`
- replay.sha256  `0b6ca7b43a32e38d5526cc3bb5b264141a23c0ffba678cfbb27ec9ac8f7cd889`
- custodian-projections.json  `41f7d96b15d4b944cf81e9d0434951e9b9016067409d1d20c884c3997185f057`
- reader-projections-local.json  `41f7d96b15d4b944cf81e9d0434951e9b9016067409d1d20c884c3997185f057`
- reader-projector.py  `8e96dc2aa055ccb7f3cf1f80f483bd2e3aa8b6b37ea7ef68bf4345b6abd14d2e`
- label-packet.txt  `b8a05126a69af25250d0008244a50d6fdbec370e8e027ab27709f30ebe61f11d`
- label-auth-envelope.json  `6585200904552f61741fd5379f600a1d59ed8f3247c0cab7868bb40b5e183547`
- baseline.py  `75eaf1c49ce03b36daf09742a315d54a81f585e34a89039e1b222694258764f9`

Electronic attestation by Codex gpt-6.2-astra. The digests identify the retained private artifacts. The custodian supplied only aggregate results to the implementation chat. The private manifest and replay inputs remain sealed.
