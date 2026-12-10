# Independent adopter replay of an unavailable exporter

Astra ran the repaired dvtm admission CLI against a fresh disposable clone of the already signed public fixture. Each command used `--root . --kind phase`. Only public synthetic inputs were used.

| Command and arguments | Exit | Result |
| --- | ---: | --- |
| `start --target replay-base` | 0 | Admitted and matched the snapshot bytes to the verified receipt digest. |
| `start --target replay-new --exporter "$PWD/missing-exporter.py"` | 3 | Pending. The last verified receipt remained byte-identical. |
| `resume --target replay-new` | 0 | Restored the regular exporter and admitted the same pending request ID. |

The replay verifies the missing-exporter recovery path with review inputs already in place. Cold elapsed time and Phase 2 historical author effort are outside this replay.
