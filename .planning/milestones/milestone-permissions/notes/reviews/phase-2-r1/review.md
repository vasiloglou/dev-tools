Both phase 2 claims that matter in practice have a break, so I am requesting changes. All 44 SHA-256 values in the brief matched, so these are the bytes it names. I created no files: nothing was run against an on-disk store or real keys, and `tests/test_milestone_grants.py` was not run. Each finding says whether it was run in memory or only read.

Line numbers refer to `skills/milestone/process-phase/scripts/milestone_grants.py` (the "helper") unless another file is named.

## 1. Findings

### F1. The whole-installation pin cannot hold on a live Claude Code installation
- **Where:** helper lines 306–320; `docs/milestone.html:118` and `:172`; fixture at `tests/test_milestone_grants.py:128-129`.
- **What is wrong:** `installation()` refuses unless every file under the pinned root is in the payload and nothing else exists. The docs tell the operator to pin `${CLAUDE_PLUGIN_ROOT}`, and the provisioning script pins every file under it. Claude Code writes its own files there: `~/.claude/plugins/cache/dvt/dvtm/0.2.14/.in_use/` holds one file per running session (seven on this machine, one created when this review started), and older versions carry `.orphaned_at`.
- **Consequence:** once a Claude session starts or ends after provisioning, every command exits 2, including `inspect` and `revoke`. The tests miss this because the fixture is a clean `copytree` of `plugins/<provider>`. It fails closed, but the phase goal is not reachable for the `claude` client on a real install.
- **Evidence:** observed the directory listing; read the code. `tests/test_milestone_grants.py:837-839` (`surprise.py`) already shows an extra file refuses. Not run end to end.
- **Reproduce:** in a `Lab`, create `lab.plugin / ".in_use" / "123"` after `enroll()`, then run `inspect` or `revoke`.

### F2. A failure between the intent and the ledger publication leaves the store permanently refused
- **Where:** helper lines 705–707 (`save` order) and 687–688 (recovery condition); `docs/milestone.html:253`.
- **What is wrong:** `save` publishes the intent, then the ledger, then the witness. If the ledger publication fails (I injected `ENOSPC`), the intent names a ledger that never landed. Recovery requires `intent["after"]` to equal the current ledger, so it refuses.
- **Consequence:** ledger and witness still agree, yet `check`, `inspect`, `restrict`, `apply`, `revoke` and `prepare --recovery` all refuse. The docs promise `prepare --recovery` after a witnessed interruption and forbid re-provisioning, so the operator has no documented exit.
- **Evidence:** run in memory on the real `Transaction`, with `read`, `exists`, `publish` and `sync_dir` replaced by a dict. The control (failure at `head.json`) recovers as the tests expect.
- **Reproduce:** add a harness fault that raises in `os.replace` when the target is `ledger.json`, run `restrict second local-only`, then `revoke` and `prepare --recovery`.

### F3. The paired installed probe does not test missing proof
- **Where:** `devtools/plugin_parity.py:946-961`; `tests/test_plugin_parity.py:279-311`.
- **What is wrong:** the probe runs `apply` under an account with no store. In that account every command gives the same answer. I ran all four installed paths with the probe's account stub: an unsigned `apply`, an `apply` with a well-formed armored signature, `inspect` and `revoke` each exit 2 with `milestone grant refused`.
- **Consequence:** the recorded observation `[2, "milestone grant refused"]` holds whether or not signatures are checked. The mutation test passes only because its mutant returns 0 at the top of `main`. A mutant that makes `Host.verify` a no-op would pass the probe on both sides (inferred, not run).
- **Reproduce:** apply that mutant and run `installed_probes` for both providers.

### F4. A per-milestone marker is bypassed by a fresh scope name, with no new signature
- **Where:** helper lines 841–843 (`restrict`) and 856–866 (`check`); `docs/milestone.html:247`.
- **What is wrong:** `restrict(name, "standing")` needs only an unused name and a valid existing grant. The milestone name in `check` is whatever the caller says.
- **Consequence:** I marked `one` as `once`, `two` as `local-only` and `three` as declined for review; `check` for review refused under all three. Then `restrict("three-b", "standing")` followed by `check(milestone="three-b", action="review")` was allowed, and likewise for `one-b` and `two-b`. Only `never` closed that route.
- **Evidence:** run in memory on the real `GrantStore`, with signature verification and live checkout checks stubbed out.
- **Reproduce:** in a `Lab`, `enroll()`, `restrict three declined review`, `restrict three-b standing`, `check("review", milestone="three-b")`.
- This is caller discipline by design, so it belongs to later intake and dispatch work. Until then, "a decline blocks the listed actions" is true per name only.

### F5. Inspect and revoke refuse in the states where the owner most needs them
- **Where:** helper lines 682 and 691, reached from `inspect` (804) and `revoke` (822).
- **What is wrong:** `revoke` refuses when the witness is missing or mismatched. `inspect` refuses in those states and also when an intent is present. The owner sees only the fixed refusal.
- **Consequence:** no durable revocation can be recorded while the stores disagree. If a matching ledger is later put back, the grant is live again. Use is denied meanwhile, so this is hardening.
- **Evidence:** run in the same in-memory setup as F4 (F2's setup for the intent case).

### F6. On macOS the pinned Git digest covers a launcher, not Git
- **Where:** `tests/test_milestone_grants.py:21`; helper lines 281–288; `docs/milestone.html:132`.
- **What is wrong:** `/usr/bin/git` here is the shared Xcode launcher: 78 hard links, SHA-256 `b8763c…`. The Git it starts is `/Library/Developer/CommandLineTools/usr/bin/git`, SHA-256 `a73bf6…`.
- **Consequence:** an operator who pins `/usr/bin/git`, as the tests do, gets no refusal when the real Git binary changes. The docs do not warn about this. Observed; the replacement itself was not tried.

### F7. Style: two matchers fitted to their examples
- **Branch exclusion (line 140):** `tree_map` refuses `refs/heads/main` and `refs/heads/master` but accepted `refs/heads/Main` and `refs/heads/MASTER` (ran the matcher). On a case-insensitive volume those name the same loose ref file. It needs an owner-signed term to matter; Git behaviour not run.
- **`core.bare` (lines 356–357):** only the spelling `false` is accepted. `no`, `off` and `0` are legal false values and were refused (ran through the pinned Git parser). Fails closed.

## 2. What I checked and found true

- **Byte identity (C3):** the source and all four installed copies share one SHA-256, so both providers and both entry paths run the same code.
- **No dispatch:** the helper starts only `git config --file -`, `git check-ref-format` and `ssh-keygen -Y verify`, with a fixed environment and `cwd="/"`. Producers and commands are hashed, never executed. No skill or agent text calls the helper yet.
- **Router path:** `resolve_workflow` in the pinned `setup.py` reaches no subprocess and reads only the seven checkout files the helper pre-checks. The checkout can satisfy routing but that is necessary, not sufficient.
- **Checkout cannot widen:** `.devtools/milestone-grants.json` only adds denials. An unmodified copy of the helper outside the pinned root refuses.
- **Canonical input:** `decode` refused duplicate keys, NaN, whitespace, unsorted keys, escaped non-ASCII, `-0`, exponents, a BOM, a list and 100,000-deep nesting. Floats and oversized integers decode but the typed checks refuse them.
- **Path and name matchers:** commit paths `.GIT/config`, `a/.Git/hooks/x`, `./src`, `src/`, `a/../b`, `-x`, `:x`, a tab, U+200C and a backslash were refused. `.gitmodules`, `.gitattributes`, `src` (a directory) and `GIT~1/config` were accepted; they are left to commit dispatch.
- **Ref matcher:** refused `a.lock`, `a..b`, `a@{1}`, `-x`, `a//b`, `a/` and `@`.
- **Git config:** refused `core.worktree` in any case, `include`, `includeIf`, `extensions.*`, format 1, an implicit-true `bare` and repeated `bare` values. `core.hooksPath`, `core.fsmonitor`, `alias.*` and `gpg.program` are accepted; they matter only once Git runs against the checkout.
- **Ledger logic (read):** a challenge is bound to document digest, revision and operation, and is cancelled by any later save. Old documents cannot match. Amendment keeps `spent`. `uncertain` never clears. Expiry is refused at equality.
- **Test independence:** fixtures build pins, ledger and expected terms without production code, and refusals assert exact exit, stdout and stderr. Because every refusal shares one message, a test can pass for the wrong reason; most cases are bracketed by a passing check, and F3 is the one place this hides a gap.
- **This machine:** no `~/.devtools-grants` or `~/.devtools-grant-witness` exists, matching the ruling.

## 3. What I could not check, and why

- **Real signatures, linked worktrees and on-disk rollback:** these need files and keys. I relied on reading the tests and on the in-memory runs above.
- **Codex's installed layout:** F1 is observed for Claude Code only.
- **Inode reuse:** tree identity is path, device and inode. Some filesystems reuse inode numbers after a delete and recreate; this cannot be shown on APFS.
- **ACLs:** `safe_mode` reads mode bits only. A directory that grants write through an ACL would pass. Not tried.
- **Single-store rollback in practice:** both stores are fixed siblings under one home directory, so a whole-home restore is a joint rollback the helper cannot see. The docs cover this with `revoke --uncertain`; nothing enforces the separation.
- **Caller-asserted inputs:** `client`, `repo` and `milestone` in `check` are whatever the caller passes. Binding them to the real caller is dispatch work, so "exact client" is unproven in this phase.

VERDICT: CHANGES_REQUESTED
