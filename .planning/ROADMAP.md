# dev-tools milestone roadmap

Browse the [milestone directory](milestones/) for each milestone’s plan and records. Work awaiting integration can also be found in the [open pull requests](https://github.com/vasiloglou/dev-tools/pulls).

## Python reachability

The next milestone extends the analysis from a registered handler to a specific console invocation. Each milestone plan owns its phase criteria and owner gates.

| Milestone | Outcome | Dependency |
|---|---|---|
| [Reliable phase checks, Phase 5](https://github.com/vasiloglou/dev-tools/blob/97e0c432212761fceab2da9710ee21a4b27e9ca8/.planning/milestones/reliable-phase-checks/006-phase-5.md) | Suggest source declarations for literal handler tables and decorator registries and report a conditional path to the handler. | Integration tracked in [PR #97](https://github.com/vasiloglou/dev-tools/pull/97). |
| [Python command reachability](milestones/python-command-reachability/notes/python-command-reachability-plan.md) | Show which functions a console command entered, which paths its source explains, and where analysis reached a limit. | Plan proposed. Implementation follows predecessor integration and the plan and phase owner gates. [GitHub milestone](https://github.com/vasiloglou/dev-tools/milestone/1) |

The proposed sequence starts with [console observation](milestones/python-command-reachability/notes/phase-1-spec.md), then follows argument-selected imports and forwarding decorators. The final phase reports analysis limits alongside per-target evidence. A self-contained Python package supplies the acceptance cases.
