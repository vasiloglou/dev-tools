# Phase 6 paid trial

One owner-authorized qwen/qwen4-max run, with --request, --one-round and a local cap of 1. The scratch brief requested adjacent run-length counts over a one-shot iterable. The primary used itertools.groupby and the trial supplied its own implementation. Both empty-input and nonadjacent-repeat tests initially failed on the fixture stub. The supervisor's test was python3 -B -m unittest -q. The only permitted path was runs.py and the maximum was fourteen added lines.

The phase plugin's installed coders_tool.py previewed 06-01-T1 for codex/gpt-6.2-astra before the launch. The trial used the exact phase 5 Qwen command with the selected model, its configured DashScope route, an isolated Qwen configuration and the unchanged brief on stdin. The Qwen stream identified qwen4-max. The launched script SHA-256 was 8ac961f2915d4359cf9c6b7af482f91a0f4432d11e6100c8a04baf7987558bac. The repository retains the launch digest and measured output. The exact runner source was not retained. The committed runner was verified by offline replay after repairs. There was no second provider call.

## Measured result

```json
{
  "version": 1,
  "task": "06-01-T1",
  "coder": "qwen/qwen4-max",
  "primary": "codex/gpt-6.2-astra",
  "base": "108c1a852b927989bbe027a7c2b0f98dc88ac478",
  "brief_sha256": "d896a0fa50c50c948e75c1fa5bd1cab6716ff238e0cd9148704b6f848fa3fa72",
  "patch_sha256": "75eed59e2099c46dcf3e94b5773d74124d264edab99257fa64ac1681d096a7a3",
  "transcript_sha256": [
    "5e54ca9e83e8d2b37dea3bc5ff218725b8566812c5272e0a590aaddc7cb6ad60"
  ],
  "rounds": [
    {
      "version": 2,
      "trial": true,
      "task": "06-01-T1",
      "coder": "qwen/qwen4-max",
      "run": "trial/qwen/qwen4-max",
      "round": 1,
      "cli_exit": 0,
      "scope_exit": 0,
      "test_exit": 0,
      "kept": false,
      "added": 7,
      "outcome": "accepted",
      "seconds": 29
    }
  ]
}
```

## Primary state before and after

The supervisor measured git rev-parse HEAD, git write-tree, all refs, registered worktrees and SHA-256 of each staged, unstaged or untracked file. The after comparison excluded exactly the result JSON and patch in the previewed directory. It compared the actual maps before importing. Both measurements were equal, including the existing modified rounds file, staged primary source and untracked note. The raw transcripts belong to the local evidence cache.

```json
{
  "head": "108c1a852b927989bbe027a7c2b0f98dc88ac478",
  "index": "c12561de060f9001ea2045fe05d5a74d2d94e046",
  "files": {
    ".devtools/coders.local.toml": "311fd77e717d7887f126e05bce193e340e797f4dc50ca018199143c75eb22464",
    ".planning/phases/06-compression/coders-rounds.jsonl": "cfc8650e507b11698f56e340e932ab236c44b78718123c5a96963b6331cc64c4",
    "local-note": "77634a07f3a13b2aa6b573fc2e8924975babe990479b8ba93682aca1b21e82b3",
    "runs.py": "9176880ee6ee891054625aa2750459034da8fd7d4471df5ad88de80445774f04"
  },
  "refs_sha256": "75fda95eac89f476a5e4bba4b3f6b1fcd8b70c2a4bddf454daf5e1c9a9afaa07",
  "worktrees_sha256": "ebfea1e16c8067295c1353ff299834846ee6951912f3c99c3051ce10dfc205be"
}
```

## Report after separate import

```text
trial coder	runs	success	paired tasks	primary added	trial added	unmeasured
qwen/qwen4-max	1	1/1 (100.0%)	1	4	7	0
```

## Replay after the review repairs

The supervisor replayed the retained patch through the repaired built runner using a local fixture executable, the original task commit and the same dirty primary inputs. The fixture checked the original brief digest. The runner produced the same patch digest, added-line count, coder and all three exits. After separate import the reporter counted one primary round and one successful measured trial. No external service was called for this replay. The original before/after evidence and paid-run digest above retain their original scope.
