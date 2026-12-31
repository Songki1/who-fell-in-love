# Order differences in Experiment 1 (exploratory), Experiment 2 minus follow-up for unexpected events, and the follow-up without items 12, 28, 38, and 44 (both planned). Writes results.csv.
"""원자료는 읽기만 하고, 값은 results.csv에 쓴다.
1) 순서 차이(탐색)  2) 뜻밖의 일: 실험 2 - 확인 실험(미리 정함)  3) 네 문항을 뺀 1~7(미리 정함)"""
import pathlib, numpy as np, pandas as pd
본 = pathlib.Path(__file__).resolve().parents[2]
읽기 = lambda p: pd.read_csv(p, dtype={"문항": str})
M = ["gpt2", "gpt2-medium", "gpt2-large", "pythia-410m", "opt-2.7b"]
더한 = ("gpt2-large", "opt-2.7b")
표1 = pd.concat([읽기(본/"exp1_exp2/surprisal_first3models.csv"), *[읽기(본/f"added_models/surprisal_exp1_exp2_{m}.csv") for m in 더한]])
표2 = pd.concat([읽기(본/f"followup/surprisal_{m}.csv") for m in M if m not in 더한] + [읽기(본/f"added_models/surprisal_followup_{m}.csv") for m in 더한])
술어 = pd.read_csv(본/"items/items48.csv", dtype={"번호": str}).set_index("번호").심리

def 효과(g):            # 문항마다: 다른 사물이 주어일 때 - 행동한 사물이 주어일 때
    y = g.assign(일치=g.기준사물 == g.주어).groupby(["문항", "일치"]).놀람도.mean().unstack()
    return y[False] - y[True]
def 구간(x):
    x = x.to_numpy(); r = np.random.default_rng(20261230)
    return np.percentile(x[r.integers(0, len(x), (10000, len(x)))].mean(1), [2.5, 97.5])
기록 = []
def 적기(m, 상대, 쓰임, 비교, x, 묶음=True):
    칸 = [구간(x)] + ([구간(x.groupby(술어[x.index]).mean())] if 묶음 else [])
    lo, hi = min(c[0] for c in 칸), max(c[1] for c in 칸)
    기록.append([m, 상대, 쓰임, 비교, x.mean(), lo, hi, len(x), "크다" if lo > 0 else "반대 방향" if hi < 0 else "아직 모른다"])

for m in M:
    e = 표1[(표1.모델 == m) & (표1.실험 == 1) & (표1.문항 != "땅콩")]
    for a in ("사랑노래", "그냥노래"):
        g = e[e.행동 == a]; 적기(m, "실험1", "탐색: 순서", a, 효과(g[g.순서 == "먼저"]) - 효과(g[g.순서 == "나중"]), False)
    n = e[e.행동 == "노래없음"]; n = n.assign(첫째=(n.주어 == 1) == (n.순서 == "먼저")).groupby(["문항", "첫째"]).놀람도.mean().unstack()
    적기(m, "실험1", "탐색: 순서", "노래없음", n[False] - n[True], False)
    뜻 = 효과(표1[(표1.모델 == m) & (표1.실험 == 2) & (표1.행동 == "뜻밖") & (표1.술어종류 == "심리")])
    for s in ("그대로", "벽"):
        g = 표2[(표2.모델 == m) & (표2.상대 == s)]
        E = {(a, k): 효과(g[(g.행동 == a) & (g.술어종류 == k)]) for a in ("말", "마음", "몸", "뜻밖", "조금") for k in ("심리", "물리")}
        사 = {k: (E["말", k] + E["마음", k] + E["몸", k]) / 3 for k in ("심리", "물리")}
        D = {k: 사[k] - E["뜻밖", k] for k in 사}
        적기(m, s, "실험 2 - 확인", "뜻밖", 뜻 - E["뜻밖", "심리"])
        for k, x in {"㉠": 사["심리"], "㉡": D["심리"], "㉢": D["심리"] - D["물리"], **{a: E[a, "심리"] for a in ("말", "마음", "뜻밖", "조금")}}.items():
            적기(m, s, "48문항", k, x); 적기(m, s, "네 문항 뺌", k, x.drop(["12", "28", "38", "44"]))
pd.DataFrame(기록, columns="모델 상대 쓰임 비교 평균 아래 위 문항수 판정".split()).to_csv(pathlib.Path(__file__).with_name("results.csv"), index=False, encoding="utf-8-sig")
