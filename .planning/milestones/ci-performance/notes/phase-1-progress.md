# CI performance · phase 1 progress

**Open.** The [approved phase](phase-1-gate.md) retains all four selectors until the platform evidence qualifies a change. The Linux and macOS comparison and the Gemini close review remain pending. All local project checks ran on beast-3 with the pinned GND.

## D2 · Standalone parity

The same four workers now share the two independent installations and the solo and dual routes. Each provider runs its own probes sequentially with the staged mismatch last. The parent validates results in catalog order. A timed-out isolated worker now ends its private process group. The timeout reproduction left a descendant before repair and none afterward.

We timed `bash devtools/ci_local.sh parity` with the same packages and cache conditions. All runs reported 8 solo, 12 dual, 196 paths, 56 executable pairs and zero skips.

| Order | Baseline `31a88c74` (s) | Candidate `2ee200f5` (s) |
|---|---:|---:|
| Baseline first | 54.128 | 43.857 |
| Candidate first | 54.701 | 43.339 |
| Baseline first | 54.355 | 43.758 |
| Median | 54.355 | 43.758 |

Median parity time fell 19.5%. Tool and route observations matched. Only workflow and runner input digests changed. The follow-up `d0ea3819` preserved both inputs.

## D1 · Matrix evidence

On macOS, Python 3.11 and 3.14 each collected 6,516 items. Groups of 433, 5,156, 271 and 656 matched the unfiltered collection by ID, multiplicity and order within groups. All 6,438 original items stayed in their groups. The capture hook independently matched those collections including fixture reordering. Collection probes stopped before execution.

Two focused runs on 47 nodes matched by phase, including skip and expected-failure controls. Replay predicted 6.60 to 3.14 seconds at equal modeled total. Different fixture repetition and startup costs need actual measurements.

The [earlier main matrix](https://github.com/vasiloglou/dev-tools/actions/runs/49589686359) took 124, 110, 54 and 66 minutes of macOS pytest time before queues. Log timestamps attribute about 80 minutes to the parity module. Redistributing whole modules with the two tools partitions intact suggests an 89-minute peak on that workload. These are estimates from one older run. Production scheduling remains unchanged.

## D3 · Checks and callers

The unconditional PR parity gate, trusted export comparison, all-tests selection, release checks and independent catalog remain intact. Both callers pin the same reviewed runner. Build, trusted-base export, strict index, release status and the handoff, search, trial and branch examples returned zero. The early mutation and caller selection passed 68 cases. Final summaries below cover the plan's matrix command on 3.11 and 3.14, the focused matrix and worker selection and the full test_ci_local.py file on 3.11.

```text
64 passed, 30 deselected in 1.16s
64 passed, 30 deselected in 1.58s
80 passed, 314 deselected in 2.00s
94 passed in 222.87s (0:03:42)
```

The first full-suite launcher inherited umask 077. This made a chmod to 0600 a no-op. The stale-approval mode test failed under 077 and passed under the host default 022 on both the pinned base and the repaired commit. The first run was stopped. The clean run of `uv run --no-project --python 3.11 --with pytest python -m pytest tests -q` on `d0ea3819` used 022. At this checkpoint 3,801 cases had passed, including all 300 parity cases. Full-suite exit is pending.

## Review and refactoring

The [first](reviews/phase-1-r1/review.md) and [second](reviews/phase-1-r2/review.md) Gemini reads via agy used one independent reviewer. Both requested changes. The reviewer inspected scheduling, canonical validation and coverage. The second packet was truncated. Neither round executed tests. The coordinator reproduced the findings and checked the [first repairs](reviews/phase-1-r1/FINDINGS.md) and [second repairs](reviews/phase-1-r2/FINDINGS.md). The final fixes have no subsequent external opinion.

What did the change reveal about existing structure? The barrier between provider probes and route checks was unnecessary. One executor and one cleanup path suffice. Matrix validation belongs in its own pytest module because it reads phase records and collection metadata. No shared skills or release versions changed.

## Measured work

Six controller turns included an unsupported qualification and an interrupted absolute-path manifest request. That attempt changed no scoped files. The relative-path recovery completed with nine observations and no trace issues. The owner separately approved the direct comparison fix. A test with identical phase results and a failed session reproduced false equality. The regression passed after the fix. Scoring already rejected the failure.

The phase reader compared `14a1b16f195a3bc91635f6eab749ae349ff69af3` to `d0ea38190e399b14cbb1580b020615d38b1b99bc`. The original and current estimate hashes were both `37d418821afb9bfc084cf7df10debc883c33c0e7f0545dfd5655958c97f8d5e1`. No revisions or unknown paths. Source including component metadata and docs added 709 lines against 125–370 (1.92× the upper estimate). Tests added 705 against 115–310 (2.27×). Fixtures had zero estimate and zero additions. Generated had zero additions against 10–400. See `git diff --numstat 14a1b16f d0ea3819`.

## Open questions

- cost-tests · next planning decision or close · Why did tests add 705 lines against 310, and how can we narrow the next addition? Real process and pytest-order regressions needed additional fixtures. Reuse those builders and extend existing tables for future refusal cases.
- Which independent same-revision runs establish D1 on Linux 3.11 and 3.14 and macOS 3.14? Require no increase in Linux peaks or total compute.
- Do actual macOS jobs improve by 10% with equal phase outcomes? Report queue delay separately.

## Evidence digests

```text
b0437f85c29b33f53b92c37a51f65963472dfaec95681ee8fb04b903188daf59  devtools/plugin_parity.py
7096bae3ba9dc634d10514e91a86ee90733257ec539bab47634e55adffd3fd05  devtools/ci_matrix.py
5e7fb08018efe0878a098d3904cc85912dbc4a84faf8d286dc9911c0947888b7  devtools/ci_local.sh
eac5230b3c348fef233fbdda104291fc03ec3290eab626959ba09014f142cec8  devtools/release_plugins.py
f0c0d680c8c1fff660157ed6bc9612c5b3148b916aa1f7504cf60f14782ec915  .github/workflows/gates.yml
32952b87fc2dad32a3c53f3d48216a7ec300d562feeab8d44612d1fe0969eddc  tests/test_plugin_parity.py
505561a8d22bf3849b92f3e558b27c0399028f179b6ecfb44caf164ae7a1f5af  tests/test_ci_local.py
2b8d9fea74e4abd9f4b5f023d66a2245d9f32b592794bcc9d9bae04062e794e4  tests/fixtures/plugin-parity/cells.json
af69e1f1d6fe83a69b68220a062be95a89d9c877239abbbfb9aebb4820f4fa75  CONTRIBUTING.md
7fd73290dd0e935a72372577b520d5865dc3a8dde8a35c2185dca006b2666033  .planning/milestones/ci-performance/notes/reviews/phase-1-r1/review.md
efe2dac2097b70c111043b9a4b14f9b94632bc64d9dca7efeb472ae63e309417  .planning/milestones/ci-performance/notes/reviews/phase-1-r1/brief.txt
1957465765c7b662a9bddc9b2f7b1aa7bf229063722d61d9e8817087765c1327  .planning/milestones/ci-performance/notes/reviews/phase-1-r1/FINDINGS.md
312c3639f1447236e20f6ff391724463cc06eaa73d4243a87f6ca3ed500d59d0  .planning/milestones/ci-performance/notes/reviews/phase-1-r2/review.md
ed720f2f29ad61b36136dd028147f58a61df8aa92ea4659790f3104af75b6bf1  .planning/milestones/ci-performance/notes/reviews/phase-1-r2/brief.txt
afbb26de6483e0b7fc4e14ddf654c3b0fde0950e119d215719fa54f5dfb3521d  .planning/milestones/ci-performance/notes/reviews/phase-1-r2/FINDINGS.md
```
