# Phase 1 configuration corpus

Start with inputs.json. Decode each document as a JSON string, encode as UTF-8, and preserve the encoded line endings. Role context selects CONTEXT.md. Role proof selects prove.md. The parser sees the document only, never its case ID. The trial registry for these cases contains EXP-001-a and EXP-002-b. A b repeated 64 times represents a known plan or import hash in this grammar fixture. Actual command tests use digests of real fixture bytes.

The first 288 inputs exercise eight field/value pairs through 36 spellings each. The other 32 cover invalid syntax, ordinary metadata, hash characters, ID and digest errors, conflicts and delimiters. Derive observations before opening the separate key. No case depends on the next one.

## Scoring

Compare one observation per ID with answers.json. Require identical ID sets, no exceptions and no duplicate input or answer keys. A fields object is the exact map of explicitly selected, decoded fields before defaulting. The grammar check accepts it. A global error refuses either mode with exit 1 and no proposals. A trial error suppresses that trial's support and proposals. An unattributed error suppresses every proposal. Both pin error categories exit 1 under required checking and preserve advisory exit 0 when no other gate fails. The line is the first offending physical line, starting at 1. An unaffected ID keeps its own eligibility. Global structural errors take precedence.

The complete project tests in T1–T8 separately exercise wrong observations, multi-trial behavior, registration, close, facts, unsafe paths, installed clients, invalid byte sequences and parser instrumentation. These 320 grammar inputs alone cannot establish those outcomes.
