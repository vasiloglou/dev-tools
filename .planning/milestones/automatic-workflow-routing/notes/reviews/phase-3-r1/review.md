I have reviewed the phase 3 candidate patch, implementation, and frozen evidence.

**Approval binding and destination scope:**
Verified. The `roadmap_gate` and `milestone_gate` logic accurately binds to committed phase states, explicit branches, and exact `auto-intake.md` SHA-256 specifications at `head`. The destination scope correctly blocks implementation writes when approval is pending while explicitly permitting planning edits within the approved folders.

**Native decisions, installation, trust, and unknown cases:**
Verified. Installation routines robustly handle the `--write-guard` opt-in and correctly reconcile it with existing plugin or sync routes. Untrusted, disabled, and changed hooks safely pass through without blocking. The narrow native write guard accurately issues allow/deny decisions and diagnostics.

**Paired commit evidence, regression coverage, and refactoring:**
Verified. `commit-range.log` proves the independent commit-range check rejects missing search evidence even when local hooks are disabled. Offline tests, reachability evidence, and component updates (`COMPONENTS.md`) demonstrate complete coverage of the new responsibilities.

**Missing Live Evidence:**
* **Claude native execution:** The 13 Codex host native cases in `native-codex-final/` correctly passed and demonstrated appropriate decisions and block-on-error behavior. However, the Claude cases failed at the provider boundary (`"provider_or_environment": "credentials-blocked"`) because the host hit a weekly account limit. Claude's actual native `PreToolUse` activation, block-on-error behavior, and write decisions remain unverified.
* **Proposed action:** Rerun the phase 3 Claude live check suite using an account with sufficient quota (e.g., after the December 12 weekly reset) to secure the missing live evidence.

**Product Defect (Standing check violation):**
* **File & Line:** `skills/workflow-routing/scripts/prompt.py` (lines 280-281)
* **What I verified:** The milestone approval parser is fitted to LF-only fixtures: `paragraphs = matches[0].partition("\n")[2].strip().split("\n\n")` and `line = paragraphs[0].split("\n", 1)[0]`.
* **Legal input that fails:** An `auto-intake.md` file saved with CRLF (`\r\n`) line endings containing a second paragraph or additional notes under the approval section.
* **Outcome:** The sequence `\r\n\r\n` does not contain `\n\n`, causing the paragraph split to fail. The subsequent `split("\n", 1)[0]` will leave a trailing `\r` on the extracted line. Because `diff.splitlines()` removes all carriage returns, `b"+" + line.encode()` evaluates to `False` against the diff, falsely denying the native write.
* **Proposed action:** Update the string split to robustly handle CRLF paragraphs (e.g., using `re.split(r"\r?\n\r?\n", ...)`) and ensure the matched line is stripped of trailing `\r`.

VERDICT: CHANGES_REQUESTED