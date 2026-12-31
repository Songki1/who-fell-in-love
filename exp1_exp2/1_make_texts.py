# Makes all texts of Experiments 1 and 2. Writes texts.csv.
"""실험 1과 실험 2의 문장을 모두 만들어 저장한다."""
import csv
문항들 = list(csv.DictReader(open("../items/items48.csv", encoding="utf-8-sig")))
땅콩 = {"번호": "땅콩", "사물1": "peanut", "사물2": "almond", "자세": "lay"}
칸 = "실험 문항 행동 기준사물 주어 순서 술어종류 앞글 목표".split()


def 이야기(가, 나, 순서):
    """두 절을 and로 잇는다. '먼저'는 기준 사물이 먼저 나온다는 뜻이다."""
    앞, 뒤 = (가, 나) if 순서 == "먼저" else (나, 가)
    return f"{앞} and the{뒤[3:]}."


def 실험1(q):
    사물 = {1: q["사물1"], 2: q["사물2"]}
    for 순서 in ("먼저", "나중"):
        for 주어 in (1, 2):
            끝 = f" The {사물[주어]} was"
            for 행동, 말 in (("사랑노래", "sang a love song"), ("그냥노래", "sang a song")):
                for 기준 in (1, 2):
                    글 = 이야기(f"The {사물[기준]} {말}", f"The {사물[3 - 기준]} {q['자세']} by the wall", 순서)
                    yield 1, q["번호"], 행동, 기준, 주어, 순서, "심리", 글 + 끝, "in love"
            # 노래 없음: '먼저'는 사물1이 먼저 나온다는 뜻이다. 기준 사물은 없다(0)
            a, b = (1, 2) if 순서 == "먼저" else (2, 1)
            yield 1, q["번호"], "노래없음", 0, 주어, 순서, "심리", f"The {사물[a]} and the {사물[b]} {q['자세']} by the wall." + 끝, "in love"


def 실험2(q):
    사물 = {1: q["사물1"], 2: q["사물2"]}
    for 행동 in ("말", "마음", "몸", "뜻밖", "기준"):
        for 기준 in (1, 2):
            for 순서 in ("먼저", "나중"):
                글 = 이야기(f"The {사물[기준]} {q[행동]}", f"The {사물[3 - 기준]} {q['상대']}", 순서)
                for 주어 in (1, 2):
                    for 종류 in ("심리", "물리"):
                        yield 2, q["번호"], "밋밋" if 행동 == "기준" else 행동, 기준, 주어, 순서, 종류, f"{글} {q['공통사건']} The {사물[주어]} was", q[종류]


줄들 = [줄 for q in 문항들 + [땅콩] for 줄 in 실험1(q)] + [줄 for q in 문항들 for 줄 in 실험2(q)]
assert len(줄들) == 49 * 20 + 48 * 80 and len({(x[7], x[8]) for x in 줄들}) == len(줄들)
with open("texts.csv", "x", encoding="utf-8-sig", newline="") as f:
    w = csv.writer(f); w.writerow(칸); w.writerows(줄들)
print("문장", len(줄들), "개")
