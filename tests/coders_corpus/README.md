# Phase 1 attribution corpus

Each value below follows the literal key `Coded-By:`. JSON quoting preserves control characters and newlines. The harness checks each value alone and beside a second trailer.

- `human` "human" — A person wrote the change.
- `simple` "codex/m" — A tool and model identify the coder.
- `vendor` "gemini/acme/Model-1.2:v3" — The model has a provider path and a revision.
- `attributes` "claude/m; effort=high; cli=2.1.0-rc+1" — Both optional attributes are present.
- `reversed` "codex/m; cli=1; effort=low" — The CLI attribute comes first.
- `folded` "codex/m;\n effort=high" — Git unfolds a continuation.
- `empty` "" — The trailer key has an empty value.
- `model` "codex/" — The slash has no model after it.
- `tool` "mystery/m" — A project has the default tool list.
- `field` "codex/m; region=west" — An attribute names a region.
- `empty-effort` "codex/m; effort=" — The effort value is empty.
- `repeat` "codex/m; cli=1; cli=2" — The CLI attribute occurs twice.
- `version` "codex/m; cli=v2" — The version begins with a letter.
- `separator` "codex/m;effort=high" — The attribute has no space after its semicolon.
- `control` "codex/m\u001fother" — A unit separator occurs inside the model.
- `human-model` "human/m" — A person is given a model.
- `effort-case` "codex/m; effort=High" — Effort contains a capital letter.

## Histories

- `missing` Write a counted file after the base, with no trailer.
- `excluded` Write only a planning file after the base.
- `old` Leave an uncredited file at the base, then write a credited file.
- `mixed` Make two uncredited counted changes on either side of a credited change.
- `closing` Follow a coder trailer with the record trailer in one block.
- `root` Begin with a counted file and check all history.
