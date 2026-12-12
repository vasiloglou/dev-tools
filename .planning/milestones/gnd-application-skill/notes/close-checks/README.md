# Post-review compatibility checks

Claude Code 2.1.337 and Codex CLI 0.174.0 were available. Each plugin was copied into its own fresh cache. The Claude tests used a new config directory and an empty project. The SDK initialization received one local control message and no inference prompt:

    {"type":"control_request","request_id":"check-skills","request":{"subtype":"initialize"}}

Its registrations can be inspected from that empty project with the following command, substituting the absolute cache path, and feeding the JSON line above on stdin.

    claude -p --verbose --no-session-persistence --plugin-dir <cache>/<plugin> --setting-sources '' --input-format stream-json --output-format stream-json

Both processes exited 0. The responses in claude-discovery.txt name the two commands, description and user-callable alias. A second check actually invoked /dvtm:gnd-application and /dvtp:gnd-application. It used the same Claude CLI with no tools, explicit plugin directory, no persisted session and a disposable home. The Anthropic endpoint pointed to a loopback-only fixture with a dummy API key. The fixture compared the canonical Markdown body, from the heading through the final instruction, with the expanded user message and returned a fixed assistant reply. It retained no headers or conversation content. Both invocations exited 0 and matched the same body digest in claude-expansion.txt. The fixture and discovery scripts are retained locally beside the private close-panel evidence under local-checks/.

This verifies the tool-specific invocation and delivery contract for both distributions. Codex independently ran the complete new-application workflow and produced the phase 2 badge application. No second application generation by a Claude model is claimed.

The site check parsed the link targets in docs/index.html, found adopt.html#gnd-application, located the target paragraph by ID and verified its invocation, approved plan, empty directory, immutable GND revision and incomplete-outcome guidance. site.txt contains the successful check. Both pages are source-controlled static site files.
