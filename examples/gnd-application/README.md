# Select a prime number with GND

Run this command from the directory containing this README. Replace `17` with the integer to check. The command uses Python’s decimal `int()` syntax, so `+17` and `1_7` also select 17.

```sh
uv run --no-project --python 3.11 --with 'get-nick-done[synth] @ git+https://github.com/vasiloglou/gnd-public@391db8dea8f0fd488d1e07fce7fae34d3579bb52' python select_number.py 17
```

| Input or condition | Exit | Output |
|---|---|---|
| 17 | 0 | The selected integer on stdout |
| 15 | 1 | The failed `prime_only` precondition on stderr |
| Provider, input or checker error | 2 | A diagnostic on stderr |

The pinned model validator rejects direct calls to project functions. The Python
application reads the fact name and bound role from the operation’s precondition
and calls the registered provider once. The default provider, `is_prime(number: int) -> bool`,
exercises this binding. A bounded model could express primality with divisor facts,
modulo and negation.

Each invocation starts with an empty, covered `selected` relation. A true observation
supplies the candidate’s `is_prime` row. A false observation supplies no row. Testing
one candidate leaves coverage of the full prime relation undeclared. GND checks
the precondition and computes the selection effect.

Call `select_number(number, providers=..., model_path=...)` to inspect the raw GND
`report` and ordered `evaluations`. Each evaluation records the fact name, bound
roles and Boolean result. A binding failure raises `BindingError`. GND can compute
a hypothetical post even for a violation. The command publishes the selected row
only after an accepted transition.

The independent badge trial applied the skill to enrollment and shift membership.
Its initial run verified B1–B5 and reported U1 unresolved. Later CLI controls
exercise descriptor writes, provider and factory failures, and interrupt
propagation. The trial retains both sets of results and a pinned replay command.
[Badge trial evidence](../../.planning/milestones/gnd-application-skill/notes/phase-2/trial/evidence/README.md)
