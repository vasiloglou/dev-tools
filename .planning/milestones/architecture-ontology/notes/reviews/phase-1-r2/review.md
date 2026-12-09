# Phase 1 follow-up evidence review (r2)

**Not yet.** The reserve baseline meets A1–A3 and repair criteria 1, 3 and 5 on attestation, but criteria 2 and 4 each lack one attested fact. Every gap closes with an amended aggregate receipt and a few record sentences. No rerun or unsealing is needed, and a rerun would exceed the "one reserve run" approval (`notes/phase-1-repair-ruling.md:3`).

I ran no commands, because this session had no file or execution tools. Everything below comes from reading the supplied bytes and checking them against each other.

## Findings

1. **Blocking: criterion 2 requires that the reader "finds source support"; the receipt shows only that source was available.**
   - **Evidence:** The receipt limits itself to availability (`notes/pilot/reserve-custody-20261208.md:7`) and reports 12 turns and 52.43 seconds for 20 cases (`:47`). The criterion is at `notes/phase-1-repair-ruling.md:8`.
   - **Consequence:** Both readers held the full catalogue of responsibility descriptions, so 20/20 agreement cannot separate source-grounded labels from catalogue matching. The plan notes one description older than its code and unchecked description truth (`notes/architecture-ontology-plan.md:15`). The r1 #3 concern is narrowed, not closed.
   - **Closure:** Add aggregates from the retained `label-envelope.json` and `reader-original.json`:
     - Read/Grep/Glob call counts and distinct module files opened.
     - Of the 16 supported cases, how many reader labels cite a line in a counted module versus the catalogue only.
     - How many cited locators resolve at the pinned bytes.
     - Whether the packet or schema disclosed case kind or the 12/4/4 split.

2. **Blocking: criterion 4's successor-custodian retrieval is not demonstrated.**
   - **Evidence:** The decryption test was run by the sealing session, which already held the path, helper and key item (`notes/pilot/reserve-custody-20261208.md:51`, `:53`). The criterion is at `notes/phase-1-repair-ruling.md:10`.
   - **Gaps:** The receipt does not say who else holds the locators or where the helper is stored. It also does not say that the 136-member manifest contains both runs at the digests published in the two receipts. The key is single, device-only, and its accessibility is only "requested".
   - **Consequence:** Losing the Astra session context can still strand the sealed corpus before the single phase 3 unsealing. The addendum named this risk (`notes/pilot/custody-manual-addendum-20261208.md:14`).
   - **Closure:** Attest each of the following, or record the owner's acceptance of the gap:
     - An owner-held private locator record exists outside the repo and implementer sessions.
     - The helper is stored durably outside the archive and temporary storage.
     - A recovery by a custodian session using only that record exited 0.
     - The enclosed manifest covers both `freeze.sha256` files and the other published digests.
     - The owner accepts the single-device and same-user limits.

3. **Completeness: the extent of the labeller's exposure is not recorded.**
   - **Evidence:** Astra saw the original run before authoring and labelling the reserve (`notes/pilot/reserve-custody-20261208.md:9`). The spec says neither reader sees retrieval results before labelling (`notes/phase-1-spec.md:38`), and Gate A requires recording known fixture exposure (`notes/architecture-ontology-plan.md:88`).
   - **Gap:** The receipt says the prompts differ (`:11`) but not whether the four reserve endpoints overlap the original four.
   - **Consequence:** If they overlap, the 9/12 baseline was authored with knowledge of how the comparator ranks those owners.
   - **Closure:** Report the count of shared endpoints and families (0–4) and record it as an exposure limitation.

4. **Completeness: supersession of the original baseline rests on the implementer's sentence.**
   - **Evidence:** "The reserve supersedes the original baseline" appears only at `notes/phase-1-repair-evidence.md:18`. The ruling approves one run and separate retention, and is silent on replacement (`notes/phase-1-repair-ruling.md:3`, `:7`).
   - **Consequence:** The implementation chat holds both aggregates, so the choice must be shown as predeclared. Gate C's "zero lost baseline hits" depends on it (`notes/architecture-ontology-plan.md:90`).
   - **Closure:** State in the phase record that the reserve is the sole scoring baseline and the original is retained sealed, never pooled, and not used for development without a ruling. Also retain verbatim the proposal the owner answered "go ahead" to; records 001 and 002 quote the owner in full (`001-plan.md:35`, `002-amendment.md:19`).

5. **Hardening: the sample is four endpoints.**
   - **Evidence:** 12 ownership prompts map to four owners (`notes/phase-1-repair-evidence.md:16`).
   - **Consequence:** Gate C's two additional hits could come from one alias on one component.
   - **Closure:** Report prompts, top-one and top-three per endpoint under opaque labels.

6. **Hardening: the mapping narrowing is not in the digest-bound disposition.**
   - **Evidence:** The exclusion of the optional planning branch appears only at `notes/phase-1-repair-evidence.md:11`, without saying who confirmed it. The independent reviewer saw line 495 only (`notes/pilot/public-mapping-review-r1/dispositions.md:12`).
   - **Consequence:** Phase 2 binds source locators to each accepted mapping (`notes/architecture-ontology-plan.md:126`), so the unreviewed call sites could inherit the ruling.
   - **Closure:** Add a handoff note listing the ruled locators and marking `from_gsd.py:919` and `sync.py:1031` as unknown.
   - **Reproduce:** `git grep -n other_plans 314499028d90 -- devtools/from_gsd.py devtools/sync.py`

7. **Completeness: r1 #11 is only partly met.**
   - **Evidence:** The manifests are present, but of the files they bind only `public-fixture.md` and `INPUTS.sha256` are in the packet. Also absent are `mapping-review.md`, `brief.txt`, `review.md` and `reviewed-plan.md`.
   - **Consequence:** I cannot confirm the dispositions table, written by the mapping author, matches the reviewer's verbatim ruling. I also cannot confirm plan lines 1–118 equal the approved bytes (`notes/architecture-ontology-plan.md:122`).
   - **Reproduce:** `cd notes/pilot && shasum -a 256 -c fixture.sha256 evidence.sha256` and `diff notes/reviews/plan-r5-gnd/reviewed-plan.md notes/architecture-ontology-plan.md`

8. **Record: authorization and ledger.**
   - **Evidence:** The intake says the prior authorization covered one phase review, with the commit conditional on it clearing (`notes/auto-intake.md:25`, `:29`). There is no entry selecting this follow-up. `notes/reviews/phase-1-r1/FINDINGS.md` still shows ten findings open.
   - **Consequence:** This verdict does not authorize the phase record or the commit.
   - **Closure:** Record the owner's selection of this review and update the ledger dispositions.

9. **Minor: timings and command listing.**
   - Timings start at workspace creation (`notes/pilot/reserve-custody-20261208.md:47`), so prompt design before that is unmeasured. Label them as lower bounds.
   - The command listing shows the reader-input check once (`:32`), while the prose says before and after (`:7`).

## Original ledger

| r1 | Status now | Basis |
|---|---|---|
| 1 | Fixed | Canonical plan, record 002 and repair ruling are in this packet |
| 2 | Resolved by ruling | Agent adjudication authorized; zero disagreements, so the labeller-as-adjudicator was never exercised |
| 3 | Partly repaired | Selection leak removed; see finding 1 |
| 4 | Resolved | Criterion 5 disposition; agent and human effort separated |
| 5 | Accepted as narrowed | See finding 6 |
| 6 | Partly repaired | Encrypted archive and local decrypt; see finding 2 |
| 7 | Fixed | Canonicalization documented; raw text and envelope digests bound |
| 8 | Accepted limitation | Needs explicit owner acceptance (finding 2) |
| 9, 10, 12 | Unchanged | Not re-reproduced here |
| 11 | Partial | See finding 7 |
| 13 | Fixed | Reported; residual in finding 5 |

## Original versus reserve

| | Original | Reserve |
|---|---|---|
| Reader source | Curated excerpts, no tools | All 24 modules plus catalogue, read tools |
| Families / endpoints | 3 / 4 | 4 / 4 |
| Top one | 6/12 | 6/12 |
| Top three | 8/12 | 9/12 |
| Related, both in top three | 1/4 | 0/4 |
| Unsupported, empty list | 0/4 | 0/4 |
| Disposition | Historical; curated-evidence agreement only | Candidate scoring baseline, pending findings 1–4 |

The initial GND trial remains an escalate result (`notes/pilot/trial.md:3`), with the route resolved by record 002.

## Reviewed claims that hold on the packet

- **Digests:** The cross-references agree across records 001 and 002, both rulings, the intake, both receipts, the addendum and both manifests.
- **Source set:** `INPUTS.sha256` has 27 entries: 24 modules, the catalogue, settings and the plugin search script. Lines 19 and 23 share a digest, which corroborates the symlink statement and the 25-file reader set.
- **Comparator:** `baseline.py` has the same digest in both runs.
- **Projections:** The custodian and manual projection digests are equal within each run.
- **Counts:** The 12/4/4 split, 40 searches, 20/20 replays and the reserve metrics agree between receipt and repair evidence. Top-three headroom is three, above Gate C's minimum of two.
- **Independence:** The readers ran in a different harness from the author, in separate sessions, and the phase 3 reader is untouched.
- **One run:** No case was rerun or replaced, and both tooling failures are disclosed.

## Limitations

- I did not recompute any digest or reproduce any source, git or CLI result; r1's reproductions are carried, not repeated.
- All private-run facts are Astra's attestations. I requested and saw no sealed material.
- Owner statements are taken from the records.
- I am Fable 5.2, the same model as the reserve label reader, projection reader, mapping reviewer and r1 reviewer, in a separate session. This is one reviewer's opinion.
- Scope is evidence only, with no opinion on plan design, thresholds or product code.

CHANGES_REQUESTED
