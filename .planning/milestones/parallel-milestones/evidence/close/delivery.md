# A6 delivery at c173d2ad

The example at skills/milestone/process-roadmap/examples/derivation-backends.json shipped in ccb9009e. Its SHA-256 matches both plugin copies and notes/phase-1-corpus/derivation-backends.json. Story in tests/test_process_roadmap.py reads this corpus. The journey seeds real branches and verified test decisions with the same graph and a simulated host. The example alone supplies no grants.

On beast-3, bash -se (inline commands in delivery.md) from the checkout root with the prepared environment exited 0. The commands below copied each installed manifest into its own disposable repository with the configured .gnd-planning root. Both installed launchers returned the [same six rows](example-status.txt) with no worktree edits. With no branches or supervisor, the owner sees waits. The full synthetic failure and recovery sequence is in [the final trace](journey.txt). The paired test command is in the installed dispatch reference.

Manual source inspection at the same revision confirmed the README roadmap pointer, the run, status and resume walkthrough in docs/milestone.html#roadmap-preview (28bb9a23), and the process isolation and supervisor prerequisites in docs/coders.html (31fa6878). The installed references describe both the saved selection and attach protocols. The adoption and contribution paths still use the same plugins and workflow selection. No site captures changed. This is a content check only.

## SHA-256 at the tested candidate

~~~text
877eea5c1a9d83359938fdc9bff0d6d128565b78336a326b3609eaf460f37509  README.md
7f23939f13093fc24d4b5dbe94fe5d783ec5acbd3208676a96a1a01bad9a3bcc  docs/milestone.html
58a9e8c1a35a92d9dbc00a811cf6609521864e026420cab1800bca3a68c70f1d  docs/coders.html
43801605d93d08a33c73120f2969ab510b3086bd582b9e5f6b7de4b4a743330c  skills/milestone/process-roadmap/SKILL.md
20f2b8b7b582aabf1fecc1ad19f07d6d7bf23f3d87116cc357659835d7bc7f00  skills/milestone/process-roadmap/references/dispatch.md
2d617d164b1da0000db9fdb97cd23e45ad7545c92ac9fd54b6910757bceccbe5  skills/milestone/process-roadmap/examples/derivation-backends.json
2d617d164b1da0000db9fdb97cd23e45ad7545c92ac9fd54b6910757bceccbe5  plugins/dvtm/skills/process-roadmap/examples/derivation-backends.json
2d617d164b1da0000db9fdb97cd23e45ad7545c92ac9fd54b6910757bceccbe5  plugins/dvtp/skills/process-roadmap/examples/derivation-backends.json
2d617d164b1da0000db9fdb97cd23e45ad7545c92ac9fd54b6910757bceccbe5  .planning/milestones/parallel-milestones/notes/phase-1-corpus/derivation-backends.json
~~~

## Recorded shell commands on the disposable beast-3 checkout

~~~sh
set -eo pipefail
root=$PWD
for p in dvtm dvtp; do
 d=$(mktemp -d ../example.XXXXXXXX)
 home="$root/plugins/$p"
 cd "$d"
 git init -q -b main
 mkdir -p .gnd-planning/roadmaps .devtools
 cp "$home/skills/process-roadmap/examples/derivation-backends.json" .gnd-planning/roadmaps/
 echo '{"workflow":"milestone","version":1,"providers":{"codex":"'"$p"'"},"delivery":{"codex":"plugin","claude":"disabled"}}' >.devtools/workflow-routing.json
 echo '{"planning_dir":".gnd-planning"}' >.devtools/phase_tool.settings.json
 echo '# Example' >.gnd-planning/PROJECT.md
 git add .
 git -c user.name=Fixture -c user.email=fixture@example.invalid commit -qm example
 "$home/bin/dvt-python" -I -B "$home/skills/process-roadmap/scripts/roadmap.py" derivation-backends status --harness codex >"$root/../$p.status"
 test "$(wc -l <"$root/../$p.status" | tr -d ' ')" = 7
 test -z "$(git status --porcelain)"
 cd "$root"
done
cmp ../dvtm.status ../dvtp.status;head -2 ../dvtm.status
~~~
