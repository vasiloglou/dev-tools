# Agent context fixtures

Each history models a paused hand-off. `progress` follows a QA invoice replay
alongside a separate credit replay. `interface` follows a staging replay with a
revised adapter contract and open decoder and delivery failures. The rulings,
jobs, and evidence are synthetic and authorize no repository activity.

## Source and views

- `source.json` contains ordered `entries` and a `current` map from scope to
  current revision ID. Entries contain `id`, `scope`, `kind`, `path`, and
  `digest`. Status entries also have `stream` and a Boolean `informational`.
- An optional `supersedes` names an earlier entry of the same scope and kind,
  and the same stream for status. An explicitly superseded informational
  status may be hidden. Ambiguous or contradictory observations remain
  visible. Superseded revisions remain visible as history.
- `full.json` and `selected.json` share the source. In each view, `ids` gives
  visible entries in source order, `current` identifies current revisions, and
  `references` maps every source ID to its `path` and `digest`, even when its
  entry is hidden. A worker can read hidden history through these references.

## Evidence and verification

JSON and entry text use UTF-8. Evidence paths are relative to the history
directory, use `/`, and resolve to regular files without symlinks. Each digest
is lowercase SHA-256 of the exact evidence bytes, including the final newline.
The view and the source must agree on an entry's path and digest.

The tests keep the fixed answer key outside these history directories. Its
source digest covers UTF-8 JSON with sorted keys, literal Unicode, and no
separator whitespace. It binds each entry to its path and evidence digest.
Pass only the authorized history or view and its evidence to a worker.
