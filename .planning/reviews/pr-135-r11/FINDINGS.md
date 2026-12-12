# Reproduction at 4b53d6e2

Eight cases failed before repair. All 17 cases in test_pr135_markdown_boundaries exited 0 after repair. Each applies setup twice and checks the exact resulting instructions.

| Id | Finding | Reproduced | Class | Disposition | Repaired at | Notes |
|---|---|---|---|---|---|---|
| 1 | Thematic breaks | yes | hardening | fixed | ca318b58 | Asterisk and underscore breaks separate inline spans and protect indented examples. Spaced breaks take precedence over list markers. |
| 2 | Empty first lines in lists | yes | hardening | fixed | ca318b58 | The ordered marker no longer exposes a fenced example and the empty bullet preserves the active import. |
| 3 | Container-closed fences | yes | hardening | fixed | ca318b58 | Leaving a quote or list closes its fence. Blank lines inside lists preserve it. |
