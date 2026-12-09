# Phase 6 review: component ontology guide and link hunks

**Verdict: CHANGES_REQUESTED.** Nothing in the guide contradicts the contract you stated, but several steps cannot be followed as written, and one code block invites an accidental cancel.

**Evidence boundary.** This is a text-only review of the guide and four hunks as pasted, checked against the contract in your request. I did not run the CLI, render the HTML, resolve links on disk, or look at Pages. Nothing here is live-site or adopter evidence, and nothing was published or merged.

## Required corrections

**1. Guide `#start`: `resume` and `cancel` share one `<pre>`.** Pasting the block resumes and then retires the request. Split it:
```html
<pre>python3 scripts/ontology_admission.py --root . resume --kind phase --target 01</pre>
<p>To abandon a pending request instead of repairing it:</p>
<pre>python3 scripts/ontology_admission.py --root . cancel --kind phase --target 01</pre>
```

**2. Guide `#start`: retry wording conflates resume with retry.** Replace "Resuming the same admitted operation reuses its start ID." with:
> Once a start is admitted, retrying it with the same kind and target returns the same start ID. It does not create a second admission.

**3. Guide `#start`: committed-only inputs are never stated.** Add:
> Admission reads committed inputs only. Edits to the policy, source, mappings, rulings or signatures are not seen until committed. The start stays pending at exit 3 until the committed policy, source, source census and independently signed review agree.

**4. Guide `#maintenance`: failure semantics are incomplete and the repair step is staged-only.** Replace "A stale code-only edit exits 2. Stage the corrected source and evidence together and run it again." with:
> A failed check in either view exits 2 and publishes no new snapshot. The previous verified snapshot stays current. A stale code-only edit is the usual cause. The staged view reads tracked mapping bytes as staged, or as committed where nothing is staged. Unstaged edits and untracked files are not read, so `git add` the corrected source, mappings, rulings and receipt together and rerun. In the cumulative view, commit the correction and rerun.

Confirm the last sentence against the implementation; it is my inference from "the selected view".

**5. Guide `#maintenance`: the publishing run is never shown.** The only invocation uses `--check-only`. Add the invocation that publishes, and say what it writes (`verified.json` and `snapshot-SHA256.json`) and its success exit code.

**6. Guide `#maintenance`: lookup and receipt cannot be followed.**
- Give the exact copy command, and say whether the lookup takes `verified.json` or the `snapshot-SHA256.json` it points to.
- `--record detect.planning_markers` reads as either a flag plus query or an option consuming the query. State which, and where the receipt is written and what it is named.
- Define `$MAPPINGS`, `$REVIEW`, `$PREVIOUS` and `$CONSULTATION` with example values. Say whether `$PREVIOUS` is the Git-directory file or the copy.
- Name the snapshot field that supplies `BASE` for `--range-base`.

**7. Guide `#sign`: the envelope step has no command and no output name.** Add a builder; this one follows the guide's own encoding rules and should be checked against a fixture first:
```sh
python3 - <<'EOF'
import hashlib, json, pathlib, subprocess
policy = subprocess.check_output(["git", "show", "HEAD:.devtools/ontology-policy.json"])
ruling = pathlib.Path("RULING.json").read_bytes()
env = {"format": "devtools-ontology-admission/1",
       "policy_sha256": hashlib.sha256(policy).hexdigest(),
       "repository": json.loads(policy)["repository"],
       "review_sha256": hashlib.sha256(ruling).hexdigest()}
pathlib.Path("review-message.json").write_bytes(
    (json.dumps(env, sort_keys=True, indent=2, ensure_ascii=True) + "\n").encode())
EOF
```
Then state:
- `ssh-keygen` writes `review-message.json.sig`, which must be moved to the policy's `signature` path.
- Whether the envelope itself is committed.
- Which digests are over file bytes (policy, ruling) and which over the canonical object (mapping).

**8. Guide `#policy` and `#sign`: policy coverage and re-signing.**
- Say whether the policy file, mappings, rulings, signatures, receipts and the snapshot copy need `exclusions` rows or are exempt from "every tracked path exactly once".
- If the envelope binds `policy_sha256` as described, add: "Any change to the policy invalidates existing signatures. Settle exclusions and reviewers before signing."
- Add one complete minimal policy example taken from a passing fixture.

**9. `adopt.html` hunk.**
- The new section has no `<div class="wrap">` like its neighbours. Wrap its contents and move the walkthrough link inside it.
- Use plain `<pre>` to match the page.
- Replace `SCRIPT` with real paths, matching the page's convention: `&lt;release&gt;/skills/components/scripts/ontology_admission.py`, or `scripts/ontology_admission.py` when synced.
- Add prerequisites: Python 3.11+, Git, and OpenSSH with `ssh-keygen -Y` (8.1 or later, from memory).
- The text promises milestone workflows but shows only `--kind phase`. Add a milestone example with the exact `--kind` value and target form, here and in the guide.

**10. `components.html`, `milestone.html`, `phase.html` hunks.** The bare `<p>` sits directly in `<main>`, outside any wrapper. Merge both links into one block:
```html
<section><div class="wrap"><p>For the policy and first-use commands, see <a href="adopt.html#ontology-admission">ontology admission</a>. <a href="ontology.html">Read the component ontology walkthrough →</a></p></div></section>
```

## Advisory

- **Key format:** say `public_key` is the single-line OpenSSH form (`ssh-ed25519 AAAA…`).
- **Dates:** give the format, whether `valid_until` is inclusive, and what the dates are compared against.
- **Format string:** the envelope and the policy both use `devtools-ontology-admission/1`. Confirm that is intended and not a copy-paste.
- **Ruling values:** list the accepted values for `ruling` and `disposition`, and link or show the mapping schema.
- **Rename sentence:** "may retain its ruling" is unclear, since changing the evidence path would seem to change the mapping digest. State exactly what the adopter edits.
- **Targets:** the guide uses `--target 01` and `adopt.html` uses `02`. Align them.
- **Evidence wording:** replace "The relevance-ranking trial remains a miss" with a plain statement that ontology-based ranking is not shipped, and that the fixtures are local rehearsals, not adopter runs.
- **Navigation:** the guide is reachable only from body links. Consider a nav entry.

## Consistent with the contract

- Python 3.11+ and `ssh-keygen` verification are stated.
- The reviewer row lists all five fields: `authors`, `harness`, Ed25519 `public_key`, `approved_on`, `valid_until`.
- The signing namespace is `devtools-ontology-review`.
- The mapping carries `review_sha256` of the separate ruling, with the mapping digest computed first.
- Pending is exit 3 and admitted is exit 0.
- Exit 2 is given for a stale edit, and both maintenance views are named.
- `adopt.html#ontology-admission` exists for the three inbound links and the guide footer.

CHANGES_REQUESTED
