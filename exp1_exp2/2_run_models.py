# Measures the surprisal of all texts with the first three models. Writes surprisal_first3models.csv and phrase_surprisal.csv.
"""모델 세 개로 모든 문장의 놀람도를 잰다."""
import csv, sys, pathlib
sys.path.insert(0, "../common")
from surprisal import 모델
sys.stdout.reconfigure(encoding="utf-8")
문장들 = list(csv.DictReader(open("texts.csv", encoding="utf-8-sig")))
문항들 = list(csv.DictReader(open("../items/items48.csv", encoding="utf-8-sig")))
with open("surprisal_first3models.csv", "x", encoding="utf-8-sig", newline="") as f, open("phrase_surprisal.csv", "x", encoding="utf-8-sig", newline="") as h:
    w = csv.writer(f); w.writerow(["모델", *문장들[0], "놀람도", "조각수"])
    v = csv.writer(h); v.writerow("모델 문항 행동 사물 표현 놀람도 조각수".split())
    for 이름 in ("gpt2", "gpt2-medium", "pythia-410m"):
        폴더 = pathlib.Path("../models") / 이름
        m = 모델(폴더)
        for s in 문장들:
            w.writerow([폴더.name, *s.values(), *m.놀람도(s["앞글"], s["목표"])])
        # 참고: 행동 표현 자체가 얼마나 뜻밖인가 (글의 맨 앞에서 잰다)
        for q in 문항들:
            for 행동 in ("말", "마음", "몸", "뜻밖", "기준"):
                for 사물 in (q["사물1"], q["사물2"]):
                    v.writerow([폴더.name, q["번호"], "밋밋" if 행동 == "기준" else 행동, 사물, q[행동], *m.놀람도("The " + 사물, q[행동])])
        print(폴더.name, len(문장들), "개 완료", flush=True)
