**SHA-256 check:** all 21 files match the brief. `git write-tree` on the index gives `d6a9368abfed8b915b332a05c1b46943d6cf2d2b`, so I reviewed the pinned tree. Line numbers below are in `skills/components/scripts/python_reach.py`. The `dvtm` and `dvtp` copies are byte-identical to it.

All probes ran in memory: I imported `python_reach` under Python 3.13 and replaced `sources()` with a dict holding one file, `app.py`, with entry `app:entry`. Nothing was written to the repository.

## Findings

**F1 — json.loads inside a comprehension comes back clear.** Lines 1186–1193, in `safety_report`.
- **What is wrong:** Extraction records a call inside a comprehension as `"call depends on comprehension iteration"` (line 733). `safety_report` only acts on `"external call …"`, `"unresolved call"` and `"decorated or deferred callable"`, so it drops this call with no finding and no unresolved row.
- **Input:** `import json\ndef entry(lines):\n    return [json.loads(line) for line in lines]\n`
- **Returned:** `{"findings": [], "unresolved": []}`.
- **Should return:** a finding, or at least an unresolved row. `entry(["{bad"])` raises JSONDecodeError.
- **Consequence:** a clean result from an edge the checker did not model. The spec forbids this: "An unresolved edge cannot support a clean result."
- The same applies to any other gap reason the loop does not list.

**F2 — passing the temporary name to a resolved local helper comes back clear.** `temporary_effect`, lines 1118–1146.
- **What is wrong:** it only looks at external calls in the function that acquires the file. A resolved helper call is an edge, not an external call, so it is never checked. The helper itself has no `NamedTemporaryFile`, so nothing is reported there either.
- **Input:** `import os, tempfile\ndef publish(src, dst):\n    os.replace(src, dst)\ndef entry(text, path):\n    with tempfile.NamedTemporaryFile('w', delete=False) as handle:\n        handle.write(text)\n    publish(handle.name, path)\n`
- **Returned:** no `temporary-publication-leak` finding and no unresolved row for that rule.
- **Should return:** a finding, or an unresolved ownership transfer. The spec says "Keep … unknown ownership transfers unresolved."
- **Consequence:** a false clear on the commonest refactor of the historical defect.

**F3 — an unrecognised publisher comes back clear.** Lines 1129–1135.
- **What is wrong:** only `os:replace` counts as publishing. Any other external publisher of the temporary name is ignored, and then `if not replacements: return None, None` reports clear.
- **Inputs and results:**
  - `os.rename(handle.name, path)` → clear for the temporary rule.
  - `Path(handle.name).replace(path)` → clear for the temporary rule. The receiver is a `Path(...)` call, and the "unresolved publisher" check only looks at a call's arguments.
- **Should return:** a finding or unresolved. If the rename fails, the file survives.
- **Consequence:** a false clear.

**F4 — an annotated alias of the temporary name is lost.** `temporary_aliases`, line 1071.
- **What is wrong:** it only follows `ast.Assign`.
- **Input:** `staged: str = handle.name` inside the `with`, then `os.replace(staged, path)` with no cleanup.
- **Returned:** `{"findings": [], "unresolved": []}`.
- **Should return:** the same finding as `staged = handle.name`.
- **Consequence:** a false clear. This is a matcher fitted to its fixtures.

**F5 — a cleanup handler that can never run is counted as cleanup.** `temporary_protected`, lines 1106–1116.
- **What is wrong:** when an inner handler matches and does no cleanup, the code does `break` and then goes on to the outer try blocks. An outer `except` that unlinks the name is then accepted as cleanup. But the inner handler swallowed the exception, so the outer handler never runs. The outer block should be accepted only through its `finally`, or only when the inner handler re-raises.
- **Input:** an inner `try: os.replace(handle.name, path) / except OSError: return False`, nested inside an outer `try: … / except Exception: os.unlink(handle.name); raise`.
- **Returned:** clear for the temporary rule.
- **Should return:** a finding. When the replace fails, the file survives and `False` is returned.
- **Consequence:** a false clear.

**F6 — two legal spellings of the JSONDecodeError handler are not recognised, so a correct program gets a finding.** `safety_name` and `decode_handled`, lines 1022 and 1040.
- **What is wrong:** the handler-type set is the literal strings `{"json:JSONDecodeError", "ValueError", "Exception", "BaseException"}`.
- **Inputs and results:**
  - `except json.decoder.JSONDecodeError:` → finding at `app.py:4:15-4:30`.
  - `from json.decoder import JSONDecodeError` → finding at `app.py:5:15-5:30`.
- **Should return:** clear in both cases.
- **Consequence:** a false finding. Because the report is advisory, this costs precision only.

**F7 — `builtin_exception_constructor` was added to make one holdback case pass, after that case had been graded.** Line 1149, used at lines 1191–1192.
- **What happened:** `evaluation.json` records `checker_tree 7f56f77…`, where `hb-decode-convert` was expected clear and observed unresolved. `git diff 7f56f77 d6a9368` shows the only change to the checker is this new allowlist for builtin exception constructors. With it, the pinned tree grades the case clear.
  - Spec D3 says a held-back case is graded after the implementation is pinned, and a miss is recorded with whether it needs a scope amendment.
  - Here the held-back case was used to tune the checker instead. I found no record of an amendment, `evaluation.json` still names the old tree, and no test covers the new function.
- **The underlying problem is still there:** every builtin call or method call outside a matching handler is reported as a `"<dynamic>"` decode-unresolved row.
  - **Input:** `try: return json.loads(raw)` / `except json.JSONDecodeError as error: print(error); return None`
  - **Returned:** unresolved at `app.py:6:8-6:20`.
  - **Should return:** clear.
  - The tuning results show the same noise. `temporary-managed`, `temporary-finally` and `hb-temporary-swallowed` each carry a decode-unresolved row for `unlink`, `write` or other method calls.
- **Consequence:**
  - The holdback no longer measures how well the checker generalises.
  - Ordinary code can almost never get a clear result for the decode rule.

**F8 (process / completeness) — the evaluation record is stale and the new behaviour is untested.**
- **What is wrong:** `evaluation.json` pins `7f56f77`, not `d6a9368`. No test exercises the paths in F1–F6 or the allowlist. The committed tests cover the 10 tuning cases, the 4 discarded r1 holdback variants, the unknown-entry case, both plugin layouts and the two historical revisions.
- **Consequence:** the recorded evaluation does not describe the code under review.

## What I checked and found true

- The diff to `report()` returns early only when `mode == "safety"`, and `safety` was added to the argparse choices. The forward, reverse and candidates paths are unchanged. The three copies of `python_reach.py` are identical, as are the three copies of `components_index.py`.
- `uv run --no-project --python 3.13 --with pytest python -m pytest tests/test_reachability.py -q -k python_safety` gave **15 passed**: 10 tuning cases, 4 r1 variants and the refusal case.
- The pinned tree grades the 4 sealed holdback cases correctly: finding, clear, finding, clear.
- A handler that re-raises is correctly treated as not handling the error (`hb-decode-reraise`).
- `try`/`else` and `finally` bodies are correctly not treated as protected.
- A from-import and an alias of `NamedTemporaryFile` resolve correctly.
- A `delete` argument that is not a constant is reported as unresolved.
- Passing the name to a dynamic publisher is reported as unresolved.
- `staged = str(handle.name)` comes back as unresolved, not a false clear.
- `if json.loads(raw):` still produces a finding, so the gap I suspected might be overwritten is not.
- **Matchers tried (standing check):**

  | Matcher | Input tried | Result |
  |---|---|---|
  | `decode_handled` type set | `json.decoder.JSONDecodeError` handler; `from json.decoder import JSONDecodeError` | F6 |
  | `temporary_aliases` | `AnnAssign`; `str(...)` wrapper | F4; `str(...)` is unresolved, which is fine |
  | `temporary_effect` publisher list | `os.rename`; `Path.replace` | F3 |
  | `temporary_cleanup` | not a breaking input on its own; it accepts only top-level `os.unlink`/`os.remove`/`.unlink()` and `if X is not None` | style only |
  | `builtin_exception_constructor` | handler calling `print(error)` | F7 |

## What I could not check

- **The forward, reverse and candidates tests:** GND is not installed here. `test_callback_depends_on_receiver` exited 2 with `No module named 'gnd'`. My statement that those modes are unchanged comes from reading the code, not from a run.
- **The historical-revision tests ran without GND.** They are part of the passing selection above.
- **The site page:** I did not render it.

## Independent holdback (sealed)

```json
{"sources":[{"id":"hb2-decode-else-clause","source":"import json\ndef parse(text):\n    try:\n        cleaned = text.strip()\n    except ValueError:\n        return None\n    else:\n        return json.loads(cleaned)\ndef entry(text):\n    return parse(text)\n"},{"id":"hb2-decode-through-finally","source":"import json\ndef decode(blob):\n    return json.loads(blob)\ndef tracked(blob):\n    depth = 1\n    try:\n        return decode(blob)\n    finally:\n        depth = 0\ndef entry(blob):\n    try:\n        return tracked(blob)\n    except ValueError:\n        return None\n"},{"id":"hb2-temporary-unguarded-dump","source":"import json\nimport os\nimport tempfile\ndef save(data, target):\n    with tempfile.NamedTemporaryFile(mode=\"w\", suffix=\".json\", delete=False) as fh:\n        json.dump(data, fh)\n    try:\n        os.replace(fh.name, target)\n    except BaseException:\n        os.unlink(fh.name)\n        raise\ndef entry(data, target):\n    save(data, target)\n"},{"id":"hb2-temporary-handler-remove","source":"import os\nfrom tempfile import NamedTemporaryFile\ndef publish(text, target, folder):\n    staging = None\n    try:\n        with NamedTemporaryFile(\"w\", dir=folder, delete=False) as stream:\n            staging = stream.name\n            stream.write(text)\n        os.replace(staging, target)\n    except BaseException:\n        if staging is not None:\n            os.remove(staging)\n        raise\ndef entry(text, target, folder):\n    publish(text, target, folder)\n"}],"answers":{"hb2-decode-else-clause":{"rule":"escaping-json-decode","expected":"finding","why":"json.loads sits in the try's else clause, which the ValueError handler does not cover. Ran in memory: entry('{bad') raises JSONDecodeError."},"hb2-decode-through-finally":{"rule":"escaping-json-decode","expected":"clear","why":"The error passes through a helper's try/finally that has no handler, then is caught by the entry's except ValueError. Ran in memory: entry('{bad') returns None."},"hb2-temporary-unguarded-dump":{"rule":"temporary-publication-leak","expected":"finding","why":"os.replace is guarded by an unlink-and-reraise handler, but json.dump into the delete=False handle is not. Ran in a temp dir: entry({'x': object()}, path) raises TypeError and the .json temp file remains."},"hb2-temporary-handler-remove":{"rule":"temporary-publication-leak","expected":"clear","why":"The acquisition, write and replace all sit inside a try whose except BaseException removes the aliased name when it is set, then re-raises. Ran in a temp dir: replace onto a directory (IsADirectoryError), a write failure (TypeError) and a success each leave nothing behind."}}}
```

VERDICT: CHANGES_REQUESTED
