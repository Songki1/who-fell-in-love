# Runs an added model (32-bit) on the unchanged texts of Experiments 1 and 2 and the follow-up. Used for GPT-2 large.
"""더하는 모델로 본실험과 확인 실험의 문장을 모두 잰다. 사용: python 1_run_model.py gpt2-large"""
import csv, sys, pathlib
sys.path.insert(0, "../common")
from surprisal import 모델
sys.stdout.reconfigure(encoding="utf-8")
이름 = sys.argv[1]
m = 모델(pathlib.Path("../models") / 이름)
for 실험 in ("exp1_exp2", "followup"):
    문장들 = list(csv.DictReader(open(f"../{실험}/texts.csv", encoding="utf-8-sig")))
    with open(f"surprisal_{실험}_{이름}.csv", "x", encoding="utf-8-sig", newline="") as f:
        w = csv.writer(f); w.writerow(["모델", *문장들[0], "놀람도", "조각수"])
        for s in 문장들: w.writerow([이름, *s.values(), *m.놀람도(s["앞글"], s["목표"])])
    print(이름, 실험, len(문장들), "개 완료", flush=True)
