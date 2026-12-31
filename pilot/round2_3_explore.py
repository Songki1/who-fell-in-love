# Pilot, round 2: additional checks. Prints round2_3_explore_output.txt.
"""2차 결과를 여러 방향에서 다시 확인한다: 1차와 같은 값인지, 순서의 영향, 문항 하나의 영향, 확률 배수."""
import sys
import numpy as np
import pandas as pd
sys.stdout.reconfigure(encoding="utf-8")
d = pd.read_csv("round2_surprisal.csv"); d["일치"] = d.단서 == d.주어
옛 = pd.read_csv("round1_surprisal.csv"); 옛 = 옛[옛.실험 == "실험2"]
합 = d.merge(옛, on=["모델", "앞글", "목표"], suffixes=("", "_1차"))
print("1차와 겹치는 줄", len(합), "| 가장 큰 차이(비트)", (합.놀람도 - 합.놀람도_1차).abs().max())

델타 = d.pivot_table(index=["모델", "문항", "순서"], columns=["술어종류", "문맥", "일치"], values="놀람도")
심리 = pd.DataFrame({c: 델타["심리", c, False] - 델타["심리", c, True] for c in ("말", "마음", "몸", "비의인화")})
물리 = pd.DataFrame({c: 델타["물리", c, False] - 델타["물리", c, True] for c in 심리})
print("\n순서별 심리 델타"); print(심리.groupby(["모델", "순서"]).mean().round(2))
print("\n기준 문맥을 뺀 심리 델타(순서별)와 95% 신뢰구간")
rng = np.random.default_rng(20261224); 뽑기 = rng.integers(0, 12, (10000, 12))
for m in 심리.index.levels[0]:
    for c in ("말", "마음", "몸"):
        for o in ("먼저", "나중"):
            v = (심리[c] - 심리["비의인화"]).loc[m].xs(o, level="순서").values
            a, b = np.percentile(v[뽑기].mean(axis=1), [2.5, 97.5]); print(f"  {m} {c} {o} {v.mean():+.2f} [{a:+.2f}, {b:+.2f}]")
print("\nG에서 문항을 하나씩 뺀 평균의 범위")
G = (심리 - 물리).groupby(["모델", "문항"]).mean(); G = G.sub(G["비의인화"], axis=0)
for m in G.index.levels[0]:
    for c in ("말", "마음", "몸"):
        v = G.loc[m][c]; 뺀 = [v.drop(i).mean() for i in v.index]; print(f"  {m} {c} {min(뺀):+.2f} ~ {max(뺀):+.2f}")
print("\n감정 표현의 확률이 기준 문맥의 몇 배인가")
s = d[d.술어종류 == "심리"].groupby(["모델", "일치", "문맥"]).놀람도.mean().unstack()
print((2 ** s[["말", "마음", "몸"]].rsub(s.비의인화, axis=0)).round(1))
