# Phase 4 expected results

- Fresh clone without its ref exits 2. With the original ref, inspection names the prior tested revision and next command but exits 2 for its current unverified case. Replay exits 1 on the reintroduced one-line regression, irrespective of the forged report. Takeover surfaces the same recovery state without executing a test.
- An unchanged cumulative tree can select a case for a phase-local change and exit 1 there. A standalone comparison of the unchanged cumulative tree selects zero.
- An expired base waiver leaves the violated case visible and exits 1.
- Both standalone PR and phase completion refuse the same protected case. After the helper repair, both exit 0 and the normal phase command records completion.
