**SHA check:** all four files match the brief. HEAD is `ccfb31defb19b6ab5235ca8f0015d1d237e599e0`. I edited nothing. The only things I ran were `git show`/`git diff`/`grep`/`shasum`, and Python in memory: I compiled every source, ran the decode cases, and parsed the JSON block below.

## Replacement sealed holdback

```json
{
  "sources": [
    {
      "id": "hb-decode-reraise",
      "source": "import json\ndef read(text):\n    try:\n        return json.loads(text)\n    except json.JSONDecodeError:\n        raise\ndef entry(text):\n    try:\n        return read(text)\n    except KeyError:\n        return None\n"
    },
    {
      "id": "hb-decode-convert",
      "source": "from json import loads as parse_json, JSONDecodeError as BadJson\ndef load(text):\n    return parse_json(text)\ndef entry(text):\n    try:\n        return load(text)\n    except BadJson as error:\n        raise RuntimeError(\"invalid settings\") from error\n"
    },
    {
      "id": "hb-temporary-swallowed",
      "source": "import os\nfrom tempfile import NamedTemporaryFile as scratch\ndef publish(text, path):\n    with scratch(\"w\", delete=False) as handle:\n        handle.write(text)\n        staged = handle.name\n    try:\n        os.replace(staged, path)\n    except OSError:\n        return False\n    return True\ndef entry(text, path):\n    return publish(text, path)\n"
    },
    {
      "id": "hb-temporary-transfer",
      "source": "import json\nimport os\nimport tempfile\ndef stage(folder):\n    with tempfile.NamedTemporaryFile(dir=folder, delete=False) as handle:\n        return handle.name\ndef entry(data, folder, path):\n    staged = stage(folder)\n    try:\n        with open(staged, \"w\") as out:\n            json.dump(data, out)\n        os.replace(staged, path)\n    except BaseException:\n        os.unlink(staged)\n        raise\n"
    }
  ],
  "answers": {
    "hb-decode-reraise": {
      "rule": "escaping-json-decode",
      "expected": "finding",
      "why": "The helper's handler matches JSONDecodeError but its body is a bare raise, so the error leaves read(). The caller's except KeyError does not match it. Path: entry -> read -> json.loads. Ran in memory: entry('{bad') raises JSONDecodeError. This tests that a matching handler whose body re-raises is not treated as handling the error."
    },
    "hb-decode-convert": {
      "rule": "escaping-json-decode",
      "expected": "clear",
      "why": "Both names come in through from-import aliases (loads as parse_json, JSONDecodeError as BadJson), with one local helper. The entry's lexical handler catches the error and raises RuntimeError from it, so no JSONDecodeError escapes; it survives only as __cause__. This is the same shape as the Phase 1 read_receipt repair. Ran in memory: raises RuntimeError whose cause is JSONDecodeError. A TypeError from non-str input is out of scope (JSON syntax only)."
    },
    "hb-temporary-swallowed": {
      "rule": "temporary-publication-leak",
      "expected": "finding",
      "why": "This is a failed publication through a module alias (NamedTemporaryFile as scratch), a name alias (staged = handle.name) and one helper. When os.replace raises OSError (for example, the destination is a directory), the handler returns False and never removes staged, so the file survives. No exception escapes, so a checker that reports a leak only when an exception escapes will miss this case. The baseline reach_gate:main has the same shape (its outer except at reach_gate.py:233 catches OSError and TypeError at 0dd174e)."
    },
    "hb-temporary-transfer": {
      "rule": "temporary-publication-leak",
      "expected": "clear",
      "why": "stage() hands ownership of the delete=False name to its named caller by an explicit return, before any write. The caller does the whole publication (open, json.dump, os.replace) inside try/except BaseException, which unlinks the name and re-raises. On success the name has been replaced away. Every failure after ownership passes is cleaned. This is the same pattern as write_atomic in devtools/sync.py:274-283. No unknown callback receives the name, so unresolved is wrong."
    }
  }
}
```

## 1. Findings on the tuning corpus

**F1: no tuning finding covers a failed publication whose exception is caught by an enclosing handler (`tuning.json:22-29`, `temporary-direct` and `temporary-helper`).**
- **What's wrong:** In both tuning findings, the exception from `json.dump`/`os.replace` escapes the entry.
- **What the baseline history control does differently:** In `reach_gate:main` at `0dd174e`, the leaking block (lines 220-222) sits inside `try:` (line 211), whose `except (ValueError,KeyError,OSError,TypeError,AttributeError)` (line 233) catches every failure there. The file still leaks, but no exception escapes.
- **What someone would see:** A checker that reports a leak only when "the exception escapes the entry while the name is live" gets all 10 tuning cases right. It would still report the baseline `reach_gate:main` as clear and miss the historical positive.
- **Class:** completeness. Tuning does not pin the distinction between the two rules: one is about an exception escaping, the other about a file surviving.
- **How to reproduce:** By reading. Compare `git show 0dd174e:skills/commit-checks/scripts/reach_gate.py` lines 211-233 with the two tuning sources.

**F2: every tuning handler ends in `return None` (`tuning.json:12` and `:16`). No case has a handler body that re-raises or converts the error. No case returns the temporary name to transfer ownership.**
- **What depends on handler bodies:** The repaired `sync:cmd_check` control turns on a converting handler (`devtools/sync.py:213-214`, `raise SyncError(...) from error`).
- **What the spec asks for:** Spec lines 36 and 38 name "an explicit return of the name" and "a resource intentionally transferring ownership to a named caller" as modelled behaviour and controls.
- **What someone would see:**
  - A checker that treats any handler whose body raises as "still escaping" passes tuning, then fails the repaired `sync:cmd_check` control on the receipt path.
  - A checker that treats a returned name as unresolved or as a leak also passes tuning.
  - Neither behaviour is fixed before the holdback is graded.
- **Class:** completeness.
- **How to reproduce:** By reading `tuning.json` and `phase-2-spec.md:36,38`.

**F3: the repaired history rows are not mechanically gradable (`README.md:9-10`).**
- **The `sync:cmd_check` repair row** says the receipt path "is handled", and that journal paths "may still produce findings".
  - A journal path does exist on the repaired code: `cmd_check:610` → `pending:770` → `plan:240` → `read_json:206`. The only handler on it is `except SyncError` (`:608`).
  - That path and the receipt path end at the same `json.loads` site (`sync.py:206`).
  - A finding carries one `path`, so the row should state its pass condition. A suggested condition:
    - at least one `escaping-json-decode` finding at `sync.py:206` whose path goes through `plan:240`;
    - no finding whose path contains `cmd_check:580` or `read_receipt:212`.
- **The `reach_gate` repair row** says "Recognize guarded cleanup". It should say whether that means `clear` (no finding and no unresolved row for the rule) or only "no finding". Spec line 21 says an unresolved edge cannot support a clean result.
- **What someone would see:** A checker that collapses findings by site and happens to report the receipt path, or that reports `reach_gate` as unresolved, cannot be marked wrong from the README as written.
- **Class:** hardening.
- **How to reproduce:** By reading. Run `grep -n "read_json\|read_receipt\|except SyncError" devtools/sync.py` and `sed -n 759,776p devtools/sync.py`.

## 2. What I checked and found true

- **Counts:** 4 finding, 4 clear and 2 unresolved, split across both families. This matches spec line 50.
- **The 10 tuning labels are correct under the README's bounds:**
  - **Decode, run in memory:** `decode-direct` and `decode-helper` raise `JSONDecodeError`. `decode-catch` and `decode-helper-catch` return `None` (`JSONDecodeError` is a subclass of `ValueError`).
  - **Temporary, by reading:**
    - `temporary-direct` and `temporary-helper` leak on a `json.dump`/`os.replace` failure.
    - `temporary-managed` is clear because `unlink(missing_ok=True)` is harmless after a successful replace.
    - `temporary-finally` is clear. It now uses the sentinel pattern of the actual repair (`reach_gate.py:220-229`), so r1-F2 is fixed.
  - **Unresolved:** `decode-dynamic` (an unknown callback) and `temporary-dynamic` (the name is passed to an unknown publisher) are correctly unresolved. This fixes r1-F1.
- **All 10 sources compile** as standalone `app.py` files with an `entry` function.
- **Historical pins:**
  - The repair diff `0dd174e..ccfb31d` touches exactly `read_receipt`/`cmd_check` in `sync.py` and the temporary block in `reach_gate.py`.
  - The baseline `cmd_check` reads the receipt through `read_json` directly.
  - The repaired `reach_gate:main` has a single `NamedTemporaryFile`, and its name reaches only `Path`, `os.replace` and `unlink`.
- **Exception scope:** the README now limits the JSON rule to `JSONDecodeError` and leaves `UnicodeDecodeError` to Phase 1. This fixes r1-F4.
- **Holdback constructs:** Extraction resolves `asname` imports (`skills/components/scripts/python_reach.py:148-155`, `components_index.py:866-872`), so the import aliases used in the holdback are supported constructs.

## 3. What I could not check

- **Temporary-file cases, run for real:** I did not run any of them, tuning or holdback. Doing so creates files, and this session is read-only. Those labels rest on documented `os.replace`/`unlink` semantics.
- **The checker's output shape:** the checker does not exist yet.
- **`ruff-tuning.json`:** it exists in the corpus folder but is not named in the brief, so I did not review it beyond noticing that it lists no diagnostics.
- **The holdback's `why` key:** I added it beyond `rule`/`expected` to carry the case discussion. Drop it if your answer schema is strict.

VERDICT: CHANGES_REQUESTED
