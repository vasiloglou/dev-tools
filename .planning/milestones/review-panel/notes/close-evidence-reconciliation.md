# Native verification ledger reconciliation

The release tree is `253bbd6fa6c8c5d35e5ad4d71cc5bb350418cae1`. The same tree was prepared from
the reviewed integration commit. The stable seat ID `deepseek` is served by
Gemini CLI with `gemini-3-flash-preview` in the owner-approved native
replacement roster. Its original Full response failed final-verdict validation.
The retry uses that same seat, model, Full profile, high native setting and
identical packet hash. No other seat was repeated in verification.

There are 31 CLI launches, including two Codex starts that stopped in local
configuration parsing. These two are explicitly recorded as
`pre_dispatch_refusal`. The settings error was reproduced at a loopback-only
capture endpoint with zero inference. Their relaunches were within the
original 28-call authorization because the first starts sent no requests.
There are 29 inference calls, one of which failed the verdict check.
The final inference call is bound by the separate owner grant. There are
28 valid outcomes across seven qualification and seven verification seats
in each profile. No further calls were sent.

- `.planning/milestones/review-panel/notes/phase-3-native-campaign.jsonl` SHA-256 `e02bb630b0e58a925cbcbf6cff1d6de8c335d5d064457804bb45c6f4aa0cf370`
- `.planning/milestones/review-panel/notes/phase-3-native-retry.jsonl` SHA-256 `5494015ea9f17892938c633f7d1cabe1d7f9ba9e65eb32750d56e8c6e37c4269`

The fixed behavior is covered by
`test_synced_required_policy_is_not_relaxed_by_project_settings`,
`test_panel_pr_prepare_pins_remote_head_and_base[spec]`, and
`test_panel_wire_gateway_closes_admission_on_shutdown`. The 66-test result
preceded the wider regression and is not a substitute for it.
