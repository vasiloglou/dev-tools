# Phase 3 prelaunch ruling · 2026-12-11

Under auto=true approve the phase 3 spec with its preflight clarification for one run of the 18-slot schedule on the existing subscription. This appendix fixes the exact invocation and inputs before dispatch. The controller reads the ChatGPT login from the owner's private path. A no-turn handshake verified the two isolated ephemeral threads. Require ordinary usage permission and all windows below 80 percent before assignment. No fallback to API keys or purchased usage.

Run from the checkout root with Python 3.11, the pinned Codex CLI 0.174.0 and a single fresh private directory outside the checkout. Inspect the first single and first paired slot separately, then let the same journal schedule all remaining assignments. A stopped inspection may divide the remaining batch into smaller batches with the same limit argument. Preserve every attempted slot, including failure. No retry or change to fixtures or prompts.

```sh
umask 077
export TRIAL_AUTH_JSON="$HOME/.codex/auth.json"
export TRIAL_JOURNAL="$PRIVATE/live-trial"
python tests/dependency_trial.py run --journal "$TRIAL_JOURNAL" --auth-file "$TRIAL_AUTH_JSON" --codex codex --timeout 180 --limit 1
python tests/dependency_trial.py run --journal "$TRIAL_JOURNAL" --auth-file "$TRIAL_AUTH_JSON" --codex codex --timeout 180 --limit 1
python tests/dependency_trial.py run --journal "$TRIAL_JOURNAL" --auth-file "$TRIAL_AUTH_JSON" --codex codex --timeout 180
python tests/dependency_trial.py packets --journal "$TRIAL_JOURNAL" > "$TRIAL_JOURNAL/packets.json"
python tests/dependency_trial.py summary --journal "$TRIAL_JOURNAL" --verdicts "$TRIAL_JOURNAL/verdicts.json" > "$TRIAL_JOURNAL/summary.json"
```

Use the exact prompts in the controller, including SYSTEM, PRODUCER, PREFLIGHT, READER and the strings composed by implement. Use the same low effort model in every thread. The affected routed reader alone gets the verified notice. Single is descriptive. Native steering is permitted in both paired arms. Apply plan §9 without tuning. Review each masked key independently in one frozen batch through agy Neon High. Record the shared batch interval against each verdict exactly once as a shared cost. Per-key timing within that batch is unavailable. Never sum that interval across keys or include it in implementation time.

## SHA-256 before dispatch

    ddcb65375eb33786340917310bb0cdb4bd3b10f2e9f32f95f2d8f25fd487ff16  tests/dependency_trial.py
    c1c5e94f121eef321e3ea8dcf3f4c1c9e0134c1203df77e4479e6615f41367f9  tests/test_dependency_trial.py
    1f24f42cd26646fe39d90c020f0e9a1922dad8a7fc8507efaf88f60731f8a897  tests/dependency_routing_pilot.py
    e1ee6300b306818bef2df351e12b0a126161184d11a4f4a6972ceda497f5cf60  tests/test_dependency_routing.py
    ae71bd6c3741eefc6dfd509541c7fb0af44be7bdd4621cbbd63016b0c1e0c49f  tests/fixtures/dependency_routing/output/v1.json
    a1c5e150230b343ed793a951c4e0c11e2ba4872496cce306b50bde9a6c62a252  tests/fixtures/dependency_routing/output/v2.json
    901da8148769de98420c8572bfd61efdc42726f42cd34ef809ab620bbc0d51d2  .planning/milestones/dependency-update-routing/notes/phase-3-spec.md
    ff3d676f024686dadbccda004e576184a4f03de6be9e1ff7e124e5c193b72b41  .planning/milestones/dependency-update-routing/notes/phase-3/preflight.md
    cb642ec04a9a128ddf631b6b9ba2977dee53e33abecbfedabcff1fd1f9462504  .planning/milestones/dependency-update-routing/notes/trial/README.md
