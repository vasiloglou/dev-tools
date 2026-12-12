# C3 implementation and trial boundaries · 2026-12-11

Development uses the private Codex App Server controller and the released usage_capture.py on Python 3.11. Each implementation prompt is separately armed and starts with the live check. Each completed-turn check uses the same journal and the run observed after submit. Session identifiers and traces stay outside the checkout. These counts never enter the recovery comparison.

| Work | CLI and model | Arm / live / completed exits | Observations | Fresh input | Cache read | Cache write | Output | Of which reasoning | Unknown rows or trace issues |
|---|---|---|---:|---:|---:|---:|---:|---:|---|
| Offline runner | 0.177.3 gpt-6.2-sol | 0 / 0 / 0 | 106 | 97,826 | 11,019,264 | 0 | 46,369 | 17,106 | none |
| Client preflight repairs | 0.177.3 gpt-6.2-sol | 0 / 0 / 0 | 17 | 41,907 | 804,224 | 0 | 7,812 | 1,726 | none |
| Pilot retirement | 0.177.3 gpt-6.2-sol | 0 / 0 / 0 | 12 | 50,937 | 410,624 | 0 | 5,130 | 748 | none |
