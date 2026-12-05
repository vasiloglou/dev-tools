---
milestone: python-reachability
station: close
skill: process-milestone
scope: close
date: 2026-12-05
---

# Python reachability pilot closed at 0.1.41

On 2026-12-05 the owner approved closing the three-phase pilot and approved D4. Further work to improve analysis precision requires a concrete maintainer use case.

The components CLI now explains possible Python dependencies from selected roots. To reproduce the public evaluation, use the source snapshots and command arguments in the [dev-tools results](evidence/close/dev.json) and [packaging 24.2 results](evidence/close/packaging.json). The frozen public baseline recovered zero of five required witness rows. The final analyzer recovered all five across four queries. The [neutral fixtures](notes/phase-2-corpus) exercise callbacks, runtime loading, entry selection and uncertainty without downstream source dependencies.

The owner accepted three residuals. File targets describe explicit file dependencies, while module-initializer targets describe import execution. Indirect calls through deferred bodies or comprehensions can leave general gaps. A deferred call used as a condition can have two diagnostic reasons at one span. Candidate findings remain advisory.

The full local milestone suite exited 0 with 968 passed and four skipped using the pinned GND package and a PATH-independent launcher. The independent final close review recommended approval. The numbered close record enables the repository’s hosted matrix after merge.
