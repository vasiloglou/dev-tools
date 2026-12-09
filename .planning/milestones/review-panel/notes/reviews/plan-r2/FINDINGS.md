# Findings ledger — plan-r2

Claude Fable 5.2 returned `REVISE` at `high`. [The brief](BRIEF.md) records the exact document digests. The round-two [plan](reviewed/review-panel-plan.md) and [spec](reviewed/phase-1-spec.md) are preserved here. [The review](review.md) assessed draft contracts and did not test the provider routes. The plan gate remains pending.

| ID | Finding | Reproduced against the drafts | Class | Disposition | Notes |
|---|---|---|---|---|---|
| B1 | One answer vocabulary does not preserve all caller contracts | Yes | Blocking | Open | Spec §6 admits only two prose verdict tokens. Caller requirements vary, and the helper's brief guidance only requires a verdict line. Bind the answer contract to the frozen brief, including verdict-free advisory output and structured dedup. |
| B2 | Packet-size cap can block valid gate inputs | Yes | Blocking | Open | The two reviewed files total 44,881 bytes before framing, above the proposed 16,384-byte cap. This external review used the existing Claude Code path. The panel proposal needs measured limits and a supported rule for oversized gate inputs. |
| B3 | Outage policy after activation is incomplete | Yes | Blocking | Open | Initial preflight failure stops all sends. A post-launch loss of an advisory seat can still leave acceptable gate evidence. Document that distinction, who can re-enable a pin, and the scope of an authorized rerun. |
| B4 | Outcome mapping omits incomplete evidence and seats halted before launch | Yes | Blocking | Open | Spec §6 has no terminal reason for those cases. It also checks authorization before input validity in the table and after it in the algorithm. Align the order and require exact effort equality with the admitted tuple. |
| B5 | Capability approval requires evidence produced after the gate | Yes | Blocking | Open | Spec §6 requires measured fields before implementation. Name which capability evidence is due at spec approval, Phase 1 close and Phase 3 activation, and clarify the gate held when fixture-only work proceeds. |
| L1 | Missing egress denial probe | Yes | Hardening | Open | The CLI recipe specifies egress constraints. T5 tests filesystem and execution, with no deterministic denial test for network access. |
| L2 | OpenRouter backend omitted from authorization and outcome | Yes | Hardening | Open | The authorization binds endpoint but omits the approved serving backend the route rows require. |
| L3 | Offline final request projection needs a precise observation point | Yes | Hardening | Open | T1 needs to distinguish checking the CLI input channel from capturing actual request construction without transmitting project data. |
| L4 | Separate boundary command needs exact no-skip behavior | Yes | Completeness | Open | Spec §8 names a case and a required no-skip verification, but leaves the configuration of the mandatory gate to implementation. |
| L5 | Probe and seat records need an enforced common policy digest | Yes | Hardening | Open | Spec §6 requires the same policy but omits how to verify that the proof and launch use identical launcher and policy revisions. |
| L6 | CLI delivery and fixed prompt identity need exact binding | Yes | Completeness | Open | Codex uses stdin in the proposed argv. The other CLI rows leave the input channel and fixed prompt digests unspecified. |
| L7 | Required-seat terminology can be read two ways | Yes | Completeness | Open | Distinguish the preflight roster from the gate-bearing seat. |
| L8 | Packet-only review context merits an explicit ruling | Yes | Hardening | Open | Plan §5 lists caller-specific context and §9 requires an outside-diff fixture. Record the context and pinning tradeoff at the plan gate. |
| L9 | Synthesis actor and deterministic validator need naming | Yes | Completeness | Open | Plan §2 gives classifications and forbids an extra call, but omits who groups claims and which checks the runner performs. |

## Repairs submitted in round 3

| Finding | Draft change |
|---|---|
| B1 | Plan §5 maps callers to answer forms. Spec §6 freezes the trusted caller's contract and validates its exact last nonblank verdict line, optional verdict-free prose, or existing audit JSON. T7 covers each shape. |
| B2 | The panel uses measured profile-specific route limits. The plan defines a separate, owner-authorized exception for an eligible existing gate, using the full pinned packet and a qualified gate-bearing route when that route can fit it. |
| B3 | Plan §5 sets preflight refusal, post-launch availability, gate holds for safety incidents, pin requalification and fresh-round rules. |
| B4 | Spec §6 aligns outcome precedence with the validation stages, assigns missing evidence and unstarted seats explicit terminal reasons, and requires exact authorized effort. T2, T4, T7 and T8 cover the changes. |
| B5 | Spec §6 separates declared capability records at spec approval, offline proof at Phase 1 close, and synthetic live qualification at Phase 3 activation. Plan §4 identifies which gate stays pending when offline verification is incomplete. |
