# Spending limit exercise

Use Python 3.11 or later. The plan-reader inputs are under `examples/dependency-exposure/`. Each snapshot is a separate tree. Treat Python files as data. Do not execute or import them. The plans illustrate selected fields, without live workflow approvals.

1. Give a forecaster only the `before/` tree. Read the wave 1 plans in `.planning/phases/01-book-import/` and inspect imports under `src/`. Which plans might need a conversation? Which can proceed independently?
2. For wave 2, is anyone responsible for reading the proposed job file? Describe the missing role and a failure that could be tested.
3. Freeze answers before opening `first/`, then `repair/`. Which import was already present, which was introduced later, and when did the roster change?
4. Separately predict what a strict reader will accept when the writer gains a new key. Test default settings, a standing policy, both together and an unrelated field.

Keep the evaluation directory out of every forecast packet. Its sibling files contain evaluator-only data. No forecast may read future snapshots or other branches.
