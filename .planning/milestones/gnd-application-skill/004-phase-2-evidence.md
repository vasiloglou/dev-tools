---
milestone: gnd-application-skill
station: "phase-2-evidence"
skill: "n/a -- repository development, not a run of a project workflow skill"
scope: phase-2-evidence
date: 2026-12-11
gates:
  - command: "Compare the 003-phase-2 evidence rows with git ls-tree -r 72fdb172, then hash git show 72fdb172:<path> for every tracked row"
    exit: 0
    output: "146 tracked digests verified; 2 untracked Python cache files excluded."
evidence:
  - path: .planning/milestones/gnd-application-skill/003-phase-2.md
    sha256: 3c53df8de52cb6627bd27633287c433dbc1eb2394355113490de93d59c9b03ad
  - path: .planning/milestones/gnd-application-skill/notes/phase-2/tracked-evidence.json
    sha256: 96c35798fcd1402daf2041a40595de4b3d57f799a9a62e419f59c736d4466120
---

# Corrected phase 2 evidence inventory

Record 003 enumerated the trial directory from disk. That included two locally generated Python bytecode files under app/service/__pycache__ alongside committed source and results. Neither cache file belongs to the replay bundle. The corrected inventory is notes/phase-2/tracked-evidence.json. It identifies both exclusions and the original Git revision. All 146 tracked evidence digests matched their Git objects, and the original trial archive contained 114 tracked files. Records 001 and 002 independently reproduced all 14 and 33 digests respectively.

The correction is limited to the evidence inventory. The clean-archive replay, panel quorum, findings dispositions and phase 2 ruling were all based on tracked inputs. The clean checkout verified admission, normal denials, unavailable results and the independent U1 control without either cache. No new product behavior or residual is introduced.
