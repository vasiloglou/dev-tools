# Phase 1 plan review replay

The owner authorized a private verifier copy on 2026-12-16 for #177. Apply the patch to a fresh copy of the installed dvtm 0.2.45. Keep the installation and original evidence unchanged. Run from the milestone checkout with RELEASE set to that plugin root.

```sh
set -eu
copy=$(mktemp -d)
cp -R "$RELEASE" "$copy/dvtm"
reader=skills/process-phase/scripts/review_tool.py
patchfile=.planning/milestones/required-component-index/evidence/phase-1/plan-reader.patch
echo "aa614a4a7a3a27f19956ba020d780ef5e22fcd132d963411736395707948831a  $patchfile" | shasum -a 256 -c -
echo "0df6fe158b110b10a594fd85b22e0167e642f56e4be077f69aa9a1073094dea4  $copy/dvtm/$reader" | shasum -a 256 -c -
patch -d "$copy/dvtm" -p1 < "$patchfile"
echo "1aac52cb73903656d427179dbb5d710208cfbc10575b752c22f73823f0e211b8  $copy/dvtm/$reader" | shasum -a 256 -c -
"$copy/dvtm/bin/dvt-python" "$copy/dvtm/skills/process-phase/scripts/phase_tool.py" milestone setup --name required-component-index --phase phase-1 --harness codex --format json
```

The exact answer at notes/reviews/plan-r1/review.md mapped sequential level-four headings to F1–F7. Seven controls matched the original reader with added whitespace, duplicated and displaced numbers, changed verdict, explicit labels, an unrelated heading and an empty answer. The ordinary status command still exited 1 for changed plan bytes. Native setup checked the retained history and the owner's plan delta and exited 0. Neither the patched reader nor an additional opinion applies to the revised spec.
