# Computes the same values in another way, runs sign-flip tests, and applies the Holm correction. Writes results_holm.csv.
"""다른 방법으로 다시 본다: (1) 순서 효과를 csv 모듈로 새로 구한다 (2) 감정 24묶음의 평균으로 부호 뒤집기 검정을 하고 Holm으로 보정한다"""
import csv, sys, itertools, collections
import numpy as np
sys.stdout.reconfigure(encoding="utf-8")
모델들 = ["gpt2", "gpt2-medium", "gpt2-large", "pythia-410m", "opt-2.7b"]
합 = collections.defaultdict(float); 감정 = {}
def 넣기(길, 상대=None):
    for s in csv.DictReader(open(길, encoding="utf-8-sig")):
        if s["술어종류"] != "심리" or s["행동"] not in ("말", "마음", "몸"): continue
        부호 = -1 if s["기준사물"] == s["주어"] else 1            # 다른 사물 - 기준 사물
        합[s["모델"], 상대 or s["상대"], s["행동"], s["순서"], int(s["문항"])] += 부호 * float(s["놀람도"]) / 2
        감정[int(s["문항"])] = s["목표"]
넣기("../../exp1_exp2/surprisal_first3models.csv", "조금 움직임")
for m in ("gpt2-large", "opt-2.7b"): 넣기(f"../../added_models/surprisal_exp1_exp2_{m}.csv", "조금 움직임"); 넣기(f"../../added_models/surprisal_followup_{m}.csv")
for m in ("gpt2", "gpt2-medium", "pythia-410m"): 넣기(f"../../followup/surprisal_{m}.csv")
앞 = {(r["모델"], r["상대"], r["무엇"], r["비교"]): (float(r["평균"]), r["판정"]) for r in csv.DictReader(open("results.csv", encoding="utf-8-sig"))}
모두 = []
rng = np.random.default_rng(7); 부호들 = rng.choice([-1, 1], (200000, 24)); 낱말 = sorted(set(감정.values()))
def 순서(m, 상, 행, i): return 합[m, 상, 행, "먼저", i] - 합[m, 상, 행, "나중", i]
def 평균(m, 상, 행, i): return (합[m, 상, 행, "먼저", i] + 합[m, 상, 행, "나중", i]) / 2
for 무엇, 함수, 쌍들 in (("상호작용", 순서, (("몸", "마음"), ("몸", "말"), ("말", "마음"))), ("평균 효과의 차이", 평균, (("마음", "몸"), ("말", "몸"), ("마음", "말")))):
    결과 = []
    for (a, b), m, 상 in itertools.product(쌍들, 모델들, ("조금 움직임", "그대로", "벽")):
        v = {i: 함수(m, 상, a, i) - 함수(m, 상, b, i) for i in range(1, 49)}
        assert abs(np.mean(list(v.values())) - 앞[m, 상, 무엇, f"{a} - {b}"][0]) < 1e-9
        w = np.array([np.mean([v[i] for i in v if 감정[i] == s]) for s in 낱말])
        p = (np.sum(np.abs(부호들 @ w) >= abs(w.sum()) - 1e-12) + 1) / 200001
        결과.append([p, f"{a} - {b}", m, 상, w.mean(), 앞[m, 상, 무엇, f"{a} - {b}"][1]])
    결과.sort(key=lambda r: r[0]); 최대 = 0
    for k, r in enumerate(결과): 최대 = max(최대, min(1, r[0] * (len(결과) - k))); r.append(최대)
    모두 += [[무엇, *r] for r in 결과]
    print(f"\n{무엇}: 평균 {len(결과)}개가 앞의 분석과 같음. Holm 보정 뒤 p < .05인 수")
    for a, b in 쌍들:
        x = [r for r in 결과 if r[1] == f"{a} - {b}"]
        print(f"  {a} - {b}: 양수 {sum(r[6] < .05 and r[4] > 0 for r in x)}, 음수 {sum(r[6] < .05 and r[4] < 0 for r in x)}, 나머지", [(r[2], r[3], round(r[4], 2), round(r[6], 3), r[5]) for r in x if r[6] >= .05])
with open("results_holm.csv", "w", encoding="utf-8-sig", newline="") as f:
    w = csv.writer(f); w.writerow(["무엇", "p", "비교", "모델", "상대", "평균", "판정", "보정p"]); w.writerows(모두)
