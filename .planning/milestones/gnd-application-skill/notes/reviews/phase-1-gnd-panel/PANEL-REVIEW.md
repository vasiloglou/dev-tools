# Panel Review
## Summary
Five of six reviewers returned valid responses. Codex and GLM identified the same path for direct provider writes to bypass the selection output guard. Qwen separately examined the checker boundary. Kimi and GLM also identified verification-record, phase-allocation and input-test concerns. Gemini approved the repair. Claude returned no valid response.
## MVP Triage
**1 of 7 retained concerns are blocking** (2 hardening, 4 completeness).
## Agreed Concerns
- **HIGH — Provider output can bypass the published-selection guard**: Replacing the Python stdout object leaves descriptor 1 and inherited child-process output available. A rejected transition can still print a number to standard output.
  - codex:provider-fd-stdout — delta.md at lines 300-304 — The provider runs under \`with redirect\_stdout\(sys.stderr\):\`, followed by \`observed = providers\[name\]\(\*\*row\)\`. This redirects Python&\#x27;s stdout object but leaves file descriptor 1 available to the provider.
  - glm:glm-8f094979-c2 — delta.md at examples/gnd-application/select\_number.py, provider invocation in select\_number — The guard is: try: / with redirect\_stdout\(sys.stderr\): / observed = providers\[name\]\(\*\*row\) / except \(Exception, SystemExit\) as exc:. redirect\_stdout replaces only the Python sys.stdout object; writes made through file descriptor 1 \(for example os.write\(1, ...\)\) or a child process inheriting fd 1 bypass it and would still reach selection stdout. results.md F4 attests isolation only for a provider calling print\(&quot;99&quot;\).
## Divergent Views
- qwen:containment-guards-wrap-provider-call-only — delta.md at examples/gnd-application/select\_number.py, select\_number\(\) — the provider call is wrapped as &\#x27;with redirect\_stdout\(sys.stderr\): observed = providers\[name\]\(\*\*row\)&\#x27; under &\#x27;except \(Exception, SystemExit\) as exc: raise BindingError\(...\)&\#x27;, while load\_model, load\_population\_bytes, model\_digest, operations\_digest and api.transition run outside both the stdout redirect and the SystemExit capture
- kimi:gnd-p1-f5-removal-narrative — results.md at Reproductions section, F5 entry — &quot;F5: All five new output-gate cases were green on the original code. Removing the three reviewed guards in a disposable copy made four cases red: violated/0 returned 1, false and integer readiness published 1, and a Boolean row published True. The accepted/1 guard still held.&quot;
- kimi:gnd-p1-size-unmeasured — spec.md at Size section, line 64-66 — &quot;Estimated 40 lines of model, 80 of Python, 75 of tests and 30 of example instructions. Measure the actual change in the record.&quot;
- glm:glm-8f094979-c1 — spec.md at phase-1-spec-amendment.md, clause 2 \(evaluation evidence\), final sentence — The approved amendment mandates: &quot;The badge trial must retain the same evidence and independently exercise the native enrollment precondition.&quot;
- glm:glm-8f094979-c3 — delta.md at examples/gnd-application/select\_number.py main\(\) input guard; tests/test\_gnd\_application.py test\_invalid\_input — main implements &quot;if len\(argv\) \!= 1: raise ValueError&quot; mapping zero or multiple arguments to exit 2 with the diagnostic &quot;input error: expected one integer&quot;, but the only input-error case among the 31 inventory IDs is test\_invalid\_input, whose body is assert\_error\(run\_app\(&quot;1.5&quot;\), 2, &quot;integer&quot;\); no case invokes the command with zero or with multiple arguments.
## Prioritized Fix Plan
1. **Reserve selection stdout for verified acceptance** — Reproduce the raw descriptor leak against the reviewed commit and exercise accepted and rejected transitions after isolating the verification path. \(supporters: codex, glm\)
   - delta.md at lines 300-304 — The provider runs under \`with redirect\_stdout\(sys.stderr\):\`, followed by \`observed = providers\[name\]\(\*\*row\)\`. This redirects Python&\#x27;s stdout object but leaves file descriptor 1 available to the provider.
   - delta.md at examples/gnd-application/select\_number.py, provider invocation in select\_number — The guard is: try: / with redirect\_stdout\(sys.stderr\): / observed = providers\[name\]\(\*\*row\) / except \(Exception, SystemExit\) as exc:. redirect\_stdout replaces only the Python sys.stdout object; writes made through file descriptor 1 \(for example os.write\(1, ...\)\) or a child process inheriting fd 1 bypass it and would still reach selection stdout. results.md F4 attests isolation only for a provider calling print\(&quot;99&quot;\).
## Response Completeness
- codex: 1 concerns, response read complete.
- qwen: 1 concerns, response read complete.
- gemini: 0 concerns, response read complete.
- kimi: 2 concerns retained, 0 dropped, 1 preamble and 0 trailing lines ignored, 2 declared.
- glm: 3 concerns, response read complete.
- codex reported reading spec.md.
- codex reported reading results.md.
- codex reported reading delta.md.
- codex: 1 of 1 concerns anchor a verbatim quotation in the artifact bytes.
- qwen reported reading spec.md.
- qwen reported reading results.md.
- qwen reported reading delta.md.
- qwen: 1 of 1 concerns anchor a verbatim quotation in the artifact bytes.
- gemini reported reading spec.md.
- gemini reported reading results.md.
- gemini reported reading delta.md.
- kimi reported reading spec.md.
- kimi reported reading results.md.
- kimi reported reading delta.md.
- kimi: 2 of 2 concerns anchor a verbatim quotation in the artifact bytes.
- glm reported reading spec.md.
- glm reported reading results.md.
- glm reported reading delta.md.
- glm: 2 of 3 concerns anchor a verbatim quotation in the artifact bytes.
  - unanchored: glm-8f094979-c2
## Advisory Boundary
This panel is advisory only; no changes were applied to reviewed artifacts.
Qwen was handed the complete digest-checked artifact bytes in its prompt. The other reviewers were given artifact paths and digests and read the files themselves. For those reference-delivered seats, this run establishes what was offered and that the files did not change while it ran; it does not establish what each reviewer read. Cited evidence is evidence of engagement, never of complete reading.
