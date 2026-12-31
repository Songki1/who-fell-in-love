# Planned analysis of Experiment 3 (all five models). Writes results.csv.
"""실험 3의 일치 효과와 '늘어난 효과'를 구한다."""
import pathlib, sys
import numpy as np, pandas as pd
sys.stdout.reconfigure(encoding="utf-8")
표 = pd.concat([pd.read_csv(p, dtype={"문항": str}) for p in sorted(pathlib.Path(".").glob("surprisal_*.csv"))], ignore_index=True)
assert 표.groupby("모델").size().eq(4992).all() and np.isfinite(표.놀람도).all()
표["일치"] = 표.행동한사물 == 표.주어
술어 = pd.read_csv("../items/items48.csv", dtype={"번호": str}).set_index("번호").심리
assert 술어.value_counts().eq(2).all()
기록 = []


def 구간(값):
    rng = np.random.default_rng(20261230); n = len(값)
    return np.percentile(값[rng.integers(0, n, (10000, n))].mean(axis=1), [2.5, 97.5])


def 요약(m, 쓰임, 비교, 무엇, 값, 묶기):
    a, b = 구간(값.to_numpy()); c = d = np.nan; a0, b0 = a, b
    if 묶기:                                  # 같은 감정 표현을 쓴 두 문항을 묶은 구간도 본다
        c, d = 구간(값.groupby(술어.loc[값.index].to_numpy()).mean().to_numpy()); a, b = min(a, c), max(b, d)
    기록.append([m, 쓰임, 비교, 무엇, 값.mean(), a, b, a0, b0, c, d, int((값 > 0).sum()), "크다" if a > 0 else "반대 방향" if b < 0 else "아직 모른다"])


def 효과(g, 묶음, 행동, 틀, 종류="심리"):         # 다른 사물 - 행동한 사물 (문항마다 값 하나)
    x = g[(g.묶음 == 묶음) & (g.행동 == 행동) & (g.술어종류 == 종류) & g.틀.isin(틀)]
    y = x.groupby(["문항", "일치"]).놀람도.mean().unstack()
    return y[False] - y[True]


틀들 = {"평균": ["멀리", "바로앞"], "멀리": ["멀리"], "바로앞": ["바로앞"]}
for m, g in 표.groupby("모델"):
    for t, 틀 in 틀들.items():
        e = {a: 효과(g, "노래", a, 틀) for a in ("사랑노래", "그냥노래", "가만히")}
        for a in e: 요약(m, "참고", f"일치 효과 ({t})", f"노래: {a}", e[a], False)
        for a in ("사랑노래", "그냥노래"): 요약(m, "참고" if t == "바로앞" else "결론", f"늘어난 효과 ({t})", a, e[a] - e["가만히"], False)
        for 종류 in ("심리", "물리"):
            e = {a: 효과(g, "행동", a, 틀, 종류) for a in ("말", "마음", "몸", "뜻밖", "가만히")}
            e["사람"] = (e["말"] + e["마음"] + e["몸"]) / 3
            for a in e: 요약(m, "참고", f"일치 효과 ({t})", f"행동: {a} {종류}", e[a], True)
            for a in ("사람", "말", "마음", "몸", "뜻밖"):
                요약(m, "결론" if a == "사람" and 종류 == "심리" and t != "바로앞" else "참고", f"늘어난 효과 ({t})", f"{a} {종류}", e[a] - e["가만히"], True)
            요약(m, "참고", f"사람 - 뜻밖 ({t})", 종류, e["사람"] - e["뜻밖"], True)
            if 종류 == "심리": 요약(m, "참고", f"늘어난 효과 ({t}), 12번 빼고", "사람 심리", (e["사람"] - e["가만히"]).drop("12"), False)
끝 = pd.DataFrame(기록, columns="모델 쓰임 비교 무엇 평균 아래 위 문항아래 문항위 묶음아래 묶음위 양수문항 판정".split())
끝.to_csv("results.csv", index=False, encoding="utf-8-sig")
빼기전 = 끝[(끝.비교 == "일치 효과 (멀리)") & 끝.무엇.isin(["노래: 사랑노래", "노래: 그냥노래", "행동: 사람 심리"])]
print(pd.concat([끝[끝.쓰임 == "결론"], 빼기전]).iloc[:, [0, 2, 3, 4, 5, 6, 11, 12]].round(3).to_string(index=False))
