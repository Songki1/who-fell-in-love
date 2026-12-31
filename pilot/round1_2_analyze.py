# Pilot, round 1: planned analysis. Prints round1_2_analyze_output.txt.
"""문항마다 일치 효과(델타), D, G를 구하고 평균과 95% 신뢰구간을 낸다."""
import csv, itertools, sys
import numpy as np
sys.stdout.reconfigure(encoding="utf-8")
표 = {}
for r in csv.DictReader(open("round1_surprisal.csv", encoding="utf-8-sig")):
    열쇠 = r["모델"], int(r["문항"]), r["실험"], r["문맥"], int(r["단서"]), int(r["주어"]), r["순서"], r["술어종류"]
    assert 열쇠 not in 표, "같은 조건이 두 번 들어 있음"
    표[열쇠] = float(r["놀람도"])
모델들 = sorted({k[0] for k in 표}); 문항들 = sorted({k[1] for k in 표})
assert len(표) == len(모델들) * 624


def 델타(m, q, 실험, 문맥, 종류, 순서):
    """불일치 평균 - 일치 평균. 양수면 단서를 받은 사물일 때 술어를 더 잘 예상했다는 뜻"""
    S = lambda 단서, 주어: 표[m, q, 실험, 문맥, 단서, 주어, 순서, 종류]
    return (S(1, 2) + S(2, 1)) / 2 - (S(1, 1) + S(2, 2)) / 2


def 두순서(*a):
    return np.mean([델타(*a, 순서) for 순서 in ("먼저", "나중")])


def 요약(이름, 값):
    값 = np.array(값); rng = np.random.default_rng(20261224)
    뽑기 = 값[rng.integers(0, len(값), (10000, len(값)))].mean(axis=1)      # 문항 다시 뽑기
    부호 = np.array(list(itertools.product([1, -1], repeat=len(값))))       # 부호를 바꾸는 4096가지 경우
    p = np.mean(np.abs((부호 * 값).mean(axis=1)) >= abs(값.mean()) - 1e-12)  # 양쪽 검정
    print(f"  {이름:<26} 평균 {값.mean():+.2f}  95% [{np.percentile(뽑기, 2.5):+.2f}, {np.percentile(뽑기, 97.5):+.2f}]"
          f"  양수 {int((값 > 0).sum())}/{len(값)}  p={p:.4f}")


for m in 모델들:
    print("\n" + m)
    for 순서 in ("먼저", "나중"):
        요약(f"실험1 델타 ({순서})", [델타(m, q, "실험1", "의인화", "심리", 순서) for q in 문항들])
    요약("실험1 델타 (평균)", [두순서(m, q, "실험1", "의인화", "심리") for q in 문항들])
    뒤집힘 = 0
    for q in 문항들:
        S = lambda 단서, 주어: np.mean([표[m, q, "실험1", "의인화", 단서, 주어, o, "심리"] for o in ("먼저", "나중")])
        뒤집힘 += S(1, 2) > S(1, 1) and S(2, 1) > S(2, 2)
    print(f"  실험1 두 순서를 평균했을 때 선호가 뒤집힌 문항 {뒤집힘}/{len(문항들)}")
    값 = {(c, k): np.array([두순서(m, q, "실험2", c, k) for q in 문항들]) for c in ("의인화", "비의인화") for k in ("심리", "물리")}
    for 순서 in ("먼저", "나중"):
        요약(f"실험2 심리 델타 ({순서})", [델타(m, q, "실험2", "의인화", "심리", 순서) for q in 문항들])
    요약("실험2 의인화 심리 델타", 값["의인화", "심리"]); 요약("실험2 의인화 물리 델타", 값["의인화", "물리"])
    요약("실험2 기준 심리 델타", 값["비의인화", "심리"]); 요약("실험2 기준 물리 델타", 값["비의인화", "물리"])
    D의, D기 = (값[c, "심리"] - 값[c, "물리"] for c in ("의인화", "비의인화"))
    요약("D (의인화)", D의); 요약("D (기준)", D기); 요약("G = 두 D의 차이", D의 - D기)
    요약("심리 델타의 차이", 값["의인화", "심리"] - 값["비의인화", "심리"])   # G가 물리 술어 때문에 커진 것인지 확인
    # 단서를 받지 않은 사물도 감정을 더 잘 예상하게 되는가 (기준 - 의인화, 양수면 그렇다)
    상대 = lambda q, c: np.mean([표[m, q, "실험2", c, s, 3 - s, o, "심리"] for s in (1, 2) for o in ("먼저", "나중")])
    요약("상대 사물의 예측 변화", [상대(q, "비의인화") - 상대(q, "의인화") for q in 문항들])
