# Pre-implementation observation

Revision 39f4a6dde1ee911a0e95a59c5c98cf7b42fd78ca, Python 3.11 on the designated remote CI machine. Both corpus files have 320 unique IDs and identical ID sets.

The existing parse_frontmatter helper returned a different field map for 91 of the 109 positive inputs covering claim_controls, prove_format and trial_home. The comparison exited 1 as expected before implementation. This is a direct scalar reader observation. Public command behavior, pin diagnosis and parsing cost still need their own tests.

Run from the repository root after the corpus commit.

```sh
python -B - <<'PY'
import json
from pathlib import Path
from runpy import run_path

fixtures = Path(".planning/milestones/structured-prove-parsing/notes/phase-1-corpus")
inputs = json.loads((fixtures / "inputs.json").read_bytes())
key = json.loads((fixtures / "answers.json").read_bytes())
parse = run_path("skills/phase/process-phase/scripts/phase_tool.py")["parse_frontmatter"]
checked, differences = 0, []
for item in inputs:
    fields = key[item["id"]].get("fields")
    if not fields or not set(fields) <= {"prove_format", "claim_controls", "trial_home"}:
        continue
    checked += 1
    if parse(item["document"].replace("\r\n", "\n")) != fields:
        differences.append(item["id"])
print(len(differences), "of", checked)
assert not differences
PY
```

This observation characterizes the old generic reader. Judge the replacement on Prove inputs through the selected entry points. Unrelated planning commands can retain their own reader.
