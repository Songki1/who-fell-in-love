# Pilot, round 1: additional checks. Prints round1_3_explore_output.txt.
"""두 사물의 감정 예측이 기준 문맥보다 각각 얼마나 쉬워졌는지, 순서별로 선호가 뒤집혔는지 본다."""
import sys
import pandas as pd
sys.stdout.reconfigure(encoding="utf-8")
d = pd.read_csv("round1_surprisal.csv")
d = d[d.문맥 != "중립"].copy()
d["단서받음"] = d.단서 == d.주어
s = d[(d.실험 == "실험2") & (d.술어종류 == "심리")].groupby(["모델", "단서받음", "문맥"]).놀람도.mean().unstack()
s["쉬워진 비트"] = s.비의인화 - s.의인화
s["확률 배수"] = 2 ** s["쉬워진 비트"]      # 1비트 쉬워지면 확률은 2배
print(s.round(2))
for m, g in d[d.실험 == "실험1"].groupby("모델"):
    p = g.pivot_table(index=["문항", "순서"], columns=["단서", "주어"], values="놀람도")
    뒤집힘 = ((p[1][2] > p[1][1]) & (p[2][1] > p[2][2])).unstack()
    print(m, 뒤집힘.sum().to_dict(), "두 순서 모두:", int(뒤집힘.all(axis=1).sum()))
