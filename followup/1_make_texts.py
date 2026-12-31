# Makes all texts of the follow-up experiment. Writes texts.csv.
"""실험 2에서 다른 사물의 말만 바꾼 문장을 만든다."""
import csv
문항들 = list(csv.DictReader(open("../items/items48.csv", encoding="utf-8-sig")))
줄들 = []
for q in 문항들:
    사물 = {1: q["사물1"], 2: q["사물2"]}
    행동들 = {"말": q["말"], "마음": q["마음"], "몸": q["몸"], "뜻밖": q["뜻밖"], "밋밋": q["기준"], "조금": "moved a little"}
    for 상대, 상대말 in (("그대로", "stayed in place"), ("벽", f"{q['자세']} by the wall")):
        for 행동, 행동말 in 행동들.items():
            for 기준 in (1, 2):
                가, 나 = f"The {사물[기준]} {행동말}", f"The {사물[3 - 기준]} {상대말}"
                for 순서, 앞, 뒤 in (("먼저", 가, 나), ("나중", 나, 가)):
                    이야기 = f"{앞} and the{뒤[3:]}. {q['공통사건']}"
                    for 주어 in (1, 2):
                        for 종류 in ("심리", "물리"):
                            줄들.append([q["번호"], 상대, 행동, 기준, 주어, 순서, 종류, f"{이야기} The {사물[주어]} was", q[종류]])
assert len(줄들) == 9216 and len({(x[7], x[8]) for x in 줄들}) == 9216
with open("texts.csv", "x", encoding="utf-8-sig", newline="") as f:
    w = csv.writer(f); w.writerow("문항 상대 행동 기준사물 주어 순서 술어종류 앞글 목표".split()); w.writerows(줄들)
print("문장", len(줄들), "개")
