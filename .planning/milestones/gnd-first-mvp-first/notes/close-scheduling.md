# Delegated verification amendment · 2026-12-15

Before starting full CI at cbe059ed25b3d7b60c649b018a97e640dcaa899c, delegated (auto=true) approved a scheduling and reporting change under the [intake](auto-intake.md). The reviewed [plan](gnd-first-mvp-first-plan.md) remains at SHA-256 df4ea39f9d01c3dfe4cb73ab40a8765dc32853fdb838a1f1b69976388cee09b6. Keep its original command here for comparison.

```sh
uv run --no-project --python 3.11 --with pytest python -m pytest tests -q
```

Run the entire tests directory once on beast-3 with Python 3.11, pinned GND and eight workers. Use the [earlier close](../../structured-prove-parsing/) as the scheduling precedent. Collect item outcomes to reconcile the case IDs required by plan finding F5. The full run is long even with parallel workers. Preserve the selection, slow cadence, refusal on a missing required result, three focused commands and review authority. Record the actual command below. No serial run is claimed.

```sh
uv run --no-project --python 3.11 --with pytest --with pytest-xdist python -m pytest tests -n 8 -v -rfs --tb=short -p no:cacheprovider --junitxml=../gnd-first-close.xml
```
