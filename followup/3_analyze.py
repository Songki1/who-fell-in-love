# Planned analysis of the follow-up experiment (first three models), compared with Experiment 2. Writes results.csv.
"""미리 정한 기준에 따라 분석하고, 본실험의 값과 견준다."""
import sys
import numpy as np
import pandas as pd
sys.stdout.reconfigure(encoding="utf-8")
모델들 = ["gpt2", "gpt2-medium", "pythia-410m"]
새 = pd.concat([pd.read_csv(f"surprisal_{m}.csv", dtype={"문항": str}) for m in 모델들])
열쇠 = ["모델", "상대", "문항", "행동", "기준사물", "주어", "순서", "술어종류"]
assert len(새) == len(모델들) * 9216 and not 새.duplicated(열쇠).any() and np.isfinite(새.놀람도).all()
옛 = pd.read_csv("../exp1_exp2/surprisal_first3models.csv", dtype={"문항": str})
옛 = 옛[옛.실험 == 2].assign(상대="본실험"); assert len(옛) == 3 * 3840
표 = pd.concat([새, 옛]); 표["일치"] = 표.기준사물 == 표.주어
술어 = pd.read_csv("../items/items48.csv", dtype={"번호": str}).set_index("번호").심리
assert 술어.nunique() == 24 and 술어.value_counts().eq(2).all()
사람 = ["말", "마음", "몸"]
기록 = []


def 구간(값):
    rng = np.random.default_rng(20261230); n = len(값)
    return np.percentile(값[rng.integers(0, n, (10000, n))].mean(axis=1), [2.5, 97.5])


def 요약(m, 상대, 쓰임, 이름, 값):
    a, b = 구간(값.to_numpy())
    c, d = 구간(값.groupby(술어.loc[값.index].to_numpy()).mean().to_numpy())
    판정 = "크다" if min(a, c) > 0 else "반대 방향" if max(b, d) < 0 else "아직 모른다"
    기록.append([m, 상대, 쓰임, 이름, 값.mean(), min(a, c), max(b, d), (값 > 0).sum(), 판정])


def 값들(g):
    """한 모델, 한 상대말에서 비교마다 문항별 값을 구한다."""
    def 효과(행동, 종류, 순서=None):
        x = g[(g.행동 == 행동) & (g.술어종류 == 종류) & ((g.순서 == 순서) if 순서 else True)]
        y = x.groupby(["문항", "일치"]).놀람도.mean().unstack()
        return y[False] - y[True]                                  # 불일치 - 일치
    심리 = {a: 효과(a, "심리") for a in g.행동.unique()}; 물리 = {a: 효과(a, "물리") for a in 심리}
    사심, 사물 = (sum(x[a] for a in 사람) / 3 for x in (심리, 물리))
    결론 = {"㉠ 사람: 심리": 사심, "㉡ 사람 - 뜻밖: 심리": 사심 - 심리["뜻밖"],
            "㉢ G": (사심 - 사물) - (심리["뜻밖"] - 물리["뜻밖"]), "말: 심리": 심리["말"], "마음: 심리": 심리["마음"], "뜻밖: 심리": 심리["뜻밖"]}
    if "조금" in 심리: 결론["조금: 심리"] = 심리["조금"]
    참고 = {"몸: 심리": 심리["몸"], "밋밋: 심리": 심리["밋밋"], **{f"{a}: 물리": x for a, x in 물리.items()}}
    for a in 심리:
        for o in ("먼저", "나중"): 참고[f"{a}: 심리 ({o})"] = 효과(a, "심리", o)
    return 결론, 참고


for m, g in 표.groupby("모델"):
    모두 = {s: 값들(g[g.상대 == s]) for s in ("본실험", "그대로", "벽")}
    for s, (결론, 참고) in 모두.items():
        for k, x in 결론.items(): 요약(m, s, "주로 봄", k, x)
        for k, x in 참고.items(): 요약(m, s, "참고", k, x)
        if s != "본실험":
            for k, x in {**모두["본실험"][0], "몸: 심리": 모두["본실험"][1]["몸: 심리"]}.items():
                요약(m, s, "본실험 - 확인", k, x - {**결론, **참고}[k])
    겹침 = ["12", "28", "38", "44"]
    for s in ("그대로", "벽"):
        for k, x in 모두[s][0].items(): 요약(m, s, "네 문항 뺌", k, x.drop(겹침))
    for k, x in 모두["그대로"][0].items(): 요약(m, "그대로 - 벽", "참고", k, x - 모두["벽"][0][k])
끝 = pd.DataFrame(기록, columns="모델 상대 쓰임 비교 평균 아래 위 양수문항 판정".split())
끝.to_csv("results.csv", index=False, encoding="utf-8-sig")
for 쓰임 in ("주로 봄", "본실험 - 확인", "네 문항 뺌"): print(쓰임); print(끝[끝.쓰임 == 쓰임].round(2).to_string(index=False))
print(끝[(끝.쓰임 == "참고") & 끝.비교.isin(["몸: 심리", "밋밋: 심리"])].round(2).to_string(index=False))
