---
phase: "{{PHASE}}"
title: "{{TITLE}}"
slug: {{SLUG}}
---

# Phase {{PHASE}}: {{TITLE}} — Discussion log

Mode: guided | fast. Batches asked: N. Date: YYYY-MM-DD.

## Batch 1

### Q1 — <short topic>
- **Context:** <why this is a gray area; code reference, e.g. `src/<package>/<module>.py:120 <function>`>
- **Options:**
  1. <option A> (recommended) — <consequence>
  2. <option B> — <consequence>
- **Answer:** <option chosen>
- **Verbatim:** "<user's exact words>"
- **Recorded as:** CX-01 (LOCKED)

### Q2 — <short topic>
- **Context:**
- **Options:**
  1.
  2.
- **Answer:**
- **Verbatim:** ""
- **Recorded as:**

## Deferred ideas
<!-- Ideas raised during discussion that were routed elsewhere (later phase or .planning/todos/). -->
| Idea | Routed to |
|---|---|

<!-- Preserve all prior notes. For every delegated plan approval, including after
     gaps, require independent source comparison. Before advancing, append and
     commit the following line unfenced at column one outside this comment,
     using the actual unpadded phase ID.
     `dvt-decision {"phase":"phase-1","scope":"plan","decision":"delegated (auto=true) approved","auto":true}`
     Earlier delegation still requires independent review after return to manual
     control. For eligible manual confirmation, follow references/plan.md §5.
     At first manual approval and every reapproval, check all six fields
     on the final unfenced line at column one after all other notes. For example,
     `dvt-decision {"phase":"phase-1","scope":"objective-source","decision":"owner approved","objectives_sha256":"21f1d5655fd79908e1345a92b8c60055e27ef40f9e75cc084e30ea58ebf86e67","dec":"DEC-007","plans_sha256":"REPLACE_WITH_PLAN_SET_SHA256"}`
     Replace REPLACE_WITH_PLAN_SET_SHA256 using the calculation in §5.
     Map all current NN-*-PLAN.md filenames to SHA-256 hex digests of their
     raw bytes. Hash the UTF-8 output of json.dumps(files, sort_keys=True)
     with SHA-256 using default JSON separators. Recompute plans_sha256
     even after gaps. If nothing changed and manual confirmation remains
     eligible, you may reuse an exact match still on the last nonblank line.
     Never reuse it for delegation or review. If the plan set changes,
     obtain renewed explicit owner confirmation and append a new final
     decision after all other notes. Reuse the DEC row for unchanged objectives.
     Commit the decision and matching DEC row before the gate.
     Delegated reapproval always requires independent plan review. -->
