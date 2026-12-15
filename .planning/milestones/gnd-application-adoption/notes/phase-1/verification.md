# Verification of b8408dd1d7539081d3350dad584914ed68b435d2

Run on beast-3 with GND at 391db8dea8f0fd488d1e07fce7fae34d3579bb52 and Python 3.11. The independent application gate executed 30 cases with no skips.

The full application export and JUnit XML stay outside Git. Only holders of those files can check these two SHA-256 digests. The case list and summarized observations are retained here.

    1ec1eb5b2f7c5a4aa8e5b4bca3d63f3e48cfed9a6dad8479d9cd71ad5653e8a1  app.json
    f714fabde3f0a74bb2e6748b938da3c8bfa68b301cdcce16000b05e99d27aa24  app.xml

    uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_gnd_application_adoption.py -q
    ..............................                                           [100%]
    30 passed in 8.92s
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
    changed against cf581af6 (cf581af): 22 file(s) differ; 0 to fix, 0 warning(s), 0 to reread
    exit 0
