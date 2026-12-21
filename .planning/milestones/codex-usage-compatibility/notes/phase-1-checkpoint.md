# First installed comparison

On 2026-12-21, the approved exception was recorded at 22:20:19 UTC.
The first installed green result was at 22:25:39 UTC, 5m20s after
that record and within the 60-minute entry window.

On beast-3 the exact O1 command in §8 of the approved spec exited 1
before product edits. All four invocations against the original installed
parser exited 2 for the unrecognized option. Test commit e5faf5a6 froze
the two projected exports after matching both full source digests.

After rebuilding in the disposable checkout the same command exited 0
(4 selected, 137 deselected). Each installed parser returned 0 for P1
and 1 for P10, with the expected streams, one version call, one export
and no server. This first comparison exercises the completion requirement.
The full protocol and measured route still require separate verification.
