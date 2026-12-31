# Computes surprisal in bits: loads a model, puts a beginning-of-text token first, and adds up the surprisal of all tokens of the target.
"""언어모델이 어떤 말을 얼마나 예상하지 못했는지(놀람도, 비트) 계산한다."""
import math
import torch
from transformers import AutoModelForCausalLM, AutoTokenizer


class 모델:
    def __init__(self, 폴더):
        # 이미 내려받은 파일만 쓴다
        self.tok = AutoTokenizer.from_pretrained(폴더, local_files_only=True)
        self.lm = AutoModelForCausalLM.from_pretrained(폴더, local_files_only=True, dtype=torch.float32)
        assert self.tok.bos_token_id is not None
        self.기계 = "cuda" if torch.cuda.is_available() else "cpu"
        self.lm.to(self.기계).eval()

    @torch.no_grad()
    def 놀람도(self, 앞글, 목표):
        """앞글 다음에 목표가 나올 때의 놀람도. 목표가 여러 토큰이면 모두 더한다."""
        시작 = [self.tok.bos_token_id]                       # 글의 시작 표시
        앞 = 시작 + self.tok.encode(앞글, add_special_tokens=False)
        전체 = 시작 + self.tok.encode(앞글 + " " + 목표, add_special_tokens=False)
        assert 전체[:len(앞)] == 앞, "토큰 경계가 어긋남"
        점수 = self.lm(torch.tensor([전체], device=self.기계)).logits[0].float()
        로그확률 = torch.log_softmax(점수, dim=-1)
        # i번째 토큰의 확률은 바로 앞(i-1) 자리에서 읽는다
        합 = sum(로그확률[i - 1, 전체[i]].item() for i in range(len(앞), len(전체)))
        return -합 / math.log(2), len(전체) - len(앞)
