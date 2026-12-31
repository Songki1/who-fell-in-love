# The same analysis for all five models (Experiments 1 and 2, follow-up). First checks that the values reported earlier for the first three models come out the same. Writes results_all5models.csv.
"""모든 모델의 본실험과 확인 실험을 같은 방법으로 분석한다."""
import pathlib, sys
import numpy as np
import pandas as pd
sys.stdout.reconfigure(encoding="utf-8")
읽기 = lambda p: pd.read_csv(p, dtype={"문항": str})
본 = pd.concat([읽기("../exp1_exp2/surprisal_first3models.csv"), *map(읽기, sorted(pathlib.Path(".").glob("surprisal_exp1_exp2_*.csv")))])
확 = pd.concat([읽기(p) for d in ("../followup", ".") for p in sorted(pathlib.Path(d).glob("surprisal_followup_*.csv" if d == "." else "surprisal_*.csv"))])
본["상대"] = "본실험"; 확["실험"] = 2
표 = pd.concat([본, 확], ignore_index=True); 표["일치"] = 표.기준사물 == 표.주어
assert 표.groupby("모델").size().eq(4820 + 9216).all() and np.isfinite(표.놀람도).all()
assert not 표.duplicated(["모델", "실험", "상대", "문항", "행동", "기준사물", "주어", "순서", "술어종류"]).any()
술어 = pd.read_csv("../items/items48.csv", dtype={"번호": str}).set_index("번호").심리
사람 = ["말", "마음", "몸"]; 기록 = []


def 구간(값):
    rng = np.random.default_rng(20261230); n = len(값)
    return np.percentile(값[rng.integers(0, n, (10000, n))].mean(axis=1), [2.5, 97.5])


def 요약(m, 상대, 쓰임, 이름, 값, 묶기):
    a, b = 구간(값.to_numpy())
    if 묶기:
        c, d = 구간(값.groupby(술어.loc[값.index].to_numpy()).mean().to_numpy()); a, b = min(a, c), max(b, d)
        assert 술어.value_counts().eq(2).all()
    기록.append([m, 상대, 쓰임, 이름, 값.mean(), a, b, (값 > 0).sum(), "크다" if a > 0 else "반대 방향" if b < 0 else "아직 모른다"])


def 효과(g, 행동, 종류="심리", 순서=None):
    x = g[(g.행동 == 행동) & (g.술어종류 == 종류) & ((g.순서 == 순서) if 순서 else True)]
    y = x.groupby(["문항", "일치"]).놀람도.mean().unstack()
    return y[False] - y[True]                                      # 불일치 - 일치


for m, g in 표.groupby("모델"):
    한 = g[(g.실험 == 1) & (g.문항 != "땅콩")]
    for a in ("사랑노래", "그냥노래"):
        요약(m, "실험1", "결론", a, 효과(한, a), False)
        for o in ("먼저", "나중"): 요약(m, "실험1", "참고", f"{a} ({o})", 효과(한, a, 순서=o), False)
        칸 = 한[한.행동 == a].groupby(["문항", "기준사물", "주어"]).놀람도.mean().unstack(["기준사물", "주어"])
        뒤 = int(((칸[1, 1] < 칸[1, 2]) & (칸[2, 2] < 칸[2, 1])).sum())
        기록.append([m, "실험1", "참고", f"{a}: 노래한 쪽을 더 예상한 문항", 뒤 / 48, np.nan, np.nan, 뒤, "비율"])
        기록.append([m, "실험1", "참고", f"땅콩/아몬드 {a}", 효과(g[g.문항 == "땅콩"], a).iloc[0], np.nan, np.nan, np.nan, "한 문항"])
        for 받, 말 in ((True, "노래한 사물"), (False, "다른 사물")):
            기록.append([m, "실험1", "참고", f"{a}: {말}의 놀람도", 한[(한.행동 == a) & (한.일치 == 받)].놀람도.mean(), np.nan, np.nan, np.nan, "평균"])
    기록.append([m, "실험1", "참고", "노래없음의 놀람도", 한[한.행동 == "노래없음"].놀람도.mean(), np.nan, np.nan, np.nan, "평균"])
    for s in ("본실험", "그대로", "벽"):
        둘 = g[(g.실험 == 2) & (g.상대 == s)]
        심, 물 = ({a: 효과(둘, a, k) for a in 둘.행동.unique()} for k in ("심리", "물리"))
        사심, 사물 = (sum(x[a] for a in 사람) / 3 for x in (심, 물))
        for k, x in {"㉠": 사심, "㉡": 사심 - 심["뜻밖"], "㉢": (사심 - 사물) - (심["뜻밖"] - 물["뜻밖"])}.items(): 요약(m, s, "결론", k, x, True)
        for a in 심:
            요약(m, s, "결론" if s != "본실험" and a in ("말", "마음") else "참고", f"{a}: 심리", 심[a], True); 요약(m, s, "참고", f"{a}: 물리", 물[a], True)
            for o in ("먼저", "나중"): 요약(m, s, "참고", f"{a}: 심리 ({o})", 효과(둘, a, 순서=o), True)
끝 = pd.DataFrame(기록, columns="모델 상대 쓰임 비교 평균 아래 위 양수문항 판정".split())

# 이미 보고한 값과 같은지 확인한다
새 = 끝.set_index(["모델", "상대", "비교"]); 맞음 = 0
옛 = pd.read_csv("../followup/results.csv"); 옛 = 옛[옛.쓰임.isin(["주로 봄", "참고"]) & 옛.상대.isin(["본실험", "그대로", "벽"])]
이름 = {"㉠ 사람: 심리": "㉠", "㉡ 사람 - 뜻밖: 심리": "㉡", "㉢ G": "㉢"}
for r in 옛.itertuples():
    n = 새.loc[(r.모델, r.상대, 이름.get(r.비교, r.비교))]
    assert abs(n.평균 - r.평균) < 1e-9 and abs(n.아래 - r.아래) < 1e-9 and abs(n.위 - r.위) < 1e-9 and n.판정 == r.판정, r; 맞음 += 1
옛 = pd.read_csv("../exp1_exp2/results.csv").set_index(["모델", "비교"])
for m in ("gpt2", "gpt2-medium", "pythia-410m"):
    for a, b in (("사랑노래", "실험1 사랑 노래"), ("그냥노래", "실험1 그냥 노래")):
        assert abs(새.loc[(m, "실험1", a)].평균 - 옛.loc[(m, b)].평균) < 1e-9; 맞음 += 1
print("이전에 보고한 값", 맞음, "개와 모두 같음")
끝.to_csv("results_all5models.csv", index=False, encoding="utf-8-sig")
for m in [x for x in 표.모델.unique() if x not in ("gpt2", "gpt2-medium", "pythia-410m")]: print(끝[끝.모델 == m].round(2).to_string(index=False))
