# Review phase-3-r2: the factory, star-import and legacy-root repairs

All 32 files the brief lists match their SHA-256. I changed nothing in the repository. The only thing I wrote is a scratch checksum list at `/tmp/r2sums.txt`, outside the checkout.

**How I ran it.** GND is not installed here (`which gnd` finds nothing), so I could not run the public `reach` command or the four new tests, which all need GND. Instead I ran `Index` and `Extraction` at `e6199c9` on sources held in memory, with no bytecode writes. I counted a definition as reached if the edges lead to it from `ex.entry`, and I collected the gaps whose owner is reached. That is the edge and gap data that `infer()` hands to GND.

## 1. Findings

None of the cases below shows a regression or a wrong answer without a gap in the changed code.

The flaw r1 described in its F2 note is still there in the ordinary name machinery, and is not part of this change. It is not a finding of this round:
- **Input:** `def handler(): pass`, `def helper(): handler()`, then `from other import *` (where `other` defines `helper`), then `def main(): helper()`.
- **Result:** the analyzer reports `app:handler` reached with no gaps. Real Python calls `other.helper`.
- **What the repair covers:** only `stable_binding`, which is enough for the wrapper's own bindings. Treating `"*"` as a possible write in general would need its own ledger row, as hardening or deferred, if the owner wants it.

## 2. What I checked and found true

**F1 (factory call at definition time) is closed.**
- At `python_reach.py:711-716`, `@relay` now adds the edge `app:<module> → app:relay`, citing the decorator's span.
- With the r1 reproduction, both `app:relay` and `app:handler` are reached.
- Neighbor case: `@never def routed(): handler()` with `main` calling `routed()`. `app:never` is reached at definition time, `handler` is not, and there is no gap. That is correct, because the wrapper returns `None`.

**F2 (star imports) is closed.** `stable_binding` now returns `None` when the module has any `*` import.
- A star import inside `try:/except ImportError:` turns the wrapper back into a gap ("definition-time decorator dispatch", "decorated or deferred callable"). `writes()` uses `ast.walk`, so nested imports count.
- A star import placed after the decorator is applied drops the module's forwarders. That is conservative.
- Because `writes()` walks into function bodies, a `global relay` rebinding inside a function also counts as a second write, so it too falls back to a gap.

**Other ways to rebind the factory before it is applied.** None of these is silent. Each still reaches `handler`, but alongside a gap at the reached module:
- A circular import in which `other.py` does `import app; app.relay = …` gives "unsupported statement Assign".
- Importing the module into itself and assigning to `_me.relay` gives the same gap.
- Assigning through `sys.modules[__name__].relay = …` gives that gap plus the "possible implicit … dispatch" gaps.

**F3 (decorated console roots) is closed.** `console_entry` now follows the body when the decorator is not a modeled wrapper.
- `@click.command()`: the body and `handler` are reached, along with the definition-time decorator gap and the external `click:command` gap.
- `@relay` as a console root reaches `handler`.
- `@never` and `@guarded` with no arguments do not reach `handler`, and raise no gap. That matches the wrapper's semantics.
- A method decorated with `@relay` stays a gap.

**Plugin copies.**
- The three copies of `python_reach.py` have the same SHA.
- `build_plugins.py --check` exited 0.

**Code fitted to its examples (standing check).**
- `wrapper_guard` accepts only `kwargs.get` with a string-literal key, or a `None`/bool literal, and raises for anything else. The fallback is a gap, which loses precision but never gives a wrong answer.
- At the call site, the reading of supplied keywords maps `**opts` to `None`, and so to "unknown". `done=1` and `done="yes"` also become unknown, which keeps both branches.
- The new `stable_binding` check is a set-membership test on parsed AST names, not a pattern over source text.
- The tests' `"decorat" in reason` and the `app.py:{line}:` prefix checks are assertions over the tool's own output, not product code.
- I found no regular expression or string matching over source in the repair.

## 3. What I could not check

- I could not run the public CLI, GND inference or the four new tests, which need GND. I did not re-run the 243 selected tests or the replay lanes. My conclusions come from the edges and gaps, not from the `reverse` output.
- I did not check that `phase-3-reach-report.json` or the rewritten `reach-evidence.json` came from exactly this code.

VERDICT: APPROVE
