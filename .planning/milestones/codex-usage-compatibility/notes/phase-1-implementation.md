# Implementation findings against the approved phase 1 spec

- The initial compact projection omitted a description on serverCapabilities.
  The full export rejected that field until the reader treated annotations
  as nonsemantic. The exports test now includes a description-only object.
- An initial implementation reused a local budget variable name for the
  deadline function. The synthetic reservation test caught the resulting
  pre-connect hold. The two names are now distinct.
- Both directory and deadline are required reader arguments. The released
  audit needs an explicit body selector for this signature. The original
  invocation [exited 1](phase-1-model/reader-selection.json). Adding
  `--body-parameter directory` [exited 0](phase-1-model/reader-audit.json).
  The probe calls the reader eagerly and transfers the private directory
  for cleanup, including on invalid schema input.
- The original support table failure was reproduced before the change.
  The shared sentence and milestone budget guidance now coexist.
- Issue #255, #257 and #260 integrations were individually authorized.
  The final owner-approved review base is 80cd27ce. Scope SHA-256
  e33f273fe58dbee591a783904e470134b142fa9ff84c3b9a1893035a5f23c601
  covers the refreshed shell exclusion for that base. Local and beast-3
  approvals were updated. No repository variable was published.
- The component search also surfaced handoff.notes and phase.coder_pool.
  Their ignored-file inventory, Python source inspection and configuration
  path checks have different inputs from a schema export. Keep the reader in
  coders.controller and reuse the installed parity and release components.
- The baseline and phase-local reach comparisons both report the drive arm
  at original lines 815–817. The same checks remain after the new refusal
  boundary. Replay the build for each revision and independently test a
  retargeted executable after reservation.
- Search leads for identity refer to sync configuration, workflow setup,
  regex rows, grants and forecasts. None identify a live executable file.
  The routing and ontology unique_object helpers reject duplicates in their
  own document formats. This reader also refuses nonlocal schema references
  and must run with just the coders siblings in isolation.
