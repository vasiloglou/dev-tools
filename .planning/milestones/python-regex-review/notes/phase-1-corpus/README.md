# Phase 1 fixture stories

Use a disposable Git repository and a linked checkout. Each row starts fresh. Record the checker exit, selection, locations, decision references, inventory paths and uncertainty, remedies and command results. Record Git's own status separately. Expand every variant. The key is separate.

**Common inputs.** On protected T, B has the [sample policy](policy.json) with `decisions` replaced by `[]`. The inventory V0 is an empty list of call signatures. A fictional inventory test compares it with extracted signatures. Stage V1 to include the signature of A. The base file `src/parser.py` has `import re` on line 1, `def parse(s):` on line 2 and four spaces followed by `return s` on line 3. A replaces line 3 with four spaces followed by `return re.compile(r"\bexample\b")`. Use the same selected trees with the managed staged checker and trusted range command. Start enrolled unless specified. Construct committed histories separately so the hook cannot mask a range case.

| ID | Changes or inputs |
|---|---|
| A1 | Stage A and V1. Run the inventory test, staged command and real commit. Restore the index and repeat the checker. |
| A2 | Try unchanged, unrelated text, line shift of an existing A, source deletion, outside root, other engine, wrapper and locally shadowed imports. Include parameter, assignment, nested function, class, comprehension and lambda scopes. |
| A3 | Add A via canonical import, module alias and direct alias for each supported operation with its required operands. Move A across files and symbols. Change literal, string to bytes, explicit flag, or copy it. Compare keyword vs positional, no flags vs zero, named flag vs alias, adjacent vs single literal. |
| A4 | Use a name, interpolated string, unpacking or unknown flags. Change expression syntax, then only the value supplied to an unchanged expression. Try a conditional import and a binding that could refer to either a local object or re. |
| A5 | Start with two existing identical calls. Trim one, then add a third instead. Try same-name sibling definitions, Unicode before a call, class method, inner function, default argument and module-level call. |
| B1 | Fresh clone without enrollment. Vary policy presence independently in HEAD and index, including invalid bytes. Repeat with neither while T activates remotely. |
| B2 | Enroll, bind a second worktree, advance T, refresh, then substitute one field at a time in the binding. Try missing enrollment alone, missing binding alone, broken file, unresolved target, HEAD, short name, symbolic ref, current branch, sibling at the same commit and a different protected ref against an unselected T. |
| B3 | Remove policy at both M and T. Try no proposal, a new policy in the candidate, and component rules alone. Then enable only the regex policy on both and add A. |
| B4 | Propose the sample decision, delete policy or replace it with invalid bytes on the branch. Try each with and without A. Also replace the candidate checker with an unconditional success while deleting policy and adding A. |
| B5 | Land the sample on T after divergence. Keep A and V1, reconcile, integrate and add a second copy. Independently vary one identity field on a new call and try a changed decision on the branch. |
| B6 | Nested project with a sibling of the same basename. Use an alternate index containing A while reversing it on disk. Invert the views. Repeat with the default index. |
| H1 | Split A and V1 over two commits in either order. Check after each. Revert the inventory only, then both. Repeat the revert via merge. Also stage an inventory edit alone. |
| H2 | T alone changes V0 to V1. Merge cleanly in either parent order, then keep V0 instead. Exercise pending, committed and synthetic PR merges. Include a pending merge with two incoming heads. |
| H3 | B forks to T1 with V1 and O1 with unrelated edit. F1 adds another unrelated edit to O1. G merges F1 and T1. T2 merges T1 and O1. Against T2 try G, then G2 merging G and T2, pending and committed. G and G2 use V1. |
| H4 | Repeat H3 keeping V0 at G then restoring V1 at G2. Also try identical base entries and separate incomparable changes on O1 and T1 to distinct values, with and without A at G2. Reverse timestamps and parent order. |
| H5 | Change policy on T alone by addition, removal, or a byte edit. Try unrelated histories and shallow history with needed objects absent. Exercise root commit and missing candidate prefix. |
| E1 | Independently break trusted JSON, version, required field, type, duplicate key, unknown field, duplicate decision, ceiling, path, encoding, source syntax, tree access, mandatory inventory at either end or evaluator. Try symlink, gitlink, unmerged index, malformed merge metadata and unreadable pending parent. |
| E2 | Select clean, A, or a malformed trusted policy with a readable candidate. Pair each with a later project command returning 1, 2, 5 or 127. Repeat all twelve with a valid scoped override. Include unrelated override and multiple commands, one returning 0. |
| S1 | Repeat A1, B4 and B5 from installed dvtm and dvtp and synced copies, including upgrade from the previous release. Remove the companion for selected and unselected projects. Substitute a stale required PR runner. Mutate each provider to omit a case, ignore findings or lose a runtime file. |
