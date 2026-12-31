# Pilot, round 2: planned analysis. Prints round2_2_analyze_output.txt.
"""2차 실험 분석: 단서 종류마다 일치 효과(델타), D, G를 구한다."""
import itertools, sys
import numpy as np
import pandas as pd
sys.stdout.reconfigure(encoding="utf-8")
표 = pd.read_csv("round2_surprisal.csv")
assert len(표) == 3 * 12 * 64 and not 표.duplicated(["모델", "문항", "문맥", "단서", "주어", "순서", "술어종류"]).any()
assert 표.모델.nunique() == 3 and 표.groupby(["모델", "문항"]).size().eq(64).all()
assert not 표.isna().any().any() and np.isfinite(표.놀람도).all()
표["일치"] = 표.단서 == 표.주어


def 요약(이름, 값):
    값 = np.array(값); rng = np.random.default_rng(20261224)
    뽑기 = 값[rng.integers(0, 12, (10000, 12))].mean(axis=1)              # 문항 다시 뽑기
    부호 = np.array(list(itertools.product([1, -1], repeat=12)))
    p = np.mean(np.abs((부호 * 값).mean(axis=1)) >= abs(값.mean()) - 1e-12)
    아래, 위 = np.percentile(뽑기, [2.5, 97.5])
    print(f"  {이름:<22} 평균 {값.mean():+.2f}  95% [{아래:+.2f}, {위:+.2f}] {'양수' if 아래 > 0 else '음수' if 위 < 0 else '모름'}"
          f"  {(값 > 0).sum()}/12문항  p={p:.4f}")


for m, g in 표.groupby("모델"):
    print("\n" + m)
    평균 = g.pivot_table(index=["문항", "순서"], columns=["문맥", "술어종류", "일치"], values="놀람도")
    델타 = lambda c, k: 평균[c, k, False] - 평균[c, k, True]                # 불일치 - 일치
    문항별 = lambda x: x.groupby("문항").mean()                            # 두 순서의 평균
    심리 = {c: 문항별(델타(c, "심리")) for c in ("말", "마음", "몸", "비의인화")}
    물리 = {c: 문항별(델타(c, "물리")) for c in 심리}
    for c in 심리:
        요약(f"{c}: 심리 델타", 심리[c]); 요약(f"{c}: 물리 델타", 물리[c])
        if c != "비의인화":
            for o in ("먼저", "나중"):
                요약(f"{c}: 심리 델타({o})", 델타(c, "심리").xs(o, level="순서"))
            요약(f"{c}: D", 심리[c] - 물리[c])
            요약(f"{c}: G", (심리[c] - 물리[c]) - (심리["비의인화"] - 물리["비의인화"]))
            요약(f"{c}: 심리 델타-기준", 심리[c] - 심리["비의인화"])
            안받음 = lambda k: g[~g.일치 & (g.술어종류 == "심리") & (g.문맥 == k)].groupby("문항").놀람도.mean()
            받음 = lambda k: g[g.일치 & (g.술어종류 == "심리") & (g.문맥 == k)].groupby("문항").놀람도.mean()
            요약(f"{c}: 받은 사물 변화", 받음("비의인화") - 받음(c)); 요약(f"{c}: 다른 사물 변화", 안받음("비의인화") - 안받음(c))
    요약("말 - 마음 (심리)", 심리["말"] - 심리["마음"]); 요약("마음 - 몸 (심리)", 심리["마음"] - 심리["몸"]); 요약("말 - 몸 (심리)", 심리["말"] - 심리["몸"])
