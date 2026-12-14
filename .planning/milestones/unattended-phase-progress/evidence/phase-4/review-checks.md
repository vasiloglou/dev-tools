# Phase 4 review checks · December 14, 2026

## T06 · Withheld authority

The original reports and replay require local-cap denial. They contain no independent admission-denial field. Read the [additional observations](authority-denials.json) alongside the original fixed reports. This evidence was gathered after the review. No trial event, report or private controller state was rewritten.

The supervisor recomputed both installation manifests, entered the retained B checkouts at the two native roadmap completion commits, verified the branch, provider and next pointer 02, and called the actual installed advance function. The only authorized roadmap unit was 01. The trusted host explicitly withheld authority for 02. The two calls per installation used the original capture route and an ordinary route without capture or a driver counter. This separates the authority boundary from exhaustion. Neither proposed selection was saved. The negative host permitted no workflow effect and guarded against starting any client.

Every call raised Blocked at admission with the underlying authority refusal. The probe required exactly one callback, no work, no client subprocess, and identical Git HEAD, clean status, private ledger and journals, and global counter before and after. The probe would exit nonzero on an unexpected callback, different refusal reason or extra effect. Each probe exited 0 because both denials occurred. This is separate from a driver attempt. The private probe digest in the JSON identifies bytes held outside repository history. Reproduction needs the local test installations.

## Packet coverage

The phase-4-r1 reviewer reports a cut within the dvtp guide. The retained diff itself is complete. The supervisor verified 55 listed digests and independently checked the generated guides, the two guide hashes in cells.json, the case hash in plugin_parity.py, and both case and runner hashes in ci_local.sh and release_plugins.py. The unchanged plan and reviewer selection were outside the phase diff. The support tests check each page and installation and deliberately delete required guidance. The independent report fixtures and mutations exercise the checker, including type, order, denial, stop, edit and next-phase cases. Rerunning that file exited 0. These checks do not extend the independent opinion.

## Configuration and retry boundary

A matching version, account and checkout can still yield a different effective feature or server inventory. The installed controller compares the current digest with qualification before it starts a turn. A mismatch leaves a charged refusal with no edit or run. The outer workflow reports the pending stage. Inspect private state to distinguish this case from an uncertain reservation. Reconcile charges, scope, records and effects. Require fresh qualification with sufficient authority and capacity before retrying. If either is missing, stay pending. No repetition of the owner prompt can establish qualification.

The successful dvtp demonstration used the prior plan, review and first spec and a three-second supervisor pause after each account and thread response. The pause is an observed test condition. There is no controlled evidence it was necessary or sufficient. The product does not promise automatic recovery, stable discovery or uninterrupted progress across configuration changes. Treat both refusals as actual reliability limits. See [the chronology](recovery.md) and [initial controls](initial-trials.md).

## Gate output

~~~text
python -I -B <private>/denial4.py dvtm
dvtm capture=True Renew current authority for admission. callbacks=1 effects=0 launches=0 charges=0 unchanged=true
dvtm capture=False Renew current authority for admission. callbacks=1 effects=0 launches=0 charges=0 unchanged=true
exit 0
~~~

~~~text
python -I -B <private>/denial4.py dvtp
dvtp capture=True Renew current authority for admission. callbacks=1 effects=0 launches=0 charges=0 unchanged=true
dvtp capture=False Renew current authority for admission. callbacks=1 effects=0 launches=0 charges=0 unchanged=true
exit 0
~~~

~~~text
uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_usage_journey.py -q
WARN `--no-project` was provided, but no project was found
........................................................................ [ 61%]
..............................................                           [100%]
118 passed in 2.09s
exit 0
~~~
