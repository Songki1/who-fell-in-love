# Experiment 3: design and criteria fixed before running (2026-12-31)

*English translation of `criteria_ko.md`. The Korean file is the original record. Notes in [square brackets] were added in the translation. For file names, see `file_names.csv`.*

This is an additional experiment that we decided on **after** seeing the results of Experiment 1, Experiment 2, and the follow-up experiment. The texts below have not been given to a model yet. After seeing the results, we do not change these criteria.

## Why we do this
In the earlier experiments, the words for the action always came right after the object that acted (*The mirror sang …*). So the models may not have followed who acted. They may have picked the object right before *sang*, or picked the first or second object depending on the position of *sang*.

## Texts
We use two sentences in which the objects appear in the same order and the words have the same positions. Only the object that acted differs. The second sentence has one more comma.

| Frame | Sentence | Right before the action words | Object that acted |
|---|---|---|---|
| 멀리 ["far"; "separated" in the paper] | The mirror beside the poster sang a song. | poster | mirror (first object) |
| 바로 앞 ["right before"; "adjacent" in the paper] | Beside the mirror, the poster sang a song. | poster | poster (second object) |

- We also make all sentences with the names of the two objects swapped.
- **Song texts**: *sang a love song*, *sang a song*, or *stayed in place*, followed directly by *The mirror / The poster was in love* (as in Experiment 1).
- **Texts with other actions**: speech, thought, physical action, and unexpected event of Experiment 2, and *stayed in place*. The sentence in the middle and the final words (emotion, appearance) are the same as in Experiment 2.
- The 48 pairs of objects are the same as in the earlier experiments. No item is removed because of the results.
- Input: for each model, songs 48 × 3 × 2 frames × 2 positions of the objects × 2 subjects = 1,152 texts, and other actions 48 × 5 × 2 × 2 × 2 × 2 final words = 3,840 texts. Together 4,992.
- Models: GPT-2 small, medium, Large, Pythia-410M (32-bit), and OPT-2.7B (16-bit), as in the earlier experiments.

## Why we also measure *stayed in place*
In both frames, the object that acted is the subject of the sentence. So an effect could simply mean that the final words were linked more to the object that was the subject of the previous sentence. We compute the same value for *stayed in place* and subtract it. This removes influences that are constant whatever the action is (position of the object, role as subject, original preference for the name of an object). It does not remove an influence that arises because some kinds of action make the subject more prominent.

## Measures
- Congruence effect = surprisal when the other object is the subject − surprisal when the object that acted is the subject. It is averaged over the two positions of the objects, giving one value per item and frame.
- **Added effect** = congruence effect of a human-like action − congruence effect of *stayed in place*.
- Human-like action = mean of speech, thought, and physical action (as in Experiment 2).

If the models were only drawn to the object right before the action words, the added effect should be below 0 in the "separated" frame. **㉤ is therefore the most important comparison.** If the attraction is equally strong in both frames, ㉣ is 0. Since the strength may differ, ㉣ alone cannot rule out this explanation.

Even if the added effect is above 0, the congruence effect before subtraction can be below 0. We therefore always also report the congruence effect before subtraction in the "separated" frame and its decision.

## Comparisons used for the conclusions (6 for each model)
| | Love song | Plain song | Human-like actions (emotion words) |
|---|---|---|---|
| ㉣ [T4] Added effect averaged over the two frames > 0 | ○ | ○ | ○ |
| ㉤ [T5] Added effect in the "separated" frame > 0 | ○ | ○ | ○ |

- The decisions are the same as in the earlier experiments. If the whole 95% confidence interval is above 0, "above zero"; if it is below 0, "reversed"; if it includes 0, "not known yet".
- The interval is found by resampling the 48 items 10,000 times (seed 20261230). For human-like actions, we also find the interval for the 24 clusters of two items that share an emotion word, and we decide on a direction only if both intervals are on the same side. Decisions are based on unrounded values.
- Each model and each comparison is decided separately. We do not correct for multiple comparisons.

## Interpretation
"Larger/smaller" means compared with *stayed in place*.

| ㉣ Mean | ㉤ Separated | What we will write |
|---|---|---|
| above zero | above zero | The congruence effect became larger even when the object that acted was separated from the action words. Neither the explanation that the models were only drawn to the object right before, nor the explanation that they linked the final words to the previous subject whatever it did, is enough on its own |
| above zero | not known yet | The effect became larger on average, but we could not confirm this in the separated frame. The explanation that the models were drawn to the object right before remains |
| above zero | reversed | The effect became larger on average but smaller in the separated frame. In the separated frame, the models leaned toward the object right before |
| not known yet | above zero | The effect became larger in the separated frame, but we could not confirm this for the mean |
| not known yet | not known yet | We could not rule out the explanation that the models picked the object right before. We weaken the conclusions of the earlier experiments accordingly |
| not known yet | reversed | This fits the explanation that the models were drawn to the object right before. We weaken the conclusions of the earlier experiments |
| reversed | any | We write that the mean was reversed and also give the decision for "separated". We weaken the conclusions of the earlier experiments |

- If ㉤ is above zero and the congruence effect **before subtraction** in the "separated" frame is also above zero: we write that the final words were more expected for the object that acted even when it was separated.
- If only ㉤ is above zero and the value before subtraction is not: the predictions shifted toward the object that acted, but we do not write that the words were more expected for that object.
- If the results differ between models or actions, we report them as they are and do not combine them into one statement.

We do not write "the models understood the syntax" or "the models understood the object as alive".

## What this experiment cannot show
The object that acted is always the subject and is in the main clause. We therefore cannot separate "the object that acted" from "the subject of the action sentence". A subject that did something human-like may also have become more prominent as the center of the story. We state this in the limitations whatever the results are.

## For reference only
The congruence effect before subtraction in the "adjacent" frame and for the mean, the added effect in the "adjacent" frame, the separate values of speech, thought, and physical action, the difference from unexpected events, the values for appearance words, and the values without item 12 (*Thunder shook the house*), which can be read as connected with *stayed in place* (item interval only).

## Risks known in advance
We did not change the object pairs and actions, so that they can be compared directly with the earlier experiments. Some actions are therefore odd beside another object, such as *ran a mile* (item 20), *swam a lap* (item 22), *flew a plane* (item 30), and *drove a car* (item 37). *Poster* (item 1) and *chair* (item 6) can also refer to people, and *ring* (item 28) is related to love. Since we average over swapped objects, the original preference for a name cancels out. We do not remove these items either.

In the paper, we say that this is an additional experiment made after seeing the results of the earlier ones. We report the results as they are, even if they are not what we hoped for.

Codex checked this document before the run (`코덱스_실행전점검.md`) [not included in this package]. We ran the experiment after correcting the description of the measures, the meaning of ㉣, missing combinations in the interpretation table, and the risks known in advance. The texts were not changed.
