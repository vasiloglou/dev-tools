# Reliable delivery · execution intake

2026-12-23. In the Claude Code session the owner invoked process-roadmap for this milestone with
`auto=true`. It holds one milestone and no roadmap manifest, so the driver proposed the milestone
workflow and pointed out that [001](../001-plan.md) recorded `auto=false`. The owner answered

> Run it, auto=true

This delegates the spec and close rulings for the four phases. The plan ruling in 001 is the owner's
own and stays in force. Studies #288, #209 and #221 stay on hold for the owner at close.

| Action | Owner's choice |
|---|---|
| Token capture | One Claude Code hook command for all four phases in the main checkout's untracked local settings, on submit, stop, stop failure and subagent stop. Private journal outside Git |
| Independent review | Gemini through the Antigravity CLI, gemini-4-neon-high. Five reviews, one round per phase diff and one at close |
| Git | Local commits, push and one pull request on claude/reliable-delivery |
| Component scope | Digest 38e95a17532358461237ca777d6e865f7373fd6364ad23e71b3dddc6a45d6168 added to this clone's approvals |
| Commit hook | Update the existing hook to also run this repository's checker |

Not granted: merge, release, GitHub comments, issue changes, other paid calls, coder trials, live
client qualification and a full suite. Checks are focused and run on beast-3.

dvt-decision {"project":"e8a08fc66fcb11b91cdd3c46d2256863f9997e4a","planning_dir":".planning","milestone":"reliable-delivery","phase":"phase-1","scope":"spec","plan_sha256":"710c892bf22f550965336520837eb0289d60bc562e706227aed44569cc4e4448","spec_sha256":"9c44c7a7d2d73ccb5c3d36c377505a80278f6ef34840f36af3cbe1d047b0d564","decision":"owner delegated (auto=true)"}
