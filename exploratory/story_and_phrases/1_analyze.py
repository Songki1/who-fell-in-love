# Exploratory (added 2027-01-01, after the first version of the manuscript): story as a whole vs. who sang; surprisal of the action phrases. Writes results.csv.
# 수정 대비 탐색 분석 (2027-01-01). 결과를 본 뒤에 한 분석이다.
# 1) 이야기 전체의 영향과 누가 노래했는지의 영향  2) 행동 표현 자체의 surprisal과 일치 효과  3) 겉모습 표현의 몫
# 실행: python 1_analyze.py
from pathlib import Path
import numpy as np, pandas as pd

여기 = Path(__file__).resolve().parent
자료 = 여기.parents[1]
모델들 = ["gpt2", "gpt2-medium", "gpt2-large", "pythia-410m", "opt-2.7b"]
행동들 = ["말", "마음", "몸", "뜻밖", "밋밋"]
rng = np.random.default_rng(20270101)
뽑기 = rng.integers(0, 48, (10000, 48))       # 문항 48개를 다시 뽑는 번호
결과 = []

def 읽기(이름): return pd.read_csv(자료 / 이름, encoding="utf-8-sig", dtype={"문항": str})
def 구간(값들): return np.percentile(값들, [2.5, 97.5])
def 적기(모델, 이름, 값, 아래=np.nan, 위=np.nan):
    결과.append([모델, 이름, 값, 아래, 위]); print(f"{모델:12s} {이름:34s} {값:7.3f} [{아래:.3f}, {위:.3f}]")
def 평균적기(모델, 이름, v): 적기(모델, 이름, v.mean(), *구간(v[뽑기].mean(1)))

원 = pd.concat([읽기("exp1_exp2/surprisal_first3models.csv")] +
              [읽기(f"added_models/surprisal_exp1_exp2_{m}.csv") for m in 모델들[2::2]])
원 = 원[원["문항"].str.isdigit()].astype({"문항": int, "기준사물": int, "주어": int})
assert set(원["모델"]) == set(모델들)
원["쪽"] = np.where(원["기준사물"] == 0, "없음", np.where(원["기준사물"] == 원["주어"], "행동한", "다른"))
평 = 원.groupby(["모델", "실험", "행동", "술어종류", "쪽", "문항"])["놀람도"].mean()

print("== 1. 이야기 전체의 영향 / 누가 노래했는지의 영향")
for m in 모델들:
    없음 = 평[m, 1, "노래없음", "심리", "없음"].to_numpy()
    for 노래 in ["사랑노래", "그냥노래"]:
        다른, 한 = (평[m, 1, 노래, "심리", 쪽].to_numpy() for 쪽 in ["다른", "행동한"])
        평균적기(m, f"{노래} 이야기 전체", 없음 - 다른)
        평균적기(m, f"{노래} 누가", 다른 - 한)
        평균적기(m, f"{노래} 전체-누가", (없음 - 다른) - (다른 - 한))
        적기(m, f"{노래} 비율(전체/누가)", (없음 - 다른).mean() / (다른 - 한).mean())

print("== 2. 행동 표현의 surprisal과 일치 효과 (세 모델)")
표현 = 읽기("exp1_exp2/phrase_surprisal.csv"); 표현 = 표현[표현["문항"].str.isdigit()].astype({"문항": int})
문항표 = pd.read_csv(자료 / "items/items48.csv", encoding="utf-8-sig")
낱말 = 문항표.sort_values("번호")["심리"].to_numpy()
짝 = np.array([np.where(낱말 == w)[0] for w in sorted(set(낱말))]); assert 짝.shape == (24, 2)
짝뽑기 = 짝[rng.integers(0, 24, (10000, 24))].reshape(10000, 48)
def 안상관(P, E):   # 행동마다 평균을 빼고(행동 종류의 차이를 없애고) 구한 상관. 모양: (..., 행동, 문항)
    P = P - P.mean(-1, keepdims=True); E = E - E.mean(-1, keepdims=True)
    return (P * E).sum((-1, -2)) / np.sqrt((P**2).sum((-1, -2)) * (E**2).sum((-1, -2)))
for m in [x for x in 모델들 if x in set(표현["모델"])]:
    P = np.array([표현[(표현["모델"] == m) & (표현["행동"] == a)].groupby("문항")["놀람도"].mean().to_numpy() for a in 행동들])
    E = np.array([(평[m, 2, a, "심리", "다른"] - 평[m, 2, a, "심리", "행동한"]).to_numpy() for a in 행동들])
    for a, p, e in zip(행동들, P, E):
        조각 = 표현[(표현["모델"] == m) & (표현["행동"] == a)]["조각수"].mean()
        적기(m, f"{a} 표현 surprisal", p.mean()); 적기(m, f"{a} 조각 수", 조각); 적기(m, f"{a} 일치 효과", e.mean())
    for 이름, 줄 in [("모든 행동", slice(None)), ("말·마음·몸", slice(0, 3))]:
        구간들 = [구간(안상관(P[줄][:, b].transpose(1, 0, 2), E[줄][:, b].transpose(1, 0, 2))) for b in (뽑기, 짝뽑기)]
        적기(m, f"행동 안 상관 {이름}", 안상관(P[줄], E[줄]), min(x[0] for x in 구간들), max(x[1] for x in 구간들))

print("== 3. ㉢에서 겉모습 표현의 몫")
for m in 모델들:
    효 = {(a, w): (평[m, 2, a, w, "다른"] - 평[m, 2, a, w, "행동한"]).to_numpy() for a in 행동들 for w in ["심리", "물리"]}
    사람 = {w: np.mean([효[a, w] for a in 행동들[:3]], 0) for w in ["심리", "물리"]}
    ㄴ = 사람["심리"] - 효["뜻밖", "심리"]; ㄷ = ㄴ - (사람["물리"] - 효["뜻밖", "물리"])
    평균적기(m, "겉모습: 사람 같은 행동", 사람["물리"]); 평균적기(m, "겉모습: 뜻밖의 일", 효["뜻밖", "물리"])
    적기(m, "㉡", ㄴ.mean()); 적기(m, "㉢", ㄷ.mean()); 적기(m, "㉢ 가운데 겉모습의 몫", 1 - ㄴ.mean() / ㄷ.mean())

pd.DataFrame(결과, columns=["모델", "값이름", "값", "아래", "위"]).to_csv(여기 / "results.csv", index=False, encoding="utf-8-sig")
