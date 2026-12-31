# Exploratory: why were the effects of unexpected events and minor motion negative in Experiment 2? Writes results.csv.
"""탐색 분석: 실험 2의 뜻밖의 일과 밋밋한 움직임에서 왜 음수가 나왔나.
모든 값은 감정 표현의 값이다. 구간은 앞의 분석과 같다(48문항, 24묶음 가운데 더 넓은 끝)."""
import pathlib, sys
import numpy as np, pandas as pd
sys.stdout.reconfigure(encoding="utf-8")
읽기 = lambda p: pd.read_csv(p, dtype={"문항": str})
본 = pd.concat([읽기("../../exp1_exp2/surprisal_first3models.csv"), *map(읽기, sorted(pathlib.Path("../../added_models").glob("surprisal_exp1_exp2_*.csv")))])
확 = pd.concat([읽기(p) for p in [*sorted(pathlib.Path("../../followup").glob("surprisal_*.csv")), *sorted(pathlib.Path("../../added_models").glob("surprisal_followup_*.csv"))]])
본 = 본[본.실험 == 2].assign(상대="본실험")
표 = pd.concat([본, 확], ignore_index=True); 표 = 표[표.술어종류 == "심리"]; 표["일치"] = 표.기준사물 == 표.주어
술어 = pd.read_csv("../../items/items48.csv", dtype={"번호": str}).set_index("번호").심리
기록 = []


def 구간(값):
    rng = np.random.default_rng(20261230); n = len(값)
    return np.percentile(값[rng.integers(0, n, (10000, n))].mean(axis=1), [2.5, 97.5])


def 적기(m, 행동, 상대, 무엇, 값):
    a, b = 구간(값.to_numpy()); c, d = 구간(값.groupby(술어.loc[값.index].to_numpy()).mean().to_numpy()); a, b = min(a, c), max(b, d)
    기록.append([m, 행동, 상대, 무엇, 값.mean(), a, b, "크다" if a > 0 else "반대 방향" if b < 0 else "아직 모른다"])


for m in ("gpt2", "gpt2-medium", "gpt2-large", "pythia-410m", "opt-2.7b"):
    g = 표[표.모델 == m].groupby(["상대", "행동", "문항", "일치"]).놀람도.mean().unstack()
    효과 = lambda s, a: g.loc[(s, a)][False] - g.loc[(s, a)][True]          # 일치 효과
    for a in ("뜻밖", "밋밋"):
        적기(m, a, "본실험", "일치 효과", 효과("본실험", a))
        for s in ("그대로", "벽"):
            적기(m, a, s, "일치 효과", 효과(s, a))
            적기(m, a, s, "값이 커진 정도", 효과(s, a) - 효과("본실험", a))
            # moved a little로 바뀌면 surprisal이 얼마나 낮아지나: 다른 사물 / 그 행동을 한 사물
            적기(m, a, s, "낮아진 surprisal: 다른 사물", g.loc[(s, a)][False] - g.loc[("본실험", a)][False])
            적기(m, a, s, "낮아진 surprisal: 행동한 사물", g.loc[(s, a)][True] - g.loc[("본실험", a)][True])
            적기(m, a, s, "어림값(효과 - moved의 효과)", 효과(s, a) - 효과(s, "조금"))
            적기(m, a, s, "본실험 - 어림값", 효과("본실험", a) - 효과(s, a) + 효과(s, "조금"))
    for s in ("그대로", "벽"): 적기(m, "조금", s, "일치 효과", 효과(s, "조금"))
끝 = pd.DataFrame(기록, columns="모델 행동 상대 무엇 평균 아래 위 판정".split()); 끝.to_csv("results.csv", index=False, encoding="utf-8-sig")
# 이미 보고한 값과 같은지 확인
옛 = pd.read_csv("../../added_models/results_all5models.csv").set_index(["모델", "상대", "비교"])
for r in 끝[끝.무엇 == "일치 효과"].itertuples():
    o = 옛.loc[(r.모델, r.상대, f"{r.행동}: 심리")]; assert abs(o.평균 - r.평균) < 1e-9 and abs(o.아래 - r.아래) < 1e-9 and o.판정 == r.판정
print("보고한 값과 같음")
끝["글"] = 끝.평균.map("{:+.2f}".format) + 끝.판정.map({"크다": "", "반대 방향": "↓", "아직 모른다": "?"})
print(끝.pivot_table(index=["행동", "무엇", "상대"], columns="모델", values="글", aggfunc="first", sort=False).to_string())
