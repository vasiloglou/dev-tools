# Scope of the phase 2 repair review

The [first round](../reviews/phase-2-r1/FINDINGS.md) on 816fb60b found an empty frozen contract and an overly literal version check. Its packet included shared implementation, tests, pins, templates and documentation. The end of the generated copies was omitted. The focused diff includes every edited reader and both copies in both plugins. The executable parity and generated-file checks cover all installations. The owner limited this round to the repair.

The expected contract is the project’s flat frontmatter and pipe-table syntax. Historical phases without an MVP binding keep the old parser. In a current phase, every required test in TESTS must be readable and covered. Rejection before freezing prevents a later deletion. The grader for the prototype is an explicitly executed locked pytest case. A guard may remain green without a task.

## Reader context

The following definitions from the shared phase_tool.py clarify unchanged calls around the repair.

```python
def split_frontmatter(text: str):
    """Return (frontmatter lines, body) or (None, text) when there is no frontmatter."""
    if not text.startswith("---\n"):
        return None, text
    end = text.find("\n---", 3)
    if end < 0:
        return None, text
    block = text[4:end]
    body = text[end + 4:]
    return block.splitlines(), body

def parse_frontmatter(text: str) -> dict:
    lines, _ = split_frontmatter(text)
    result = {}
    for line in lines or []:
        if not line.strip() or line.startswith((" ", "\t", "#")) or ":" not in line:
            continue
        key, _, value = line.partition(":")
        result[key.strip()] = value.strip().strip('"').strip("'")
    return result

def dedup_require(test, message):
    if not test:
        raise ValueError(message)

def scalar(text: str) -> str:
    """One YAML-ish value: the text inside its quotes, or the text before a trailing comment."""
    text = text.strip()
    if text[:1] in ("'", '"'):
        end = text.find(text[0], 1)
        return text[1:end] if end > 0 else text[1:]
    return re.sub(r"\s+#.*$", "", text).strip()

def test_path(folder: str, name: str) -> str:
    """A test id with its folder: one written as a bare file name is in the phase's test_dir."""
    name = name[2:] if name.startswith("./") else name
    return folder + "/" + name if folder and "/" not in name.split("::")[0] else name

def prototype_lock(pl, nn, contract):
    """Keep the test lock fixed from tests_approved through integration and replay."""
    pdir = pl.phase_dir(nn)
    dedup_require(pdir, "missing phase folder for prototype test lock")
    lock = pdir / f"{nn}-TESTLOCK.json"
    dedup_require(lock.is_file() and dedup_digest(lock.read_bytes()) == contract.get("lock_sha256"),
                  "missing or changed prototype test lock")
    errors = check_testlock(pl, nn)
    dedup_require(not errors, "prototype test lock: " + ", ".join(i["message"] for i in errors))
    return json.loads(lock.read_bytes())["files"]

def markdown_tables(text: str) -> list:
    """Return pipe tables as lists of (line number, cells), excluding separators."""
    tables, current = [], []
    for lineno, line in enumerate(text.splitlines(), 1):
        if line.strip().startswith("|"):
            cells = [c.strip() for c in line.strip().strip("|").split("|")]
            current.append((lineno, cells))
        elif current:
            tables.append(current)
            current = []
    if current:
        tables.append(current)
    return [table[:1] + table[2:] for table in tables
            if len(table) >= 2 and len(table[0][1]) == len(table[1][1])
            and all(re.fullmatch(r":?-+:?", c) for c in table[1][1])]

```
