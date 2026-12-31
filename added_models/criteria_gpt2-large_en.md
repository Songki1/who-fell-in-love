# Adding models: criteria fixed before running (2026-12-30)

*English translation of `criteria_gpt2-large_ko.md`. The Korean file is the original record. Notes in [square brackets] were added in the translation. For file names, see `file_names.csv`.*

We add models after seeing the results of the main experiment and the follow-up experiment. These texts have not been given to the added model yet.

- First model to add: **GPT-2 Large** (`openai-community/gpt2-large`). We chose it because Hanna et al. (2023) used it and because it runs on a laptop. We did not choose it because of its results.
- We use `../실행/문장_전체.csv` [`exp1_exp2/texts.csv`] (4,820 texts) and `../확인실험/문장_전체.csv` [`followup/texts.csv`] (9,216 texts) without changing a single character.
- The measures, confidence intervals, decision criteria, and interpretation tables are exactly those of `../실행/0_미리정한기준.md` [`exp1_exp2/criteria_ko.md`] and `../확인실험/0_미리정한기준.md` [`followup/criteria_ko.md`].
- For this model, we decide on the five comparisons of the main experiment (love song, plain song, ㉠, ㉡, ㉢) and on ㉠, ㉡, ㉢, speech, and thought in the follow-up experiment.
- If the results differ from those of the other models, we do not leave them out but report them as they are.
- This time, we compute all values by action and by order from the start and report them for reference.
- For changes with model size, we only show GPT-2 small, medium, and large side by side. With only three models, we do not write that size is the cause.
- The analysis code also computes the values of the three earlier models again and first checks that they are the same as those already reported.
