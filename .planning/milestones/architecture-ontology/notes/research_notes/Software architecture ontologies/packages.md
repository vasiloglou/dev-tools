# Software architecture ontology packages

## Which vocabulary can connect differently named components?

### Takeaway

Use an identifier for each architectural responsibility and attach the names maintainers actually use. SKOS supplies an established vocabulary for this part of the problem. [W3C SKOS Reference](https://www.w3.org/TR/skos-reference/)

### Cited Findings

- SKOS distinguishes preferred and alternative labels, hierarchical and associative relationships, and exact and close mappings between concept schemes. The integrity conditions allow at most one preferred label per language per concept. [W3C SKOS Reference](https://www.w3.org/TR/skos-reference/)
- FAMIX offers a language-independent metamodel of source code and a maintained Pharo implementation under MIT. [FAMIX repository and installation instructions](https://github.com/moosetechnology/Famix)

### Inferences

- Give the concept an ID that survives label and module renames. Associate both implementations with the concept, then ask what contracts and callers each serves. A label match or a shared concept can open a reuse decision. Inferring interchangeability would require stronger evidence. [SKOS semantic relationships](https://www.w3.org/TR/skos-reference/#semantic-relations)
- Borrow structural distinctions from FAMIX if the existing extractors can attest them. Loading a second metamodel and language runtime needs a demonstrated consumer. [FAMIX installation](https://github.com/moosetechnology/Famix)

### Gaps

- The sources give vocabulary and code-model structure. A dev-tools trial must measure whether these improve retrieval or reduce incorrect reuse decisions on its own cases.

## Which packages could execute queries or verify claims?

### Takeaway

Two useful independent comparisons are jQAssistant for a graph-enrichment workflow and Import Linter for Python import boundaries. RDFLib and pySHACL can support an RDF interchange or conformance requirement. [jQAssistant manual](https://jqassistant.github.io/jqassistant/current/) [Import Linter](https://github.com/import-linter/import-linter) [RDFLib](https://github.com/RDFLib/rdflib) [pySHACL](https://github.com/RDFLib/pySHACL)

### Cited Findings

- jQAssistant extracts a structural graph, labels it with project-specific concepts using queries, and applies constraints that report offending elements. Its embedded Neo4j store eliminates a separately administered server. The core repository identifies its license as GPL-3.0. [User manual](https://jqassistant.github.io/jqassistant/current/) [Core repository](https://github.com/jQAssistant/jqassistant)
- Import Linter (BSD-2-Clause) compares Python module import structure against declared contracts. Its layer rules can express a permitted dependency direction. [Repository](https://github.com/import-linter/import-linter) [Layers documentation](https://github.com/seddonym/import-linter/blob/main/docs/contract_types/layers.md)
- RDFLib (BSD-3-Clause) supplies RDF parsers, serializers, an in-memory store and SPARQL queries. pySHACL (Apache-2.0) validates RDF data against shape declarations through its Python API and CLI. A report can point to the specific node that violates a shape. [RDFLib](https://github.com/RDFLib/rdflib) [pySHACL](https://github.com/RDFLib/pySHACL) [W3C SHACL](https://www.w3.org/TR/shacl/)

### Inferences

- Test one local RDF projection only if a downstream consumer requires RDF queries or shapes. An initial comparison could query for implementations of an alias and test a deliberately dangling implementation reference against an explicit shape. Package support says nothing about the accuracy of the upstream concept assignments. [RDFLib](https://github.com/RDFLib/rdflib) [SHACL validation](https://www.w3.org/TR/shacl/)
- Use Import Linter as a narrow comparator when an architectural obligation concerns import direction. Preserve separate evidence for invocation, configuration, and intentional responsibility. [Import Linter](https://github.com/import-linter/import-linter)

### Gaps

- No packages were installed or timed for this review. Interpreter support, dependency distribution, loader coverage and incremental cost must be checked on the selected release and target repositories before adoption.

## How should the milestone choose a dependency?

### Takeaway

My recommendation is to pilot the existing extractors with a small reviewed vocabulary first. Select a new package when a named query, check, or exchange format requires it.

### Cited Findings

- jQAssistant's concept rules illustrate the extra mapping needed between scanned artifacts and project-specific roles. [Concepts and constraints](https://jqassistant.github.io/jqassistant/current/)
- SKOS defines vocabulary relationships, while SHACL defines conditions on a data graph. Those facilities address different validation questions. [SKOS](https://www.w3.org/TR/skos-reference/) [SHACL](https://www.w3.org/TR/shacl/)

### Inferences

- Compare the current component search and the enriched lookup using the same change descriptions and component set. Include a differently named pair with a shared responsibility, a similarly named pair with different responsibilities, and intentional multiple implementations. Retain the responsible maintainer's disposition and the evidence that explains it.
- Exercise a move, rename, deletion, and extraction failure before choosing storage. Verify that approved terms survive regeneration and fresh queries never present stale evidence as current.

### Gaps

- The package review did not establish any drop-in tool that handles extraction, responsibility adjudication, and dev-tools' existing phase decisions end to end. Package integration and maintained vocabulary ownership remain project decisions.
