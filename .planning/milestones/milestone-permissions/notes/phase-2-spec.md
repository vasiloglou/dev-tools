# Phase 2 · Authenticated terms and private decisions

## 1. Status

Delegated approval (auto=true), December 13, 2026. The [ruling](phase-2-ruling.md) binds the approval instrument and exact inputs.

## 2. Provenance

[Issue #144](https://github.com/vasiloglou/dev-tools/issues/144), [plan](milestone-permissions-plan.md) §§0–10, [plan ruling](../001-plan.md), [phase 1](../002-phase-1.md) and the [intake](auto-intake.md). Phase base e3b53e11660ce959e589f1cf924bba264e32da0a. Use dvtm 0.2.14. No optional spec review. The phase 1 opinion covered the comparator before the probe repair, never this phase.

## 3. Obligations

| Source | Required result | Proof |
|---|---|---|
| §§1–4 2A, D3, #144 behaviors 1–3 and 5 | An independently signed, finite opt-in works in two registered trees, with exact recipient, data, action, budget, client and branch combinations. Show the private owner view. | T1–3, T5 |
| §§1–4 2B, panel precedent and project_identity limits | Refuse expiry, signed replay, foreign or altered state, client drift and loss. Inspect and revoke without the checkout. | T2–3, T5–7 |
| §§1–4 2C, plan r1 F1–F3 and F6 | Amend deliberately without refilling balances. Enforce a second revision witness, conservative recovery and restrictive scope history. | T4–7 |
| auto-workflow-gates §10 and its phases 002 and 003 | No note, file, invocation, permission comparison, option or hand-off confers authority. Missing evidence on resume leaves the workflow local-only. | T2, T4, T8 |
| §§5–9, R1–R6 | Both providers, same source. Installed checks and documentation. No inference about capture, charging or provider limits. | §6 and T8, G |
| Phase 1 open questions | D3 is due now. F2 prompt minimization is due at phase 5. Leave native firing, spending and dispatch checks with their assigned phases. | §7, §9 |

## 4. Standing rules

| Rule | Discharge |
|---|---|
| Owner authority | Only an external owner signature can increase rights. No agent decision is proof. |
| Independent evidence | Keep plan, spec, capture checks and review opinions separate. |
| Bounded effects | Recheck current revision and deny on loss or interruption under the same lock. |
| Private by default | Fixed public labels and errors. Full terms and counters stay in private owner storage. |
| Paired delivery · Every feature ships in both plugins | Check shared paths, real isolated imports and refusal controls under each namespace. |
| A script change comes with a test | Cover every new public operation in §8 and verify the paired probe on wrong answers. |
| The plugins are rebuilt, and released under a new version | Run the bump, build and installed checks, without tagging. |
| A wording change says what prompted it | #144 describes repeated questions and a stale installation. Explain only what is implemented. |
| Shared skills stay general | Host trust, action terms and restrictions carry no defaults specific to this repository. |
| Both agents read the same file | Keep Codex's resolved root and Claude Code's plugin root on the same canonical source. Test both clients. |
| Captures on the site are real output | Give command instructions only. No transcript or capture replacement. |
| The page that describes it is updated too | Update the affected site pages in §6 with the implementation. |

## 5. Goal

A trusted operator can prepare, sign externally, apply, inspect, change and revoke one finite repository grant. The same choice can be checked from two registered worktrees. Every invalid attempt produces zero uses, zero positive state transitions and no checkout write.

## 6. Design

| Capability | Recorded searches in order and decision |
|---|---|
| Authority, clone identity and private recovery | grant permission 86ca91c898084412bceebfda658c7606, signature verify 39988931b32f4a3fa6c52699d1570de3, owner authorization 47c8d152d1694204af643c0009566f36, worktree identity 77179c5c26f24e809c386960d5610a88, trusted installation 8806c488dd684c0397cd71c0695db012, rollback witness f9f57f9381574e76b988e6bb13fbc30b, revocation ledger 8af91a8be6cc4a64860927638480512e. New module 6914d91b4f3141c29dfc1e23c2d2a073. Use milestone.permissions for comparisons later. Adapt the review.rounds witness design. The panel's packet and coders.usage path hash cannot authenticate an owner or replacement checkout. |
| Installed evidence | grant permission (above), plugin parity e6c74d0c62854dd4941ec679a3f872a2. Adapt plugins.parity under ad7cff41fd1e44d595adf6e3a197b698. |

### Public and internal entry points

Add `skills/milestone/process-phase/scripts/milestone_grants.py`. Standard library on POSIX with OpenSSH signature support. No imports of checkout modules, executable settings, or agent-side signing code. Use the released workflow resolver first for workflow use. Trusted administration (including revocation away from a checkout) uses the independently verified installed helper from an owner terminal with absolute Python and `-I -S -B`. No positive path through sync or direct source. The trusted installation and unmodified interpreter are prior conditions. A self-hash cannot authenticate the code performing the check.

Use a small typed service with these operation contracts. Allow private factoring, additional explicit context parameters and equivalent CLI spelling if documented and tested. Freeze the actual names in the findings before review.

```python
class GrantStore:
    def prepare(self, terms: dict, *, recovery: bool = False) -> bytes: ...
    def apply(self, document: bytes, signature: bytes) -> None: ...
    def inspect(self) -> dict: ...
    def revoke(self) -> None: ...
    def restrict(self, milestone: str, choice: str, denied: tuple[str, ...] = ()) -> None: ...
    def check(self, *, repo: Path, client: str, milestone: str, action: str) -> dict: ...
def main(argv=None) -> int: ...
```

Proposed owner CLI `prepare` with private terms on stdin, `apply` with signed document and signature, `inspect`, `revoke` and explicit owner recovery. Refusal is nonzero with a closed safe message. No printing raw exceptions. Prepare and inspect are explicit **private** owner operations. Do not place a grant, identifier, path, key, token or private payload in shared logs or review folders. No debug switch for untrusted state. A check returns verified private terms only for a qualifying context. Every effect must still recheck them. A check is never a credential.

### Verified input and identity

The host configuration is provisioned independently in an owner-private non-repository root derived from the operating system account, outside every Git and checkout directory. No production trust root from cwd, environment, flags or a checkout file. Keep the witness in a separate owner-controlled directory outside the ledger backup. Require pre-provisioned trusted bootstrap state to distinguish first use from lost data. Provide exact setup instructions. Isolate tests by injecting private test locations into trusted test code, never by exposing a trust override on the CLI.

Pin the exact owner principal, allowed-signers file digest, absolute verifier and Git binaries, expected clone and trusted trees, and installed provider roots and payload digests externally. Include interpreter and sensitive helper identities or name the independently authenticated runtime prerequisite. Check the real installed manifest and executable bytes before loading any helper or reading repository requests. Refuse a changed digest, symlink, unsafe permissions, unexpected owner, private hardlink, overlapping roots or untrusted path. No automatic cache discovery. Sanitize Git configuration, executable location and environment. Use read-only Git identity checks. Require canonical path, device and inode of the common directory, worktree root and administrative directory, exact reciprocal links and registered membership. Pair a tree with each allowed full topic ref. Require a currently attached exact pair at use. Never trust root commit or remote alone. A future ref may be approved explicitly on an existing tree. A new tree needs a verified addition. Refuse ambiguous provider, client, local authority and policy conflicts. A stricter policy always wins.

### Signed data

Canonical UTF-8 JSON, sorted compact keys, no duplicate fields, floats, booleans as integers, unsupported versions, oversize or unknown shapes. A document is bounded to 1 MiB, with finite named terms, bounded lists and counters. Validate the entire document before acting. Require exact canonical bytes. A version 1 document has these logical fields, including the full terms and identity values in the signed envelope or their pinned host binding.

```text
version = 1, fresh challenge = 32 random bytes encoded as lowercase hex
prior revision, lineage, generation, operation (initial/amend/recover)
clone = {common path, device, inode}
client = codex | claude, provider = dvtm | dvtp, installation digest
worktrees = [{root identity, admin identity, refs: [refs/heads/...]}]
finite expires UTC (seconds, invalid at equality)
actions = exact nonempty subset of capture, setup, controller, review, commit
capture = source, data
setup = source, data, commands
controller = source, data, commands, budget
review = reviewer, data, budget
commit = branch, commit_scope
source = producer kind and verified identity
data = read and send boundary, private paths, retention terms
commands = exact approved executable identities and argument limits
reviewer = route, recipient, model, effort, subjects
commit_scope = operation commit and repository-relative path limits
budget = per-milestone and cumulative calls and incremental money in integer micro-USD
```

Keep each grant coherent. The format may group duplicate fields or use explicit pinned identifiers for exact privately displayed terms. No wildcard authority. Plan for a shared cumulative lineage across reviewer and controller launches, with milestone counters stable across tree changes. Cap the alternatives per action at 128. Do not infer cost or authorize a command here.

The owner signs the entire prepared canonical message externally with `ssh-keygen -Y sign -n dev-tools-milestone-grant`. Keep that key and any signing agent outside the workflow account. Use the pinned absolute verifier with `-Y verify -I PRINCIPAL -f ALLOWED_SIGNERS -n dev-tools-milestone-grant -s SIGNATURE` on exact bytes from stdin (see the [OpenSSH manual](https://man.openbsd.org/ssh-keygen.1)). Require exit 0. Pin the pending challenge, intended action, digest, revision and expiry to the current state. Consume it once. Recheck proof, context, expiry and restrictions at use. No action from a prepared or replayed proposal.

### Private state and recovery

Use one cross-process exclusive lock, atomic durable replacement with file and directory synchronization, and a revision plus digest in the second protected root. Never follow links or expose temporary payloads. A mismatch, ambiguous write or missing anchor blocks reuse. Verify the whole state including schema before trusting any counters or denials. Immutable owner-signed terms and a separately updated private ledger share a lineage. Record cumulative and milestone counters, pending or uncertain operations and restrictions. A new valid signature never silently resets consumption, revocation or decisions. Recovery must be independently signed and preserve the conservative maximum liability. Without sufficient evidence refuse recovery or exhaust all possibly consumed allowances and withhold any lost permissions. Joint privileged rollback of both stores, arbitrary same-account code and privileged clock rollback are outside the guarantee. After known joint rollback disable reuse and require new independent confirmation.

Keep a restrictive marker per clone and stable milestone across trees, including one-time, local-only, denied actions and repository opt-out. Only an explicit owner change may relax one. Store no positive one-time evidence. Preserve later denials against outstanding challenges. Distinguish a fresh delegated start from a resume, and never reinterpret missing/corrupt state as a fresh scope. An opt-out does not bar a separate one-time owner choice. Revocation does not depend on live Git, checkout availability or an active grant. Inspection reports private terms, active or inactive status, expiry, balances and restrictions.

### Delivery

Add the new module to both stable and canonical installed names and both namespaces. Register a semantic refusal probe and independent expected results under the milestone feature. Exercise missing owner proof on a disposable setup and detect a permissive mutant on both sides. Update plugin inventory, runner additions, expected counts (180 paths, 46 probes if two added), pins, consumers and component graph, with 168 original paths and both empty transitional maps intact. Preserve parity, sync and workflow restrictions. Update docs/milestone.html with both client and plugin paths, trust preparation, signing, inspect, revoke, recovery, usage limits and the current lack of dispatch. No invented output or enroll-on-install flow.

## 7. Decisions

Delegated approval (auto=true), December 13, 2026, for all §3 rows and D3. Require external OpenSSH proof and two private roots. A simpler project-file marker cannot protect against a clone or a replay. Use a restricted POSIX implementation and fail closed elsewhere. Prefer explicit recovery over silent recreation. An unreachable verifier disables reuse and leaves one-time rules intact. The implementability check found absolute Git and ssh-keygen, detached signature support and linked Git worktrees. Controlled fixture roots avoid touching any account pins. No claim of native firing, actual billing or universal trust.

## 8. Tests and selection

T1–T8 correspond in order to the [stories](phase-2-corpus.md) and [answer key](phase-2-answers.md). Land executable controls red before the module. Exercise real signature verification, challenge consumption, two linked trees, the full admin CLI, private file safety, corruption, wrong installation and actual rollback in tests/test_milestone_grants.py. Include error and output canaries. Demonstrate installed refusal and a mutation with tests/test_plugin_parity.py. All denials are asserted inside the selected tests.

- Run once per payload change with `uv run --no-project --python 3.11 python devtools/release_plugins.py bump`. Regenerate the index with `uv run --no-project --python 3.11 python plugins/dvtm/skills/components/scripts/components_index.py write`. Never edit generated copies.
- Run the selected focused commands below from the worktree. Require exit 0 for all positive gates and assert each refusal in the tests. Record the red selections before implementation. Use only isolated fixtures and the default project exclusions.
- Recheck every changed script, package, expectation, pin and affected consumer after repairs. If a release or parity caller changes, rerun the affected behavioral controls. No credit across changed inputs. The wider historical replay remains outside the phase. Full CI runs on the numbered close reaching main. See the ruling for admission and base-specific checks.
- Run `uv run --no-project --python 3.11 python devtools/build_plugins.py --check` and repeat with `--parity-base "$(git merge-base origin/main HEAD)"`. Run `bash devtools/ci_local.sh parity` and `uv run --no-project --python 3.11 python plugins/dvtm/skills/components/scripts/components_index.py --check --strict`. Record `uv run --no-project --python 3.11 python devtools/release_plugins.py status` separately. Expect exit 1 for a ready release candidate. No tag.
- Keep readiness and reach start. Require reach phase, strict changed components, staged and range checks, and pending and final coder checks. Resolve missing investigations against the corresponding base bytes and retain the reports. Record any gap. An observed entry and completed check are mandatory on each implementation turn.

```sh
uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_milestone_grants.py tests/test_milestone_permissions.py -q
uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_usage_accounting.py tests/test_workflow_routing_setup.py -q
uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_plugin_parity.py tests/test_release_plugins.py tests/test_ci_local.py -k 'milestone or inventory or independent_cases or offline_parity or parity_behavior or parity_job or parity_wiring or parity_selection or migration' -q
uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_own_index.py tests/test_toolchain.py::test_shipped_entry_inventory_smoke tests/test_plugins.py tests/test_sync.py -q
```

The first command selects both grant and comparison semantics. The second covers affected Git identity and routing claims. The third covers installed controls, selection, migration, release and CI pin consumers. The fourth covers the graph, script inventory, delivery and sync. The independent runner exercises the unchanged client matrix. No paid route, live grant, native client change or broad historical replay is selected.

## 9. Out of scope

Hook repair, actual review and controller dispatch, debit transactions, commit execution, final prompt minimization and end-to-end orchestration belong to later phases. A signature alone does not approve any of them in this run.

## 10. Size

Estimate 650–1,200 lines of grant logic, 350–700 lines of tests, 25–70 probe lines and 35–100 lines of owner guidance, plus generated outputs, callers and graph updates. Prefer one cohesive external trust boundary. Reassess factoring at review.

## 11. Approval instrument

Corpus-first. Adopt the eight independently narrated groups and answer key at the delegated ruling. The spec fixes the safety properties and the externally testable operations. No optional spec round. A change to the expected outcomes returns to the owner.

## Implementation findings · December 13, 2026

The preceding sections remain the approval input at 9afc27d1. Adopt the following implementation details under the existing auto delegation. All eight answer groups still apply.

- The helper lives in milestone_grants.py. GrantStore uses the six operations in §6, with an optional restore argument on prepare. Use the account database and two private roots, one clone per account, one active provider and client binding. A switch requires independent operator action. Phase 3 must distinguish verified equivalent relocation from a changed installation. Phase 5 must prove no transfer can reset the accounting lineage.
- Supported authority uses an independent Ed25519 signer and absolute verifier, isolated interpreter, explicit saved plugin delivery and provider, and registered Git worktrees. The bootstrap example and signed proposal formats are in docs/milestone.html. Prepare reads canonical terms, apply reads document and signature strings. Command refusal exits 2 with a fixed message. Check and restrict are internal operations only.
- A missing witness or ledger blocks use. An interrupted publication needs matching independent intent. Signed recovery keeps uncertain budgets exhausted. If there is no trustworthy pair or corroborating evidence, withhold reuse. A normal one-time choice remains outside the helper.
- The new module inherited private mode in the driver shell. The paired inventory caught it. The driver corrected the source to 0644 and regenerated both entry paths. All four Git blobs and the source are identical. The helper now covers both additional executable paths and 46 paired observations in total.
- Reject the five suggested overlaps. The hand-off ignored inventory does not verify release evidence. The coder pool configuration locator cannot validate Git configuration. The live test and report checkers cannot validate worktree identity or maintain denial history. The component fact reader cannot lock a grant transaction.
- Phase 4 must distinguish a proven zero incremental cost from an unknown price and still enforce call limits. This phase supplies no accounting or dispatch path.
