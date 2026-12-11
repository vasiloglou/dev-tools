# Select a prime number with GND

Run this command from the directory containing this README. Replace `17` with the integer to check.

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
