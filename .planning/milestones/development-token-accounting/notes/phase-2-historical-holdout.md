# Development token history holdout

The December 6, 2026 UTC holdout used the Codex active and archived roots and Claude project transcripts on the operator's local dev-tools machine. The [aggregate report](phase-2-historical-holdout.json) is backed by the private phase-2-historical-holdout-v3.json snapshot in the owner-selected directory. Its digest is in the aggregate. The earlier private snapshot is retained.

There were 905 distinct recovered responses or request observations, all at project scope with unassigned phase. The known subtotal includes 1,467,051 fresh input tokens, 74,748,841 cache-read tokens, 1,127,471 cache-write tokens and 77,729 output tokens. The 14,909 measured reasoning tokens are an output subset. Output and reasoning are unknown for 285 observations. The project lifetime denominator is unknown.

The review inventory includes tracked and local-only classifications for milestones and pull requests. Fifty tracked Codex review launches selected ephemeral mode, so ordinary persistence cannot establish usage for those launches. The census has no observed review-to-usage joins. Raw source exclusions and repeated rows have their own coverage counters, separate from reconciled observations. The snapshot and capture report replayed byte identically after the reviewed scope repairs.

The fresh-checkout intake was demonstrated on synthetic inputs. A mapped file with a corroborating Git commit and content SHA-256 reproduced its known amounts. An unrelated sibling and a nested unrelated Git checkout contributed zero.
