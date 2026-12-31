# Adding models 2: OPT-2.7B, criteria fixed before running (2026-12-30)

*English translation of `criteria_opt-2.7b_ko.md`. The Korean file is the original record. Notes in [square brackets] were added in the translation. For file names, see `file_names.csv`.*

We add this model after seeing the results of the four earlier models (GPT-2 small, medium, large, and Pythia-410M). These texts have not been given to this model yet.

- Model: **OPT-2.7B** (`facebook/opt-2.7b`). We chose it because it is the smallest OPT model used by Hanna et al. (2023) and fits into the graphics memory of this laptop (8 GB).
- The texts, measures, confidence intervals, decision criteria, and interpretation tables are exactly those of `0_미리정한기준.md` [`criteria_gpt2-large_ko.md`]. We do not leave the model out if its results differ.
- **One difference:** Because of limited memory, we compute in 16-bit precision (the four earlier models: 32-bit). The published OPT file is also stored in 16-bit precision. To see how much 16-bit precision changes the values, we first measure some texts of the main experiment with GPT-2 medium in both ways.
- Question asked in advance (comparison for reference): In Experiment 1, is there also an effect when the object that sang comes **second**? For GPT-2 Large, we could not confirm this. If both songs are "above zero", we write that this model shows the effect. If only one or neither is "above zero", we report that as it is. Whatever the result, we do not write that it explains the result of GPT-2 Large.
- Peanut/almond is not included in the averages.
