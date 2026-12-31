# Pilot, round 2: runs the three models. Writes round2_surprisal.csv.
"""2차 실험: 단서를 말, 마음, 몸, 비의인화 네 가지로 바꾸어 놀람도를 잰다."""
import csv, sys, pathlib
sys.path.insert(0, "../common")
from surprisal import 모델
sys.stdout.reconfigure(encoding="utf-8")
문항들 = list(csv.DictReader(open("round2_items.csv", encoding="utf-8-sig")))


def 조건들(q):
    사물 = {1: q["사물1"], 2: q["사물2"]}
    for 문맥 in ("말", "마음", "몸", "비의인화"):
        for 단서 in (1, 2):
            for 순서 in ("먼저", "나중"):
                가, 나 = f"The {사물[단서]} {q[문맥]}", f"The {사물[3 - 단서]} {q['상대']}"
                앞, 뒤 = (가, 나) if 순서 == "먼저" else (나, 가)
                이야기 = f"{앞} and the{뒤[3:]}. {q['공통사건']}"
                for 주어 in (1, 2):
                    for 종류 in ("심리", "물리"):
                        yield 문맥, 단서, 주어, 순서, 종류, f"{이야기} The {사물[주어]} was", q[종류]


if __name__ == "__main__":
    with open("round2_surprisal.csv", "x", encoding="utf-8-sig", newline="") as f:
        w = csv.writer(f)
        w.writerow("모델 문항 문맥 단서 주어 순서 술어종류 앞글 목표 놀람도 토큰수".split())
        for 폴더 in [pathlib.Path("../models") / x for x in ("gpt2", "gpt2-medium", "pythia-410m")]:
            m, 개수 = 모델(폴더), 0
            for q in 문항들:
                for 줄 in 조건들(q):
                    w.writerow([폴더.name, q["번호"], *줄, *m.놀람도(줄[5], 줄[6])]); 개수 += 1
            print(폴더.name, 개수, "개 입력 완료")
