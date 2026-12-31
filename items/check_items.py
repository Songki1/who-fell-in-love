# Checks the rules for the items (three words per phrase, no repeated object, no shared content words). Usage: python check_items.py items48.csv
"""새 문항이 규칙을 지켰는지 확인한다. 사용법: python check_items.py 문항.csv"""
import csv, sys
from collections import Counter
sys.stdout.reconfigure(encoding="utf-8")
q = list(csv.DictReader(open(sys.argv[1], encoding="utf-8-sig")))
옛 = list(csv.DictReader(open("../pilot/round2_items.csv", encoding="utf-8-sig")))
단서 = ["말", "마음", "몸", "뜻밖", "기준", "상대"]
문제 = []
사물 = [r[k] for r in q for k in ("사물1", "사물2")]
for 이름, 값, 횟수 in [("사물", 사물, 1)] + [(k, [r[k] for r in q], n) for k, n in
        [("말", 1), ("마음", 1), ("몸", 1), ("공통사건", 1), ("심리", 2), ("물리", 2)]]:
    틀림 = {k: n for k, n in Counter(값).items() if n != 횟수}
    if 틀림: 문제.append((이름, "나오는 횟수가 다름", 틀림))
for k in ("말", "마음", "몸", "심리", "물리"):
    같음 = {r[k] for r in q} & {r[k] for r in 옛}
    if 같음: 문제.append((k, "예비실험과 같음", 같음))
if set(사물) & {r[k] for r in 옛 for k in ("사물1", "사물2")}: 문제.append("예비실험의 사물")
흔한말 = set("a an the some of in on to and all its about into was did not for".split())
줄기 = lambda 글: {w.strip(".,").lower().rstrip("s") for w in 글.split() if w.lower().strip(".,") not in 흔한말}
for r in q:
    for k in 단서:
        if len(r[k].split()) != 3: 문제.append((r["번호"], k, "세 단어가 아님"))
    뒤 = 줄기(r["공통사건"]) | {r["심리"], r["물리"], r["사물1"], r["사물2"]}
    for k in 단서:
        if 줄기(r[k]) & 뒤: 문제.append((r["번호"], k, "뒤와 같은 말", 줄기(r[k]) & 뒤))
    if 줄기(r["공통사건"]) & {r["심리"], r["물리"], r["사물1"], r["사물2"]}: 문제.append((r["번호"], "사건과 같은 말"))
길이 = [len(r["공통사건"].split()) for r in q]
print("문항", len(q), "| 사건 문장 평균", round(sum(길이) / len(q), 1), "단어, 가장 긴 것", max(길이))
print("뜻밖", dict(Counter(r["뜻밖"] for r in q)))
print("문제", len(문제))
for x in 문제: print(" ", x)
