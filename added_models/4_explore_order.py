# Exploratory analysis of order in Experiment 1. Prints 4_explore_order_output.txt.
"""탐색: 결과를 본 뒤에 정한 분석. 노래의 효과와 먼저 나온 사물의 이점을 나눈다.
노래한 사물이 먼저 = 노래 + 이점, 나중 = 노래 - 이점 이라고 보면, 노래 = 두 값의 평균, 이점 = 차이의 절반이다."""
import sys, pathlib
import numpy as np
import pandas as pd
sys.stdout.reconfigure(encoding="utf-8")
읽기 = lambda p: pd.read_csv(p, dtype={"문항": str})
표 = pd.concat([읽기("../exp1_exp2/surprisal_first3models.csv"), *map(읽기, sorted(pathlib.Path(".").glob("surprisal_exp1_exp2_*.csv")))])
표 = 표[(표.실험 == 1) & (표.문항 != "땅콩")].assign(일치=lambda x: x.기준사물 == x.주어)
def 줄(x):
    x = x.to_numpy(); r = np.random.default_rng(20261230); a, b = np.percentile(x[r.integers(0, 48, (10000, 48))].mean(1), [2.5, 97.5])
    return f"{x.mean():+.2f} [{a:+.2f}, {b:+.2f}]"
for m in ("gpt2", "gpt2-medium", "gpt2-large", "pythia-410m", "opt-2.7b"):
    g = 표[표.모델 == m]
    for a in ("사랑노래", "그냥노래"):
        y = g[g.행동 == a].groupby(["문항", "순서", "일치"]).놀람도.mean().unstack(); e = (y[False] - y[True]).unstack()
        print(f"{m:<12}{a}  먼저 {줄(e.먼저)}  나중 {줄(e.나중)}  | 노래 {줄((e.먼저 + e.나중) / 2)}  먼저 나온 이점 {줄((e.먼저 - e.나중) / 2)}")
    # 아무도 노래하지 않을 때: 두 번째 사물 - 첫 번째 사물. '먼저'는 사물1이 먼저 나온다
    n = g[g.행동 == "노래없음"].copy(); n["첫째"] = (n.주어 == 1) == (n.순서 == "먼저")
    z = n.groupby(["문항", "첫째"]).놀람도.mean().unstack(); print(f"{'':<12}노래없음  먼저 나온 이점 {줄((z[False] - z[True]))}")
