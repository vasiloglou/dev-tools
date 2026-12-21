# Phase 1 entry evidence

Observed on beast-3 with Python 3.11 and the released dvtm 0.2.103 tools. The planning branch at `f1aa64baa5da79bb87fec27960642670789635c1` has the same product bytes as main at `016de5403ee3e253566dd875c29954d06d77e665`. P denotes the external copy of that plugin in the isolated checkout’s parent directory.

| Command | Exit | Observation |
|---|---:|---|
| `"$P/bin/dvt-python" "$P/skills/process-phase/scripts/phase_tool.py" milestone setup --name parallel-roadmap-phases --phase phase-1 --harness codex --format json` | 0 | [Approved plan and review history](approved.json) |
| `"$P/bin/dvt-python" "$P/skills/commit-checks/scripts/install.py" --phase-readiness --root . --target origin/main` | 1 | [Before installation](before.json), scratch clone had no hook |
| `"$P/bin/dvt-python" "$P/skills/commit-checks/scripts/install.py" --root .` | 0 | Installed the managed hook only in the scratch clone. GND 0.7.4 matched the pinned revision. |
| `"$P/bin/dvt-python" "$P/skills/commit-checks/scripts/install.py" --phase-readiness --root . --target origin/main` | 0 | [Managed hook and enabled reachability](ready.json) |

The released component reader reported Ready and ontology admission returned admitted for `parallel-roadmap-phases/phase-01`. The planning checkout has no local comparison policy. No candidate jobs were launched.

## Existing behavior

Run in the committed sample with [ROADMAP.md](../../notes/phase-1-cases/ROADMAP.md) and [STATE.md](../../notes/phase-1-cases/STATE.md) under .planning. The [reader observation](observed.txt) exited 0. The existing list reader extracts two numbers from a range, so validate raw dependency tokens first.

~~~sh
python -I -B -c 'import runpy,sys,pathlib; api=runpy.run_path(sys.argv[1]); text=pathlib.Path(".planning/ROADMAP.md").read_text(); print([(p["id"],p["depends_on"]) for p in api["parse_roadmap"](text)]); print([api["norm_phase"](n) for n in ["17.1","17.10","3.2.1","017.01"]]); print(api["phase_list"]("17.1 through 17.5"))' "$P/skills/process-roadmap-phase/scripts/phase_tool.py"
~~~

The proposed entry was also tried against this sample. For each plugin root Q and each client, the command below exited 2 with empty stdout and the diagnostic shown. This establishes the baseline only. The proposed tests have not run.

~~~sh
"$Q/bin/dvt-python" -I -B "$Q/skills/process-roadmap/scripts/roadmap.py" --phases 17.1,17.2,17.3,17.4,17.5,17.6 preview --harness "$client"
~~~

~~~text
dvtp codex exit=2 stdout-bytes=0 stderr=error unsupported-operation ?
dvtp claude exit=2 stdout-bytes=0 stderr=error unsupported-operation ?
dvtm codex exit=2 stdout-bytes=0 stderr=error unsupported-operation ?
dvtm claude exit=2 stdout-bytes=0 stderr=error unsupported-operation ?
~~~
