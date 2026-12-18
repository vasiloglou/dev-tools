| Id | Finding | Reproduced | Class | Disposition | Repaired at | Notes |
|---|---|---|---|---|---|---|
| F1 | A verified directory alias with a source suffix is mistaken for a file | yes | blocking | fixed | e3c940eaf7a37c68c65e8c8617a9a566fe85eeba | test_workflow_directory_alias_suffix exited 1 for all three names before the fix. It exits 0 after removing only bound directories from file classification. The same names as file links still exit 2 with unchanged proof. |
