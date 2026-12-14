# Round 1 reproduction

At 816fb60b, in a disposable checkout on beast-3 with Python 3.11, this command exited 0. It uses the existing tests and each installed plugin. The inner approvals unexpectedly exited 0. The inner reinitializations unexpectedly exited 1. The last three cases per side show that the problem extends beyond quoted input.

```sh
PYTHONPATH=tests python -B - <<'PY'
import test_tools as t
import tempfile,json
from pathlib import Path
original=t.TESTS
for side in ("dvtp","dvtm"):
 with tempfile.TemporaryDirectory() as d:
  p=t.RoadmapScan(Path(d),side,"phase")
  p.env.update(PYTEST_DISABLE_PLUGIN_AUTOLOAD="1", PYTEST_ADDOPTS="-p no:cacheprovider")
  t.TESTS=original.replace("\n## Red run","| 4 | | | | |\n\n## Red run")
  p.prepare_scan(single=True)
  print(side,"frozen",json.loads((p.folder/"01-DEDUP-CONTRACT.json").read_text())["contracts"])
  p.trace.write_text("\n".join(s for s in p.trace.read_text().splitlines() if not s.startswith(("| 4 |","| 2 |")))+"\n")
  print(side,"after dropping skips_hidden",p.run(*t.APPROVE_SCAN)["to"])
  src=p.context.read_text()
  for value in ['"1"',' 1','1  # format']:
   p.context.write_text(src.replace("mvp_version: 1\n","mvp_version: "+value+"\n"))
   p.run("init","--phase","1",error="MVP_VERSION")
   print(side,value,"MVP_VERSION")
PY
```

```text
dvtp frozen []
dvtp after dropping skips_hidden plan_approved
dvtp "1" MVP_VERSION
dvtp  1 MVP_VERSION
dvtp 1  # format MVP_VERSION
dvtm frozen []
dvtm after dropping skips_hidden plan_approved
dvtm "1" MVP_VERSION
dvtm  1 MVP_VERSION
dvtm 1  # format MVP_VERSION
```

## Executable red controls

On be216bc7, apply [the control patch](repair-red.patch). SHA-256 5af7b74aa04b137ea18f7edbfb690f271dd820e9b7609b432d531a49105ed0ff. It changes only tests. Run the following in Python 3.11.

    uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_tools.py -k 'mvp_roadmap_freeze_traceability or mvp_roadmap_version_scalar'

Exit 1, six failures. Both installations accepted the malformed table on advance and direct dedup-init. Both rejected the quoted version. The first control places a malformed row inside the table. A separate row after a blank line was ignored on the same revision but did not erase the first two valid claims. Keep both cases separate.
