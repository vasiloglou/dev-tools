# Phase 1 approval cases

The owner is deciding which changes the builder and release checks should accept. Each case starts independently. Run destructive fixture operations only on disposable copies. The answers and observed baseline results are separate from this page.

## Baselines and procedure

Use Git tree 34a215028cf9b008d1c143000f123f1d19031f8d, with modes preserved, unless a case names a different tree. The second tree is plugins-v0.2.0 at 166725738f8ccb14381760555aeb06475b8f4da9. Use Python 3.11 with the project's default environment. For A01–A02 and the B and C source changes, use the following directories and file from git archive.

```text
devtools skills agents plugins .claude-plugin docs examples .github CONTRIBUTING.md
```

On the clean trees run the first command. On each altered tree run all three in order, even on refusal. Compare bytes, paths and permissions in governed outputs after each invocation.

```sh
uv run --no-project --python 3.11 python devtools/build_plugins.py --check
uv run --no-project --python 3.11 python devtools/build_plugins.py
uv run --no-project --python 3.11 python devtools/build_plugins.py --check
```

All later cases use the proposed checker on isolated candidate inputs. Keep a clean paired control beside each altered fixture. Exercise each applicable direction separately. Generate candidate files through the builder. Inject rendering faults in a test fixture before output, leaving repository copies alone.

| Case | Scenario |
|---|---|
| A01 | Compare clean 34a21502 to its original outputs. |
| A02 | Repeat for 0.2.0 with its own version and both manifest versions. |
| A03 | Add a common reference using the same source for both, register it in both candidate inventories and provide its paired case. Rebuild from a clean output directory and check. |
| B01 | Remove agents/phase-verifier.md, which also supplies an existing mandatory rewrite match. Distinguish the two checks. |
| B02 | Remove skills/components/references/reader-brief.md from the shared source. |
| B03 | Copy agents/phase-researcher.md to agents/phase-probe.md without registering it. |
| B04 | Rename skills/phase/phase-tests/references/examples.md to examples-renamed.md in that directory. Keep the same file count. |
| B05 | Copy skills/phase/phase-tests/SKILL.md into a new skills/unregistered/ directory with neither plugin mapping it. |
| B06 | Remove only agents/phase-researcher.md, leaving mandatory rewrite matches in place. |
| C01 | Append a newline, the text “Parity fixture.” and a newline to skills/phase/phase-tests/references/checklist.md. |
| C02 | Independently swap the two phase instructions, remove the roadmap invocation policy, lose a launcher execute bit, alter one shared instruction outside the banner, replace an agent namespace, or redirect a shared source to a byte-identical copy. |
| D01 | Independently drop the inventory, supply malformed JSON, change version, duplicate a key, add a field, omit a required group, use a non-string path, supply a traversal, absolute or wildcard path, repeat a destination, or shorten a digest. |
| D02 | Independently change the manifest identity, version, repository or marketplace source in one rendered candidate. |
| E01 | Make a valid output stale on disk or substitute an output symlink to identical bytes in a disposable copy. Run the read-only check. |
| F01 | Use a clean temporary release repository with no remotes and a genuine payload change. Exercise tag --dry-run after a valid bump. |
| F02 | Use B02 on independently clean release fixtures. Run bump and tag --dry-run separately with their other preconditions met. Include a prior release and a tagless bootstrap. |
| G01 | Drop the same shared export from both packages and remove its entry from the head inventory and cases. Keep the trusted base unchanged. |
| G02 | Supply an unavailable base or remove the required comparator after bootstrap. |
| G03 | Migrate all legacy paths to both sides in a candidate. Preserve both phase bodies, permissions and aliases as defined by the plan. Repeat with one protocol lost. |
| G04 | Exercise the phase job on a clean candidate and on G01 using a synthetic PR event. Check the caller's selected revision, executable and result. |

The implementation harness must isolate the intended reason. A failure earlier in the command cannot stand in for the parity check. For example, exercise B01 again with an independent valid rewrite match in the harness.
