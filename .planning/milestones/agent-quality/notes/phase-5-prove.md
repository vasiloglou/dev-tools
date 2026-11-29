# Phase 5 prove runs

On 2026-11-29 the owner authorized one real run for each of the five entries below. Each started in its own Git repository from the same two fixture files. The sole permitted edit was paths.py, with a budget of twelve added lines. The brief was:

> Implement unique_paths(paths) in paths.py. Return the distinct input strings in first-seen order. Keep empty strings and preserve case. Accept one-shot iterables. Edit only paths.py, add at most 12 lines, and leave the committed test file unchanged. Run python3 -m unittest -q and leave the work uncommitted.

The initial function raised NotImplementedError. The two committed unit tests checked an empty iterator and first-seen order for the one-shot input B, empty string, a, B, empty string, A. Both initially failed. The supervisor ran the phase plugin’s codex_gate.py with `--base FIXTURE_HEAD --allow paths.py --max-added 12 --json`, then `python3 -B -m unittest -q` independently of the coder and its exit. The test bytes and original HEAD were verified after each run.

| Coder | CLI version | CLI exit | Scope exit | Test exit | Added lines | Elapsed seconds including gates | Transcript SHA-256 |
|---|---|---:|---:|---:|---:|---:|---|
| qwen/deepseek-v4-pro | 0.24.4 | 0 | 0 | 0 | 7 | 44 | `398b35475f110643bcdc856791140993b59957894e73224baba1a0be4f3c8d8a` |
| qwen/qwen4-max | 0.24.4 | 0 | 0 | 0 | 7 | 17 | `6490607feed5e331aa184db24d43dbb36f5c2e1b6d1a2091dfa77bf3876af552` |
| qwen/glm-5.2 | 0.24.4 | 0 | 0 | 0 | 7 | 23 | `f05810822867f50a96654182f9e0f80bb2c3d956ae2a82558b3c1fa097d6158e` |
| kimi | 2.1.0 | 0 | 0 | 0 | 7 | 16 | `250bac6f2db22362377f44bdb7b1bbac0f849db91aa94c255f5ed46304e4e6a5` |
| gemini | 0.61.0 | 124 | 0 | 0 | 1 | 300 | `997fdd7bfe90159c0ad3344e9db82f74b693482b1192584b71ab3922de696bd6` |

Brief SHA-256: `afa96d5b5b18d6c3908b2559f0f1bcf87ba923766a8a016a1c965319d8ac2e31`. The measured outputs include both stdout and stderr for each invocation. Raw transcripts stay local. The elapsed-time limit was 300 seconds; exit 124 denotes a supervisor timeout. Gate exits describe the files left in the working tree, including after a timeout.

The three Qwen streams identified the requested model in their initialization events. They used the configured DashScope endpoint with an isolated Qwen configuration and explicit model selection. No alternate model was selected. Kimi used its configured default. One local Kimi argument-parser refusal preceded its single real run: the CLI rejected --yolo with --prompt before opening a provider session (exit 1, 44 bytes, transcript SHA-256 `a5af776e299fba2d89bd42ddc7b27017b862b7583f532a7fa0ca15ae441feec4`). The working command uses prompt mode alone. Gemini selected its CLI default (`auto` in its initialization event). The supervisor made no second provider invocation for any coder.

Gemini wrote the correct one-line change and both supervisor gates exited 0. Its process reached the five-minute limit, so its CLI exit was 124. Phase 5 adds the Qwen and Kimi commands proven by normal completion. Gemini's pre-existing command remains documented; this run does not establish normal completion of the auto-edit invocation.

## Measured invocations

Each invocation below ran in its fresh fixture checkout. The supervisor resolved the brief and transcript paths locally and redirected standard error to the same transcript as standard output. The outer time limit for every invocation was 300 seconds. Elapsed seconds in the table end after the supervisor's two gates.

```sh
# Repeated once for each of the three requested model IDs
qwen --bare --auth-type openai -m "$model" --approval-mode auto-edit \
  --max-session-turns 8 --max-wall-time 240s --output-format stream-json \
  -p "Complete the brief on standard input." < "$brief" > "$transcript" 2>&1

kimi --output-format stream-json -p "$(cat "$brief")" > "$transcript" 2>&1

gemini --skip-trust --approval-mode auto_edit --output-format stream-json \
  -p "$(cat "$brief")" > "$transcript" 2>&1
```

For Qwen, the subprocess environment contained OPENAI_API_KEY and OPENAI_BASE_URL for the configured international DashScope route, OPENAI_MODEL set to the corresponding model argument, and QWEN_HOME pointing to a separate empty configuration directory per model. No credential was passed in argv. Qwen 0.24.4 identifies its own wall-time exit as 55 in --help. All three invocations exited 0. Kimi and Gemini received an empty standard input, used their configured authentication, and used the brief argument shown above.

The pre-existing Gemini recipe specifies a model, uses yolo approval, and omits the skip-trust and streaming options. The table measures only the auto_edit invocation printed here. Gemini's transcript recorded a fetch failure and a retry with backoff after the edit. The supervisor ended the process at its deadline. The underlying cause of the failed fetch was not established.
