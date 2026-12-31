# Measures the surprisal of all texts with the first three models. Writes surprisal_<model>.csv.
"""모델마다 모든 문장의 놀람도를 잰다. 다른 모델을 더 재려면: python 2_run_models.py 모델폴더이름"""
import csv, sys, pathlib
sys.path.insert(0, "../common")
from surprisal import 모델
sys.stdout.reconfigure(encoding="utf-8")
문장들 = list(csv.DictReader(open("texts.csv", encoding="utf-8-sig")))
for 이름 in sys.argv[1:] or ("gpt2", "gpt2-medium", "pythia-410m"):
    m = 모델(pathlib.Path("../models") / 이름)
    with open(f"surprisal_{이름}.csv", "x", encoding="utf-8-sig", newline="") as f:
        w = csv.writer(f); w.writerow(["모델", *문장들[0], "놀람도", "조각수"])
        for s in 문장들:
            w.writerow([이름, *s.values(), *m.놀람도(s["앞글"], s["목표"])])
    print(이름, len(문장들), "개 완료", flush=True)
