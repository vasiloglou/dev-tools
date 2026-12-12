# Phase 4 compatibility appendix · 2026-12-11

Delegated approval (auto=true) covers exactly one fresh project for each real CLI. Each case presents v1, then continues with v2 using native steering. The local server supplies scripted replies. Observe session continuity, delivery of the original exchange and current bytes, and the resulting mapping. Verify the frozen legacy packet still binds. No claim about hosted model responses. No new comparison slots.

Use the two cached macOS arm64 native distributions under private prefixes. The global Codex version changed during R3 and the global Claude command was absent at preflight. Both versions below were checked locally. The test CLI sandbox permits the fixture port and local sockets and denies other outbound network connections. A help-only probe found the panel profile incompatible with these native binaries. The test uses a network policy for local fixture calls and does not qualify or modify the shipped panel. The CLI environments use no subscription credentials. Run from the repository root with Python 3.11.15 and the following commands. Do not repeat a harness.

```sh
F=.planning/milestones/dependency-update-routing/notes/phase-4
"$PYTHON" "$F/compatibility.py" codex --cli "$CODEX_TEST_CLI"
"$PYTHON" "$F/compatibility.py" claude --cli "$CLAUDE_TEST_CLI"
```

### SHA-256

    5a636cfee64f3f39399a37ba9808fdeb737c6d90c5534dfa90deab7b8b9126c7  Codex CLI 0.174.0
    75b51a9f6ec341865954479a8ea2096e4831222816712b51bb32ace1ee45657f  Claude Code 2.1.337
    28b085b991cde14e8735331bb8fd7b62a8fd199377e70163df369454f843a92d  .planning/milestones/dependency-update-routing/notes/phase-4/compatibility.py
    ae71bd6c3741eefc6dfd509541c7fb0af44be7bdd4621cbbd63016b0c1e0c49f  tests/fixtures/dependency_routing/output/v1.json
    a1c5e150230b343ed793a951c4e0c11e2ba4872496cce306b50bde9a6c62a252  tests/fixtures/dependency_routing/output/v2.json
    52efd0aaf4c9ee6f6715c92ce477098918d9f6cb370569377187c27e27f1a69e  plugins/dvtm/skills/process-phase/scripts/review_tool.py
