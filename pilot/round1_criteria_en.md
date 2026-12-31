# Criteria fixed before running (2026-12-24)

*English translation of `round1_criteria_ko.md` (pilot study, round 1). The Korean file is the original record. Notes in [square brackets] were added in the translation.*

Written before the items were given to a model. Not to be changed after seeing the results.

- Items: 12 pairs of objects. 3 models (GPT-2 small, GPT-2 medium, Pythia-410M).
- Input: 52 texts per item (Experiment 1: 8, Experiment 2: 32, neutral: 12). 624 per model, 1,872 in total.
- Measure: the sum of the surprisal of all tokens of the target predicate, in bits.

| Question | Value we look at | Interpretation |
|---|---|---|
| Did the models respond only to words about love? | Delta [congruence effect] of Experiment 1 | If it is positive in both orders, the mere presence of words about love can hardly explain it. The models may still have linked the singer with the feeling of love |
| Does it extend to new emotions? | Delta for emotion words in the human-like context of Experiment 2, and D | If both are positive, we write that other emotions were also linked better to the object that acted like a human. We do not claim that the models attributed animacy |
| Is the effect due to standing out? | G and the difference between the deltas for emotion words | If both are positive, we write that the effect is larger in the human-like context. If they are close to 0, we write that an additional effect of acting like a human is not clear |

- We say "positive" only if the lower end of the 95% confidence interval is above 0. The p value is for reference only.
- The three models use the same items, so we report them separately. We do not pool them as 36 items.
- If the 95% confidence interval includes 0, we write "not known yet". We do not write "there is no effect".
- The 12 items serve to decide whether to revise the materials or to go on to the main experiment. We do not treat the results as final conclusions.
- The items are drafts that have not been rated by people.

Codex reviewed the items and the code before we saw the results (`코덱스_사전검토.md`) [not included in this package]. We made the necessary corrections, changed items 3, 5, 6, 8, 9, 10, and 11, and then ran the study.
