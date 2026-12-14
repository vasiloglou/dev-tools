# Findings ledger for phase-2-r1

| Id | Finding | Reproduced | Class | Disposition | Repaired at | Notes |
|---|---|---|---|---|---|---|
| F1 | Field labels produced false pairs | yes | blocking | fixed | bac0f40c | A title declaration linked to Covers via a frontmatter key. Test that substantive references survive while labels and template scaffolding do not. |
| F2 | Directory read without trailing slash disappeared | yes | blocking | fixed | bac0f40c | A directory read with an import-free consumer lost its pair. Resolve known directories in the frozen tree. |
| F3 | Valid drafts caused an opaque refusal | yes | blocking | fixed | bac0f40c | A numeric phase on the later wave prevented preview. Exercise checkpoints, comments, qualified symbols, prose and unrelated links alongside genuine unsafe inputs. |
| F4 | Common imports drowned the report | yes | hardening | fixed | bac0f40c | Three ordinary imports added three messages. Keep incomplete or ambiguous project imports explicit. |
| F5 | Flat packages lacked a source root | yes | hardening | fixed | bac0f40c | An explicit dot failed on a committed tree. Test a root package while preserving traversal refusals. |
| F6 | Preview ignored Git on the selected path | yes | hardening | fixed | bac0f40c | Default and caller paths resolved different Git programs. Verify caller path selection and subprocess isolation. |
| F7 | A second line comment after code was read as a coding cookie | yes | hardening | fixed | bac0f40c | A second line latin-1 comment removed the real import. Retain that witness and reject unsupported actual encodings. |
