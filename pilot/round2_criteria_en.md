# Round 2: criteria fixed before running (2026-12-24)

*English translation of `round2_criteria_ko.md` (pilot study, round 2). The Korean file is the original record. Notes in [square brackets] were added in the translation.*

Written after seeing the results of round 1 and before running round 2.

- Question: Is the effect of round 1 only a matter of linking emotions to an object that spoke or laughed aloud?
- What we changed: only the human-like cues. The objects, the shared events, and the predicates are the same as in round 1. This is therefore not a replication with new items.
- Cues: speech (as in round 1), thought (things done silently in the mind), body (things people do with their bodies, regardless of sound), and not human-like (the baseline of round 1).
- Input: 64 texts per item, 768 per model, 2,304 in total.

| Result | Interpretation |
|---|---|
| For both thought and body, the delta [congruence effect] for emotion words, D, G, and the delta for emotion words − baseline are positive | In these 12 items, the effect also appeared with cues that do not express speaking. The explanation "emotions were only linked to the one that spoke" is not enough |
| Only thought is positive | This may be a relation between verbs about the mind and emotion words |
| Only body is positive | We write that the effect extended only to actions done with the body |
| Only some of the values are positive | We write that the criteria were not met and report each value separately |
| Neither is positive | We write that we could not confirm that the effect extends to cues without speaking. We do not claim that there is no effect |

- We say "positive" only if the lower end of the item-based 95% confidence interval is above 0. Each model is judged separately.
- Comparisons of size between kinds of cues are exploratory only.
- Whatever the result, we do not write that "the models believe the object is alive".

Codex reviewed this before we saw the results (`코덱스_사전검토2.md`) [not included in this package]. We corrected 13 cues and the criteria above and then ran the study.
