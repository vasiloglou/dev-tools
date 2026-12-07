# Phase 3 · Follow source-visible forwarding decorators

**Delegated approval (auto=true), December 7, 2026.** The reviewed milestone plan §4 P3, §9 and [verification selections](plan-gate-checks.md) govern this phase. Reuse Phase 2’s pinned console query and witness model. The new fixture is part of the same console package.

## Criteria and boundaries

| Requirement | Control |
|---|---|
| **A source-visible wrapper forwards ordinary arguments.** | A local decorator defines and returns a synchronous variadic wrapper. The wrapper calls the captured input through its own positional and keyword arguments. Ordinary caller keyword binding is checked at the receiving function. |
| **The witness explains the call.** | Check source spans for application, wrapper invocation, the call to the captured definition, and any forwarding guard. |
| **Metadata alone adds no call.** | A recognized `functools.wraps` around a forwarding wrapper retains its witness. The metadata-only wrapper never reaches the captured handler. |
| **Early return and rebinding stay sound.** | An early return yields no handler call. A captured name rebound before forwarding and a decorator stack remain gaps. A known guard selects the appropriate path before scheduling. |
| **Advisory behavior remains qualified.** | Unsupported decorators keep both a source gap and the associated reverse/candidate qualification. Legacy cache and registry cases remain covered. |

Reuse the existing `Index` bindings, extractor context allocation, call binding and proof sites. The supported grammar is one module-local, undecorated factory function, one captured positional input and one nested synchronous variadic wrapper returned by name. The wrapper may use recognized `wraps(captured)` metadata. Its bounded suite consists of pass, string docstrings, returns and small conditionals on simple boolean literals or a literal-key lookup on the keyword arguments. The only supported forwarding expression calls the unchanged captured input with exactly the wrapper’s positional and keyword collections. Unsupported effects, rebindings, and wrapper stacks preserve a gap. Existing static query and evidence formats carry the new spans without a schema change.

Ordinary positional and named keyword call sites bind arguments through the existing extractor. A proven false guard or unconditional early return excludes the forwarding edge. A supported unknown boolean preserves the conditional path and cites the guard. The model neither executes decorators nor derives reachability from metadata. Decorated entry roots must preserve unsupported gaps and stop claiming a body that never forwards when the supported wrapper rules establish that outcome.

## Standing rules and gates

- **A script change comes with a test.** The worker and public CLI are exercised through the expanded console fixture and wrapper controls.
- **The plugins are rebuilt, and released under a new version.** Bump once and produce both packaged copies and the refreshed index.
- **A wording change says what prompted it.** Describe when the previously opaque decorator has source evidence and where the qualified gap remains.
- **Shared skills stay general.** The wrapper grammar uses ordinary Python bindings.
- **Both agents read the same file.** Verify the worker and reference in both plugins and the supported sync layout.
- **Captures on the site are real output.** Run the supported and unsupported wrapper cases through the shipped command.
- **The page that describes it is updated too.** Update the adoption guide and reach reference.

Use the corpus-first approval gate and keep the literal argument and decorator registry controls. Run the four selected compatibility suites, component and build checks, staged and committed-range checks, and phase reachability. The close owns the full repository suite. One initial Claude Opus diff review and a bounded repair round are authorized by the milestone intake.

## Delegated ruling

The milestone intake supplies the delegated spec approval and the one-initial and one-repair Claude Opus review budget. Adopt the guarded variadic wrapper grammar above. The approval instrument is the shared fixture with separately checked route expectations and eleven executable selectors. The predecessor corpus exited 1 with six failures and five matching controls. The missing cases cover actual forwarding and misattributed decorated roots.

The reuse decision is `e958c1020d7c411b843b591d139ab236` from receipts `2f5973e5483b49a0b34f290bae68eb7c` and `25854bebf47b49f88bab8110d626ea73`. The implementability sweep verified that the existing call binder can receive original arguments and that the witness can carry decorator, guard and invocation spans without admitting a new public definition type. A console entry supplies no Python positional or keyword arguments.

## Implementation findings

The shared wrapped route now produces a handler witness in the shipped CLI. Known early returns and metadata-only wrappers produce no captured handler witness, including at selected console roots. Rebinding and stacked decorators retain named gaps. Original positional and keyword callbacks enter only through supported binding. Both delivered plugins and sync reproduce the route. The selected suite exited 0 with 239 passed. The staged replay gate covered all 49 cumulative and 10 phase-local obligations.

The first review oracles reproduced four failures. A supported factory now has an explicit definition-time witness. Wildcard imports make the factory and wraps bindings uncertain. A console entry with an unsupported wrapper retains the legacy body query with a definition-time gap. These repairs keep the declared Phase 3 source grammar and legacy boundaries.
