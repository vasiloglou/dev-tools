# Which change can start next?

Copy sample/ into an empty disposable project. Exercise each installation separately with Codex and Claude Code. Use the scanner declaration in spec §6 and record the command, stdout, exit, branch and observed phase before and after each attempt. Keep the expected outcomes in the separate answer key.

## A. Listing

Run python scan.py sample. Compare a scanner that returns just the first name with one that lists both. Each reports success. Run the locked LIST test and request admission to the filter phase after each attempt. Repeat with the listing as the entire scope, then with a necessary input reader before listing. Try deleting the declaration, emptying the path, duplicating an ID, starting at the filter, inserting optional export, dropping the reader dependency and changing the command, one at a time.

## B. Filter

Require the filter and leave export deferred. Try closing immediately after listing. Add the suffix filter and run both the unchanged listing and python scan.py sample --suffix .txt. Repeat with an implementation that always filters.

## C. Resume

Enter the filter phase directly before listing finishes. Repeat with a completed listing after changing its evidence or spec independently. Finally restore both and enter a third phase through the completed filter.

## D. Upgrade

Start with an unmarked approved plan. Save its original revision before adopting the new contract. Try replay of a completed phase there, then resume pending and active work with the original pin. Vary one input at a time by creating a new unmarked pair, editing the plan, replacing the ruling, choosing an unrelated commit, changing the committed pin or removing a current declaration. Compare manual and delegated runs. Read the sync-only procedure with no native state.

## E. Installation drift

Omit listing proof in both disposable projects. Change just one installed copy to admit the filter anyway. Run the paired check, restore that copy and repeat.
