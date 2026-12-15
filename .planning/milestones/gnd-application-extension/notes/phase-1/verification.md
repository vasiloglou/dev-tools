# Verification of 1de32834f6789f22e713fb39caed3e0d92c42b76

Run on beast-3 with GND at 391db8dea8f0fd488d1e07fce7fae34d3579bb52 and Python 3.11. The independent application gate executed 102 cases with no skips.

The full application export and JUnit XML stay outside Git. Only holders of those files can check these two SHA-256 digests. The case list and summarized observations are retained here.

    00c0f629ab20b70c398700ad906487c6401ccbb793920c129c8dc8b7be54c303  app.json
    08eea8e9be09d2cc8c8fdec679359cd68d9957097bcf8403776d3aacff4ee84f  app.xml

    uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_gnd_existing_applications.py tests/test_gnd_application.py -q
    ........................................................................ [ 70%]
    ..............................                                           [100%]
    102 passed in 39.08s
    exit 0

    reach_gate.py phase --target origin/main --state .planning/milestones/gnd-application-extension/notes/phase-1/reach-start.json --output .planning/milestones/gnd-application-extension/notes/phase-1/reach-result.json --summary
    enforced cumulative: 0 obligations, 0 missing
    enforced local: 0 obligations, 0 missing
    exit 0

    uv run --no-project --python 3.11 python plugins/dvtm/skills/components/scripts/components_index.py --check --strict
    WARN `--no-project` was provided, but no project was found
    exit 0

    uv run --no-project --python 3.11 python plugins/dvtm/skills/components/scripts/components_index.py changed --base cf581af6 --strict
    WARN `--no-project` was provided, but no project was found
    search rules: no new findings
    changed against cf581af6 (cf581af): 21 file(s) differ; 0 to fix, 0 warning(s), 0 to reread
    exit 0
