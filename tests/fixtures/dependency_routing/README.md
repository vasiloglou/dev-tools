# Revision delivery replay fixtures

Each case has a driver-supplied `manifest.json` and an ordered `events.json`
array. Both are UTF-8 JSON with unique object keys. Shared artifact files are
UTF-8 JSON too. Paths use forward slashes and are relative to this fixture
directory. Reads must resolve to regular files inside it.

The manifest has three fields.

- `contracts` maps names to a `producer`, an `initial` publication ID and a
  list of `consumers`. Each consumer needs a required use on that contract.
- `expected` lists required observations in scenario order. Each row is
  `[id, kind, contract, actor]` with a unique ID. The order declares the
  publication chain and the order in which to report gaps.
- `files` maps each required publication ID to its artifact. Digests cover
  every byte, including the trailing newline.

Every event has `seq`, `id`, `kind`, `contract`, `actor` and `revision`.
Sequence numbers are strictly increasing positive integers. The revision is a
lowercase SHA-256 hex digest. Each kind has the following additional fields.

| Kind | Additional fields and identity |
| --- | --- |
| `publish` | The producer publishes. Successors add `previous` for the immediately preceding publication in the manifest. |
| `send` | The actor is `driver`. `recipient` is an assigned consumer and `publication` names the published bytes. |
| `receive` | The actor is the `recipient`. `send` links to the driver's send for that recipient and `publication`. |
| `verify` | The consumer names a `publication` and verifies its bytes. Direct reads can omit delivery observations. |
| `use` | The consumer links to its own `verify`. |
| `edit` | The consumer links to its own `use`. |

An observed link must point backward and agree on the required kind, contract
and applicable actor. Links also agree on the revision, except for
`previous`, which names a predecessor. A missing link must name an earlier
manifest row with the required kind, contract and applicable actor. Exact
publish, send and receive retries can repeat only with a new sequence number.

The scorer uses the current publication at each use or edit. A gap in a
contract's publication history suspends comparisons for that contract.
Missing observations appear once in manifest order after any stale verdicts.
Invalid input returns a single diagnostic. Verdicts look like
`stale-use:u1:6`, `stale-edit:e1:7`, `incomplete:v1:-` and `invalid:p1:1`.
File-level failures use `invalid:-:-`.

All cases share the same two artifact revisions. `dependent` changes
`label` to `name` between verification and an edit. `latest` uses the
updated revision for its edit. In `independent`, the change belongs to a
separate contract with no assigned consumers.
