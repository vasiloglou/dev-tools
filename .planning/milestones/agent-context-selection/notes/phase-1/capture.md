# Driver evidence · 2026-12-11

Use the released 0.1.91 bin/dvt-python and skills/coders/scripts/usage_capture.py from the execution checkout. The private controller adapts the Codex App Server stdio witness in development-token-accounting. One journal and an authorized local session trace root are used throughout. Session and run identifiers are redacted.

- `usage_capture.py arm --repo . --journal <private> --milestone agent-context-selection --phase phase-1` exited 0 before each prompt.
- The initial configured model gpt-6.3-astra and the second model gpt-6 were refused by the CLI before any implementation edits. In each case `usage_capture.py check --repo . --journal <private> --milestone agent-context-selection --phase phase-1 --harness codex --session <private> --completed <private>` exited 1 and the corresponding `--runs` inspection exited 0, showing failed, zero observations and no_matching_native_rows. Both are gaps. No work is credited to either attempt.
- The App Server model list identified gpt-6.2-sol as the accessible default. A newly armed turn must complete the entire implementation and verification before it can be counted.

The gpt-6.2-sol turn used the same check without --completed inside the turn before edits and exited 0 after selecting Python with uv's default cache disabled. The controller's completed check exited 0. It observed 26 implementation rows and no trace issues or unknown token rows. Totals were 52,192 fresh input, 1,248,256 cache read, zero cache write and 18,521 output including 5,299 reasoning output. These are development counts only.
