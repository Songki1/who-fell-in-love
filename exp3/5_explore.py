# Exploratory comparison of the two frames. Prints 5_explore_output.txt.
"""결과를 본 뒤에 한 탐색: 늘어난 효과가 '바로 앞'일 때 '멀리'보다 큰가?"""
import sys, io, contextlib
sys.stdout.reconfigure(encoding="utf-8")
with contextlib.redirect_stdout(io.StringIO()): exec(open("3_analyze.py", encoding="utf-8").read().replace('끝.to_csv(', '0 and 끝.to_csv(').replace('sys.stdout.reconfigure(encoding="utf-8")', ''))
기록.clear()
for m, g in 표.groupby("모델"):
    늘 = {}
    for t in ("멀리", "바로앞"):
        for a in ("사랑노래", "그냥노래"): 늘[t, a] = 효과(g, "노래", a, [t]) - 효과(g, "노래", "가만히", [t])
        늘[t, "사람"] = sum(효과(g, "행동", a, [t]) for a in ("말", "마음", "몸")) / 3 - 효과(g, "행동", "가만히", [t])
    for a in ("사랑노래", "그냥노래", "사람"): 요약(m, "탐색", "바로 앞 - 멀리", a, 늘["바로앞", a] - 늘["멀리", a], a == "사람")
    x = 늘["멀리", "사람"]; 
    for b in ("사랑노래", "그냥노래"): 요약(m, "탐색", "멀리: 사람 - 노래", b, x - 늘["멀리", b], True)
for r in 기록: print(r[0], "|", r[2], "|", r[3], "|", f"{r[4]:.2f} [{r[5]:.2f}, {r[6]:.2f}]", r[-1])
