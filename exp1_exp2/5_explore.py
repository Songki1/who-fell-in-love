# Exploratory analysis, decided after seeing the results. Prints 5_explore_output.txt.
"""탐색: 결과를 본 뒤에 정한 분석. 결론의 판정에는 쓰지 않는다."""
import sys
import numpy as np
import pandas as pd
sys.stdout.reconfigure(encoding="utf-8")
표 = pd.read_csv("surprisal_first3models.csv", dtype={"문항": str}); 표 = 표[표.문항 != "땅콩"]
표["받음"] = 표.기준사물 == 표.주어
문항 = pd.read_csv("../items/items48.csv", dtype={"번호": str}).set_index("번호")
행동값 = pd.read_csv("phrase_surprisal.csv", dtype={"문항": str}).groupby(["모델", "문항", "행동"]).놀람도.mean()


def 줄(이름, x):
    x = np.asarray(x, float); r = np.random.default_rng(20261230)
    a, b = np.percentile(x[r.integers(0, len(x), (10000, len(x)))].mean(1), [2.5, 97.5])
    print(f"  {이름:<34}{x.mean():+.2f} [{a:+.2f}, {b:+.2f}]  {(x > 0).sum()}/{len(x)}")


for m, g in 표.groupby("모델"):
    print(m)
    한 = g[g.실험 == 1]; 없음 = 한[한.행동 == "노래없음"].groupby("문항").놀람도.mean()
    for a in ("사랑노래", "그냥노래"):
        for 받 in (True, False):
            줄(f"{a}: {'노래한' if 받 else '다른'} 사물, 노래 없음보다 낮아진 양", 없음 - 한[(한.행동 == a) & (한.받음 == 받)].groupby("문항").놀람도.mean())
    둘 = g[(g.실험 == 2) & (g.술어종류 == "심리")]
    v = 둘.groupby(["문항", "행동", "받음"]).놀람도.mean().unstack(["행동", "받음"])
    for a in ("말", "마음", "몸", "뜻밖"):
        for 받 in (True, False): 줄(f"{a}: {'그 행동을 한' if 받 else '다른'} 사물, 밋밋보다 낮아진 양", v["밋밋", 받] - v[a, 받])
    효 = pd.DataFrame({a: v[a, False] - v[a, True] for a in ("말", "마음", "몸", "뜻밖", "밋밋")})
    for a in ("말", "마음"):
        동사 = 문항[a].str.split().str[0].loc[효.index]
        print("  동사별", a, 효[a].groupby(동사.to_numpy()).mean().round(2).to_dict())
    for a in 효:
        x = 행동값[m].unstack()[a].loc[효.index]
        print(f"  {a}: 행동의 놀람도와 심리 효과의 순위 상관 {x.rank().corr(효[a].rank()):+.2f}", end=";")
    x = 행동값[m].unstack().loc[효.index]
    겹 = (x["몸"] - x["뜻밖"]).abs() < 5
    print(f"\n  몸과 뜻밖의 놀람도 차이가 5비트 미만인 문항 {겹.sum()}개: 몸 - 뜻밖 {(효.몸 - 효.뜻밖)[겹].mean():+.2f}\n")
