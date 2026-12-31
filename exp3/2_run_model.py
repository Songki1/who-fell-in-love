# Runs one model on the texts of Experiment 3. First repeats 20 earlier texts and checks that the values are the same. Usage: python 2_run_model.py gpt2
"""한 모델로 모든 문장의 놀람도를 잰다. 사용: python 2_run_model.py gpt2"""
import csv, importlib.util, pathlib, sys
sys.path.insert(0, "../common")
from surprisal import 모델
sys.stdout.reconfigure(encoding="utf-8")
이름 = sys.argv[1]; 폴더 = pathlib.Path("../models") / 이름
if 이름 == "opt-2.7b":                      # 메모리가 모자라 16비트로 계산한다(앞 실험과 같은 코드)
    s = importlib.util.spec_from_file_location("반", "../added_models/5_run_model_16bit.py"); 반 = importlib.util.module_from_spec(s); s.loader.exec_module(반)
    m = 반.반모델(폴더)
else: m = 모델(폴더)
# 앞 실험의 문장 20개를 다시 재어, 그때와 같은 값이 나오는지 먼저 확인한다
옛파일 = "../exp1_exp2/surprisal_first3models.csv" if 이름 in ("gpt2", "gpt2-medium", "pythia-410m") else f"../added_models/surprisal_exp1_exp2_{이름}.csv"
옛 = [r for r in csv.DictReader(open(옛파일, encoding="utf-8-sig")) if r["모델"] == 이름][::241]
차 = max(abs(m.놀람도(r["앞글"], r["목표"])[0] - float(r["놀람도"])) for r in 옛)
print(이름, "앞 실험 문장", len(옛), "개의 가장 큰 차이", f"{차:.5f}비트", flush=True); assert 차 < 0.01
문장들 = list(csv.DictReader(open("texts.csv", encoding="utf-8-sig")))
with open(f"surprisal_{이름}.csv", "x", encoding="utf-8-sig", newline="") as f:
    w = csv.writer(f); w.writerow(["모델", *문장들[0], "놀람도", "조각수"])
    for s in 문장들: w.writerow([이름, *s.values(), *m.놀람도(s["앞글"], s["목표"])])
print(이름, len(문장들), "개 완료", flush=True)
