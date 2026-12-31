# Computes the main values again without numpy/pandas and compares them with results.csv.
"""3_analyze.py를 쓰지 않고, 표준 라이브러리만으로 결론의 다섯 값을 다시 구한다."""
import csv, math, sys
from collections import defaultdict
sys.stdout.reconfigure(encoding="utf-8")
값 = {}
for r in csv.DictReader(open("surprisal_first3models.csv", encoding="utf-8-sig")):
    값[r["모델"], r["실험"], r["문항"], r["행동"], r["기준사물"], r["주어"], r["순서"], r["술어종류"]] = float(r["놀람도"])
평균 = lambda x: sum(x) / len(x)


def 효과(m, 실험, q, 행동, 종류="심리"):
    """설계안의 식: 순서마다 (B + C) / 2 - (A + D) / 2, 그다음 두 순서의 평균"""
    v = lambda 기준, 주어, o: 값[m, 실험, str(q), 행동, 기준, 주어, o, 종류]
    return 평균([(v("1", "2", o) + v("2", "1", o)) / 2 - (v("1", "1", o) + v("2", "2", o)) / 2 for o in ("먼저", "나중")])


분석 = {(r["모델"], r["비교"]): float(r["평균"]) for r in csv.DictReader(open("results.csv", encoding="utf-8-sig"))}
for m in ("gpt2", "gpt2-medium", "pythia-410m"):
    d = defaultdict(list)
    for q in range(1, 49):
        d["실험1 사랑 노래"].append(효과(m, "1", q, "사랑노래")); d["실험1 그냥 노래"].append(효과(m, "1", q, "그냥노래"))
        심 = {a: 효과(m, "2", q, a) for a in ("말", "마음", "몸", "뜻밖")}; 물 = {a: 효과(m, "2", q, a, "물리") for a in 심}
        사심, 사물 = 평균([심[a] for a in ("말", "마음", "몸")]), 평균([물[a] for a in ("말", "마음", "몸")])
        d["실험2 ㉠ 사람: 심리"].append(사심); d["실험2 ㉡ 사람 - 뜻밖: 심리"].append(사심 - 심["뜻밖"])
        d["실험2 ㉢ G"].append((사심 - 사물) - (심["뜻밖"] - 물["뜻밖"]))
    for k, x in d.items():
        a = 평균(x); se = math.sqrt(sum((y - a) ** 2 for y in x) / 47 / 48)
        assert abs(a - 분석[m, k]) < 1e-9
        print(f"{m:<12}{k:<20} {a:+.3f}  t구간 [{a - 2.012 * se:+.2f}, {a + 2.012 * se:+.2f}]  분석과 같음")
