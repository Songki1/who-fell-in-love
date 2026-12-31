# Computes the main values of an added model again without numpy/pandas. Usage: python 3_recheck.py gpt2-large (or opt-2.7b)
"""표준 라이브러리만으로 더한 모델의 결론 값을 다시 구한다. 사용: python 3_recheck.py gpt2-large"""
import csv, sys
sys.stdout.reconfigure(encoding="utf-8")
m = sys.argv[1]; 평균 = lambda x: sum(x) / len(x); 값 = {}
for 실험 in ("exp1_exp2", "followup"):
    for r in csv.DictReader(open(f"surprisal_{실험}_{m}.csv", encoding="utf-8-sig")):
        상대 = ("실험1" if r["실험"] == "1" else "본실험") if 실험 == "exp1_exp2" else r["상대"]
        값[상대, r["문항"], r["행동"], r["기준사물"], r["주어"], r["순서"], r["술어종류"]] = float(r["놀람도"])


def 효과(s, a, k="심리", 순서=("먼저", "나중")):
    v = lambda q, 기, 주, o: 값[s, str(q), a, 기, 주, o, k]
    return 평균([(v(q, "1", "2", o) + v(q, "2", "1", o) - v(q, "1", "1", o) - v(q, "2", "2", o)) / 2 for q in range(1, 49) for o in 순서])


분석 = {(r["상대"], r["비교"]): float(r["평균"]) for r in csv.DictReader(open("results_all5models.csv", encoding="utf-8-sig")) if r["모델"] == m}
구한 = {("실험1", a): 효과("실험1", a) for a in ("사랑노래", "그냥노래")}
for a in ("사랑노래", "그냥노래"):
    for o in ("먼저", "나중"): 구한["실험1", f"{a} ({o})"] = 효과("실험1", a, 순서=(o,))
for s in ("본실험", "그대로", "벽"):
    심, 물 = ({a: 효과(s, a, k) for a in ("말", "마음", "몸", "뜻밖")} for k in ("심리", "물리"))
    사심, 사물 = (평균([x[a] for a in ("말", "마음", "몸")]) for x in (심, 물))
    구한 |= {(s, "㉠"): 사심, (s, "㉡"): 사심 - 심["뜻밖"], (s, "㉢"): 사심 - 사물 - 심["뜻밖"] + 물["뜻밖"], **{(s, f"{a}: 심리"): 심[a] for a in 심}}
assert all(abs(x - 분석[k]) < 1e-9 for k, x in 구한.items())
print(m, "다시 구한 값", len(구한), "개가 모두 분석과 같음")
