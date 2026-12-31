# Exploratory: does the influence of order differ between kinds of action? Writes results.csv and results_by_verb.csv.
"""행동에 따라 순서의 영향이 다른가? (결과를 본 뒤에 하는 탐색 분석)
순서 효과 = (먼저 나올 때의 일치 효과) - (나중에 나올 때의 일치 효과)
상호작용 = 두 행동의 순서 효과의 차이"""
import sys
import numpy as np, pandas as pd
sys.stdout.reconfigure(encoding="utf-8")

모델들 = ["gpt2", "gpt2-medium", "gpt2-large", "pythia-410m", "opt-2.7b"]
큰모델 = ["gpt2-large", "opt-2.7b"]
본 = pd.concat([pd.read_csv("../../exp1_exp2/surprisal_first3models.csv")] + [pd.read_csv(f"../../added_models/surprisal_exp1_exp2_{m}.csv") for m in 큰모델])
본 = 본[본.실험.astype(str) == "2"].assign(상대="조금 움직임")
확인 = pd.concat([pd.read_csv(f"../../added_models/surprisal_followup_{m}.csv" if m in 큰모델 else f"../../followup/surprisal_{m}.csv") for m in 모델들])
d = pd.concat([본, 확인]); d = d[d.술어종류 == "심리"].copy()
d["문항"] = d.문항.astype(int)
감정 = d.drop_duplicates("문항").set_index("문항").목표.sort_index()      # 문항마다 쓴 감정 표현
assert len(감정) == 48 and 감정.nunique() == 24

# 문항마다 일치 효과를 구한다: 다른 사물이 주어일 때 - 기준 사물이 주어일 때
d["맞음"] = d.기준사물.astype(str) == d.주어.astype(str)
g = d.groupby(["모델", "상대", "행동", "순서", "문항", "맞음"]).놀람도.mean().unstack()
E = (g[False] - g[True]).unstack("문항")

rng = np.random.default_rng(20261230)
문항뽑기 = rng.integers(0, 48, (10000, 48))
묶음 = np.array([np.flatnonzero(감정.values == s) for s in sorted(감정.unique())])   # 24묶음 x 2문항
묶음뽑기 = 묶음[rng.integers(0, 24, (10000, 24))].reshape(10000, 48)

def 잰다(v):
    구간 = [np.percentile(v[뽑기].mean(1), [2.5, 97.5]) for 뽑기 in (문항뽑기, 묶음뽑기)]
    아래, 위 = min(k[0] for k in 구간), max(k[1] for k in 구간)
    return v.mean(), 아래, 위, "크다" if 아래 > 0 else "반대 방향" if 위 < 0 else "아직 모른다"

줄 = []
for m in 모델들:
    for 상 in ["조금 움직임", "그대로", "벽"]:
        e = lambda 행, 순: E.loc[(m, 상, 행, 순)].values
        순서 = {행: e(행, "먼저") - e(행, "나중") for 행 in ("말", "마음", "몸")}
        평균 = {행: (e(행, "먼저") + e(행, "나중")) / 2 for 행 in ("말", "마음", "몸")}
        for 행 in 순서: 줄.append([m, 상, "순서 효과", 행, *잰다(순서[행])])
        for a, b in (("몸", "마음"), ("몸", "말"), ("말", "마음")):
            줄.append([m, 상, "상호작용", f"{a} - {b}", *잰다(순서[a] - 순서[b])])
        for a, b in (("마음", "몸"), ("말", "몸"), ("마음", "말")):
            줄.append([m, 상, "평균 효과의 차이", f"{a} - {b}", *잰다(평균[a] - 평균[b])])
r = pd.DataFrame(줄, columns=["모델", "상대", "무엇", "비교", "평균", "아래", "위", "판정"])
r.to_csv("results.csv", index=False, encoding="utf-8-sig")

# 동사마다 나누어 본다 (문항 16개씩)
동사 = d[d.행동.isin(["말", "마음"])].copy()
동사["동사"] = 동사.앞글.str.extract(r"\b(talked|asked|spoke|thought|dreamed|wondered) about", expand=False)
assert 동사.동사.notna().all()
h = 동사.groupby(["모델", "상대", "동사", "순서", "문항", "맞음"]).놀람도.mean().unstack()
h = (h[False] - h[True]).groupby(["모델", "상대", "동사", "순서"]).mean()
h.to_csv("results_by_verb.csv", encoding="utf-8-sig")

pd.set_option("display.width", 200); pd.set_option("display.max_rows", 200)
for 무엇 in r.무엇.unique():
    x = r[r.무엇 == 무엇]; print("\n##", 무엇, x.groupby("비교").판정.value_counts().to_dict())
    x = x.assign(값=x.apply(lambda q: f"{q.평균:.2f} [{q.아래:.2f}, {q.위:.2f}]" + {"크다": "", "반대 방향": "↓", "아직 모른다": "?"}[q.판정], axis=1))
    print(x.pivot(index=["비교", "상대"], columns="모델", values="값")[모델들].to_string())
print("\n## 동사별: 가장 작은 값과 0 이하의 수 (모델 5 x 상대 3 x 순서 2 = 30)")
print(h.groupby("동사").agg(["min", "mean", "max", lambda v: (v <= 0).sum()]).round(2).to_string())
print(h[h <= 0].round(2).to_string())
