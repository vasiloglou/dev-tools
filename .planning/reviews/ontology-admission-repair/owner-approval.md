# Owner rulings for the ontology evidence repair

On December 11, 2026, the policy-authorized reviewer `vasiloglou` approved the exact two mappings in the [ruling packet](owner-ruling-packet.json), SHA-256 `d6bb439705b5d9102dfb608c41e6504e07d85f68a07d84c9c5f0c538f67a55d8`, and authorized their ruling records and commit.

> I approve the exact `components.ontology` and `phase.state` mappings. Record and commit both rulings, retry the existing ontology admission request, and resume phase 1 with corpus-first verification once admission succeeds.

The repair retains the existing ownership assertions and source ranges, refreshes the stale source digests and binds fresh rulings at the paths the policy already lists. Claude Code independently reviewed the evidence. Its second review, SHA-256 `c3939d1a2b1b5c5d2cf7ec5d2fc4df703c76f608c63c13dfe317fb1d6ff7a094`, recommended retaining the original ranges after rejecting a broader alternate proposal. The approved packet uses that narrower repair. The reviewer authorization in the repository policy is unchanged.
