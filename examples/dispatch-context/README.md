# Dispatch context examples

Run these from the repository root with a Python environment that has the tested GND installed.

```sh
root=examples/dispatch-context
index=skills/components/scripts/components_index.py

python "$index" --root "$root" reach reverse --entry stage_table:run --target stage_table:trim --suggest-context
python "$index" --root "$root" reach reverse --entry stage_table:run --target stage_table:trim --suggest-context --context stage_table.context.json

python "$index" --root "$root" reach reverse --entry decorator_registry:run --target decorator_registry:double --suggest-context
python "$index" --root "$root" reach reverse --entry decorator_registry:run --target decorator_registry:double --suggest-context --context decorator_registry.context.json
```

| Example | Without context | With context | Distinct gaps in both runs |
|---|---|---|---:|
| Stage table | No result for `stage_table:trim` | `conditionally-retained` | 4 |
| Decorator registry | No result for `decorator_registry:double` | `conditionally-retained` | 6 |

The worker suggests the registration and lookup spans. The supplied context retains the handler when the root reaches the initializer and the lookup. The dynamic `getattr` call in each example remains unresolved. The raw gaps stay visible with the context applied.
