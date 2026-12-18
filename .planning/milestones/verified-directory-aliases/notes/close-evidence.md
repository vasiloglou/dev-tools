# Local close evidence for verified directory aliases

This is a procedural record of the checks on fbc9277284ec8eed2aa132bc895447dc73502689.
The working branch incorporates 90a36e72. The final product change is
e3c940eaf7a37c68c65e8c8617a9a566fe85eeba. Only milestone evidence changed after that.

The owner specifically approved the procedural evidence lane on
2026-12-17. The installed dvtm 0.2.81 native phase and close verifier
does not recognize Gemini for this driver. No native approval, checkpoint,
usage measurement, attestation or completion receipt is asserted.
The driver’s usage and cost remain unavailable.

The [approved plan](verified-directory-aliases-plan.md) identifies
four required checks plus the offline parity command. On beast-3,
all five exited 0. So did relocated sync, the generated package check
against the merge base, the strict index, verified lookup, staged
judgment, cumulative reachability and range replay. The Git checks
use each separately approved inventory as explained in the
[observations](../evidence/phase-1/observations.md). The final scope
SHA-256 is 39554c0f9ab7f88fae6c74403ab2acef5939231c6bff70cc9cff0e31a78da09e. The 21 roots, owners and reasons are unchanged.

The released record reader and a digest comparison at each original
commit gave these results on beast-3.

    plan 300233b6597fb96a6cd8310d49ae1ef8ccc5409e 12 citations checked at record commit
    phase-1 fbc9277284ec8eed2aa132bc895447dc73502689 61 citations checked at record commit
    3 questions accounted for and 4 required commands verified

The helper reports the original draft as changed for plan-r1. That
opinion governs only the original draft. The owner gate is for the
amended plan. The first phase transport likewise reports the changed
reader. Its two findings were reproduced and repaired. The second
round confirmed both repairs and identified a suffix case. The third
round approved the repaired product. The advisory limits on ignored
paths and non-UTF-8 link names remain as stated by that reviewer.

The [verification](../evidence/close/verification.json) carries the
actual command summaries, tested revision, plan digest and all three
answers. Per the [phase record](../002-phase-1.md), the GND maintainer
owns the separate companion mismatch. There is no evidence that the
three GND branches can already resume.

## Additional checks at close

The checkpoint's 4.42 seconds and the later phase run's 7.78 seconds
are separate measurements of the same paired selector. The close run
took 6.24 seconds. The independent close reviewer did not run tests.
Codex drove the work and Gemini reviewed it. The exception concerned
the review routes available to a Codex driver.

On beast-3 the following comparison exited 0 with empty output at
bd0d5375, confirming no product edits after the last phase review.

```sh
git diff --exit-code f6dc290e462ccdedb75d22c48c797b658b30ca1c HEAD -- . ':(exclude).planning'
```

The documentation check below ran in the project root on beast-3 with
Python 3.11 and exited 0, including on repeat after the close review.

```sh
python - <<'PY'
from pathlib import Path
from html.parser import HTMLParser
from urllib.parse import urlsplit,unquote
import re
class Links(HTMLParser):
 def __init__(self):
  super().__init__()
  self.links=[];self.ids=set()
 def handle_starttag(self,tag,attrs):
  for k,v in attrs:
   if k in ('href','src'): self.links.append(v)
   if k in ('id','name'): self.ids.add(v)
def page(p):
 parser=Links();parser.feed(p.read_text());return parser
def check(path,urls):
 count=0
 for url in urls:
  u=urlsplit(url)
  if u.scheme or u.netloc:continue
  p=path.parent/unquote(u.path) if u.path else path
  if p.is_dir():p=p/'index.html'
  assert p.is_file(),(path,url)
  if p.suffix=='.html' and u.fragment: assert unquote(u.fragment) in page(p).ids,(path,url)
  count+=1
 print(path,count,"local references")
site=Path("docs/components.html")
check(site,page(site).links)
for root in ['.', 'plugins/dvtm','plugins/dvtp']:
 p=Path(root,'skills/components/references/build.md')
 check(p,re.findall(r'\]\(([^) ]+)\)',p.read_text()))
PY
```

    docs/components.html 20 local references
    skills/components/references/build.md 3 local references
    plugins/dvtm/skills/components/references/build.md 3 local references
    plugins/dvtp/skills/components/references/build.md 3 local references

The [independent close review](reviews/close-r1/review.md) returned
APPROVE with no findings. Its eight inputs and their digests are listed
in the [brief](reviews/close-r1/brief.json). The review helper reported
zero findings on the retained answer. The reviewed inputs were committed
at bd0d5375 and the review was retained at 9db1309d.
