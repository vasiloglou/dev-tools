# Greeting baseline on beast-3

Use the generated dvtm from revision `0f1054e14761f1923a33c8bc4cfdc4c2b275ec03`. Set P to its absolute root outside a disposable project, DVT_PYTHON to the absolute Python 3.11.18 virtual environment interpreter and INPUT to the absolute corpus inputs directory. Begin in the clean committed A fixture. The commands below reproduce the observation. Admission output is projected to the two selected fields to exclude per-project IDs. The first write discards its path-specific starter notice.

```sh
I=$P/skills/components/scripts/components_index.py
"$P/bin/dvt-python" "$P/skills/workflow-routing/scripts/setup.py" resolve --project . --harness codex --requested milestone 2>&1
"$P/bin/dvt-python" "$P/skills/components/scripts/ontology_admission.py" --root . start --kind milestone --target demo | "$DVT_PYTHON" -c 'import sys,json; a=json.load(sys.stdin);print(a["status"],a["ownership"])'
test -f .devtools/components/COMPONENTS.md || echo 'COMPONENTS.md missing'
"$P/bin/dvt-python" "$I" write >/dev/null
"$P/bin/dvt-python" "$I" --no-cache --check --strict || echo "strict exit $?"
cat "$INPUT/entry.md" >> .devtools/components/COMPONENTS.md
"$P/bin/dvt-python" "$I" write
"$P/bin/dvt-python" "$I" --no-cache --check --strict
echo "strict exit $?"
"$P/bin/dvt-python" "$I" --no-cache search welcome visitor
"$P/bin/dvt-python" "$I" --no-cache search rotate bitmap
```
