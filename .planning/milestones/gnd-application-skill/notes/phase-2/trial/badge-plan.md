# Badge-entry application

- B1. Record an entry for a named person only when the model says that person is enrolled and the authoritative shift roster confirms current membership.
- B2. Use an explicit membership-only Python provider with a fully bound person. Its test double reads a fixture roster file. The application consumes only the Boolean response, and cannot enumerate the authoritative service. GND must own enrollment, both preconditions and the effects. Record the lookup input and returned Boolean.
- B3. Enrolled and rostered must admit. Enrolled and absent from the roster must be a normal denial. Rostered and unenrolled must be a native denial. Vary the roster alone and reproduce the change. No denial publishes an entry.
- B4. Missing binding, provider exception/unreadable roster and non-Boolean result must each make verification unavailable, with distinguishable diagnostics. No entry may be published.
- B5. Check an initially empty entry relation with genuine model and transition verification. Record outcome and requirement evidence. If the supplied constraints make it inadequate, the application must report that verdict honestly.
- U1 (separate control). Given an extension requesting that an external predicate enumerate all people for an unbound output role, identify U1 as unresolved and report the plan incomplete. Run this independently of the supported B1–B5 plan.
