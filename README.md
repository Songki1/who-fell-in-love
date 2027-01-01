# Who Fell in Love? Do Language Models Distinguish Who Did What? — Data and code

This package contains the items, all texts given to the language models, the criteria written before each run, the surprisal values, and the code for all analyses, tables, and figures.

The study was done in Korean. Column names, values, and most names inside the scripts are therefore Korean. All of them are explained below. We kept them because changing the files would have changed the original records.

The author is not named in this package.

## 1. Quick start

You do not need a language model to repeat the analyses. The surprisal values are included.

```
pip install numpy==2.5.5 pandas==3.1.1 matplotlib==3.11.2
python run_all_analyses.py
```

This runs every analysis again, compares the results with the files in this package, and draws the tables and figures. It takes about a minute. (The figures use the Arial font. Without it, matplotlib uses another font.)

## 2. What was done, and in what order

The models were **not** all run at the same time, and not all experiments were planned from the start.

| Step | Date | What | Models | Folder |
|---|---|---|---|---|
| 1 | 2026-12-24 | Pilot study with 12 other pairs, two rounds. Round 2 was planned after seeing round 1 | GPT-2 small, GPT-2 medium, Pythia-410M | `pilot` |
| 2 | 2026-12-30 | Experiments 1 and 2 | the same three | `exp1_exp2` |
| 3 | 2026-12-30 | Follow-up experiment, planned **after** seeing the results of step 2 | the same three | `followup` |
| 4 | 2026-12-30 | GPT-2 large added **after** seeing the results of steps 2 and 3; same texts and criteria | GPT-2 large | `added_models` |
| 5 | 2026-12-30 | OPT-2.7B added **after** seeing the results of steps 2 to 4; same texts and criteria | OPT-2.7B | `added_models` |
| 6 | 2026-12-31 | Experiment 3, planned **after** seeing the results of steps 2 to 5 | all five | `exp3` |
| 7 | 2027-01-01 | Exploratory analysis for Tables B.8 and B.9, added **after** the first version of the manuscript; no new model runs | all five (action phrases: first three) | `exploratory/story_and_phrases` |

The criteria were written down before each run, but they were not preregistered publicly. Everything in `exploratory` and every script with `explore` in its name was added after seeing the results. (In `exploratory/order_and_four_items`, two of the three calculations had been planned; see the note in the script.)

The experimental items were written by an AI system (Claude, Anthropic) and reviewed by another (Codex, OpenAI). Claude also wrote the code, and Codex reviewed the analyses. No person rated the items.

## 3. Files

| Folder or file | Content |
|---|---|
| `run_all_analyses.py` | Runs all analyses and compares the results |
| `file_names.csv` | Name of each file here, its original Korean name, and whether it was changed |
| `requirements.txt` | Versions of Python and the packages |
| `common/surprisal.py` | Computes surprisal; used by all experiments |
| `items` | `items48.csv` (the 48 items), the script that writes them, and a script that checks the rules for the items |
| `pilot` | Pilot study: items, criteria, surprisal values, analyses (`round1_…`, `round2_…`) |
| `exp1_exp2` | Experiments 1 and 2 with the first three models |
| `followup` | Follow-up experiment (the other object did something else) with the first three models |
| `added_models` | Surprisal values of GPT-2 large and OPT-2.7B for Experiments 1 and 2 and the follow-up. **`results_all5models.csv` has the results of all five models** |
| `exp3` | Experiment 3 with all five models |
| `exploratory/action_order` | Comparisons between kinds of action, with the Holm correction |
| `exploratory/negative_effects` | Why effects were negative for unexpected events and minor motion |
| `exploratory/order_and_four_items` | Order differences in Experiment 1; follow-up without items 12, 28, 38, and 44 |
| `exploratory/story_and_phrases` | Experiment 1: influence of the story as a whole and of who sang. Experiment 2: surprisal of the action phrases and the effects |
| `figures_tables` | Scripts for the tables and figures, and their output |

Files with the same name have the same role in each folder:

| File | Content |
|---|---|
| `criteria…_ko.md` | Criteria written before the run (Korean, unchanged original) |
| `criteria…_en.md` | English translation, made later for this package |
| `fingerprints.txt` | SHA-256 values of the criteria and texts, recorded before the run |
| `texts.csv` | All texts given to the models |
| `surprisal_….csv` | Texts with the measured surprisal |
| `phrase_surprisal.csv` | Surprisal of the action phrases themselves, after *The* + object (first three models) |
| `results….csv` | Results of the analysis |
| `…_output.txt` | Printed output of the script with the same number |

### About the fingerprints

The Korean criteria and the texts contained nothing that identifies a person. We did not change a single character, so their SHA-256 values still match `fingerprints.txt`. `run_all_analyses.py` checks this. Three points to note:

- `fingerprints.txt` uses the original Korean file names. `file_names.csv` shows which file is which.
- `exp3/fingerprints.txt` also lists three scripts. We changed the file paths in the scripts for this package, so the values of these scripts no longer match. If anyone edits a criteria file, for example to remove words, its value will change as well.
- The values were recorded by us, not by an independent service. They show that the files have not changed since then, but they do not prove when the files were written.

### What we changed for this package

- Files and folders have English names.
- In the scripts, we changed the file paths, added a line in English at the top, and list the three pilot models by name.
- `figures_tables/make_tables.py` now reads the result files. For the paper, the tables were converted from the author's manuscript. The output is the same.
- `figures_tables/draw_figures.py` no longer writes the date and the program into the PDF files.

### What is not included

The model weights, the manuscript, the review notes written by AI systems, earlier drafts of the items, and earlier versions of the figures. The criteria mention some of these files. We also left out a small test script of the pilot study because it contains two stories from an earlier publication.

## 4. Tables and figures in the paper

The files are in `figures_tables/tables` and `figures_tables/figures`. The numbers of the tables and figures are those of the manuscript. Tables B.8 and B.9 were added in January 2027, after the first version of the manuscript. The numbers in the other tables have not changed. Tables 1 and 2 contain no results.

| Paper | File | Source |
|---|---|---|
| Table 3 (Experiment 1) | `exp1.tex` | `added_models/results_all5models.csv` |
| Table 4 (Experiment 2) | `exp2.tex` | `added_models/results_all5models.csv` |
| Table 5 (follow-up experiment) | `followup.tex` | `added_models/results_all5models.csv` |
| Table 6 (Experiment 3) | `exp3.tex` | `exp3/results.csv` |
| Table A.1 (objects, events, and final words) | `items.tex` | `items/items48.csv` |
| Table A.2 (phrases for the actions) | `actions.tex` | `items/items48.csv` |
| Table B.1 (Experiment 1 by order) | `b1.tex` | `added_models/results_all5models.csv` |
| Table B.2 (Experiment 2 and follow-up by order) | `b2.tex` | `added_models/results_all5models.csv` |
| Table B.3 (differences between the two orders) | `b3.tex` | `exploratory/order_and_four_items/results.csv` |
| Table B.4 (follow-up without four items) | `b4.tex` | `exploratory/order_and_four_items/results.csv` |
| Table B.5 (comparisons between kinds of action) | `b5.tex` | `exploratory/action_order/results.csv`, `results_holm.csv` |
| Table B.6 (Experiment 3 by kind of action) | `b6.tex` | `exp3/results.csv` |
| Table B.7 (which surprisal changed) | `b7.tex` | `exploratory/negative_effects/results.csv` |
| Table B.8 (story as a whole and who sang) | `b8.tex` | `exploratory/story_and_phrases/results.csv` |
| Table B.9 (surprisal of the action phrases) | `b9.tex` | `exploratory/story_and_phrases/results.csv` |
| Figure 1 (design) | `fig1_design.pdf` | drawing, no data |
| Figure 2 (how the effect is computed) | `fig2_effect.pdf` | `exp1_exp2/surprisal_first3models.csv`, item 1 |
| Figure 3 (Experiment 1 by order) | `fig3_exp1_order.pdf` | `added_models/results_all5models.csv` |
| Figure 4 (surprisal of *in love*) | `fig4_exp1_surprisal.pdf` | `added_models/results_all5models.csv` |
| Figure 5 (Experiment 2 by action) | `fig5_exp2_actions.pdf` | `added_models/results_all5models.csv` |
| Figure 6 (follow-up experiment) | `fig6_followup.pdf` | `added_models/results_all5models.csv` |
| Figure 7 (Experiment 3) | `fig7_exp3.pdf` | `exp3/results.csv` |

Some numbers appear only in the text of the paper:

| Number | Source |
|---|---|
| Pairs in which the singer was preferred no matter which object sang; peanut and almond | `added_models/results_all5models.csv` |
| Number of tokens in the action phrases; effects for appearance words alone | `exploratory/story_and_phrases/results.csv` |
| Surprisal of the action phrases (about 42 and 28 bits) | `exp1_exp2/phrase_surprisal.csv` (mean by action) |
| Rise of the effects when *moved a little* is replaced | `exploratory/negative_effects/results.csv` |
| Difference between the two frames of Experiment 3 | `exp3/5_explore_output.txt` |
| 16-bit and 32-bit precision compared on 402 texts | run `python 5_run_model_16bit.py check` in `added_models` (needs GPT-2 medium and a graphics card) |

## 5. Korean column names

| Korean | English |
|---|---|
| 번호, 문항 | item number (땅콩 = the special item peanut/almond, not in the averages) |
| 사물1, 사물2 | object 1, object 2 |
| 말, 마음, 몸, 뜻밖, 기준 (`items48.csv`) | phrase for speech, thought, physical action, unexpected event, minor motion |
| 상대 (`items48.csv`) | phrase for the other object in Experiment 2 (always *moved a little*) |
| 자세 | posture (*lay* or *stood*) |
| 공통사건 | event sentence in the middle |
| 심리, 물리 (`items48.csv`) | emotion word, appearance word |
| 모델 | model |
| 실험 | experiment (1 or 2) |
| 묶음 (`exp3`) | set of texts: 노래 = songs, 행동 = other actions |
| 행동 | action |
| 상대 (all other files) | what the other object did |
| 기준사물 | acting object (1 or 2; 0 = nobody sang) |
| 행동한사물 (`exp3`) | acting object (1 or 2) |
| 첫사물 (`exp3`) | object that comes first (1 or 2) |
| 틀 (`exp3`) | frame |
| 주어 | subject of the final sentence (1 or 2) |
| 순서 | order: does the acting object come first or second? (If nobody sang: does object 1 come first or second?) |
| 술어종류 | type of final word |
| 앞글 | text given to the model |
| 목표 | final words whose surprisal was measured |
| 놀람도 | surprisal, in bits |
| 조각수, 토큰수 | number of tokens in the final words |
| 사물, 표현 (`phrase_surprisal.csv`) | object, phrase |
| 쓰임 | use of the comparison |
| 비교, 무엇 | comparison, what was measured |
| 동사 | verb |
| 값이름, 값 (`exploratory/story_and_phrases`) | name of the value, value |
| 평균 | mean, in bits (for rows with 비율 as the decision: a proportion) |
| 아래, 위 | lower and upper limit of the 95% interval. In `exp1_exp2/results.csv`: item interval only. In all other files, where both intervals were computed: lowest and highest limit of the two |
| 문항아래, 문항위 | limits of the interval from resampling the 48 items |
| 묶음아래, 묶음위 | limits of the interval from resampling the 24 emotion words |
| 양수문항 | number of items with a value above zero |
| 문항수 | number of items |
| 하나뺀최소, 하나뺀최대 | smallest and largest mean after leaving out one item |
| 판정 | decision |
| p, 보정p | p value, p value after the Holm correction |
| 0 (`results_by_verb.csv`) | mean congruence effect, in bits |
| 문맥 (`pilot`) | context, kind of cue |
| 단서 (`pilot`) | object that received the cue (1 or 2; 0 = neutral) |
| 의인화, 비의인화, 중립 (`pilot`) | human-like cue, cue that is not human-like (baseline), neutral |

## 6. Korean values

| Korean | English |
|---|---|
| 사랑노래, 사랑 노래 | love song |
| 그냥노래, 그냥 노래 | plain song |
| 노래없음, 노래 없음 | nobody sang |
| 말 | speech |
| 마음 | thought |
| 몸 | physical action |
| 뜻밖 | unexpected event |
| 밋밋 | minor motion |
| 조금 | the acting object *moved a little* (follow-up experiment) |
| 가만히 | *stayed in place* (Experiment 3) |
| 사람 | human-like actions (mean of speech, thought, and physical action) |
| 심리, 물리 | emotion word, appearance word |
| 먼저, 나중 | first, second |
| 멀리, 바로앞 | separated, adjacent (Experiment 3) |
| 본실험, 조금 움직임 | (other object) *moved a little*, that is, Experiment 2 |
| 그대로 | (other object) *stayed in place* |
| 벽 | (other object) *lay by the wall* or *stood by the wall* |
| 실험1, 실험2 | Experiment 1, Experiment 2 |
| 노래한 사물, 행동한 사물, 다른 사물 | object that sang, acting object, other object |
| ㉠, ㉡, ㉢, ㉣, ㉤ | T1, T2, T3, T4, T5 in the paper |
| D | effect for emotion words − effect for appearance words |
| G | D for human-like actions − D for unexpected events (= T3). In the pilot study: minus D for the baseline |
| 일치 효과 | congruence effect (pilot study: 델타) |
| 늘어난 효과 | added effect |
| 늘어난 효과 (…), 12번 빼고 | added effect without item 12 |
| 노래한 쪽을 더 예상한 문항 | items in which the singer was preferred no matter which object sang |
| 원래 선호의 크기 | size of the original preference (nobody sang) |
| 순서 효과 | effect when the acting object comes first − effect when it comes second |
| 상호작용 | difference between two kinds of action in 순서 효과 |
| 평균 효과의 차이 | difference between two kinds of action in the mean effect |
| 값이 커진 정도 | how much the effect rose when *moved a little* was replaced |
| 낮아진 surprisal | how much lower surprisal was with *moved a little* |
| 어림값 | estimate: effect of the action − effect of *moved a little* |
| 이야기 전체, 누가, 전체-누가, 비율(전체/누가) | influence of the story as a whole, of who sang, their difference, their ratio |
| … 표현 surprisal, … 조각 수, … 일치 효과 | mean surprisal of the action phrases, mean number of tokens, congruence effect for emotion words |
| 행동 안 상관 모든 행동 / 말·마음·몸 | correlation within kinds of action: all five / human-like actions only |
| 겉모습: 사람 같은 행동, 겉모습: 뜻밖의 일 | congruence effect for appearance words: human-like actions, unexpected event |
| ㉢ 가운데 겉모습의 몫 | share of T3 that comes from appearance words |
| 결론, 주로 봄 | planned main comparison |
| 참고 | for reference |
| 탐색 | exploratory |
| 본실험 - 확인, 실험 2 - 확인 | Experiment 2 minus follow-up experiment |
| 네 문항 뺌, 48문항 | without items 12, 28, 38, and 44; with all 48 items |
| 크다 | above zero (there is an effect) |
| 반대 방향 | below zero (reversed) |
| 아직 모른다 | the interval includes zero (undetermined) |
| 비율, 평균, 한 문항 (as decision) | a proportion, a mean, a single item; no decision was made |

Example: in `added_models/results_all5models.csv`, the row `gpt2 | 본실험 | 결론 | ㉠` is T1 of Experiment 2 for GPT-2 small, and `마음: 심리 (나중)` is the effect of thought on emotion words when the acting object came second.

Frequent names inside the scripts: 효과 = effect, 구간 = 95% interval, 요약 / 적기 = summarize and record, 표 = data table, 문항들 = items, 문장들 = texts, 줄 = row, 기록 = records, 읽기 = read, 일치 = congruent.

## 7. Models

| Name in the files | Model on the Hugging Face Hub | Version | Precision |
|---|---|---|---|
| `gpt2` | `openai-community/gpt2` | `607a30d783dfa663caf39e06633721c8d4cfcd7e` | 32-bit |
| `gpt2-medium` | `openai-community/gpt2-medium` | `6dcaa7a952f72f9298047fd5137cd6e4f05f41da` | 32-bit |
| `gpt2-large` | `openai-community/gpt2-large` | `model.safetensors` with SHA-256 `5f47f3e12f91cd33b662ce7e433b6150ad5512b5884a2cee961b50e9c3bbebce` | 32-bit |
| `pythia-410m` | `EleutherAI/pythia-410m` | `9879c9b5f8bea9051dcb0e68dff21493d67e9d4f` | 32-bit |
| `opt-2.7b` | `facebook/opt-2.7b` | `pytorch_model.bin` with SHA-256 `476391562b9b2635c672d15bd69cfa881c5c824ebe89b00fee6c58947541e6e4` | 16-bit |

The weights are not in this package. **OPT-2.7B comes with its own license, which allows noncommercial research only.** Please read the license of each model before you use it.

We used Python 3.12.10, PyTorch 2.8.0 (CUDA 12.8), Transformers 4.57.6, NumPy 2.5.5, pandas 3.1.1, and Matplotlib 3.11.2 on Windows, with a graphics card with 8 GB of memory.

## 8. Measuring surprisal again

1. Install the packages in `requirements.txt`.
2. Make a folder `models` next to this file and download the models into it, for example:
   ```
   hf download openai-community/gpt2 --revision 607a30d783dfa663caf39e06633721c8d4cfcd7e --local-dir models/gpt2
   ```
   The folders must have the names in the first column of the table above.
3. The scripts never overwrite texts or surprisal values. Before you run one, move or rename the file that it writes.
4. Run the scripts inside their folders, in this order:

| Folder | Commands |
|---|---|
| `exp1_exp2` | `python 1_make_texts.py`, `python 2_run_models.py` |
| `followup` | `python 1_make_texts.py`, `python 2_run_models.py` |
| `added_models` | `python 1_run_model.py gpt2-large`, `python 5_run_model_16bit.py opt-2.7b` |
| `exp3` | `python 1_make_texts.py`, then `python 2_run_model.py` with each model name |
| `pilot` | `python round1_1_run_models.py`, `python round2_1_run_models.py` |

OPT-2.7B needs a graphics card. Other hardware or versions may change the values slightly.

5. Run `python run_all_analyses.py` in the main folder. It runs the analyses in the right order.

## 9. License

The code (all `.py` files) is under the MIT License (`LICENSE`). Everything else is under CC BY 4.0 (`LICENSE-DATA.md`). The language models are not included and have their own licenses.
