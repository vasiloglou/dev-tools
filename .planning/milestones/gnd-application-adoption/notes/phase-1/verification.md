# Verification of 09cb11ba15e84be109cdc98ce4ec25f804c8e844

Run on beast-3 with GND at 391db8dea8f0fd488d1e07fce7fae34d3579bb52 and Python 3.11. The independent application gate executed 73 cases with no skips.

The full application export and JUnit XML stay outside Git. Only holders of those files can check these two SHA-256 digests. The case list and summarized observations are retained here.

    3189fe2c21a05d4a248753ca8c4f0e66552bbb1b6f0bba95a42cd75256198623  app.json
    a8739adb3282ed9d98ef531c83e6a72c1dd235d1248b5674215936c613fe7385  app.xml

    uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_gnd_application_adoption.py -q
    ........................................................................ [ 98%]
    .                                                                        [100%]
    73 passed in 13.14s
    exit 0

    reach_gate.py phase --target origin/main --state .planning/milestones/gnd-application-adoption/notes/phase-1/reach-start.json --output .planning/milestones/gnd-application-adoption/notes/phase-1/reach-result.json --summary
    enforced cumulative: 0 obligations, 0 missing
    enforced local: 0 obligations, 0 missing
    exit 0

    uv run --no-project --python 3.11 python plugins/dvtm/skills/components/scripts/components_index.py --check --strict
    WARN `--no-project` was provided, but no project was found
    exit 0

    uv run --no-project --python 3.11 python plugins/dvtm/skills/components/scripts/components_index.py changed --base cf581af6 --strict
    WARN `--no-project` was provided, but no project was found
    search rules: no new findings
    changed against cf581af6 (cf581af): 30 file(s) differ; 0 to fix, 0 warning(s), 0 to reread
    exit 0
