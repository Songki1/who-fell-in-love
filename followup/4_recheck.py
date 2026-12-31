# Computes the main values again without numpy/pandas and compares them with results.csv.
"""3_analyze.py를 쓰지 않고, 표준 라이브러리만으로 주요 값을 다시 구한다."""
import csv, sys
sys.stdout.reconfigure(encoding="utf-8")
평균 = lambda x: sum(x) / len(x)
분석 = {(r["모델"], r["상대"], r["비교"]): float(r["평균"]) for r in csv.DictReader(open("results.csv", encoding="utf-8-sig")) if r["쓰임"] == "주로 봄"}
같음 = 0
for m in ("gpt2", "gpt2-medium", "pythia-410m"):
    값 = {}
    for r in csv.DictReader(open(f"surprisal_{m}.csv", encoding="utf-8-sig")):
        값[r["문항"], r["상대"], r["행동"], r["기준사물"], r["주어"], r["순서"], r["술어종류"]] = float(r["놀람도"])
    for s in ("그대로", "벽"):
        def 효과(a, k):
            """(B + C) / 2 - (A + D) / 2 를 두 순서와 48문항에서 평균한다"""
            v = lambda q, 기, 주, o: 값[str(q), s, a, 기, 주, o, k]
            return 평균([(v(q, "1", "2", o) + v(q, "2", "1", o) - v(q, "1", "1", o) - v(q, "2", "2", o)) / 2 for q in range(1, 49) for o in ("먼저", "나중")])
        심 = {a: 효과(a, "심리") for a in ("말", "마음", "몸", "뜻밖", "조금")}; 물 = {a: 효과(a, "물리") for a in 심}
        사심, 사물 = (평균([x[a] for a in ("말", "마음", "몸")]) for x in (심, 물))
        for k, x in {"㉠ 사람: 심리": 사심, "㉡ 사람 - 뜻밖: 심리": 사심 - 심["뜻밖"], "㉢ G": 사심 - 사물 - 심["뜻밖"] + 물["뜻밖"], "말: 심리": 심["말"], "마음: 심리": 심["마음"], "뜻밖: 심리": 심["뜻밖"], "조금: 심리": 심["조금"]}.items():
            assert abs(x - 분석[m, s, k]) < 1e-9, (m, s, k); 같음 += 1
print("다시 구한 값", 같음, "개가 모두 분석과 같음")
