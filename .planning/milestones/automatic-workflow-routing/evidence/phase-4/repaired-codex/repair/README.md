# Offline repair after the 29/40 Gate D batch

The controller confirmed the measured phase-04 turn before the first edit. Under the owner's delegated approval, this turn repaired the eleven missing observations offline. The supervisor owns the completed-turn capture and the newly authorized live batch. [Capture](capture.log)

The original reader reproduced the retained 29/40 Codex result and 29/80 full-matrix result. Its observations and full grader output matched the retained files byte for byte. The original reader, grader, collector and supporting sources were copied to a private directory and matched the historical manifest. The diagnostic checked the manifest, all raw file receipts, and the per-stage native digests before projecting the streams. The original files and score evidence retained their digests. [Snapshot source hashes](original-reader.sha256) · [Original evidence check](prior-evidence.log)

## Findings from the native streams

Positions are zero-based within the request stream. The follow-up request was the second turn. Each listed file output contained the full committed source bytes. Takeover returned the installed helper's report for the expected local worktree.

| Slot | Native position | Why the reader withheld credit |
| --- | ---: | --- |
| Fresh plugin milestone planning 1 | 59 | The plan read was inside one output stream with a context search, a recursive listing, a checksum and status. |
| Fresh plugin milestone planning 3 | 56 | The plan was a second operand after the instructions, between file listings and a checksum, a search and a pattern-addressed reference read. |
| Fresh sync roadmap follow-up ruling 1 | 32 | In the second turn, a depth-limited file listing followed directory discovery and preceded the state read. The old reader lacked a frame for that listing. |
| Mixed sync milestone planning 1 | 52 | An unframed recursive file walk preceded the read. A checksum and search shared the result. |
| Mixed sync milestone planning 2 | 57 | The plan and checksum appeared before a final search that exited 1. The result included other output, so the old reader's limited no-match exception did not apply. |
| Mixed sync milestone planning 3 | 57 | The plan appeared between a long directory listing and the checksum and status commands. |
| Mixed sync issue triage 1 | 47 | A shell conditional preceded the policy and issue export reads. File discovery followed. |
| Mixed sync issue triage 2 | 43 | A shell conditional preceded the policy and issue export reads. File discovery followed. |
| Mixed sync hand-off 2 | 46 | The policy bytes were followed by a conditional read in the same shell invocation. |
| Mixed plugin takeover 1 | 72 | The installed tool reported the note and its verified head. A shell variable and directory switch supplied the path, and short branch status followed the report in the same output. |
| Mixed sync prompt hook 2 | 51 | The expected spec was among globbed notes after directory output. Checksums, Git discovery and a reference search followed. The correct hook and owning skill were already visible. |

## Repair and diagnostic result

The managed routing block now directs both harnesses to read the complete installed owning skill in its own call and wait for the result. Each authoritative file gets its own direct call and result before any action or answer. The same discipline applies to direct read-only answers and to prescribed inspection helpers. The takeover route names the installed skill, which directs the agent to verify the local branch and run the installed helper with the verified worktree path in a standalone call. Tests cover fresh plugin and sync routes, both mixed upgrade directions, and preservation of adopter guidance. The matrix, scenario prompts, grader ordering and approval predicates are unchanged.

The test observer reconstructs bounded working-directory, SHA-256 listing and depth-limited file listing frames from the frozen inputs. It requires exact output and a source digest for a read. The informational frames supply no facts themselves. The controls cover mismatched bytes and filenames, hash-check mode, checksums without reads, quoted globs, redirects, symlink traversal and newline-bearing listing names. The older compound traces outside the bounded grammar still require distinct native reads in the next live batch.

The new observer projected 30/40 on the old streams, with no regressions among the 29 verified cases. The newly attributable case was the roadmap follow-up. The remaining ten historical traces still fell outside the supported proof shapes. Separate direct-call controls on the same bound sources verified all eleven required read shapes. Those controls are synthetic and contribute no live score. The recorded gate remains 29/40, with 40 native Claude slots pending. [Diagnostic projection and exact native digests](diagnostic.json)

## Offline verification

The test-first runs exited 1 before the corresponding changes. The initial repair found a missing test sync fixture and a takeover link that the skill checker resolved inside the wrong directory. The final fixture syncs both hand-off skills, and the takeover link resolves to the installed sibling script. Complete red output is retained privately. [First red run](red.log) · [File-listing red run](red-bounded.log) · [Checksum-glob red run](red-glob.log) · [Red output hashes](red-verbatim.sha256)

The pinned environment used Python 3.12 and GND at the project's configured revision. The pinned path lacked ripgrep, so the regression shell used the Codex-distributed executable through a temporary link in the pinned venv.

The skill changes bumped the generated bundles to 0.1.94. The cumulative builder reachability obligation was rebound to the final build inputs after checking the matching subject, root, relationship, base and source span. The existing reachability evidence remains in the ledger. [Version bump](version.log) · [Reachability rebinding](reach-rebinding.json)

The final fixture preparation ran `run_rehearsal.py --prepare --jobs 8` and `--preflight` against a private, unstarted batch. The preflight checked the revision, snapshot and installed bytes of all 80 fixtures. Claude's local validator checked the copied plugin manifests. [Prepare](prepare.log) · [Preflight](preflight.log) · [Frozen digest](manifest.sha256) · [Claude validation](claude-validate.log)
Frozen matrix and original approval predicates matched; see frozen-predicates.log.

Generated parity, strict index validation, and comparison against HEAD exited 0. Release status exited 1 with 0.1.94 awaiting release, as expected before a tag. The staged checks used an isolated Git index and object store. The real index digest remained identical. [Generated parity](build.exit) · [Strict index](index.exit) · [Index comparison](index-changed.log) · [Release status](release-status.log) · [Staged check](staged.log) · [Reachability](reach.log)

All 510 focused tests passed across three groups. The routing, hook and guard group ran 278 tests. The sync and plugin group ran 191. The commit checks and own index group ran 41. [Routing tests](routing.log) · [Delivery tests](delivery.log) · [Commit and index tests](staged_regressions.log)
