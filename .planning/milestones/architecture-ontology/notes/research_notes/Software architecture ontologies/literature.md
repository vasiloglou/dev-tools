# Architecture ontology and recovery research

## Which concepts can dvt reuse?

### Takeaway

Existing ontologies offer composable vocabularies for program structure, change history and concept naming. The project still needs its own definitions of its responsibilities.

### Cited Findings

- EvoOnt (Kiefer, Bernstein and Tappolet, MSR 2007) publishes OWL models for software, versions and bugs, with links to the individual schemas. The project lists its 2008 schema revision and a Creative Commons attribution license. [University of Zurich](https://files.ifi.uzh.ch/ddis/oldweb/ddis/research/evoont/)
- Atzeni and Atzori’s CodeOntology (ISWC 2017) models object-oriented source code. Its GPL-3.0 Java parser generates RDF triples from Maven and Gradle projects. [ISWC paper](https://iswc2017.ai.wu.ac.at/wp-content/uploads/papers/MainProceedings/271.pdf) and [parser](https://github.com/codeontology/parser)
- SKOS gives a concept its own identity, preferred and alternate labels, scope notes, and hierarchical and associative relationships. [W3C Recommendation](https://www.w3.org/TR/skos-reference/)

### Inferences

- Give each project capability a stable ID, a definition with scope and aliases. Keep the component ID and capability ID distinct. Several components can implement the same capability with legitimate differences in contracts.
- Borrow vocabulary selectively. Syntax extraction and term normalization are different jobs. An RDF dependency should earn its place by answering a query that simpler representations struggle with.

### Gaps

- These studies do not evaluate pre-implementation reuse decisions by coding agents. The license for any schema or implementation selected for redistribution needs a separate package-specific check.

## Which conclusions can be recovered from code?

### Takeaway

Extractors provide structural evidence. Published approaches to recovered architecture depend on the chosen view and can benefit from additional signals.

### Cited Findings

- Murphy, Notkin and Sullivan (FSE 1995) define reflexion models by mapping program entities to an engineer’s high-level model, then comparing observed and expected relationships. The paper reports an Excel reengineering application. [Authors’ publication](https://www.cs.ubc.ca/~murphy/papers/rm/fse95.html)
- A 2023 FSE study combined dependencies, code text and folder structure for module clustering. Six published architectures and three collaborator-labeled projects supplied its comparison data. The reported improvement measures structural recovery on those cases. [Study](https://arxiv.org/abs/2311.04643)
- Shahbazian and colleagues (ICSA 2018) linked issue and version history to recovered structure to recover design decisions. On Hadoop and Struts they reported 75% recall and 77% precision. Their description distinguishes rationale from structural consequences. [Authors’ paper](https://people.cs.umass.edu/~brun/pubs/pubs/Shahbazian18icsa.pdf)

### Inferences

- Give extracted facts, candidate mappings and accepted project responsibilities distinguishable provenance. Verification can report a mismatch between expected and observed edges while preserving the original claim and linking supporting evidence.
- Record a reuse or justified separation decision when it happens. An observed dependency alone supplies little evidence for why two similar implementations intentionally coexist.

### Gaps

- Clustering metrics and historical decision-recovery precision do not establish the precision of a proposed overlap detector in dev-tools. No transfer of those numerical targets is justified.

## How should the milestone establish its value?

### Takeaway

Independent reference judgments enable a meaningful comparison. A local evaluation should test the actual decisions that the ontology is supposed to improve.

### Cited Findings

- Lutellier and colleagues publish reference architectures alongside their dependency-based architecture-recovery studies, including examples in RSF form for Bash, ITK and Chromium. [Authors’ companion data](https://www.cs.purdue.edu/homes/lintan/ArchRecovery/)
- The FSE 2023 evaluation measures agreement with labeled architectures. The reflexion model approach explicitly makes the engineer’s mapping available for inspection. [FSE 2023](https://arxiv.org/abs/2311.04643) and [FSE 1995](https://www.cs.ubc.ca/~murphy/papers/rm/fse95.html)

### Inferences

- Freeze owner-adjudicated cases before comparison. Include vocabulary-mismatched reuse, a plausible false match with incompatible contracts, a genuine new capability, and a moved or removed implementation. Run identical prompts against current component search and the proposed query. Record top-k relevant-component hits, false reuse recommendations, and the evidence used in the decision.
- Test maintenance independently of search quality. A move should keep an accepted capability reachable, while a removed implementation should expose the changed support instead of silently carrying the old assertion.

### Gaps

- None of the cited studies supplies an admissible local baseline, target recall, or cost ceiling. Measure those on the repository during the milestone.
