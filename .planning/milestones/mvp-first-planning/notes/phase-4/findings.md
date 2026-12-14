# Phase 4 spec · implementation findings

At b0971187 the 151 earlier approval, journey, lock and amendment checks and six trial and prove checks exited 0 on the phase 3 product.

## The original defect

With delta ebe504bacb8328ac028acb77f0d66a0bcdea15d9b8b18e3866769e1c6810b7a4, gate_premise exited 1 with 14 failures. The eight milestone invocations, two lock writes, two lock checks and two gap transitions returned exit 0 when the dependency required a refusal. The one-sided loss of an assumption refusal escaped the milestone_state parity probe. It also exited 0 when the mutation test required 1.

These are real reader outcomes. The scanner initially ran once on the sample and wrote a marker. Reading the decision must never recreate that marker. Matching the exact two visible filenames requires preserving the final newline.
