# Planned analysis of Experiments 1 and 2 (first three models). Writes results.csv.
"""미리 정한 기준에 따라 일치 효과, D, G를 구한다."""
import sys
import numpy as np
import pandas as pd
sys.stdout.reconfigure(encoding="utf-8")
표 = pd.read_csv("surprisal_first3models.csv", dtype={"문항": str})
열쇠 = ["모델", "실험", "문항", "행동", "기준사물", "주어", "순서", "술어종류"]
assert len(표) == 3 * 4820 and not 표.duplicated(열쇠).any() and np.isfinite(표.놀람도).all()
표["일치"] = 표.기준사물 == 표.주어
술어 = pd.read_csv("../items/items48.csv", dtype={"번호": str}).set_index("번호").심리
assert len(술어) == 48 and 술어.value_counts().eq(2).all() and 술어.nunique() == 24
사람행동 = ["말", "마음", "몸"]
기록 = []


def 구간(값, 묶음수, 뽑기수=10000):
    """값을 묶음째 다시 뽑아 평균의 95% 구간을 구한다."""
    rng = np.random.default_rng(20261230)
    return np.percentile(값[rng.integers(0, 묶음수, (뽑기수, 묶음수))].mean(axis=1), [2.5, 97.5])


def 요약(m, 이름, 값, 묶기=False, 결론=False):
    a, b = 구간(값.to_numpy(), len(값)); c = d = np.nan
    if 묶기:                                           # 같은 심리 술어를 쓴 두 문항을 먼저 평균한다
        묶음 = 값.groupby(술어.loc[값.index].to_numpy()).mean().to_numpy(); assert len(묶음) == 24
        c, d = 구간(묶음, 24)
    낮, 높 = np.nanmin([a, c]), np.nanmax([b, d])
    판정 = "크다" if 낮 > 0 else "반대 방향" if 높 < 0 else "아직 모른다"
    뺀평균 = (값.sum() - 값) / (len(값) - 1)
    기록.append([m, "결론" if 결론 else "참고", 이름, 값.mean(), a, b, c, d, (값 > 0).sum(), len(값), 뺀평균.min(), 뺀평균.max(), 판정])


for m, g in 표.groupby("모델"):
    본 = g[g.문항 != "땅콩"]
    def 효과(x, 행동, 종류="심리", 순서=None):
        """문항마다 불일치 평균 - 일치 평균"""
        x = x[(x.행동 == 행동) & (x.술어종류 == 종류) & ((x.순서 == 순서) if 순서 else True)]
        y = x.groupby(["문항", "일치"]).놀람도.mean().unstack()
        return y[False] - y[True]
    한, 둘 = 본[본.실험 == 1], 본[본.실험 == 2]
    # 실험 1
    사랑, 그냥 = 효과(한, "사랑노래"), 효과(한, "그냥노래")
    요약(m, "실험1 사랑 노래", 사랑, 결론=True); 요약(m, "실험1 그냥 노래", 그냥, 결론=True)
    요약(m, "실험1 사랑 노래 - 그냥 노래", 사랑 - 그냥)
    for 노래 in ("사랑노래", "그냥노래"):
        for o in ("먼저", "나중"): 요약(m, f"실험1 {노래} ({o})", 효과(한, 노래, 순서=o))
        칸 = 한[한.행동 == 노래].groupby(["문항", "기준사물", "주어"]).놀람도.mean().unstack(["기준사물", "주어"])
        뒤집힘 = (칸[1, 1] < 칸[1, 2]) & (칸[2, 2] < 칸[2, 1])
        기록.append([m, "참고", f"실험1 {노래}: 노래한 쪽을 더 예상한 문항", 뒤집힘.mean(), *[np.nan] * 4, 뒤집힘.sum(), 48, np.nan, np.nan, "비율"])
    원래 = 한[한.행동 == "노래없음"].groupby(["문항", "주어"]).놀람도.mean().unstack()
    요약(m, "실험1 노래 없음: 원래 선호의 크기", (원래[1] - 원래[2]).abs())
    for 노래 in ("사랑노래", "그냥노래"):
        기록.append([m, "참고", f"땅콩/아몬드 {노래}", 효과(g[g.문항 == "땅콩"], 노래).iloc[0], *[np.nan] * 4, np.nan, 1, np.nan, np.nan, "한 문항"])
    # 실험 2
    심리 = {a: 효과(둘, a) for a in 사람행동 + ["뜻밖", "밋밋"]}; 물리 = {a: 효과(둘, a, "물리") for a in 심리}
    심리["사람"], 물리["사람"] = (sum(x[a] for a in 사람행동) / 3 for x in (심리, 물리))
    D = {a: 심리[a] - 물리[a] for a in 심리}
    요약(m, "실험2 ㉠ 사람: 심리", 심리["사람"], True, True)
    요약(m, "실험2 ㉡ 사람 - 뜻밖: 심리", 심리["사람"] - 심리["뜻밖"], True, True)
    요약(m, "실험2 ㉢ G", D["사람"] - D["뜻밖"], True, True)
    for a in 심리: 요약(m, f"실험2 {a}: 심리", 심리[a], True); 요약(m, f"실험2 {a}: 물리", 물리[a], True)
    for a in 사람행동: 요약(m, f"실험2 {a} - 뜻밖: 심리", 심리[a] - 심리["뜻밖"], True); 요약(m, f"실험2 {a}: G", D[a] - D["뜻밖"], True)
    요약(m, "실험2 사람 - 밋밋: 심리", 심리["사람"] - 심리["밋밋"], True); 요약(m, "실험2 밋밋과 비교한 G", D["사람"] - D["밋밋"], True)
    for o in ("먼저", "나중"):
        요약(m, f"실험2 사람 - 뜻밖: 심리 ({o})", sum(효과(둘, a, 순서=o) for a in 사람행동) / 3 - 효과(둘, "뜻밖", 순서=o), True)

끝 = pd.DataFrame(기록, columns="모델 쓰임 비교 평균 아래 위 묶음아래 묶음위 양수문항 문항수 하나뺀최소 하나뺀최대 판정".split())
끝.to_csv("results.csv", index=False, encoding="utf-8-sig")
print(끝.round(2).to_string(index=False))
행동 = pd.read_csv("phrase_surprisal.csv")
print("\n행동 표현 자체의 놀람도 (비트)"); print(행동.groupby(["모델", "행동"]).놀람도.mean().unstack().round(1))
