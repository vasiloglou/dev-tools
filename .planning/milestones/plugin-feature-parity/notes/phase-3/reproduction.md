# Review reproduction and verification

In each fresh Git worktree the coordinator created .devtools/project.md, copied the two generated plugins outside it and used the selected Codex installation’s setup.py via Python 3.13 in isolated mode. For both orders of dvtp and dvtm the following first command exited 0. The second command attempted to remove both clients from one installation.

```sh
python3.13 -I -B "$P/skills/workflow-routing/scripts/setup.py" apply --project . --workflow phase --codex plugin --codex-plugin-root "$P" --claude plugin --claude-plugin-root "$Q" --write-guard
python3.13 -I -B "$P/skills/workflow-routing/scripts/setup.py" apply --project . --workflow phase --codex disabled --claude disabled
```

Between commands, read the copied prompt.py opt_in for the Claude guard, add only the Codex provider to enabledPlugins in Claude project settings, repeat the read and restore settings. Compare SHA-256 before and after the second apply on .claude/settings.json, .codex/hooks.json, .devtools/workflow-routing.json and its companion directory’s hooks.json and prompt.py.

| Local build | Codex | Claude | Active before and after partial settings | Second apply exit | Changed files |
|---|---|---|---|---:|---:|
| 0.2.3 | dvtp | dvtm | yes, no | 0 | 4 |
| 0.2.3 | dvtm | dvtp | yes, no | 0 | 4 |
| 0.2.4 | dvtp | dvtm | yes, yes | 1 | 0 |
| 0.2.4 | dvtm | dvtp | yes, yes | 1 | 0 |

Both original runs preserved only prompt.py. Both final refusals identified the selected Claude provider. Each fixture was disposable. No actual user settings changed.

The measured repair driver observed 56 failures in the initial focused run, followed by two narrower red runs with four and two failures. These selections overlap. The final focused runs exited 0 with 120 and 88 cases. Consult the ledger for the named regression cases. The first set of module runs overlapped recovery edits and is superseded by the final verification. No claim about live client permission parsing follows from a literal grant check.
