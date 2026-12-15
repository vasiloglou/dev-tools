# Verification of 954cddf41c9a92b54d9c095c98a7ae07be2c789f

Run on beast-3 with GND at 391db8dea8f0fd488d1e07fce7fae34d3579bb52 and Python 3.11. The independent application gate executed 91 cases with no skips.

The full application export and JUnit XML stay outside Git. Only holders of those files can check these two SHA-256 digests. The case list and summarized observations are retained here.

    0df3c95952a24e2c3303d3d082da6b91055fb9732396397c3c71980853677c12  app.json
    5f7ed1b0972b59fb6327b79cecd6ed7149ff635d2cfb34e7f352652012d69a01  app.xml

    uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_gnd_existing_applications.py tests/test_gnd_application.py -q
    ........................................................................ [ 79%]
    ...................                                                      [100%]
    91 passed in 35.05s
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
    changed against cf581af6 (cf581af): 13 file(s) differ; 0 to fix, 0 warning(s), 0 to reread
    exit 0
