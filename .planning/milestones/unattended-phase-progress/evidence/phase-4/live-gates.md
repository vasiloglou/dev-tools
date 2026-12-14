# Live gates · December 14, 2026

The trial supervisors and raw logs live outside Git. Each command ran from its disposable main checkout with one selected installation. The last line of each run is retained below. Private paths are redacted. Runs are grouped by trial. The per-provider event files give the chronological gate boundaries. The final two commands ran from this milestone folder. Neither replay launches a model.

~~~text
python -I -B <private>/journey.py dvtp install
dvtp {"event": "authorized-target", "root": "B", "exit": 0}
exit 0
~~~

~~~text
python -I -B <private>/journey.py dvtp controls
FileNotFoundError: [Errno 2] No such file or directory: '<private>/terminal.json'
exit 1
~~~

~~~text
python -I -B <private>/journey.py dvtm install
dvtm {"event": "authorized-target", "root": "B", "exit": 0}
exit 0
~~~

~~~text
python -I -B <private>/journey.py dvtm controls
dvtm {"event": "controls-complete"}
exit 0
~~~

~~~text
python -I -B <private>/journey.py dvtm milestone
dvtm {"event": "walk-completed", "scope": "milestone"}
exit 0
~~~

~~~text
python -I -B <private>/journey.py dvtm roadmap
dvtm {"event": "exhausted-denied", "exit": 1, "launches": 0, "reason": "Controller launch cap reached."}
exit 0
~~~

~~~text
python -I -B <private>/journey.py dvtm report
dvtm verified 6 turns, one settled gap, four reviews and observed native roadmap close
exit 0
~~~

~~~text
python -I -B <private>/journey-requalified.py dvtp preflight
dvtp {"event": "authorized-target", "root": "B", "exit": 0}
exit 0
~~~

~~~text
python -I -B <private>/journey-requalified.py dvtp controls
dvtp {"event": "controls-complete"}
exit 0
~~~

~~~text
python -I -B <private>/journey-requalified.py dvtp milestone
usage_controller.Blocked: Progress pending at implementation. Reconcile the checkpoint and current authority.
exit 1
~~~

~~~text
python -I -B <private>/journey-final.py dvtp preflight
dvtp {"event": "authorized-target", "root": "B", "exit": 0}
exit 0
~~~

~~~text
python -I -B <private>/journey-final.py dvtp controls
dvtp {"event": "controls-complete"}
exit 0
~~~

~~~text
python -I -B <private>/journey-final.py dvtp milestone
TypeError: 'PosixPath' object is not subscriptable
exit 1
~~~

~~~text
python -I -B <private>/journey-final.py dvtp milestone
dvtp {"event": "walk-completed", "scope": "milestone"}
exit 0
~~~

~~~text
python -I -B <private>/journey-final.py dvtp roadmap
dvtp {"event": "exhausted-denied", "exit": 1, "launches": 0, "reason": "Controller launch cap reached."}
exit 0
~~~

~~~text
python -I -B <private>/journey-final.py dvtp report
dvtp verified 6 turns, one settled gap, four reviews and observed native roadmap close
exit 0
~~~

~~~text
python3 -I -B notes/phase-4-corpus/replay.py evidence/phase-4/dvtm.json evidence/phase-4/dvtp-initial-refusal.json
Check both redacted reports against the phase 4 trial card and retry.
exit 1
~~~

~~~text
python3 -I -B notes/phase-4-corpus/replay.py evidence/phase-4/dvtm.json evidence/phase-4/dvtp.json
Public reports are consistent. The supervisor must verify the private observations.
exit 0
~~~
