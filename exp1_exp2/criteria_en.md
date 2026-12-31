# Main experiment (Experiments 1 and 2): criteria fixed before running (2026-12-30)

*English translation of `criteria_ko.md`. The Korean file is the original record. Notes in [square brackets] were added in the translation. For file names, see `file_names.csv`.*

Written before any of the new items was given to a model. Not to be changed after seeing the results.

## Data
- Items: all 48 pairs in `../쉬운문항/쉬운문항48.csv` [`items/items48.csv`]. No item is removed because of the results.
- Special item: peanut/almond. It is used in Experiment 1 only and is not included in the averages.
- Models: GPT-2 small, GPT-2 medium, Pythia-410M (the same as in the pilot study). Each model is judged separately.
- Input: for each model, 980 texts in Experiment 1 (48 pairs × 20 + 20 for the special item) and 3,840 in Experiment 2 (48 pairs × 80).

## Measures
- Surprisal: the sum over all tokens of the target expression, in bits.
- Congruence effect = surprisal when incongruent − surprisal when congruent. It is averaged over the two roles and the two orders, giving one value per item.
- Congruent in Experiment 2: the subject is the object that received one of the five actions.
- Human-like = mean of speech, thought, and physical action. D = congruence effect for emotion words − congruence effect for appearance words. G = D(human-like) − D(unexpected).

## Comparisons used for the conclusions
| Experiment | Comparison |
|---|---|
| 1 | Congruence effect of the love song > 0 |
| 1 | Congruence effect of the plain song > 0 |
| 2 ㉠ [T1] | Congruence effect for emotion words with human-like actions > 0 |
| 2 ㉡ [T2] | The effect in ㉠ − congruence effect for emotion words with unexpected events > 0 |
| 2 ㉢ [T3] | G > 0 |

- We say "above zero" [크다, literally "large"] only if the whole 95% confidence interval is above 0. If the whole interval is below 0, we write "reversed" [반대 방향]; if it includes 0, "not known yet" [아직 모른다; "undetermined" in the paper].
- The interval is found by resampling the 48 items 10,000 times (bootstrap, seed 20261230).
- In Experiment 2, the two items that share an emotion word are also treated as one cluster, and a second interval is found by resampling the 24 clusters. If both intervals are above 0, we write "above zero"; if both are below 0, "reversed"; otherwise "not known yet".
- The values per item are resampled with replacement, and the 2.5th and 97.5th percentiles of the 10,000 means are used. For the clusters, the two items are averaged first, and then the same method is used. Decisions are based on unrounded values.

## Interpretation
Any comparison that comes out reversed must be reported as such. In the table below, "not above zero" covers both "not known yet" and "reversed".

| Result | What we will write |
|---|---|
| Both the love song and the plain song are above zero | *In love* is more expected for the object that sang. Repetition of *love* alone can hardly explain this |
| Only the love song is above zero | We confirmed an effect only for the love song. We cannot tell whether it is due to the repetition of *love* or to the content about love. We say that the two songs differ only after looking at the interval of their difference |
| Only the plain song is above zero | We confirmed an effect only for the plain song. We say that the two songs differ only after looking at the interval of their difference |
| Neither is above zero | We found no evidence that the models distinguish who sang |
| ㉠, ㉡, and ㉢ are all above zero | Emotion words are more expected for the object that acted like a human, and this effect is larger than for unexpected events. If the two kinds of actions stand out to a similar degree, this supports the interpretation that acting like a human mattered. We also write that this experiment cannot show whether they really stand out equally |
| Only ㉠ and ㉢ are above zero | We confirmed an effect for emotion words with human-like actions, but found no evidence that it is larger than for unexpected events |
| Only ㉠ is above zero | We could not rule out that the models simply picked the object that stands out |
| ㉠ and ㉡ are above zero but ㉢ is not | We do not know yet whether the effect is larger for emotion words |
| ㉠ is not above zero | We found no evidence that the effect extends to new emotions |

## For reference only
Effects by order, the difference between the love song and the plain song, the separate values of speech, thought, and physical action, the comparison with minor motion, the congruence effect for appearance words, the surprisal of the action phrases themselves, the proportion of items that favored the singer (items in which, after averaging over the orders, the singer has the lower surprisal in both roles), the original preference in stories without singing, the means after leaving out one item at a time, and the values for peanut/almond.

Whatever the result, we do not write that "the models understood the object as alive".

Codex checked this document before the run (`코덱스_실행전점검.md`) [not included in this package]. We ran the experiment after filling in missing combinations of results and the decision method.
