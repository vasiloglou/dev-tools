# Close evidence clarifications · 2026-12-14

The [second close review](../reviews/close-r2/review.md) identified two documentation gaps. The earlier review inputs retain their original bytes.

## 1. Which revision each command checked

The branch range check, `check.py --range origin/main..HEAD`, exited 0 at `2c5ec5b3`. Its scope ended with the product and replay changes. It did not include the following phase 4 record or either close commit. The other ten commands in [verification.json](verification.json) ran at `eff2c082`, whose parent is `2c5ec5b3`. These include all three mandatory checks, the coder and impact checks, and the informational release status. The phrase “recheck on the phase 4 record” in the extract refers to the close checks. There was no second range check in that evidence.

## 2. Updated review allowance

The owner originally approved four phase reviews and one close review. After phase 4 the owner selected Gemini 4 Neon for reviews going forward. The first close review requested changes because its input was truncated before phase 4. On 2026-12-14 the owner approved one additional read-only, anonymized Gemini 4 Neon high review for this close. That approval supersedes the earlier count in verification.json and the [reviewer selection](../phase-4/reviewer-selection.md) only for this purpose. Both attempts count.

The execution total is four phase reviews by Fable 5.2 high and two close reviews by Gemini 4 Neon high. The two earlier plan reviews were separate. The second close review returned the final visibility code 7fb8c3, 31 experiment tests and both questions. It approved the local, offline scope on the supplied evidence. No further review, live forecast, publication or push is authorized by this extension.
