# Runs an added model in 16-bit precision. Used for OPT-2.7B. 'python 5_run_model_16bit.py check' compares 16-bit and 32-bit values of GPT-2 medium on 402 texts.
"""큰 모델을 16비트로 올려 모든 문장을 잰다. 사용: python 5_run_model_16bit.py opt-2.7b"""
import csv, sys, pathlib
import torch
from transformers import AutoModelForCausalLM, AutoTokenizer
sys.path.insert(0, "../common")
from surprisal import 모델
sys.stdout.reconfigure(encoding="utf-8")


class 반모델(모델):                        # 놀람도를 구하는 식은 그대로 쓰고, 불러오는 방법만 바꾼다
    def __init__(self, 폴더):
        self.tok = AutoTokenizer.from_pretrained(폴더, local_files_only=True)
        assert self.tok.bos_token_id is not None and torch.cuda.is_available()
        self.기계 = "cuda"
        self.lm = AutoModelForCausalLM.from_pretrained(폴더, local_files_only=True, dtype=torch.float16, low_cpu_mem_usage=True).to("cuda").eval()


def 읽기(실험): return list(csv.DictReader(open(f"../{실험}/texts.csv", encoding="utf-8-sig")))


if __name__ == "__main__":
    이름 = sys.argv[1]
    if 이름 == "check":                     # 16비트와 32비트의 값을 견준다
        문장들 = 읽기("exp1_exp2")[::12]; a, b = 모델("../models/gpt2-medium"), 반모델("../models/gpt2-medium")
        차 = [abs(a.놀람도(s["앞글"], s["목표"])[0] - b.놀람도(s["앞글"], s["목표"])[0]) for s in 문장들]
        print(f"문장 {len(차)}개, 차이 평균 {sum(차)/len(차):.4f}비트, 최대 {max(차):.4f}비트"); sys.exit()
    m = 반모델(pathlib.Path("../models") / 이름)
    print("시작 표시", m.tok.bos_token, "| 메모리", round(torch.cuda.memory_allocated() / 1e9, 2), "GB", flush=True)
    for 실험 in ("exp1_exp2", "followup"):
        문장들 = 읽기(실험)
        with open(f"surprisal_{실험}_{이름}.csv", "x", encoding="utf-8-sig", newline="") as f:
            w = csv.writer(f); w.writerow(["모델", *문장들[0], "놀람도", "조각수"])
            for s in 문장들: w.writerow([이름, *s.values(), *m.놀람도(s["앞글"], s["목표"])])
        print(이름, 실험, len(문장들), "개 완료", flush=True)
