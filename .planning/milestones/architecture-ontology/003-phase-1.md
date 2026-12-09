---
milestone: architecture-ontology
station: phase-1
skill: "n/a -- repository development"
scope: phase-1
date: 2026-12-08
gates:
  - command: 'shasum -a 256 -c fixture.sha256 evidence.sha256'
    exit: 0
  - command: 'components_index.py changed --base d87dd092315d492f29704c3336759f6ce2e60a76 --strict'
    exit: 0
  - command: 'gnd recovery verify "$PWD" model.recovery.json (changed-evidence control)'
    exit: 3
slow_cadence:
  command: 'uv run --no-project --with pytest python -m pytest tests -q'
  trigger: 'separately scoped CI at milestone close'
  reason: 'Phase 1 changed planning and evidence only'
evidence:
  - path: .planning/milestones/architecture-ontology/001-plan.md
    sha256: 1d3cf99c0d1af310f93448a9757f9db492d82f006c82e172d85d4bab8c181c72
  - path: .planning/milestones/architecture-ontology/002-amendment.md
    sha256: 4804f5147a95a4902de467fa3becbf755f9acf3e1cd54b068fa6b1b46ff28287
  - path: .planning/milestones/architecture-ontology/notes/architecture-ontology-plan.md
    sha256: dcaf66d74bed9c3cb73e8eb391b1f3feacfd992508494e00ed8a1c867eb8094b
  - path: .planning/milestones/architecture-ontology/notes/auto-intake.md
    sha256: d45c0171a1ba9bae999fa907e9e902b6ba36edf3a731f4282fad88d0c667078f
  - path: .planning/milestones/architecture-ontology/notes/phase-1-evidence-review.md
    sha256: 233a1d738771c9000fec1d6decb50554823563bb150f43f79400ef32fc60d581
  - path: .planning/milestones/architecture-ontology/notes/phase-1-repair-evidence.md
    sha256: 56b6bae06f07f24fc85a57d14c3d24df76e0681161ce32ee704c75710b5d3830
  - path: .planning/milestones/architecture-ontology/notes/phase-1-repair-ruling.md
    sha256: 30bcc823f7e155e8daecffad25340d328031a5deeda1e75d9832bbb05dfd9103
  - path: .planning/milestones/architecture-ontology/notes/phase-1-ruling.md
    sha256: 76373ca1f73e3a771de4984e96f0c94717a5ea94c15da4eca2f29c4174ea1f60
  - path: .planning/milestones/architecture-ontology/notes/phase-1-spec.md
    sha256: c42c5832aa8811fa776bd29c71712c39b9d8b48743e2f6bc576088619d10fbe8
  - path: .planning/milestones/architecture-ontology/notes/pilot/INPUTS.sha256
    sha256: d00174e4158c3a7d828bc42f26e1699b5a370a8b45ddf0e3b49211bdac478c4b
  - path: .planning/milestones/architecture-ontology/notes/pilot/bundle/model.orm.yaml
    sha256: 79969fe59e01249ec518ea020111dec9801e288663b10027fa56e2f0bf89c45a
  - path: .planning/milestones/architecture-ontology/notes/pilot/bundle/model.recovery.json
    sha256: 790e83728025ed7095a57ee0110e0550c3addba36cdb73add5272a98658f024e
  - path: .planning/milestones/architecture-ontology/notes/pilot/bundle/model.verbalization.txt
    sha256: 73eccf842418129de51a42fabcefbc019b578ea438c4d828131aa8d1683a8759
  - path: .planning/milestones/architecture-ontology/notes/pilot/custody-manual-addendum-20261208.md
    sha256: 6ba2625026a648eb8d106953add3f52656fade4abfa4eb2cce8e707ceda1662b
  - path: .planning/milestones/architecture-ontology/notes/pilot/custody-receipt-20261208.md
    sha256: 7e4cba245effa4e13524adaff34c713bfbaccde03696de90fda21e62bca4ba26
  - path: .planning/milestones/architecture-ontology/notes/pilot/custody-receipt.md
    sha256: 944e0ac29c885d281a2e3d3642855f31c8cb845b58800453cd97f4b1efc63421
  - path: .planning/milestones/architecture-ontology/notes/pilot/evidence.sha256
    sha256: 1ff81f286680eb0b7029a941a01d1a5a993ac57511dd7a2ee135617fbb9ddef6
  - path: .planning/milestones/architecture-ontology/notes/pilot/facts.json
    sha256: fac24a7f64c6ab31b14041adf0fc9161df66c250e2796b25bccf263333c0dc5c
  - path: .planning/milestones/architecture-ontology/notes/pilot/fixture.sha256
    sha256: fd0619a8e645ba40695e4671d475d329a0808dd1956f5e0a7c815bcb1408c59a
  - path: .planning/milestones/architecture-ontology/notes/pilot/mapping-review.md
    sha256: b777424afd8056319de742f1bd3911de0831530ec47c42da0ad3a824690cedbe
  - path: .planning/milestones/architecture-ontology/notes/pilot/public-fixture.md
    sha256: 1f5ac5923ca55a37fd5f6e3777f31f42014f1b2e632169273c36d14f88e653a2
  - path: .planning/milestones/architecture-ontology/notes/pilot/public-mapping-review-r1/brief.txt
    sha256: e0e6abecec8aad52493d0f7ac034324034255238651e0bbab336feceb301eb6c
  - path: .planning/milestones/architecture-ontology/notes/pilot/public-mapping-review-r1/dispositions.md
    sha256: 22001cfaabbf66ae58f9e8ac8582226bc5797945d59874cf58b47d6217c75e07
  - path: .planning/milestones/architecture-ontology/notes/pilot/public-mapping-review-r1/review.md
    sha256: 7553c4f8cdb2221b68d3b94e1a513040d2bb0bc6b2a2a918924fcdfbe58a3a06
  - path: .planning/milestones/architecture-ontology/notes/pilot/public-mapping-review-r1/run.json
    sha256: eb34a9c67b50a67e2f1ae45ab8daf16e5642ec7ab3d54335f5d797f150013e4f
  - path: .planning/milestones/architecture-ontology/notes/pilot/reserve-custody-20261208.md
    sha256: de2b4e5ae4ecb38c75cecffed51add4d62de737c2d6be811e60b0f6adf44c03e
  - path: .planning/milestones/architecture-ontology/notes/pilot/reserve-custody-audit-20261208.md
    sha256: a2fbd3ad1bc28f42123e7e626db7c781f34ff4b7e6facc815f5c06a4eb9ea590
  - path: .planning/milestones/architecture-ontology/notes/pilot/tracked-paths.txt
    sha256: dde8d4858c3efa5e57dbb1c6580dd25985f3145c521b03c743b31a158691fa2d
  - path: .planning/milestones/architecture-ontology/notes/pilot/trial.md
    sha256: d87bc04ba14ce79cbd2f6a9a6577c2d816582a1edb01f611c9d9f3226f7a7394
  - path: .planning/milestones/architecture-ontology/notes/pilot/verify-1.json
    sha256: def42cfde652bdc501c794bde829693e554016a2ad900a4cff95fb659f5c1467
  - path: .planning/milestones/architecture-ontology/notes/pilot/verify-2.json
    sha256: def42cfde652bdc501c794bde829693e554016a2ad900a4cff95fb659f5c1467
  - path: .planning/milestones/architecture-ontology/notes/pilot/verify-changed.txt
    sha256: f24b6cd7e1a7862750ea8173d86205d77ec72ee2ba50e1193371391865b87169
  - path: .planning/milestones/architecture-ontology/notes/reviews/phase-1-r1/BRIEF.md
    sha256: 9539d24db0299dd78117ff5663eadad3db876769e0072ef27b9dd3983d3d6010
  - path: .planning/milestones/architecture-ontology/notes/reviews/phase-1-r1/FINDINGS.md
    sha256: c8a68eeaa1d4a59742d3d3e91ced4e08a1bfcdc6702aba9a95de10a60ef11901
  - path: .planning/milestones/architecture-ontology/notes/reviews/phase-1-r1/review.md
    sha256: fd5cc1866255a39d9c2ecce045103d2cd1f388688f0aacff5c20e49f3b705fd5
  - path: .planning/milestones/architecture-ontology/notes/reviews/phase-1-r1/run.json
    sha256: 12abb60a602c7e0622de6bd833e3237ec6a7c50f45b58b960d63ec5c0080969e
  - path: .planning/milestones/architecture-ontology/notes/reviews/phase-1-r2/BRIEF.md
    sha256: 9430b17b0a4bee1ab007d0837ccfd7ed7a43c629020df29f1702d8a470662044
  - path: .planning/milestones/architecture-ontology/notes/reviews/phase-1-r2/FINDINGS.md
    sha256: 7b92d840ffe94e20683fc5703d74b7e8f14bdbc36b23be3a626020c5db17edd5
  - path: .planning/milestones/architecture-ontology/notes/reviews/phase-1-r2/review.md
    sha256: 8121daa51ef374d2a0d63b2aa1985422c11bd82605512f606c64d3e17a453eee
  - path: .planning/milestones/architecture-ontology/notes/reviews/phase-1-r2/run.json
    sha256: 376b1bc1cc06f7aa24c0983919f3bf35307fc95f557d815c82fbc26cfbb0008e

---

# Claim

The independently labelled reserve baseline completed 20 byte-identical transcript comparisons and 20 matching independent ordered projections. The adopted Gate B route uses component facts plus the independently ruled public mappings. The original GND source pilot escalated and remains historical.

## Gate output (verbatim)

The public digest command ran from notes/pilot.

```text
public-fixture.md: OK
bundle/model.orm.yaml: OK
bundle/model.recovery.json: OK
bundle/model.verbalization.txt: OK
facts.json: OK
INPUTS.sha256: OK
tracked-paths.txt: OK
verify-1.json: OK
verify-2.json: OK
verify-changed.txt: OK
```

The released dvtm 0.1.67 components checker ran with the pinned GND available and DVT_PYTHON=/opt/homebrew/bin/python3.12.

```text
search rules: no new findings
changed against d87dd092315d492f29704c3336759f6ce2e60a76 (d87dd09): 209 file(s) differ; 0 to fix, 0 warning(s), 0 to reread
```

The original verifier's two exit-0 runs and changed-file exit-3 output are retained in notes/pilot. The custodian's attestation retains the exact clean-tree, source manifest, search, replay, label and archive commands and their results. The private evidence is deliberately retained outside Git in the encrypted archive. Checkability of individual cases is limited to the custodian.

## What shipped and criteria

- A1: 40 successful searches, 20 byte-identical transcript pairs and 20 matching independent projections.
- A2: 12 ownership, four related and four unsupported cases. Four scored families, four distinct expected endpoints, zero public family collisions, zero unresolved and zero label disagreements.
- A3: Both readers resolved expected endpoints. All 16 supported labels cite counted module lines. All 65 source and catalogue references resolve on pinned bytes. The deliberately dangling public endpoint is absent.
- A4 and A5: The GND scan lacked source locators for sync/migration. The owner adopted the component fact export and independent manual review. The public fact export reproduced byte for byte and the review accepted two mappings and narrowed two. Only the ruled locators enter the Gate B handoff. The original pilot's human effort remains unmeasured. The reserve records agent and wall-clock time.

The reserve is the sole Gate C scoring baseline. The original remains separately sealed for audit. It is excluded from scoring and development. Reserve baseline results were top one 6/12, top three 9/12, both related endpoints 0/4 and empty unsupported projections 0/4.

## Review and ruling

Both public evidence review rounds returned CHANGES_REQUESTED. The first round led to the owner-approved bounded reserve repair and separately verified archive recovery. The second round's source citation and custody findings were addressed through the aggregate audit and owner acceptance. The reviewer did not inspect the private case files or rerun the commands. One reviewer is one reviewer.

On 2026-12-08 the owner replied “accepted” to the option of recovery by Astra on this Mac and account. The auditor recovered the encrypted archive via the durable locator and verified all 136 members and both frozen manifests on that boundary. A separate successor and other-device recovery remain untested.

## Boundary

The sample is directional. The original and reserve share one scored family and endpoint. Exact Fable tool-call counts were unavailable. The case wording and grouping could suggest case type. The phase 3 blinded reader has received no packet. No ontology code, product search change, or rollout was exercised.

## Open questions

- Before Phase 2 implementation, appoint an independent mutation-key author and custodian and freeze the key digest.
- At the Gate C report, account for repeated ownership prompts without exposing the cases to implementers before candidate freeze.

## Refuted premises

- The pinned GND scanner did not supply source locators for both pilot families. The owner replaced the route in 002-amendment.md.
- The original label packet tested agreement on curated evidence. The reserve replaced it using a uniform pinned source set.

## Refactoring review

None needed. The phase changed the pilot, planning and evidence records only.
