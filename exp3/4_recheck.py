# Computes the values again without numpy/pandas, reading from the texts themselves who acted, and compares them with results.csv.
"""표준 라이브러리만으로 실험 3의 값을 다시 구해 3_analyze.py의 결과와 견준다."""
import csv, glob, sys
sys.stdout.reconfigure(encoding="utf-8")
평균 = lambda x: sum(x) / len(x)
값 = {}
for p in glob.glob("surprisal_*.csv"):
    for r in csv.DictReader(open(p, encoding="utf-8-sig")):
        # 앞글을 직접 읽어 누가 행동했는지 다시 정한다(표의 '행동한사물' 칸을 믿지 않는다)
        글 = r["앞글"]; 멀리 = not 글.startswith("Beside")
        if 멀리: 첫, 둘 = 글[4:].split(" beside the ")[0], 글.split(" beside the ")[1].split()[0]
        else: 첫, 둘 = 글[11:].split(",")[0], 글.split(", the ")[1].split()[0]
        주어 = 글.split("The ")[-1].removesuffix(" was"); 행동한 = 첫 if 멀리 else 둘
        assert 주어 in (첫, 둘)
        키 = (r["모델"], r["묶음"], r["행동"], r["술어종류"], "멀리" if 멀리 else "바로앞", int(r["문항"]), 첫, 주어 == 행동한)
        assert 키 not in 값; 값[키] = float(r["놀람도"])
사물 = {}
for k in 값: 사물.setdefault(k[5], set()).add(k[6])


def 효과(m, 묶음, a, 틀들, 종류="심리"):
    return 평균([값[m, 묶음, a, 종류, t, q, 첫, False] - 값[m, 묶음, a, 종류, t, q, 첫, True] for q in range(1, 49) for t in 틀들 for 첫 in 사물[q]])


분석 = {(r["모델"], r["비교"], r["무엇"]): float(r["평균"]) for r in csv.DictReader(open("results.csv", encoding="utf-8-sig"))}
수 = 0
for m in sorted({k[0] for k in 값}):
    for t, 틀들 in {"평균": ("멀리", "바로앞"), "멀리": ("멀리",), "바로앞": ("바로앞",)}.items():
        구한 = {}
        for a in ("사랑노래", "그냥노래"):
            구한[f"일치 효과 ({t})", f"노래: {a}"] = 효과(m, "노래", a, 틀들)
            구한[f"늘어난 효과 ({t})", a] = 효과(m, "노래", a, 틀들) - 효과(m, "노래", "가만히", 틀들)
        for k in ("심리", "물리"):
            사 = 평균([효과(m, "행동", a, 틀들, k) for a in ("말", "마음", "몸")])
            구한[f"일치 효과 ({t})", f"행동: 사람 {k}"] = 사
            구한[f"늘어난 효과 ({t})", f"사람 {k}"] = 사 - 효과(m, "행동", "가만히", 틀들, k)
            구한[f"사람 - 뜻밖 ({t})", k] = 사 - 효과(m, "행동", "뜻밖", 틀들, k)
        for k, x in 구한.items(): assert abs(x - 분석[(m, *k)]) < 1e-9, (m, k); 수 += 1
print("다시 구한 값", 수, "개가 모두 분석과 같음")
