# Skill distribution and clean-consumer verification

The scope is the approved phase 2 spec at 0edb3106. The authoring driver and the independent badge driver passed their released capture checks on entry and completion, with 26 and 15 observations respectively. Only the new drivers’ phase transcripts were supplied. No session identifiers are recorded here.

## Distribution

The packaging and sync controls first returned four failures without the new skill. Both generated distributions and both example sync configurations subsequently met their checks. The builder's installed note is specific to each plugin. Its remaining skill content matches the canonical file. The release counter is 0.1.89.

    uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_plugins.py tests/test_sync.py -q -rs
    191 passed in 50.42s

The command exited 0. The plugin consistency and strict component index commands exited 0. The first staged verification identified two component entries to reread. After the catalogue was updated, the staged verification exited 0.

## Trial

Copied the whole generated dvtm plugin into a fresh local cache using the repository's cache-install convention. Compared the installed SKILL.md to its packaged copy. The consumer received the installed path, approved badge-plan.md, empty app directory, pinned GND environment, and an evidence directory. It generated and checked the application without access to implementation guidance from the author. The generated model, host adapter, commands, observations and requirement report are retained under trial/. The replay README substitutes a portable pinned setup command for the original local interpreter path.

From a fresh copy containing just badge-plan.md, app/ and evidence/, the coordinator ran the following with the pinned interpreter and tool on PATH.

    python evidence/replay.py <fresh-output-directory>

The replay exited 0. It checked the dependency revision, validated the model, regenerated the same manifest, verified the empty initial relation, and ran conformance before and after implementing the host. All four conformance assertions executed. The approved requirement IDs B1–B5 and U1 matched the report IDs exactly.

| Runtime case | Exit and published behavior |
|---|---|
| Enrolled and rostered, including restoration of a changed roster | 0, one entry |
| Enrolled but absent from the roster | 1, no entry |
| Rostered but unenrolled | 1, no entry |
| Missing provider, person or source; unreadable roster; non-Boolean response | 2, no entry |
| Original U1 check | Exited 0 and reported incomplete using the badge adapter. The independent capability trial below supersedes this check. |

The runtime used the membership-only interface and an authoritative file fixture. This trial establishes one new consumer application on GND 391db8de. It does not exercise a published plugin installation or a live production roster service. No release was tagged or published.

## Synchronous CLI robustness checks

At 87b3a39e the fixture cases above worked, but an additional injected provider could write an entry-shaped line on denial, and SystemExit(0) could exit without an audit. The later phase 2 driver reproduced these cases, documented the guard in the shared skill, and extended the retained badge trial. This was a repair after the independent generation trial. Its capture checks exited 0 at entry and completion with 26 observations. A clean-copy replay then ran 22 commands. It verified one structured stderr audit, no selection stdout on a noisy denial, exactly the accepted entry on a noisy admission, exit 2 for provider and factory failures and exit 130 for an interrupt. The combined example, plugin and sync tests exited 0 with 226 cases under the pinned Python 3.11 configuration. The isolated earlier run that selected system Python 3.9 failed two sync hook cases. Both generated plugins and the strict index exited 0. The release bump selected 0.1.91 above the then-tagged 0.1.90. This is a local release candidate.

## Independent extension replay

The cache-installed skill was applied to the extension and service contract before inspecting the badge trial. In an empty working directory the standalone evaluator found U1 unresolved (exit 1) and the bound membership counterfactual supported (exit 0). A clean copy then replayed all 26 commands, including malformed roster, CLI usage, help and interrupt controls. The replay exited 0. The declarations, executable and command captures are in `trial/evidence/`.

## Standalone U1 and panel repair

The GND panel on 87b3a39e met the required quorum with five valid responses. One blocking issue reproduced: the original U1 program failed when isolated from the badge application. An independent measured driver used the installed skill and only the U1 extension and a bound-input/Boolean-output contract. It produced a standalone contract comparison outside the badge project. Its entry and completed capture checks exited 0 with 14 observations. Commit 571c60a9 retains this repair and the additional CLI and malformed-roster controls. In a fresh Git archive of the trial the coordinator verified all 26 command exits. U1 now exits 1 for an unsupported query, produces unresolved/incomplete, and a bound membership counterfactual exits 0. The same replay checks the supported badge plan separately. The original trial and its earlier U1 exit remain available at 87b3a39e for comparison.
