Perform the authorized independent Phase 6 review of the unpublished docs. Review the guide and link hunks for actionable setup, signed identity policy, pending/resume semantics, current exact lookup and both maintenance views. The user has withheld publishing and merging. Distinguish local document approval from live Pages or adopter evidence. No hidden case data or credentials are included. Report exact actionable corrections and end with APPROVE or CHANGES_REQUESTED.

The CLI uses Python 3.11+, local committed Git inputs and ssh-keygen -Y verify. Each dated reviewer policy row contains approved_on, valid_until, authors, harness and an Ed25519 public_key. Use the review namespace devtools-ontology-review. A mapping artifact has a digest of its separate review artifact. Initial start is pending at exit 3 until committed configuration, source, census and independently signed review agree. A success reuses its stable ID on retries. Failed staged/cumulative maintenance is exit 2 and does not publish a new snapshot. Staged maintenance reads committed or staged tracked mapping bytes from the selected view.

## Guide
<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Component ontology · dev-tools</title>
<meta name="description" content="Verify reviewed component ownership before a new workflow start and maintain its evidence as code changes.">
<link rel="stylesheet" href="assets/style.css">
</head>
<body>
<header class="nav"><div class="wrap">
  <a class="brand" href="index.html">dev<span>-</span>tools</a>
  <nav>
    <a href="phase.html">Phase workflow</a>
    <a href="milestone.html">Milestone workflow</a>
    <a href="components.html">Component index</a>
    <a href="adopt.html">Add it to your project</a>
  </nav>
</div></header>
<main>
<div class="page-head"><div class="wrap">
  <h1>Verify component ownership before starting</h1>
  <p class="lede">Use existing component search to discover responsibilities. Use an exact ontology lookup to open a reviewed assertion and see the source that supports it.</p>
</div></div>

<section id="policy"><div class="wrap prose">
  <h2>Set the repository policy</h2>
  <p>Install the components skill from either plugin or sync it into the project. The examples use <code>scripts/</code>, the synced destination in the sample configuration. With a plugin, use its <code>skills/components/scripts/</code> directory. Run the scripts with Python 3.11 or newer from the repository root. OpenSSH&rsquo;s <code>ssh-keygen</code> verifies review signatures.</p>
  <p>Commit <code>.devtools/ontology-policy.json</code> under the repository owner&rsquo;s review. Set <code>format</code> to <code>devtools-ontology-admission/1</code> and select a stable repository name in <code>repository</code>. List source path prefixes in <code>sources</code> and give each other tracked prefix a reason in <code>exclusions</code>. The two sets must cover every tracked path exactly once. List the mapping file in <code>mappings</code> and each ruling and signature under <code>reviews</code> as a <code>record</code> and <code>signature</code> pair.</p>
  <p>In <code>authors</code>, map each author ID to its harness. In <code>reviewers</code>, authorize a distinct person or harness for specific author IDs. For each reviewer give <code>authors</code>, <code>harness</code>, one Ed25519 <code>public_key</code>, <code>approved_on</code>, and <code>valid_until</code>. Dates are UTC calendar dates. An author and an agent reviewer must use different harnesses.</p>
  <p>Export component facts for Python source. For non-Python source, <code>manual_sources</code> maps each tracked path to its component and requires signed ownership evidence for that path. Each governed component needs a reviewed ownership assertion. An empty project can admit with an empty source set once all tracked paths have explicit exclusions.</p>
</div></section>

<section id="sign"><div class="wrap prose">
  <h2>Review and sign the ownership record</h2>
  <p>A ruling contains <code>format: devtools-ontology-review/1</code>, the <code>mapping_sha256</code>, <code>author</code>, <code>reviewer</code>, <code>ruling</code>, and <code>disposition</code>. Compute the mapping digest from the mapping object before adding <code>review_sha256</code>. Add the digest of the ruling file as <code>review_sha256</code> on the mapping. The reviewer checks the assertion and source locators before signing an envelope.</p>
  <p>The envelope is an object with <code>format: devtools-ontology-admission/1</code>, <code>policy_sha256</code> of the exact committed policy bytes, <code>repository</code> from the policy, and <code>review_sha256</code> of the exact ruling bytes. Encode hashed JSON objects and the envelope with sorted keys, two-space indentation, ASCII escaping, UTF-8 and a final newline. Sign the envelope using the reviewer&rsquo;s own key.</p>
  <pre>ssh-keygen -Y sign -f "$REVIEWER_KEY" -n devtools-ontology-review review-message.json</pre>
  <p>Commit the resulting signature at the path named by the policy. Keep the private key with the authorized reviewer.</p>
</div></section>

<section id="start"><div class="wrap prose">
  <h2>Start, repair or resume</h2>
  <p>Use the same kind and target for the whole operation. This example uses a standalone phase ID. Direct and coordinated milestone phases use <code>MILESTONE/phase-NN</code>.</p>
  <pre>python3 scripts/ontology_admission.py --root . start --kind phase --target 01
python3 scripts/ontology_admission.py --root . status --kind phase --target 01</pre>
  <p>An invalid signature or an unclassified source path returns <code>pending</code> with exit 3. Review the reason, commit the corrected inputs and resume. The start remains pending until verification succeeds. Resuming the same admitted operation reuses its start ID. Use <code>cancel</code> to retire a pending request.</p>
  <pre>python3 scripts/ontology_admission.py --root . resume --kind phase --target 01
python3 scripts/ontology_admission.py --root . cancel --kind phase --target 01</pre>
  <p>The successful response is <code>admitted</code> with exit 0. Use <code>--exporter</code> if the component exporter lives outside the admission script&rsquo;s directory.</p>
</div></section>

<section id="maintenance"><div class="wrap prose">
  <h2>Consult, record and maintain</h2>
  <p>The local Git administration directory holds <code>dvt-ontology/verified.json</code> and its content-addressed <code>snapshot-SHA256.json</code>. Copy the current verified snapshot to a project-relative path outside your source scope for lookup. Use an exact responsibility, assertion or component ID, and add <code>--record</code> to retain the consultation receipt.</p>
  <pre>python3 scripts/components_index.py search "plan detection"
python3 scripts/components_index.py search --ontology snapshot.json --record detect.planning_markers</pre>
  <p>The result names the assertion, ruling and source lines. Keep the receipt and the verified snapshot used for the consultation. Update affected mapping and review records when staging source. A byte-identical Git rename may retain its ruling when only its evidence path changes.</p>
  <pre>python3 scripts/ontology_snapshot.py --root . \
  --exporter scripts/components_index.py --source src \
  --mappings "$MAPPINGS" --review "$REVIEW" --previous "$PREVIOUS" \
  --consultation "$CONSULTATION" --staged --check-only</pre>
  <p>Use tracked repository-relative paths for mappings, review artifacts and the consultation receipt. Repeat <code>--review</code> for additional ruling files. For cumulative verification replace <code>--staged</code> with <code>--range-base BASE</code>, using the preceding snapshot&rsquo;s revision. A stale code-only edit exits 2. Stage the corrected source and evidence together and run it again.</p>
</div></section>

<section id="evidence"><div class="wrap prose">
  <h2>Rehearsal evidence</h2>
  <p>Local fixtures cover Python, manually reviewed Rust, an empty source census, signature refusal and repair, concurrent retries, and staged and cumulative maintenance. The relevance-ranking trial remains a miss. The supported ontology operation is exact lookup alongside the existing free-text search.</p>
</div></section>
</main>
<footer><div class="wrap">
  <span>dev-tools · development-process skills for Claude Code and Codex</span>
  <a href="adopt.html#ontology-admission">First-use policy and admission</a>
</div></footer>
</body>
</html>

## Navigation diff
diff --git a/docs/adopt.html b/docs/adopt.html
index 22a7cad..b0dd7b4 100644
--- a/docs/adopt.html
+++ b/docs/adopt.html
@@ -610,6 +610,15 @@ paper.scan:run  unseen / possible</pre>
     <pre>python3 &lt;release&gt;/skills/commit-checks/scripts/reach_upgrade.py inspect --project . --target origin/main --dispatch-root COMMAND --json</pre>
   </div>
 </div></section>
+<section id="ontology-admission">
+  <h2>Verify the ontology before a new start</h2>
+  <p>New milestone and phase workflows use the admission command delivered by the components skill. Commit <code>.devtools/ontology-policy.json</code>, covering every tracked path with either a source scope or a justified exclusion. Define the reviewer identities and keys the project owner authorizes. Source ownership records need independent signed rulings. A populated project with missing or stale evidence stays pending.</p>
+  <pre><code>python3 SCRIPT --root . start --kind phase --target 02
+python3 SCRIPT --root . status --kind phase --target 02
+python3 SCRIPT --root . resume --kind phase --target 02</code></pre>
+  <p>Use the delivered <code>ontology_admission.py</code> for <code>SCRIPT</code>. Point <code>--exporter</code> at the installed component exporter if it lives elsewhere. A pending response identifies the input to repair. Commit the repaired inputs and resume the same target. Use <code>cancel</code> to retire a pending request. Admission records live in the local Git administration directory.</p>
+</section>
+<section><div class="wrap"><p><a href="ontology.html">Read the component ontology walkthrough →</a></p></div></section>
 </main>
 
 <footer><div class="wrap">
diff --git a/docs/components.html b/docs/components.html
index 881b707..009dac4 100644
--- a/docs/components.html
+++ b/docs/components.html
@@ -341,6 +341,8 @@ exit 0</pre></div>
     <p>The first rules show where a JSON decoding exception can escape and where temporary report output can survive a failed publication. A finding lists its source spans. An unresolved row identifies a path the query could not model. Use a focused runtime test to confirm the expected behaviour at the public boundary.</p>
     <p>These findings are advisory. The <a href="python-safety-contracts.html#advisory">Python safety contracts guide</a> says how far to trust them and how to register the runtime test as a contract that later changes replay.</p>
   </section>
+<p>For the policy and first-use commands, see <a href="adopt.html#ontology-admission">ontology admission</a>.</p>
+<section><div class="wrap"><p><a href="ontology.html">Read the component ontology walkthrough →</a></p></div></section>
 </main>
 
 <footer><div class="wrap">
diff --git a/docs/milestone.html b/docs/milestone.html
index f1a61b5..0a7fc6f 100644
--- a/docs/milestone.html
+++ b/docs/milestone.html
@@ -309,6 +309,8 @@ review_tool.py status notes/reviews</pre>
     <p>Phase entry checks the local commit hook with <code>install.py --phase-readiness --root . --target origin/main</code>. A missing hook requires installation or a recorded phase exception. Reachability status reports whether the gate is enabled or declined.</p>
   </div>
 </div></section>
+<p>For the policy and first-use commands, see <a href="adopt.html#ontology-admission">ontology admission</a>.</p>
+<section><div class="wrap"><p><a href="ontology.html">Read the component ontology walkthrough →</a></p></div></section>
 </main>
 
 <footer><div class="wrap">
diff --git a/docs/phase.html b/docs/phase.html
index e19cfbf..fd00bde 100644
--- a/docs/phase.html
+++ b/docs/phase.html
@@ -600,6 +600,8 @@ warnings: []</pre></div>
     <p>Use <code>wave-accept --propose-override</code> to obtain the exact marker for the owner’s decision. Use an uncrossed marker in visible prose, inline code, or emphasis. Keep approval markers out of Markdown reference identifiers and image descriptions. Retry with <code>--override --dec DEC-NNN</code> for an exact other-phase planning rename or a named duplicate finding. The receipt retains the original candidate, decision and audited findings. Each later wave supplies its own audits.</p>
   </div>
 </div></section>
+<p>For the policy and first-use commands, see <a href="adopt.html#ontology-admission">ontology admission</a>.</p>
+<section><div class="wrap"><p><a href="ontology.html">Read the component ontology walkthrough →</a></p></div></section>
 </main>
 
 <footer><div class="wrap">
