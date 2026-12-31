# Exploratory analysis, decided after seeing the results. Prints 5_explore_output.txt.
"""탐색: 확인 실험의 결과를 본 뒤에 정한 분석. 판정에는 쓰지 않는다."""
import sys
import numpy as np
import pandas as pd
sys.stdout.reconfigure(encoding="utf-8")
묶음 = pd.read_csv("../items/items48.csv", dtype={"번호": str}).set_index("번호").심리


def 효과(t):
    t = t[t.술어종류 == "심리"].assign(일치=lambda x: x.기준사물 == x.주어)
    y = t.groupby(["문항", "행동", "일치"]).놀람도.mean().unstack()
    return (y[False] - y[True]).unstack("행동")


def 줄(이름, x):
    def 구간(v):
        r = np.random.default_rng(20261230); return np.percentile(v[r.integers(0, len(v), (10000, len(v)))].mean(1), [2.5, 97.5])
    a, b = 구간(x.to_numpy()); c, d = 구간(x.groupby(묶음.loc[x.index].to_numpy()).mean().to_numpy())
    print(f"  {이름:<30}{x.mean():+.2f} [{min(a, c):+.2f}, {max(b, d):+.2f}]  {(x > 0).sum()}/48")


옛 = pd.read_csv("../exp1_exp2/surprisal_first3models.csv", dtype={"문항": str}); 옛 = 옛[옛.실험 == 2]
for m in ("gpt2", "gpt2-medium", "pythia-410m"):
    새, 본 = pd.read_csv(f"surprisal_{m}.csv", dtype={"문항": str}), 효과(옛[옛.모델 == m])
    for s in ("그대로", "벽"):
        e = 효과(새[새.상대 == s]); print(m, s)
        for a in ("말", "마음", "몸", "뜻밖"): 줄(f"{a} - 조금", e[a] - e.조금)
        줄("몸 - 뜻밖", e.몸 - e.뜻밖); 줄("몸 - 밋밋", e.몸 - e.밋밋)
        # 두 사물의 효과를 그냥 뺀 값으로 본실험을 얼마나 맞히는가
        for a in ("말", "마음", "몸", "뜻밖", "밋밋"): print(f"  {a}: 본실험 {본[a].mean():+.2f}, ({a} - 조금)으로 어림 {(e[a] - e.조금).mean():+.2f}")
