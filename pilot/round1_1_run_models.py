# Pilot, round 1: runs the three models. Writes round1_surprisal.csv.
"""12문항의 모든 조건을 세 모델에 넣고 놀람도를 저장한다."""
import csv, sys, pathlib
sys.path.insert(0, "../common")
from surprisal import 모델
sys.stdout.reconfigure(encoding="utf-8")
문항들 = list(csv.DictReader(open("round1_items.csv", encoding="utf-8-sig")))


def 조건들(q):
    """한 문항에서 나오는 (실험, 문맥, 단서 받은 사물, 주어, 순서, 술어 종류, 앞글, 목표)"""
    사물 = {1: q["사물1"], 2: q["사물2"]}

    def 두사건(단서, 순서, 단서행동, 상대행동):
        가, 나 = f"the {사물[단서]} {단서행동}", f"the {사물[3 - 단서]} {상대행동}"
        글 = f"{가} and {나}." if 순서 == "먼저" else f"{나} and {가}."
        return "T" + 글[1:]

    for 주어 in (1, 2):
        끝 = f" The {사물[주어]} was"
        for 순서 in ("먼저", "나중"):
            for 단서 in (1, 2):
                # 실험 1: 사랑 노래
                yield ("실험1", "의인화", 단서, 주어, 순서, "심리",
                       두사건(단서, 순서, "sang a love song", "lay on a shelf") + 끝, "in love")
                # 실험 2: 의인화 문맥과 비의인화 기준 문맥
                for 문맥 in ("의인화", "비의인화"):
                    for 종류 in ("심리", "물리"):
                        yield ("실험2", 문맥, 단서, 주어, 순서, 종류,
                               두사건(단서, 순서, q[문맥], q["상대"]) + " " + q["공통사건"] + 끝, q[종류])
            # 중립 문맥: 아무도 행동하지 않는다. '먼저'는 사물1을 먼저 쓴다는 뜻이다
            a, b = (1, 2) if 순서 == "먼저" else (2, 1)
            중립 = f"The {사물[a]} and the {사물[b]} were in the same place."
            yield ("실험1", "중립", 0, 주어, 순서, "심리", 중립 + 끝, "in love")
            for 종류 in ("심리", "물리"):
                yield ("실험2", "중립", 0, 주어, 순서, 종류, 중립 + " " + q["공통사건"] + 끝, q[종류])


if __name__ == "__main__":
    with open("round1_surprisal.csv", "x", encoding="utf-8-sig", newline="") as f:
        w = csv.writer(f)
        w.writerow("모델 문항 실험 문맥 단서 주어 순서 술어종류 앞글 목표 놀람도 토큰수".split())
        for 폴더 in [pathlib.Path("../models") / x for x in ("gpt2", "gpt2-medium", "pythia-410m")]:
            m, 개수 = 모델(폴더), 0
            for q in 문항들:
                for 줄 in 조건들(q):
                    값, 토큰 = m.놀람도(줄[6], 줄[7])
                    w.writerow([폴더.name, q["번호"], *줄, 값, 토큰]); 개수 += 1
            print(폴더.name, 개수, "개 입력 완료")
