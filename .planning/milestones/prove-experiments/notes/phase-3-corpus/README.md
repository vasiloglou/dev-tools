# Two lending desks

Read inputs.json before consulting the separate answers.json. Each row identifies one authored variation of an eligible checkout. Local number 7 can occur at either desk. The issuing desk and holding desk are 1. Checkout is at tick 10. The copy starts free. A grant takes effect at its tick, including tick 10. Only the member at the issuing desk can borrow. Events describe complete histories. Physical input order does not alter event time. An annotation carries no policy information.

Member keys are [desk, local number]. A grant has the form ["grant", desk, local number, tick]. The applicant is identified locally at desk 1. The representation case encodes the identifier as a canonical decimal string consistently. Reject malformed identifiers. The first and last rows supply irrelevant material that the reducer may remove.

These are external controls for rendering the variations. Never send the answers, variant labels, oracle observations, class labels or generator sidecars to a subject.
