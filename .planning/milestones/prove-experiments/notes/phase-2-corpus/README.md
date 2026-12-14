# Lending desk cases

One copy, one issuing desk and one checkout instant. The three columns in inputs.json are copy available, branch matches, membership active at checkout. Null means that the observation is absent. The second desk reuses the first desk's member number. Its membership alone cannot establish eligibility at the first desk. A loan ending at checkout frees the copy. Activation after checkout leaves a known inactive membership at checkout when the complete history is available.

Read inputs.json before answers.json. These hand-judged examples anchor the decision table. Keep the two generated populations and their constraint labels separate. For the empty population there are no subjects to measure. An unsupported rule stays uncovered. Neither counts as a decision case.
