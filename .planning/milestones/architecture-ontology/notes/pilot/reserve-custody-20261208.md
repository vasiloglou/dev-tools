# Phase 1 reserve baseline custody receipt

Attested by Codex gpt-6.2-astra, 2026-12-08. This reserve run fulfills the owner's bounded repair and authorization for agent adjudication. The original run and its limitations remain sealed and recorded. The implementation chat received only aggregate findings. The phase 3 blinded decision reader has received nothing.

## Independent source discovery and adjudication

A fresh Claude Fable 5.2 source reader, session `07a946d9-de55-491f-b841-572430bc46ca`, received the reserve questions and response schema. Its isolated, read-only workspace contained the entire committed component catalogue and full contents at **all 24 counted module paths**, selected mechanically from the pinned component-to-module inventory. One tracked symlink was materialized as its pinned target bytes. The same 25-file manifest verified before and after the review. All 17 non-subsystem entries and the subsystem entries were available. No source was selected around the custodian’s expected answers. The reader could search competing implementations with Read, Grep and Glob. No key, prior projections, old prompts or baseline retrieval outputs were supplied. The reader reported no prior exposure. The invocation reported 12 turns and zero permission denials. This establishes availability of all sources, without claiming that the reader read every line.

Astra had seen the previous run, designed the reserve prompts, and labelled them before inspecting Fable’s responses. The same agent authorized for source custody also adjudicated. The readers agreed on all classifications, ordered endpoints, relation labels and dispositions. All 20 retained, zero disagreements and zero unresolved. Both readers independently resolved all four unique expected endpoints. Source citations and both original labels were retained. The development-only negative endpoint `pilot.absent_component` was confirmed absent from the catalogue.

The reserve contains 12 ownership, four related, and four unsupported prompts across four scored responsibility families. Family/endpoint intersection with all three named public control families was zero. All reserve prompts were distinct from the original questions and the checked public examples. Each unsupported prompt shared project terms but asked for a capability absent from the catalogue. Original key and independent labels were frozen before any reserve search. Agent agreement is the pilot’s authorized adjudication mechanism. No human review effort was measured.

## Baseline and independent rank inspection

Pinned commit `314499028d906e3ef41633959ef3b7af95fc7f5d`, tree `c14d3dc5eb7511086921ee6b780a42d74c82a144`. Shared public INPUTS.sha256 SHA-256 `d00174e4158c3a7d828bc42f26e1699b5a370a8b45ddf0e3b49211bdac478c4b`. Interpreter Python 3.12.13, with its libexec bin directory first on PATH. A private XDG cache and disabled bytecode writes kept the checkout clean. All 40 searches exited 0. Clean-tree and input-manifest checks exited 0 before each run. All 20 transcript pairs compared byte-identically. Clean-tree and retained-manifest checks also exited 0 after replay.

Independent post-freeze rank reviewer Fable 5.2, separate session `d0a46814-217c-4061-bfc0-3a456733de13`, received only opaque case IDs, ordered hit types and identifiers, and module-to-component mappings. The tool-free reader reports projecting by hand. All 20 projected arrays matched in membership and order. The complete raw response envelope is retained. The single fenced JSON object was extracted from response text, then serialized using UTF-8, sorted case keys, two spaces of indentation, unchanged ranking array order and one terminal newline. The normalized comparison exited 0. Raw response text SHA-256 `d902fde558150c6a25827dfc50cd1cc51ec0dc37695bfc7ac8c315db3de44ff1`.

| Baseline measurement | Result |
|---|---|
| Ownership expected first | 6/12 |
| Ownership expected in first three | 9/12 |
| Both related endpoints in first three | 0/4 |
| Unsupported query with empty projected list | 0/4 |
| Typed relationship explanation | Unavailable |

## Commands and elapsed time

Placeholders below name private shell variables, file descriptors and paths retained in custody. The original absolute plaintext workspace location, ciphertext path and key material are omitted for custody. Source preparation checked all 25 member bytes against the pinned Git revision; an initial check treated the Git symlink blob as source bytes and stopped before any reviewer run. The corrected preparation checked the resolved committed target and exited 0. Review workspace files were read-only. Both reader commands exited 0.

```sh
shasum -a 256 -c "$READER_INPUTS"
claude -p --model claude-fable-5-2 --safe-mode --tools Read,Grep,Glob --allowedTools 'Read(./**)' 'Grep(./**)' 'Glob(./**)' --permission-mode dontAsk --permission-prompts none --strict-mcp-config --mcp-config '{"mcpServers":{}}' --setting-sources '' --no-session-persistence --session-id "$LABEL_SESSION" --output-format json < "$LABEL_PACKET" > "$LABEL_ENVELOPE" 2> "$LABEL_STDERR"
shasum -a 256 -c source-prelabel.sha256
shasum -a 256 -c freeze.sha256
test -z "$(git status --porcelain --untracked-files=all)"
shasum -a 256 -c /private/tmp/arch-pilot-run/notes/pilot/INPUTS.sha256
python3 plugins/dvtm/skills/components/scripts/components_index.py search --limit 20 "$question"
cmp "$BASELINE" "$REPLAY"
claude -p --model claude-fable-5-2 --safe-mode --tools '' --strict-mcp-config --mcp-config '{"mcpServers":{}}' --setting-sources '' --no-session-persistence --session-id "$PROJECTION_SESSION" --output-format json < "$PROJECTION_PACKET" > "$PROJECTION_ENVELOPE" 2> "$PROJECTION_STDERR"
cmp manual-projection.json canonical-custodian-projection.json
shasum -a 256 -c baseline.sha256
shasum -a 256 -c replay.sha256
/opt/homebrew/bin/python3.12 seal.py
```

The first projection parser encountered explanatory prose after the fenced JSON and failed before comparison. Extracting the sole fenced object preserved the original response and produced an exact match. None of the cases was rerun or replaced. Agent/command wall time from private workspace creation to verified durable archive was 3.25 minutes. Question/source preparation through question-file write took 0.82 minutes from workspace creation. Fable source review took 52.43 seconds, freeze through second search manifest 3.57 seconds, and Fable rank inspection 10.75 seconds. Intervals overlap with independent work. Completed archival verification at 2026-12-08T06:07:37+00:00. These timings are agent and wall-clock measurements.

## Durable custody and replay

Both private runs were retained in a new AES-256-GCM authenticated archive in the owner’s private Application Support storage, outside the shared checkout. A dedicated random 256-bit key was created in the local macOS Keychain with device-only, unlocked accessibility requested. The retained local helper reopened the ciphertext using the Keychain item, compared restored archive bytes to the input, and verified each of 136 private member digests against the enclosed manifest. The operation exited 0. The temporary packed plaintext and its readback were removed. Original private run files remain unchanged. Encrypted archive SHA-256 `142780ea2781a55f4f0cd163008f16470fa2bf0974d7fa57230158ada714233a`. Archive member manifest SHA-256 `98e9bf86f16d30342d1cc0e90fb3a24da32ff1333f837f91c2ff82ccefc46797`. Retained recovery helper SHA-256 `76da3e47b46853c296d6d39fa8d1a64453a0757021202e4e2af168889140bfbb`.

Resumption on this Mac can verify the archive digest, recover the dedicated Keychain key via the retained helper, and validate the internal manifest before replay. Successful local decryption was tested. Cross-device recovery and protection against processes running as the same unlocked OS user are outside the demonstrated custody guarantee. No recovery secret or private artifact location was provided to the implementation chat.

## Aggregate evidence digests

| Retained evidence | SHA-256 |
|---|---|
| questions.json | `cd8d183308e71efee7c3c7853748c353fd5d22d7631e0a16799d007d4e54a240` |
| families.json | `efe6883259555031c27999ff08f4dd330b5cdef385f2ad72f8f85941e5f39404` |
| source-original.json | `806ea5c85d633b9855808edc17b66b34b26db82e40c740140dc5f3364156834b` |
| reader-original.json | `6674cc4f37826dd29490f5707af6c3188e7b11214d1a417f1e954e63ac4fc87a` |
| adjudicated.json | `21c4d1514b1d38f1c595b012b5adb507fa917a1112dd4e778d4a5d873779e999` |
| freeze.sha256 | `8a80cf93fe0da3a79b6983cf14258a720831bbfd09c429030200108162b173e0` |
| access-log.txt | `ee899c165985c6d2d73444006e8a6bec49a03f85dd7dc5168deb0e239b4875fe` |
| baseline.sha256 | `f7b71b8c53d356365f3c77ec1f8ebc08467e5ca4d6394c993be0357e445ef1cf` |
| replay.sha256 | `75d8ac61a9ac43c2d3f3cbec975f02c06f37551da1d3ca600d8f157239b5b4c5` |
| reader-inputs.sha256 | `74e0ee0a742392e9f0fbe6105e53d9ce5918109ba8854fa1f73f8d4a5e36c267` |
| label-packet.txt | `7c5ba54a807a1bfbbb4d60efe70c3a7cb0a71520c918033420524f8885130636` |
| label-envelope.json | `de4d6e8b45c46f8cc7e0481e8945157a6486a91ee29e8a44cbe71056366919e5` |
| manual-packet.txt | `f0e4ee8794d4a359546971351684a0840ce712fb21c97973884ad0dd586f6ab0` |
| manual-envelope.json | `739008797601649cf012d502b97060d59d4d65ebe63ab4c2dece4e15e1bc3813` |
| canonical-custodian-projection.json | `3d1908708af2d74a4eef69640d3944bf535f79efad9c8e92ca7c82342d2db2bd` |
| manual-projection.json | `3d1908708af2d74a4eef69640d3944bf535f79efad9c8e92ca7c82342d2db2bd` |
| baseline.py | `75eaf1c49ce03b36daf09742a315d54a81f585e34a89039e1b222694258764f9` |
| seal.py | `a1194d781f5ef1d0cf29e85fabeab2a0ae9eaef867804fccaf1a60a2a05b7fc6` |
