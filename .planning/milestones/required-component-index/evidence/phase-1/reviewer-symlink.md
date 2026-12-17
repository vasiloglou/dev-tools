# Shared reviewer delivery

The owner approved the generated regular copy on December 16 and requested the fast lane for this repair. At `f2ec580d`, project verification exited 2 on the tracked roadmap symlink. In a disposable copy on beast-3, replacing it with a regular file exposed a second problem. The builder exited 1 because both source walks claimed the same destination.

[The builder](../../../../../devtools/build_plugins.py) now maintains the roadmap copy for checkout and directory-only sync. The [milestone reviewer](../../../../../skills/milestone/process-phase/scripts/review_tool.py) remains the single editable source. Both plugins export that source. The builder checks drift and reads the old link in the Git comparison base. No reader exception or second reviewer implementation is necessary.

The focused delivery selection on beast-3 exited 0 for 16 cases. At `43fa3c03` the four executable paths have mode 100755 and the same Git blob `623c92cb73173b1c3ebc9ef039576ae354d88ae0`. See the [project scope](project-scope-inventory.md) for the separate exclusion decision.
