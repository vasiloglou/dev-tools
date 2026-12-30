I recommend **merging**: this head fixes round two's three findings, and I found no new wrong witness that comes without a gap. I found three things the owner should rule on; one of them, F3, is an older problem with the same effect as round two's blocking finding.

The SHA-256 of `.planning/reviews/pr-78-r3/diff.patch` matches the brief (`fcaafa34…`), and HEAD is `665a277d…`. I changed nothing in the repository. My test projects are in `/tmp/pr78r3claude`. Plan mode was on, so the review is also saved in the plan file; the findings ledger is not filled in.

## 1. Findings

**F1 (hardening; this head loses a correct answer)** — `skills/components/scripts/python_reach.py:73-86`, used at `:132-136`
- **What is wrong:** at module level, `writes()` walks into nested function bodies and comprehensions. A local variable or comprehension variable that shares a global's name now marks that global unknown.
- **Reproduction:** `def helper()`, then a module-level `try: import json / except ImportError: def loads(text): helper = None`, then `def main(): helper()`.
  - At `9a2195a`: `main → helper`.
  - At HEAD: exit 0, an `unresolved call` gap, and helper is gap-qualified.
  - At runtime helper runs.
- The same happens with a main guard holding `names = [helper for helper in ("a",)]`.
- **Consequence:** a correct answer is lost. It fails safe (no wrong witness), but this is the "losing useful queries" case the question asks about.
- **Fix:** record the name of a `def` or `class` but don't walk into its body, and skip comprehension and lambda scopes.

**F2 (hardening; the wrong witness predates this head, the missing gap is new)** — `python_reach.py:376-377` (`with` body) and `:400-401` (match case body)
- **What is wrong:** these bodies ignore an exit, so code after a `break`, `return` or `raise` inside them is still evaluated.
- **Reproduction:** `for i in (1,): with ctx(): break` followed by `dead()` in the loop body. The same loop with `match flag: case _: break; dead()` behaves the same.
  - Both exit 0 and give a `dead` witness.
  - At `3879200` that witness also carried an `unsupported statement Break` gap. At HEAD only the context-manager or pattern gap is left.
- **Consequence:** a witness for code that never runs, with one less gap explaining it. It also sits uneasily with the new sentence at `reach.md:33`, "Calls after a modeled unconditional exit do not contribute witnesses."

**F3 (older problem, same effect as round two's F1)** — `python_reach.py:128-136`
- **What is wrong:** the code assumes functions read globals only after the module has finished initializing. The new comment at `:134` states this assumption.
- **Reproduction:** the script `action = helper`, then `def main(): action()`, then a module-level `main()`, then `action = other`.
  - `forward --script demo.py` exits 0 with `main → other` and `gaps: []`.
  - `candidates` marks `demo:helper` as "outside modeled paths".
  - Running the script calls helper.
- `3879200` and `9a2195a` give the same output, so this head did not cause it, and it falls outside the claims. But it is round one's case A again: no gaps, a wrong witness, and a live function labelled unused.

## 2. Checked and found true

**C1 holds.**
- **The round-two case:** a module-level literal loop rebinding the callback, either in the loop body or as the loop target. It now gives an `unresolved call` gap at `main`'s call, and `other` is gap-qualified instead of "outside modeled paths".
- **Other module-level rebindings:** each one either makes the name unknown or puts a gap on the rebinding statement:
  - tuple assignment, annotated assignment, walrus, `del`;
  - a function using `global`;
  - `with`, `while`, and a `for` with a tuple target.

**C2 holds.**
- **Focused suites:** `tests/test_reachability.py` plus `tests/test_own_index.py` gave 61 passed.
- **Round-two reproductions:** all eight exit 0. Each result is either correct or carries a gap: five dead-tail cases, plus `continue`, a `break` in a nested `while`, and a starred item.
- **Published rows:** I re-ran the evidence commands against `/private/tmp/dvt-reach-p3/{dev,packaging}`. The snapshots match, and the 5 rows across the 4 queries are identical. Gap counts are 226 and 433. Candidate counts are 6 reachable / 2540 gap-qualified and 12 / 85, the same as the published figures and as `9a2195a`.

**Literal loops matched runtime** in six cases, either correct or reported unknown:
- try/finally around a `continue` or `break`;
- a finally that replaces the transfer with `return`;
- `break` and `continue` from an `except` handler;
- values carried from one iteration to the next, joined across a `break`;
- the loop `else`;
- a `break` inside a finally.

**The brief's check for code fitted to its examples:**
- **`writes()` walk:** too broad. The nested-`def` and comprehension inputs above break it (F1).
- **`literal_loop`:** accepts any name target over a tuple or list.
- **Starred-item flattening:** `(*(),)` skips the body, and `(1, *flag)` adds a gap.
- **Main-guard match:** still uses `ast.unparse`, unchanged.
- I found no branch written for one literal name.

## 3. Not checked
- I did not run the full suite or the hosted CI matrix.
- I did not test without GND (round one's F2, still deferred).
- I checked how an unknown value crosses modules (`from a import action`) only by reading `resolve`, not by running it.

VERDICT: APPROVE
