# Follow-up experiment: criteria fixed before running (2026-12-30)

*English translation of `criteria_ko.md`. The Korean file is the original record. Notes in [square brackets] were added in the translation. For file names, see `file_names.csv`.*

This is an additional check that we decided on **after** seeing the results of the main experiment. The texts below have not been given to a model yet. After seeing the results of the follow-up experiment, we do not change these criteria.

## Why we do this
In Experiment 2 of the main experiment, the other object always *moved a little*. For unexpected events and minor motion, the congruence effect for emotion words was reversed. *Moved a little* may read like the movement of a person and may have raised the expectation of emotions for the other object. We check whether the effects of speech and thought depend on this one phrase.

## What we change
- The phrase for the other object is replaced with two others.
  - **그대로** ["as it was"]: *stayed in place*
  - **벽** ["wall"]: *lay by the wall* or *stood by the wall* (the posture used for the item in Experiment 1)
- There are six actions: the five of the main experiment plus **조금** ["a little"] (*moved a little*). It is there to measure *moved a little* directly.
- The 48 pairs of objects, the sentence in the middle, the final words, and the three models are the same as in the main experiment. No item or phrase is removed because of the results.
- Input: for each model, 48 pairs × 2 phrases for the other object × 6 actions × 2 roles × 2 orders × 2 subjects × 2 final words = 9,216 texts.

## Measures and decisions
The congruence effect, human-like (mean of speech, thought, and physical action), D, G, the confidence intervals, and the decisions "above zero / reversed / not known yet" are all the same as in the criteria of the main experiment. We look at both the interval from resampling the 48 items and the interval from resampling the 24 word clusters. Each model and each phrase for the other object is judged separately.

## Main comparisons
1. ㉠ [T1] Congruence effect for emotion words with human-like actions > 0
2. ㉡ [T2] ㉠ − congruence effect for emotion words with unexpected events > 0
3. ㉢ [T3] G = D(human-like) − D(unexpected) > 0
4. Congruence effect for emotion words with speech > 0
5. Congruence effect for emotion words with thought > 0
6. Direction of the congruence effect for emotion words with unexpected events
7. Direction of the congruence effect for emotion words with *moved a little*

## Interpretation
| Result | What we will write |
|---|---|
| 1–5 are above zero with both phrases | For that model, the conclusion of the main experiment does not depend only on the phrase *moved a little* |
| 1–5 are all above zero with only one phrase | We confirmed the conclusion only with that phrase. We say which comparisons were not met. We say that the two phrases differ only after looking at the interval of the differences per item |
| With both phrases, some of 1–5 are not met | We narrow the conclusion for that comparison and say which one it is |
| 7 is above zero | Emotions are more expected for an object that *moved a little* than for one that stayed still. Only if the value for unexpected events is also larger than in the main experiment do we write that this phrase may have contributed to the reversed effects in the main experiment |
| 7 is reversed | Emotions are more expected for the object that stayed still. This does not fit the explanation that *moved a little* attracted the expectation of emotions |
| 7 is not known yet | We found no evidence that *moved a little* attracted the expectation of emotions |
| 6 is reversed with both phrases | The reversed effect of unexpected events does not occur only with *moved a little* |
| Any other result for 6 | We report the decision for each phrase as it is and do not combine them |

To see how much the values changed, we compute "value in the main experiment − value in the follow-up experiment" for each item and find the interval in the same way. If this difference is "above zero", we write "the value became smaller"; if it is "reversed", "the value became larger". If a negative value came closer to 0, we write "the reversed effect became weaker".

## For reference only
The congruence effect for emotion words with physical action, minor motion, the congruence effect for appearance words, values by order, the difference between the two phrases (그대로 − 벽), and the values of 1–7 without the four items below.

## Risks known in advance
In four items, the new phrase can be read as connected with the original item: item 12 (*Thunder shook the house* – *stayed in place*), item 28 (*painted a wall*), item 38 (*about walls*), and item 44 (*built a wall*). We do not change the texts, so that they can be compared directly with the main experiment, and we include these items in the decisions as they are. We also report the values without these four for reference.

We do not write that "the models understood the object as alive". In the paper, we say that this is an additional check made after seeing the results of the main experiment.

Codex checked this document before the run (`코덱스_실행전점검.md`) [not included in this package]. We ran the experiment after closing gaps in the interpretation table.
