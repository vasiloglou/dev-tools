# Keep full history for hand-offs

All 12 recovery attempts were correct. Selecting context saved a median **1.34%** of tokens across six matched pairs. The adoption threshold was **15%**. Under plan §9, reject adoption and remove the experimental path. No further trials or release are authorized by this result.

| Pair | History | Receiver | First | Full tokens | Selected tokens | Savings | Full seconds | Selected seconds | Time change |
|---|---|---|---|---:|---:|---:|---:|---:|---:|
| 1 | Progress | Neon | Full | 15,334 | 15,626 | −1.90% | 14.426 | 16.780 | +16.32% |
| 2 | Progress | Neon | Selected | 15,576 | 15,327 | 1.60% | 16.149 | 14.760 | −8.60% |
| 3 | Progress | Codex | Full | 6,504 | 6,348 | 2.40% | 13.344 | 12.985 | −2.69% |
| 4 | Interface | Neon | Selected | 15,903 | 15,471 | 2.72% | 16.087 | 14.102 | −12.34% |
| 5 | Interface | Codex | Full | 6,637 | 6,566 | 1.07% | 12.892 | 11.889 | −7.78% |
| 6 | Interface | Codex | Selected | 6,633 | 6,561 | 1.09% | 12.739 | 12.039 | −5.50% |

Progress saved a median 1.60% and time changed by −2.69%. Interface saved 1.09% and time changed by −7.78%. Neither history regressed on median tokens and both stayed within the 10% time ceiling. Pooling the six unrounded savings gives the midpoint of the results for pairs 6 and 2. All calls had complete counters. The redacted ledger records 132,486 total tokens across both arms. No receiver requested extra evidence or reported repeated work. Each slot consumed one turn, without a coordinator retry or fallback.

The shorter inputs saved 50–121 input tokens per pair. In pair 1, 408 more output tokens outweighed 116 fewer input tokens. No pair saved even 3% overall. These observations cover two synthetic workloads, six pairs and a single terminal submission per slot. They do not measure long multi-turn recovery, live producer behavior or the cost of an interactive retrieval loop. Different workloads could yield different results. Elapsed time includes setup, rendering and checks on a shared machine. Do not infer a speed advantage or compare clients causally.

## Evidence and replay

- [Freeze](freeze.md) and [public bindings](bindings.json) identify the source, controls and assignments.
- [Results](results.json) contain the exact ratios and observed counts. [C2 inputs](trial-inputs.json) identify the two histories.
- Git revision 0c699968ae3a5d9bd064439c6133a183b77332b3 contains the exact runner, tests and pilot. Use that revision in an isolated checkout for offline inspection. Run the first command in [the spec](../phase-3-spec.md) with Python 3.11, pytest and pinned GND. The live journal stays private. Do not dispatch again.
- Review and product disposition are separate gates. Keep the #112 release hold.
