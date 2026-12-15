# Keep the wrong-desk failure

Use a disposable phase 04 project with the kept lending trial. Follow the
trial instructions and set `challenge_replays: propose` in CONTEXT.
Save the JSON from `check --prove 04` as `checked.json`. Required mode
still exits 1 because the example has coverage gaps. Inspect the issues.

Find the `replay proposal ` note for the eligible source transformed to the
other desk with two deletions. Copy only the JSON after that prefix into
`tests/fixtures/p04_replay/checkout.json`. The second case has the same
input but a different origin. Keep both in the original trial.

Compare the source manifest, rule, generator, decisions, adapter and subject
digests to your reviewed originals. Run a fresh check and feed its JSON to
the comparison below. The comparison only establishes agreement with that
report. An edited report cannot establish its own authenticity.

From the project root, set `example` to the absolute path of prove-lending.
Use a fresh acceptance directory. Copy the reviewed product separately.

```sh
python "$example/regression/review.py" tests/fixtures/p04_replay/checkout.json < checked.json
mkdir -p tests/acceptance/p04_replay
cp "$example/regression/test_checkout.py" "$example/regression/p04_helpers.py" tests/acceptance/p04_replay/
cp "$example/subjects.py" .
PYTHONPATH=. CHECKOUT_SUBJECT=ignore-branch python -B tests/acceptance/p04_replay/test_checkout.py
```

Expect exit 1 with `expected deny, observed allow`. Desk 2 granted membership
to patron 7 at time 9. That cannot authorize desk 1 at time 10. A grant
at desk 1 must allow checkout. Review the helper, contrast and fixture and
trace them to the rule in 04-TESTS.md. Obtain the normal initial Specify
approval. Only then run the installed phase tool with
`testlock --phase 04 --write --fixture tests/fixtures/p04_replay` and
`check --testlock 04`. Stop if a lock exists. Follow Specify for any amendment.

```sh
PYTHONPATH=. CHECKOUT_SUBJECT=reference python -B tests/acceptance/p04_replay/test_checkout.py
```

Expect exit 0 on identical locked bytes. The regression needs only Python,
the local product, the test, the helper and the fixture.
