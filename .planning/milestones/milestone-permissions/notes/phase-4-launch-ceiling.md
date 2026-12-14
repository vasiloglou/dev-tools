# Launch ceiling decision

December 14, 2026 · [Plan §3 and §4, 4B](milestone-permissions-plan.md) · Decision D5

The owner ruled on the resumed milestone, “Keep the hard ceiling. Leave automatic reviewer reuse pending until a verifiable route is available.” This retains the approved scope and leaves A1 open. It grants no permission for a paid qualification, extra review, controller launch or persistent settings change. Existing one-time decisions retain their original scope.

## Evidence

- [Google's CLI credit controls](https://antigravity.google/docs/cli/credits/) describe the credit fallback setting. [Google's plans](https://antigravity.google/docs/plans/) explain the difference between baseline quota and credit overages. On the installed agy 1.5.30, the three read-only probes below established that the settings parser recognizes the switch. The quota response contained remaining limits without an attestation of billing identity, route or enforceable maximum. The review helper's init event verifies the model and review mode. That does not qualify the billing route.
- [Anthropic's CLI reference](https://code.claude.com/docs/en/cli-reference) describes an estimated cap that may be exceeded. The CLI flag alone cannot meet the required ceiling. Claude is also outside this milestone's current reviewer authorization.
- [Codex pricing](https://learn.chatgpt.com/docs/pricing) describes usage beyond included limits on eligible plans. A recorded turn or a usage estimate supplies no enforceable upper bound. No controlled driver route has demonstrated that property here.

| Local command | Exit | What it establishes |
|---|---|---|
| `agy --settings '{"useG1Credits":false}' usage --json` | 0 | A session-only setting is accepted by the quota command |
| `agy --settings '{"useG1Credits":"invalid"}' usage --json` | 1 | Invalid credit setting refused |
| `agy --settings '{"unsupportedFieldZZ":false}' usage --json` | 1 | Unknown setting refused |

No prompt was submitted to a reviewer for these probes. No account values, raw responses or client settings are retained here.

## Conditions to resume automatic dispatch

1. Bind a verifiable billing identity and route to the exact reviewer or controller invocation. Supply fresh evidence of an enforced zero-overage policy or a hard maximum covering the entire launch, including the final request and any automatic retries.
2. Verify the real control and its refusal path without buying an experiment. Confirm that changed identity, stale evidence or absent limits prevent launch. Obtain separate authority before any paid qualification.
3. Cover both the foreground and background paths. Reserve the maximum incremental cost and one launch atomically against the milestone and cumulative balances. Require fresh evidence at dispatch. Preserve ambiguous debits through interruption and resume.
4. Keep the independent requirements for receipt scope, review packet, private data and exact local commit restrictions. A valid grant or an available quota cannot substitute for any missing prerequisite.

The [plan](milestone-permissions-plan.md) requires this decision before implementing dispatch. Keep one-time approval and local preparation available. Do not mark 4B, phase 5 or close complete on the strength of the parser tests.

## Local qualification · December 14, 2026

The owner subsequently authorized a separate local-only product route using an existing model, synthetic input, disabled networking and no paid calls. The standing decision above remains in force for cloud routes. Gemini 4 Neon High remains the independent reviewer of this milestone.

Qualification used an isolated Python 3.12 environment with mlx-lm 0.32.2 and MLX 0.32.5, the existing Qwen3.6-35B-A3B-4bit snapshot, macOS and /usr/bin/sandbox-exec. The private runtime and weights are operator provisioned. No provider account, API, prompt relay or paid transport exists in this route. The billing identity is the local operator under the registered OS user. External provider cost for the whole operation is zero. Hardware and electricity remain the operator's costs.

The following command received a synthetic subtraction example on stdin. It exited 0 and returned NO. MODEL was the existing snapshot and PY the isolated interpreter. No project data was used. An earlier 80-token generation emitted an incomplete explanation, so the measured command disabled thinking. A reply still has to meet the actual review contract before it counts.

```sh
printf '%s\n' 'Synthetic unit test. Code: def add(a,b): return a-b. Does add(4,1) return 5? Respond with NO or YES.' |
/usr/bin/env -i HOME="$PRIVATE_HOME" PATH=/usr/bin:/bin HF_HUB_OFFLINE=1 TRANSFORMERS_OFFLINE=1 HF_HUB_DISABLE_TELEMETRY=1 /usr/bin/sandbox-exec -p '(version 1)(allow default)(deny network*)' "$PY" -I -B -m mlx_lm generate --model "$MODEL" --prompt - --max-tokens 64 --temp 0 --chat-template-config '{"enable_thinking":false}' --verbose false
```

Under the same profile, a loopback bind and a loopback connection each failed with EPERM. A malformed profile refused launch with exit 65 before its child ran. A valid profile and a local executable are mandatory. No network fallback, alternative executable, account selection or unsupported operating system qualifies. Recheck the actual shipped adapter against the real sandbox with synthetic input. A local calculation proves no cloud provider ceiling.
