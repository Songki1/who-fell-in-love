# Makes all texts of Experiment 3. Writes texts.csv.
"""실험 3의 문장을 만든다. 사물의 순서는 같고 행동한 사물만 다르다."""
import csv
문항들 = list(csv.DictReader(open("../items/items48.csv", encoding="utf-8-sig")))
줄들 = []
for q in 문항들:
    사물 = {1: q["사물1"], 2: q["사물2"]}
    노래들 = {"사랑노래": "sang a love song", "그냥노래": "sang a song", "가만히": "stayed in place"}
    행동들 = {"말": q["말"], "마음": q["마음"], "몸": q["몸"], "뜻밖": q["뜻밖"], "가만히": "stayed in place"}
    for 첫 in (1, 2):                                   # 먼저 나오는 사물
        둘 = 3 - 첫
        for 틀, 앞부분, 한쪽 in (("멀리", f"The {사물[첫]} beside the {사물[둘]}", 첫), ("바로앞", f"Beside the {사물[첫]}, the {사물[둘]}", 둘)):
            for 주어 in (1, 2):
                끝 = f"The {사물[주어]} was"
                for 이름, 말 in 노래들.items():
                    줄들.append(["노래", q["번호"], 이름, 틀, 첫, 한쪽, 주어, "심리", f"{앞부분} {말}. {끝}", "in love"])
                for 이름, 말 in 행동들.items():
                    for 종류 in ("심리", "물리"):
                        줄들.append(["행동", q["번호"], 이름, 틀, 첫, 한쪽, 주어, 종류, f"{앞부분} {말}. {q['공통사건']} {끝}", q[종류]])
assert len(줄들) == 1152 + 3840 and len({(x[8], x[9]) for x in 줄들}) == len(줄들)
with open("texts.csv", "x", encoding="utf-8-sig", newline="") as f:
    w = csv.writer(f); w.writerow("묶음 문항 행동 틀 첫사물 행동한사물 주어 술어종류 앞글 목표".split()); w.writerows(줄들)
print("문장", len(줄들), "개")
