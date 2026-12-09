**Outcome:** the packet does not support closing phase 1. Four findings block closure, five more need a correction or a record, and four are low-severity gaps.

## Scope and limits

- I reviewed only the packet text as supplied and ran nothing. I did not recompute any SHA-256, open the pinned checkout, or reproduce any public finding.
- The amended plan (`dcaf66…`), reviewed plan (`e95cf9…`), record 001, `INPUTS.sha256`, `brief.txt`, `run.json`, the GND bundle and the verify outputs are not in the packet.
- I treated the custody aggregates as attestations and requested no sealed material; every remedy below needs only public or aggregate evidence.
- I took "evidence-only, no runtime changes" as given; the packet contains no diff or file list to confirm it.
- I am the same model (Fable 5.2) as the public mapping reviewer, so this review is not model-independent of `review.md`.

## Claims checked

- **Effective requirements:** spec A1–A5 and the ruling, as modified by the owner's quoted words at `002-amendment.md:19`. Nothing in that quote waives A1–A3, measured effort, human adjudication or the owner's custody role.
- **Digest cross-references:** the stated digests agree with each other, not recomputed.
  - The ruling cites the spec's digest.
  - The amendment cites the digests of `trial.md` and `mapping-review.md`.
  - The dispositions cite the digests of `mapping-review.md` and `review.md`.
  - The addendum cites the receipt's digest.
- **A4, original route:** internally consistent. Verify exited 0 twice and the changed-evidence copy exited 3 with stale-digest (`trial.md:27`).
- **Other consistency:** the 27 manifest entries match 24 modules plus catalogue, settings and search implementation. Line citations agree across the fixture, mapping packet and review.

## Findings

1. **High: the amended phase criteria are not in the packet.**
   - `002-amendment.md:21` says Codex translated the amendment into phase criteria and close predicates. The spec digest is unchanged from the pre-amendment ruling (`phase-1-ruling.md:3`), and the amended plan is absent.
   - `phase-1-evidence-review.md:15` asks reviewers to judge against "amended phase criteria" that cannot be read.
   - Spec A5 requires a fallback to have "its own approved criteria" (`phase-1-spec.md:61`). The owner's quote approves the route, not the criteria.
   - `trial.md:3` still says phase 2 stays on hold, and nothing in the packet states the hold's status at closure.
   - Consequence: closure would rest on predicates no reviewer saw. The same applies to the downstream claims at `002-amendment.md:25` and `phase-1-evidence-review.md:11`, which are assertions only.

2. **High: the custodian and source labeller is not the appointed owner.**
   - `phase-1-ruling.md:5` says the owner is source labeller and custodian and "alone routes the private packets and retains" labels and outputs.
   - `custody-receipt-20261208.md:2` is attested by "Codex gpt-6.2-astra, delegated source labeller and custodian", with no delegation record. The custodian holds the material in a chat (`custody-manual-addendum-20261208.md:14`).
   - `phase-1-spec.md:20` requires that human adjudication owns semantic claims, yet `custody-receipt-20261208.md:24` says no human labelling or review time was measured. Original labels were written 0.39 minutes after directory creation (`:26`).
   - Consequence: the 20-case key is an agent-to-agent product, and the A2 signed checklist carries no owner signature.

3. **High: the "independent" labels were not made from source.**
   - `custody-receipt-20261208.md:2` says both readers "inspected pinned source". The same line says the reader saw "selected numbered source excerpts", and `:24` shows tools disabled.
   - The first labeller therefore chose the second labeller's evidence. The 20/20 agreement with zero disagreements (`:7`) is what excerpt leakage would produce.
   - A3's resolution "against the pinned component index" (`phase-1-spec.md:58`) was against a census supplied by the custodian.
   - Aggregate check, no sealed content needed: the custodian reports how many cases included excerpts from at least one component other than the expected owner.

4. **High: measured human effort is absent everywhere.**
   - `phase-1-ruling.md:7` says A5 "requires … measured human effort" and applies the 60-minute ceiling. `phase-1-spec.md:42` requires authoring and review minutes per operation.
   - `trial.md:27` says the criterion "remains unverified". `dispositions.md:3` records agent seconds only. `review.md:76` says not measured.
   - `trial.md` records no wall time for inventory or verify.
   - `phase-1-evidence-review.md:11` omits effort from the amended-route row without saying it was waived.

5. **Medium: the mapping review falls short of "independently reviewed".**
   - The proposer wrote the brief. The reviewer saw excerpts only and did not verify digests (`review.md:2`, `:4`).
   - `dispositions.md:12` then cites a call site at `from_gsd.py:919` that the reviewer never saw, to rebut the reviewer's finding at `review.md:51`. The brief therefore omitted relevant source, as the reviewer warned at `review.md:66`.
   - Caveats are dropped from the effective assertions at `dispositions.md:14`: M2 "advancing" only (`review.md:37`), R2 breadth (`:68–69`), and the unowned branch (`:25`).
   - Whether any caller passes `planning` is unchecked. If one does, the amended M1 drops a live responsibility.
   - Reproduction: `git grep -n 'other_plans(' 314499028d906e3ef41633959ef3b7af95fc7f5d -- devtools plugins`.

6. **Medium: the phase's output is not durably held.**
   - `phase-1-spec.md:26` and `:73` make a replayable, independently keyed corpus the deliverable.
   - Its only copy sits in temporary storage under a chat's control (`custody-receipt-20261208.md:8`, `custody-manual-addendum-20261208.md:14`).
   - `phase-1-evidence-review.md:13` frames this as a "long-term replay" limit. A reboot, tmp cleanup or lost chat context ends replay and makes every published digest uncheckable.

7. **Medium: the projection agreement is weaker than A1 presents.**
   - `custody-receipt-20261208.md:39–40` and `custody-manual-addendum-20261208.md:21–22` show three artifacts with the identical digest `41f7d9…`, one of them a model's "manual" output. That implies the custodian re-serialized it or copied it; the packet does not say which.
   - The manual reader received pre-parsed hits (`custody-manual-addendum-20261208.md:4`), so a custodian parsing error would be shared by all three projections. Symbol-to-module data is not listed in that packet.
   - The manual reader is a third session that the ruling did not appoint. The owner's authorization at `custody-manual-addendum-20261208.md:4` is relayed, not recorded.
   - Remedy: publish the digest of the reader's raw result before normalization and state the serialization step.

8. **Medium: custodian and implementer separation is unverifiable.**
   - Neither Codex session has an identifier, and both carry the same label (`phase-1-ruling.md:5`, `custody-receipt-20261208.md:2`).
   - Separation is same-user procedural only (`custody-receipt-20261208.md:8`).
   - `custody-receipt-20261208.md:6` publishes `/private/tmp/arch-pilot-run/…`, while `phase-1-evidence-review.md:3` says no custody location is in the packet.
   - Remedy: attest whether the private directory lies under that root.

9. **Medium: the checker's exit 2 without GND is unexplained.**
   - `phase-1-evidence-review.md:13` reports exit 2 without GND on PATH and exit 0 with it.
   - If the phase's retained bundle causes that, an "evidence-only" change adds a GND prerequisite to the strict gate. That conflicts with the out-of-scope list at `phase-1-spec.md:65`.
   - Reproduction: run `changed --base d87dd092315d492f29704c3336759f6ce2e60a76 --strict` without GND at the base commit and at head, and compare exits.

10. **Low: the fact-export replay claims differ in strength.**
    - `002-amendment.md:25` says byte for byte. `custody-receipt-20261208.md:24` says the fresh export "matched the saved inventory structurally" and records no digest.
    - Reproduction: pipe `facts --modules` through `shasum -a 256` and compare with `fac24a7f…` at `mapping-review.md:3`.

11. **Low: pinning gaps.**
    - `phase-1-evidence-review.md` names no head commit and no digests for the receipt, addendum, fixture or dispositions.
    - No file in the packet pins `public-fixture.md`, so "frozen before recovery" (`public-fixture.md:1`) is unanchored.
    - `dispositions.md:3` says "the command exited 0" without the command.

12. **Low: provenance mismatch.** `phase-1-spec.md:7` stops at round 4, while the plan the ruling binds is the round 5 copy (`002-amendment.md:9`). `phase-1-spec.md:3` still reads "awaiting owner review".

13. **Low: the denominator is thin.** Twelve ownership cases map to at most four endpoints (`custody-receipt-20261208.md:7`), so top-1 6/12 reflects at most four independent owners. The record should say so beside the scores.

## Verdict

**CHANGES_REQUESTED.** Findings 1–4 block closure. Findings 5–9 need a correction or an explicit owner acceptance on record.
