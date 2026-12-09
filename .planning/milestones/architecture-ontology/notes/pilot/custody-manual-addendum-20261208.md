# Phase 1 independent ranking inspection
Addendum to aggregate receipt SHA-256 `7e4cba245effa4e13524adaff34c713bfbaccde03696de90fda21e62bca4ba26`. Attested by Codex gpt-6.2-astra on 2026-12-08.

The owner expressly authorized the minimum external projection packet after the initial approval rejection. The custodian recorded that authorization and verified the packet schema before transmission. A fresh Claude Code claude-opus-5-5 reviewer received only opaque case identifiers, ordered hit types and identifiers, and module-to-component mappings, plus generic projection instructions. Tools, MCP and local session persistence were disabled. The packet contained no questions, answers, source text, raw transcripts, or earlier projections.

Review session `d282d844-d9f6-4631-87b4-df125064bdd7` completed at 2026-12-08T05:20:38.476117+00:00 in 10.9 seconds. The command below exited 0.

```sh
claude -p --model claude-opus-5-5 --safe-mode --tools '' --strict-mcp-config --mcp-config '{"mcpServers":{}}' --setting-sources '' --no-session-persistence --session-id "$MANUAL_SESSION" --output-format json < manual-packet.txt > manual-envelope.json 2> manual-stderr
```

The custodian parsed the returned JSON and compared every ordered list with the original custodian projection. The case-ID sets matched and all 20 lists matched exactly, including order and length. The Python comparison exited 0. The previously pending A1 independent ranking inspection is complete. The original label session and this manual projection session were separate. A different, fresh blinded decision reader remains reserved for phase 3.

The commands `shasum -a 256 -c freeze.sha256`, `shasum -a 256 -c baseline.sha256`, and `shasum -a 256 -c replay.sha256` each exited 0 at resumption. Private custody remains in an owner-only temporary directory outside the checkout. This custodian resumed access successfully and can recheck the same digests upon a future request in this chat while the artifacts and chat remain available. OS cleanup or loss of chat context could prevent resumption. A durable protected custody copy has not been established. No revealing locations or materials have been supplied to the implementation chat.

| Retained artifact | SHA-256 |
|---|---|
| manual-access.txt | `621f43d4d8ba59913c319f82ea7a5e1a17c3e4ac93ca617a51f3c1d3c6517aab` |
| manual-packet.txt | `ae6d3fb742c7ab139c9f7bf5642f490e093cb5d712dae432dec6364f7303d414` |
| manual-envelope.json | `e93397dd0da77f74d654be4f68553a085563257b7f80272145cf9f1dda66df13` |
| manual-projection.json | `41f7d96b15d4b944cf81e9d0434951e9b9016067409d1d20c884c3997185f057` |
| custodian-projections.json | `41f7d96b15d4b944cf81e9d0434951e9b9016067409d1d20c884c3997185f057` |
