# Phase 2 diff review findings

Claude Code (Opus) read the phase diff with Read, Grep and Glob and requested
changes. The reviewer had no shell. Runtime evidence below comes from the
driver. The review and its brief remain the original bytes. The repairs are
in `f6bf52c` and have had regression checks.

| Id | Finding | Reproduced | Class | Disposition | Repaired at | Notes |
|---|---|---|---|---|---|---|
| F1 | Non-UTF-8 filenames at text and subprocess boundaries | yes | blocking | fixed | f6bf52c | The Git input check raised UnicodeEncodeError before judgment. The regression exercises a raw byte without needing local filesystem support. A strict UTF-8 Python 3.11 Linux run writes the path, clones the note and confirms both JSON identity and escaped terminal output. Git and rsync receive NUL-separated bytes. |
| F2 | A missing rule checker suppressed verified prose | yes | blocking | fixed | f6bf52c | The fresh-clone waiver assertion failed after disabling the checker. Verified facts now survive its absence. The fixture also verifies the extracted population from a second installation root. |
| F3 | Incomplete automation of the three rule examples | yes | blocking | fixed | f6bf52c | The CI sync assertion failed on the reviewed workflow. CI and its local equivalent now run the required command. A standalone components installation judges all six examples. The fresh clone suppresses a folder count finding for its waived folder while retaining the finding for the other folder. |
| F4 | Git attributes and CRLF conversion produced insufficient diagnostics | yes | hardening | fixed | f6bf52c | A higher-priority eol=crlf attribute initially allowed write. Both converted-file cases in the receiver now identify CRLF, and the writer checks effective attributes and requires a regular attributes file. A normalized digest is used solely for the explanation. |
| F5 | A marker inside a display bullet hid a stated legacy count | yes | hardening | fixed | f6bf52c | The old-format fixture returned null for an explicit count of one. It now returns one. With the count removed it returns null, irrespective of the displayed bullet. |
| F6 | An unsuccessful Git inventory command produced a traceback | yes | hardening | fixed | f6bf52c | An incomplete scratch Git index exercises the public writer. It now exits 2 and names the failed Git command. The normal no-match status from check-ignore remains a valid result. |
| F7 | Replacing hand-off artifacts discarded checkout permissions | yes | hardening | fixed | f6bf52c | Under umask 027 the new file initially had mode 0600. It now has mode 0640, and a refresh preserves a deliberate mode 0600. |
| F8 | The missing-key remedy omitted the manual key policy | yes | hardening | fixed | f6bf52c | A missing key in the receiver now produces an explicit manual-handling remedy. Both absence and an unverified count on an absent, unwaived folder remain findings under the approved separate rules. A key alone permits readiness in both reader generations. |
| F9 | Stale version and head messages, and report version naming | yes | completeness | fixed | f6bf52c | The example pinned v0.5.2 under a v0.3.1 comment. It now describes the pin and the CI test checks the example's install line. Diagnosed versions 16 and 17 are named together, and the legacy head message reports an unverifiable commit. The documented restriction to the installed checker is intentional. |

The short failure summaries are in `red.txt`. For the CI and missing-key
controls the driver reconstructed the two scripts, rules, model, workflows and
example at seven digests in the original brief. The default launcher exited 1
before Claude received a prompt. The retry put an end-of-options marker before
the prompt and limited the session to read and search tools. `launch-failure.json`
and `run.json` preserve both outcomes.
