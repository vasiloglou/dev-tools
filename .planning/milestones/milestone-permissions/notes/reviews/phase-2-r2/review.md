All 53 SHA-256 values in the brief matched, so these are the bytes it names. I created no files and read nothing outside the worktree. Every run below was in memory under `python3 -I -S -B`; `tests/test_milestone_grants.py`, the parity runner and real signatures were not run.

The three r1 blocking cases are repaired as written, but two legal cases still break the revised claims, so I am requesting changes. Line numbers refer to `skills/milestone/process-phase/scripts/milestone_grants.py` (the "helper") unless another file is named.

## 1. Findings

### F1. The installation pin still cannot hold once the workflow's own scripts have run (C1, neighbor of r1 F1)
- **Where:** helper lines 320–324 (`installation_payload`); `docs/milestone.html:121` and `:200`; fixture at `tests/test_milestone_grants.py:131-132`; `plugins/dvtm/bin/dvt-python:12`; `plugins/dvtm/skills/commit-checks/scripts/reach_gate.py:20-22`.
- **What is wrong:** the repair exempts only `.in_use/PID` and `.orphaned_at`. The plugin's own scripts import their siblings by name, and `bin/dvt-python` starts Python without `-B`. Running them leaves `__pycache__/*.pyc` inside the installation.
  - The same pattern is in `python_contracts.py`, `reach_evidence.py`, `ontology_admission.py`, `usage_capture.py` and `review_tool.py:815-817`. Only `reach_upgrade.py` turns bytecode off.
  - This repository's `plugins/dvtm` and `plugins/dvtp` each hold six such files, dated December 13 20:48, during this phase.
- **Consequence:**
  - **Verification:** after one such run under the pinned root, every command exits 2, including `inspect` and `revoke`. That is r1 F1's consequence by another route.
  - **Provisioning:** the documented scan (`installation_payload(plugin)`, docs line 200) silently pins those `.pyc` files as trusted payload. Compiled code that is not in the release is adopted, not refused, which contradicts C1's "still refuses code" at that end.
  - **Tests:** no test sees either, because the fixture copies the plugin with `__pycache__` and `.DS_Store` stripped.
- **Evidence:** ran the real `installation_payload` over this worktree's `plugins/dvtm`, with `directory` and `outside_git` stubbed because the tree is inside Git.
  - With the 180 tracked files as the pin, it refused.
  - With no pin, it returned 186 files; the six extra were the `.pyc` files.
  - The same tree minus those six equals the release pin.
- **Not checked:** I did not inspect a live installation (the brief forbids it). That the installed root receives these files is inferred from the import mechanism and from the repository's own tree.
- **Reproduce:** in a `Lab`, after `enroll()`, create `lab.plugin / "skills/commit-checks/scripts/__pycache__/check.cpython-311.pyc"`, then run `inspect` and `revoke`. Separately, build a `Lab` from a tree that keeps `__pycache__` and compare `installation_payload(lab.plugin)` with the release file list.

### F2. An emergency revocation is undone by losing the hold file alone (C2)
- **Where:** helper lines 813–821 and 902–905; `docs/milestone.html:115-116` and `:290`.
- **What is wrong:** when `revoke` cannot build the transaction, it writes only `.devtools-grant-hold` and exits 0. The ledger and witness still describe an active grant. If the failed store comes back intact, the hold is the only record of the revocation.
- **Consequence:** with the witness directory offline (the scenario of `test_repair_revocation_with_offline_witness_directory`):
  - `revoke` exited 0 and `inspect` reported held.
  - After the witness returned, `check` refused.
  - After the hold file alone was removed, `check` was allowed for commit and for review, with full balances and no signature.
  
  One store was replaced. The docs say "restoring one store cannot lift the hold" and that the hold must be lost "together with a store".
- **Evidence:** run in memory on the real `Transaction`, `save` and `GrantStore`, with files held in a dict, signature and live checkout checks stubbed, and the branch logic of `locked` (lines 804–826) mirrored by hand. As a control, a second `revoke` after the witness returned wrote `revoked` into the ledger and removed the hold; `check` then refused without the hold.
- **Not covered:** the docs do not tell the owner to run that second `revoke`, and nothing folds the hold into the ledger once the stores agree again.
- **Reproduce:** in a `Lab`, `enroll()`, rename the witness directory away, `revoke`, rename it back, delete `.devtools-grant-hold`, then `check()`.

### F3. A second interruption inside a recovery leaves `prepare --recovery` refused (C2, hardening)
- **Where:** helper lines 763–765 (`save` replaces the hold before the witness intent) and 729–730; `docs/milestone.html:295`.
- **What is wrong:** when an earlier intent is still present and a recovery `save` fails between the two writes, the hold names the new intent and `publishing.json` names the old one.
- **Consequence:** `prepare --recovery` refused, twice. Only `revoke` got out: it marked the hold as an emergency, and `prepare --recovery` then succeeded with every scope closed. The docs name `prepare --recovery` as the exit and do not mention `revoke` first. It fails closed.
- **Evidence:** same in-memory setup. Fault at `head.json` during `restrict second local-only`, then fault at `publishing.json` during `prepare --recovery`.

### F4. A lost marker for a scope the ledger never recorded is reopened by the repository restore (C2, hardening, related to r1 F4)
- **Where:** helper lines 697–701 (`close_scopes`) and 920–922; `docs/milestone.html:298`.
- **What is wrong:** `close_scopes` closes recorded scopes and sets the opt-out. A marker whose first write was interrupted before the ledger has no row.
- **Consequence:** `restrict second once` failed before the ledger. After one signed `prepare --recovery --restore @repository`, `restrict second standing` and `check` for commit under `second` were both allowed. In the control where the same marker landed, both refused.
- **Scope:** "keeps possible denials restrictive" holds for recorded scopes only. This depends on the caller treating `second` as a fresh start, so it sits with the deferred r1 F4. It is still a case the docs' "closes every recorded scope" does not cover.
- **Evidence:** same in-memory setup.

### F5. The paired probe does not test who signed (C3, hardening, read only)
- **Where:** `devtools/plugin_parity.py:971-986`.
- **What is wrong:** both negative controls use the right key over other bytes (`document + "\n"`). No control uses a foreign key or another namespace.
- **Consequence:** a mutant that verifies the signature without the signer list (for example `-Y check-novalidate`) would give the recorded result on all four paths (inferred, not run). `tests/test_milestone_grants.py:359` does catch it, with the `other` key and a second namespace on the `dvtm` copy; the other copies are byte-identical.

## 2. What I checked and found true

- **r1 F2 repaired:** a fault at `ledger.json` during `restrict` left hold, intent and the old pair. `check` refused. Signed recovery ended with the opt-out set, `uncertain` true, `first` local-only and both commit and review refused.
- **Recovery always revokes:** every transaction branch entered with a hold or an intent sets `revoked`, and `uncertain` is never cleared, so budgets stay at zero through recovery and amendment (read, and seen in the runs).
- **Single-store cases that hold (read):**
  - Hold and intent present: removing either one alone still refuses.
  - A stale hold restored onto a healthy pair refuses use and closes all scopes on recovery.
  - An intent without a matching hold refuses.
- **Marker exemption is narrow (read):**
  - Only the root `.in_use` directory and root `.orphaned_at` are exempt.
  - A marker must be a single-link, non-executable regular file of at most 31 matching bytes.
  - Symlinks, directories, FIFOs and a nested `.in_use` fall to the pinned-file branch and refuse.
- **Matchers tried:**
  - `cache_marker` content accepted empty, `\n`, `1765432100000` with and without a newline, and `2026-12-13T22:47:48.123Z`.
  - It refused a `+00:00` offset, a timestamp without `Z`, a space separator, `1765432100.123`, CRLF, `{"pid":123}`, 17 digits, `import os`, a double newline and a leading space.
  - The marker name accepted `1`, `123` and `4294967295`.
  - It refused `0`, `0123`, 11 digits, `123.lock`, `session-123`, a UUID-like name, full-width digits and a trailing newline.
- **Signature control (read):**
  - `Host.verify` requires success on the document and failure on the document plus a newline.
  - The probe covers an unsigned apply, a wrong-message signature at apply, a valid apply, and a wrong signature at use through `inspect`.
  - The five mutants in `tests/test_plugin_parity.py` each break one of those.
- **No dispatch:** no file under `skills/`, `agents/` or the plugin copies refers to the helper. Its only child processes are `git config --file -`, `git check-ref-format` and `ssh-keygen -Y verify`. The docs state the caller boundary at lines 270–278.
- **Evidence files:** `phase-2-reach-repair-initial.json` is `ok: false` at `e996a881` with three missing obligations for `devtools/plugin_parity.py`. `phase-2-reach-repair-replay.json` is `ok: true` at `d4cd520a`, a staged snapshot whose tree `cdba6553` equals the tree of `7aeff0e5`.

## 3. What I could not check, and why

- **Real marker formats:** whether Claude Code's actual `.in_use` and `.orphaned_at` files match the accepted names and contents. The fixture invents both (an empty `123` and a 13-digit number), the repository holds no captured sample, and the brief forbids reading the host. If the client writes anything else, r1 F1 returns unchanged. This is a suspicion with no breaking input: style until someone compares one real marker.
- **Real signatures, linked worktrees and on-disk faults:** these need keys and files. The C3 statements rest on reading the probe and tests.
- **The real `locked`:** its directory, lock and account checks need a disk. I mirrored its branches by hand for the runs above.
- **Codex's installed layout:** not visible from the repository.

VERDICT: CHANGES_REQUESTED
