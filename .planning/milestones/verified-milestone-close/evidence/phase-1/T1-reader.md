# T1 reader checkpoint

[Original failure](T1.md) at ae317832b06d8c6fea98e69120d989b4f9f0bc42. Each run below used the same test file with SHA-256 `8e77408a623335adb0fb302e09e81b8f4472a9990de736a760b8ea55d7850d62`. On beast-3, rebuild the disposable exports and compare the source reader with the plugin copy before each run. Use a fresh temporary directory to retain the repositories for observation.

```sh
uv run --no-project --python 3.11 python devtools/build_plugins.py
cmp skills/workflow-routing/scripts/prompt.py plugins/dvtm/skills/workflow-routing/scripts/prompt.py
uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_workflow_routing_hooks.py -k verified_close_resume
```

## First reader run

2026-12-17 00:41:16–00:41:26 UTC. Reader SHA-256 `97d13d94c9d9fc1cc4af9308d705a1ed265aab80c760ac0f501ff32df25b5723`. Build and comparison exited 0. Pytest exited 1 with 4 failed and 176 deselected in 9.74s. Log SHA-256 `6d5bac2970073e94878aa34f471f4d1c2299e04cdc1a4ef0a6c4886e551ab39f`.

All four histories reached 003 and omitted completion. On the retained my plans fixture, the first edge showed the new regular close file. The history reader rejected the repository before inspecting that edge. With graft loading disabled via GIT_GRAFT_FILE, Git 2.54.0 reported /dev/null for --git-path info/grafts. The existence check therefore rejected ordinary history. Checking evidence and continuity separately on the observed first edge returned the expected completion. The repair checks info/grafts relative to the Git common directory and keeps graft loading disabled.

## Repaired reader

2026-12-17 00:42:35–00:43:07 UTC. Reader SHA-256 `009351f0c373a17fd62af44c5522a0ee34e65b8c6c2310079a7b7d335c3b924c`. Build and comparison exited 0. **T1 exited 0** with 4 cases and 176 deselected in 32.20s. Log SHA-256 `0fd97bcdd1ad5d9110c6545db0de83996edfce969d3202be6cea0eae661af67b`.

Both installed clients recognized 001, withheld phase and gate for AB2 and reported the original 003 close at introduction, after each correction and after maintenance. The earlier intermittent 001 failure did not recur in either reader run. Its cause remains unconfirmed.

[Decoded final contexts](T1-green-observations.json) come from a separate read-only replay on the four retained repositories. Each installed reader matched the tested source. Both clients agreed on all fields and named the original close commit in each history. The one-correction histories had one later maintenance commit each. The two-correction histories had 100 each. Residual counts remained unknown with the original record as source. Native verification and the other phase gates remain pending.
