````markdown
# Component ontology: developer walkthrough

> **Status: proposed feature.** Everything here was observed on synthetic public fixtures only. It has not been published live, measured at production scale, or rehearsed with adopters.

The component ontology adds a reviewed, source-backed answer to the question "who owns this responsibility, and where does it live?" It sits alongside the existing free-text search and does not replace it.

| You want to | Use |
| --- | --- |
| Explore by keyword | `components_index.py search "words"` |
| Get the reviewed ruling for a known responsibility | `components_index.py search --ontology snapshot.json <exact-responsibility-id>` |

Ontology lookup is by exact responsibility ID. There is no relevance ranking, so use free-text search when you do not know the ID.

## Lifecycle at a glance

1. The repository owner writes a policy.
2. You admit a phase with `ontology_admission.py`.
3. You look up responsibilities against a snapshot.
4. You record a receipt for the consultation.
5. You run maintenance checks as the code changes.

## 1. Set the repository owner policy

The policy does two things:

- It classifies every tracked path as **source** or **exclusion**.
- It selects the **authorized reviewer identities**.

Verification is bound to the Git view, the code, and the delivery identity. A review that is valid for one view does not carry over to another.

Two rules to know before you start:

- A regular source file with no scope disposition keeps admission **pending**. Classify every tracked path.
- Admission with zero source files is allowed only when the census is explicitly marked complete.

## 2. Admit a phase

Run from the repository root:

```sh
ontology_admission.py --root . start --kind phase --target 01
```

### First error: invalid review signature (exit 3)

If the review signature is invalid, the command:

- exits with code `3`,
- reports status `pending`,
- creates no phase artifacts.

Nothing needs to be cleaned up. The request is saved and waits for repair.

### Recovery

1. Repair the selected policy and review inputs so that the review is signed by an authorized reviewer identity.
2. Commit them:

   ```sh
   git add <policy-file> <review-inputs>
   git commit
   ```

3. Resume with the same `--kind` and `--target`:

   ```sh
   ontology_admission.py --root . resume --kind phase --target 01
   ```

On success the response is `admitted`.

### Repeats, status and cancel

- **Repeats are safe.** Repeated and concurrent requests reuse the same start ID instead of creating a new admission.
- **`status`** reports the saved request.
- **`cancel`** retires a pending request.

## 3. Look up a responsibility

On a clean view with a current snapshot:

```sh
components_index.py search --ontology snapshot.json <exact-responsibility-id>
```

The result names:

- the reviewed **ownership or delegation**,
- the **locators** (where the responsibility lives in the source),
- the **ruling**.

## 4. Record the consultation

Add `--record` to bind the resulting receipt to the snapshot:

```sh
components_index.py search --ontology snapshot.json <exact-responsibility-id> --record
```

Keep the receipt. Maintenance checks take it as input.

## 5. Maintain locators as code changes

The maintenance command takes a preceding snapshot and a consultation receipt, and checks them against view-specific Git inputs. The command name and the way the snapshot and receipt are passed are shown as placeholders.

Check staged changes:

```sh
<maintenance-command> <preceding-snapshot> <consultation-receipt> --staged --check-only
```

Check a commit range:

```sh
<maintenance-command> <preceding-snapshot> <consultation-receipt> --range-base BASE --check-only
```

What to expect:

| Change | Result | What to do |
| --- | --- | --- |
| Code-only rename | Locator is invalidated; maintenance exits `2` | Resolve as one of the two rows below |
| Byte-identical Git rename | Locator can be updated under the same ruling | No new review needed |
| Meaning change | Not accepted under the existing ruling | Supply independently reviewed, exact mapping bytes |

Only a genuinely byte-identical rename keeps its ruling. Anything that changes content is treated as a possible meaning change and needs review.

## Exit codes seen in this walkthrough

| Code | Command | Meaning |
| --- | --- | --- |
| `2` | maintenance | A locator was invalidated |
| `3` | `ontology_admission.py start` | Invalid review signature; request is pending |

## What has been verified

- **One-module Python repository (synthetic fixture):** an invalid signature was refused, a signed repair was admitted, and five repeated requests reused the same receipt.
- **Synced fixture with manually reviewed Rust:** exercised separately.

No other languages, repository shapes or scales have been observed.
````

Gaps for the documentation author to fill before this goes on a site:

- **Maintenance command:** the brief gives its flags (`--staged --check-only`, `--range-base BASE --check-only`) but not its name or how the snapshot and receipt are passed, so those are placeholders.
- **`status` and `cancel`:** the brief does not give their arguments, so I described them in prose without command lines.
- **`resume`:** I wrote it as `ontology_admission.py --root . resume --kind phase --target 01`, mirroring `start`; confirm that is the exact form.
- **Receipt link:** I assumed the receipt from `--record` is the consultation receipt that maintenance takes.
- **Snapshot origin:** the brief does not say which step produces `snapshot.json`, so step 3 only says "a current snapshot".
- **Success exit codes:** none were stated, so the table lists only `2` and `3`.
