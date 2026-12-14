# Phase 1 · Permission comparison cases

Draft for the owner. For each case, write down the result label and any fields that need attention, or the exception. The cases apply only to comparing terms. No case authorizes an action.

Each letter from a through f stands for 64 copies of that lowercase character. Use the following complete rows. Unless a case says otherwise, the request and sole alternative are the same row, and both flags are false.

| Action | Fields |
|---|---|
| capture | source a, data b |
| setup | source a, data b, commands c |
| controller | source a, data b, commands c, budget d |
| review | reviewer a, data b, budget d |
| commit | branch a, commit_scope b |

| Case | Situation |
|---|---|
| C01 | The new milestone requests only capture and review. Compare the two exact rows separately. |
| C02 | A prior milestone also requested commits. This time the commit request is null and the project blocks commits. |
| C03 | The reviewer stays the same but the requested data field changes to c. |
| C04 | Change only the reviewer to c, then only the budget to e, then only the commit branch to c. Three separate comparisons. |
| C05 | The reviewer changes to c and the remaining launch count is zero. Set exhausted to true. Repeat with requested budget e. |
| C06 | The project blocks review. The remaining launch count is also zero. |
| C07 | This eligible milestone requests setup for the first time. No alternatives exist. Repeat with a blocked request. |
| C08 | The old command location is gone. Compare the original capture row and a separate setup request with commands f. |
| C09 | One review alternative covers reviewer a and data b. Another covers reviewer c and data e. Both have budget d. Request reviewer a, data e, budget d. Reverse the alternatives and repeat. |
| C10 | Add the complete requested row to C09. Repeat it until the tuple contains 128 alternatives. Then append one more. |
| C11 | Append a malformed row with an extra field to an otherwise exact match. Repeat with a null request. |
| C12 | The action is push. Separately try a commit marked exhausted and a review with an integer 1 as its blocked flag. |
| C13 | Use a controller with a changed source f, data e, unchanged commands and exhausted budget. |
| C14 | Replace a branch digest in turn with a private path, uppercase hexadecimal and a valid digest followed by a newline. |
| C15 | A local-only instruction is in force. Compare each of the five otherwise exact requests with blocked set to true. |
| C16 | No eligible reviewer terms exist. The review request is present, the alternatives tuple is empty and exhausted is true. |
