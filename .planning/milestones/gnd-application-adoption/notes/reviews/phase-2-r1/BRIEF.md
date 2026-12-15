# Review brief: a phase's diff

You are an independent reviewer, working in a different tool from the one that produced
this work. Nothing here asks you to agree with it. Answer from the files themselves, not
from any summary of them, including this brief's.

## The question

Independently review gnd-application-adoption phase-2 against the approved plan, in particular Try to refute A3/A4, prior equivalence then exact policy change, operation and failure identity, first-adoption routing, repeat refusal, extension compatibility. Read the FIRST diff.patch in full from the phase start through the last test. It contains the complete implementation, spec, tests and delivery changes. Later whole-file copies can truncate. Report any missing portion of the change diff. The operator ran actual GND and compares the two installed captures separately against fresh executions. The large JSON captures are hashed and retained separately from this code review. The broader delivery suite is a separate mandatory gate before recording completion. The owner selected auto=true and Gemini through close. Inspect the scoped artifacts read-only. Do not edit or run tests. Seek counterexamples and distinguish genuine defects from preferences. Give concrete reproductions and line references for material findings, each starting F1. or F2. etc. If none say No findings. End with a single verdict APPROVE or REQUEST CHANGES.

## The change under review

The work from `3a422eb367c4c3f2613240d665e62405d13b95ab` to the working tree at `15e40ff9524d`. Its diff is `.planning/milestones/gnd-application-adoption/notes/reviews/phase-2-r1/diff.patch`.

## What to read

Paths are relative to the repository root, the directory you start in. Before you rely
on a file, check its SHA-256 (`shasum -a 256 <path>`); if one differs, say so first in
your answer: you are not reading the bytes this brief names.

| File | SHA-256 |
|---|---|
| `.planning/milestones/gnd-application-adoption/notes/reviews/phase-2-r1/diff.patch` | `5bd07bb55dd659fd750ce2bc8bddaf2ce0f4e9dcc66f7b5e8e26b9a736a69576` |
| `.devtools/components/COMPONENTS.md` | `ae8d13ed676b57f3559ffa12bcf449fc7f671f4d31ad50cbbf1798983cab5415` |
| `.devtools/reach-evidence.json` | `7ec358655cf0258df4e2722f7161b4da1d96176ba034bfad693b5c67ac9bd0ce` |
| `.planning/milestones/gnd-application-adoption/notes/auto-intake.md` | `dd6bc38c6e314400f5e8fd61c3633ca38df3858d0e9ac9b6be5524e06f6d409a` |
| `.planning/milestones/gnd-application-adoption/notes/phase-2-spec.md` | `d40d689d7829ed8a9c4c0c5d2db771be051c96582c1a4100e4269d86e99e62b7` |
| `.planning/milestones/gnd-application-adoption/notes/phase-2/admission.json` | `0f6b090dfdad8e207fbe5cadad2aa5568dd85288957e55cba37c24af1442471f` |
| `.planning/milestones/gnd-application-adoption/notes/phase-2/executed.txt` | `4d0df13ca3ff05cdab94d94afb5ad196096b7c6d9000fca92e4d01d05f6c7f14` |
| `.planning/milestones/gnd-application-adoption/notes/phase-2/hook.json` | `0f93c58f7997347aa38b3e5cc782127edbd3a5ae31bbd7fd156c349fc6fd4b0f` |
| `.planning/milestones/gnd-application-adoption/notes/phase-2/integration.md` | `2fbe9481d87a81b83f4621ddab4d9b4e3a7ddba968f780b55d6348460736456a` |
| `.planning/milestones/gnd-application-adoption/notes/phase-2/preview-ruling.md` | `11ff19c2807b48b4d8f31dc7c3af0c1165d229691d8c49817d5363ccb81c76b4` |
| `.planning/milestones/gnd-application-adoption/notes/phase-2/reach-start.json` | `742d71de9a499f5f6c3d8799851267eba6c837d8d988dbf6c8693f1abb945b11` |
| `.planning/milestones/gnd-application-adoption/notes/phase-2/trials.md` | `2916cf234780fbd51037ee17b1001484d4a265e718289b0f0c39fae85c921527` |
| `.planning/milestones/gnd-application-adoption/notes/phase-2/verification.md` | `f99cc20b1c669236ae6a146260666c8bf092ce7c8f433b38590f2883797e315f` |
| `devtools/PLUGIN_VERSION` | `32184eeb4002cad5b1e85217985dcd1f1af0e3719af2958b1b712cfd8a0a2554` |
| `devtools/ci_local.sh` | `21f65de9bbcd9bf2d596450fe350f0caaa9ce1a9c35c98e6cfe59ed0e327663a` |
| `devtools/plugin_parity.py` | `459b1679b370f2033f6ec2ff0da2031af5224d0b5f7f7ddf18a2473f3bb236ef` |
| `devtools/release_plugins.py` | `470910b5553b1cd1d4af2670fdc5517895f9634ea6bdb8e2d602f759f5f46bdb` |
| `docs/adopt.html` | `cf111653e8aa5a6f41eece9658e0bd63858ab764dc81d0bb809afa3ae81ee711` |
| `docs/gnd-application.html` | `5a8dc7cf45cbe33d3f77392e3756f94bbb65e5482894330b3828cb96870dc68a` |
| `docs/index.html` | `ec9dcf72f1e6d1f28d228b23d085cb6124cf1f3d91def6318e9765ae646ca869` |
| `plugins/dvtm/.claude-plugin/plugin.json` | `8d2118311b61c3b483e2ef396ff98bcca3675094451a886257be574cc573be27` |
| `plugins/dvtm/skills/gnd-existing-applications/SKILL.md` | `de05ad3f53f855397c9f85bef7447f048ca1154973b4671ca4f63a70888e1d8e` |
| `plugins/dvtp/.claude-plugin/plugin.json` | `b7cfaec9d22ade312323c275b634b584cb578a234b0dd798f0ae0d08bdd37b36` |
| `plugins/dvtp/skills/gnd-existing-applications/SKILL.md` | `71764c6dc07788ffcc4dfc286bd610c39a84f9ea61faa84ff820b72af67672c8` |
| `skills/gnd-existing-applications/SKILL.md` | `c878f77c92c28c14b1f2af0e5c72a036d860f5138b2f147b868d0cac2b6f6e47` |
| `tests/fixtures/gnd-existing-applications/extension/README.md` | `0ba9c9503c83a485494cb054b4bbc4ab3f84790115646c3690502dc71aec92ed` |
| `tests/fixtures/gnd-existing-applications/library/README.md` | `d77918c007f73aa6aac614755a6657d118e75b840371534ce30cde92edee5d8d` |
| `tests/fixtures/gnd-existing-applications/library/policy/src/renewal.py` | `ef187046e7634e8d6731d367587f8dfc4fdc3e44bc9b97812d7c9e3d15f1652b` |
| `tests/fixtures/plugin-parity/cells.json` | `9d0eb9af6006bc0731bcc6545b92d0cf54dfebdfbd43c2e1188200f198f672c9` |
| `tests/test_gnd_application_adoption.py` | `b98b10c17de42ecd766d221ad725a84e608bd3acc2e6105dee613b37a20d2012` |
| `tests/test_gnd_existing_applications.py` | `7cbcc37ee2053ab15b0156f9f5e513529b3e8f25884c751f2cd68cd5e774df62` |
| `tests/test_plugin_parity.py` | `0691dc0ecc1f3095f1c84749b36e9aadbbe800dc6dba988a1a5f8abf7a1f3d5b` |
| `tests/test_sync.py` | `ec18456cf441249fca6b329a7f956655be751d95541690278865fdd30dc13cbc` |
| `.planning/milestones/gnd-application-adoption/notes/gnd-application-adoption-plan.md` | `e1c9253947aabd1cd0a7a2fbc74cb701cedb7d6c037580876d36594e0fa85cc7` |

You may read anything else in the repository that helps you answer.

## A standing check: code fitted to its examples

Whatever the question above, also look in the code this change adds or changes for a
solution that handles the examples in its tests and fixtures, and not the whole class of
input it is given:

- a regular expression, string split, slice or index over structured text (JSON, YAML,
  TOML, source code, paths, command lines) that a parser or an existing reader in this
  repository already reads;
- a pattern over output this project renders itself (a report, a table, a log line), where
  the code could have been handed the data instead;
- a pattern fitted to the fixtures: it matches every committed example and fails on a
  legal input with other whitespace, quoting, casing, nesting, Unicode or a line break;
- a branch on one literal name, file or message, added to make one case pass;
- a second matcher for something an existing helper already does.

A regular expression is not a finding in itself: one that states the whole grammar of a
flat token (an identifier, a version number, a hex digest) is the right tool. For each
suspect, build a legal input that the tests and fixtures lack and run the code on it.
Report a finding only with that input: what the code returned and what it should have
returned. A suspicion with no breaking input is style: label it so. In your list of what
you checked, name each matcher you tried and the input you tried it with.

## Rules

- Read only. Do not edit, create, stage, commit, push or post anything.
- Do not open `.env` files, keys, tokens, `auth.json` or any other credential file, and do
  not print environment variables. If you need one, name it and go on without it.
- A finding names its file and line and the consequence someone would observe. Run what
  you can to show it; where you only read, say so.

## What to return

1. Findings, each with an id (F1, F2, ...), file and line, what is wrong, the observable
   consequence, and how to reproduce it. A finding with no observable consequence is
   style: label it so.
2. What you checked and found true.
3. What you could not check, and why.
4. A last line: `VERDICT: APPROVE` or `VERDICT: CHANGES_REQUESTED`.
