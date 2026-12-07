# Review phase-3-r1: forwarding-decorator grammar

I checked all 26 files the brief lists with `shasum -a 256`, and each one matches. I changed nothing in the repository; the only file I wrote is the plan file that plan mode requires.

**How I ran it.** GND is not installed on this machine (`which gnd` finds nothing), so I could not run the public `reach` command or the tests marked `requires_dispatch_gnd`. Instead I ran `Index` and `Extraction` in a separate Python process with no bytecode writes, using sources held in memory. I treated a definition as reached if the extractor's edges lead to it from the entry, and I collected the gaps raised by reached owners. That is the edge and gap data `infer()` hands to GND. To compare before and after, I loaded the version at `a6d85a0` from `git show`.

## 1. Findings

**F1 (blocking): `skills/components/scripts/python_reach.py:708-709`, also in both plugin copies.** The change suppresses the "definition-time decorator dispatch" gap whenever the decorated function is a modeled wrapper. But no edge models the call `relay(routed)` that applying the decorator makes when the module is imported.
- **Consequence:** the decorator function (the factory) is called every time the module loads. Yet `reverse --target app:relay` (or `paper.wrapping:relay` in the shared fixture) now returns no witness and no gap. `candidates` would report it as unseen rather than gap-qualified. Before this change the same input raised the gap.
- **Reproduce:** take `wrapping.py` and add `@relay def routed(m, *, done=False): handler()` and `def main(): routed('x', done=True)`, then run from `app:main`.
  - At `a6d85a0`: reached `['app:main']`, with gaps including `app.py:40:0-41:13 definition-time decorator dispatch`.
  - Now: reached `['app:handler', 'app:main', 'app:routed']`, with gaps `[]`, and `app:relay` absent.
- **Fix:** add an edge from the module to the factory, citing the decorator span, or keep a gap for the factory call.

**F2 (hardening; the same flaw already exists for ordinary functions): `python_reach.py:287-290` (`stable_binding`).** It finds the single statement that binds a name by calling `writes()`. `writes()` records `from m import *` as the name `"*"`, so a star import between the factory and the place it is applied counts as no write.
- **Consequence:** an incorrect handler witness with no gap. Suppose `other.py` defines `def relay(f): return lambda *a, **k: None` and `wrapping.py` has `from other import *` just above `@relay def packaged`.
  - The analyzer reports `app:handler` reached and no gaps.
  - Real Python, with both modules loaded in the interpreter, returns `None` and never runs `handler`.
  - The same happens when the star import rebinds `wraps`.
- **Scope:** this flaw already existed. A plain function rebound by a star import is also followed wrongly with no gap (`helper` case). But the new matcher's claim of a stable binding depends on it, so a one-line fix there (treat `"*"` as a possible write of any name) would close it for wrappers.

**F3 (completeness): `python_reach.py:562-572` (`console_entry`).** A console root with any decorator the grammar doesn't support (`@click.command()`, typer) now gets only the gap "unsupported decorated console entry", and its body is not followed at all.
- **Consequence:** a forward query on a click console script lists no targets, where before it listed the body's targets. Meanwhile `--entry app:main` on the same function still follows the body. This is sound (it is a gap, not a wrong witness), but it is a visible regression for the most common kind of decorated console root.
- **Spec:** the spec only asks to "stop claiming a body that never forwards when the supported wrapper rules establish that outcome". This change does more than that. The owner should confirm it is intended.

## 2. What I checked and found true

- **`wrapper_guard` and `forwarding_paths`:**
  - `done=False`, `done=None` and a guard key passed by position (`routed('x', True)`) all exclude the handler. That is correct, because the key is then absent from `kwargs`.
  - `done=1` (a literal that isn't a bool) keeps the path and cites the guard.
  - `**opts` at the call site makes the guard unknown.
  - Any statement other than `pass`, `if` or `return`, and any guard shape other than a constant, `not`, or `kwargs.get` with a literal key, falls back to a gap.
- **Calling the decorated function through a callback parameter** (`run(routed)`, then `f(done=False)`) keeps the guard semantics correct.
- **`stable_binding` and the definition-order check:**
  - A class body that assigns `relay` turns the wrapper back into a gap (the walk is conservative).
  - Rebinding `relay` through `exec` or `globals()[...]` gives a witness, but alongside the unresolved-call gaps that already existed.
- **`wraps_metadata`:** the binding must come before the decorator is applied, the import must be unique, and a local `functools` module disables it.
- **Rejected shapes:** async functions, generators, decorator stacks, captured-name shadowing and annotated factories are all rejected.
- **Argument checks:** `missing_forwarded_arguments` handles required positional and required keyword-only parameters, and the wrong-arity test raises the binding gap.
- **Code fitted to its examples:** the `kwargs.get(<str literal>)` matcher is narrow but conservative. `"done" in kwargs` and `kwargs["done"]` both fall back to a gap, which loses precision but never gives a wrong answer. I found no regular expression or string matching over source.

## 3. What I could not check

- I could not run the public CLI or the GND inference, so I could not confirm that the reverse, candidates and scenario outputs follow from the edges and gaps above. The 239 selected tests and the replay lanes in the plugin and sync layouts were not re-run.
- I did not check whether the rewritten `reach-evidence.json` is the output of this exact code.

VERDICT: CHANGES_REQUESTED
