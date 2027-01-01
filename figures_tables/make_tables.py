"""Writes the LaTeX tables of the paper into tables/. All numbers are read from the result files.
Run inside this folder: python make_tables.py
(For the paper, the same tables were converted from the author's manuscript, which is not in this package.
This version reads the result files directly. The output is the same.)"""
import pathlib
import pandas as pd

MODELS = {"gpt2": "GPT-2 small", "gpt2-medium": "GPT-2 medium", "gpt2-large": "GPT-2 large", "pythia-410m": "Pythia-410M", "opt-2.7b": "OPT-2.7B"}
OTHER = {"본실험": "moved a little", "그대로": "stayed in place", "벽": "by the wall"}           # what the other object did
ORDER = {"먼저": "first", "나중": "second"}
ACTIONS = {"말": "speech", "마음": "thought", "몸": "physical action", "뜻밖": "unexpected event", "밋밋": "minor motion", "조금": "moved a little"}
SONGS = {"사랑노래": "love song", "그냥노래": "plain song"}
MARK = {"크다": "", "아직 모른다": "$^{?}$", "반대 방향": "$^{\\downarrow}$"}                      # above zero, undetermined, reversed

read = lambda path, *keys: pd.read_csv("../" + path).set_index(list(keys))
main = read("added_models/results_all5models.csv", "모델", "상대", "비교")
extra = read("exploratory/order_and_four_items/results.csv", "모델", "상대", "쓰임", "비교")
exp3 = read("exp3/results.csv", "모델", "비교", "무엇")
actions = read("exploratory/action_order/results.csv", "모델", "상대", "무엇", "비교")
holm = read("exploratory/action_order/results_holm.csv", "모델", "상대", "무엇", "비교")
negative = read("exploratory/negative_effects/results.csv", "모델", "행동", "상대", "무엇")
items = pd.read_csv("../items/items48.csv", dtype=str)


def num(v):
    s = f"{v:.2f}"
    return "0.00" if s == "-0.00" else s.replace("-", "$-$")


def short(r): return num(r.평균) + MARK[r.판정]                       # value and mark
def interval(r): return f"{num(r.평균)} [{num(r.아래)}, {num(r.위)}]"


def write(name, spec, head, rows, group=None, size="\\footnotesize", sep="3.5pt"):
    out = [size, f"\\setlength{{\\tabcolsep}}{{{sep}}}", f"\\begin{{tabular}}{{{spec}}}", "\\toprule", head + " \\\\", "\\midrule"]
    before = None
    for r in rows:
        c = list(r)
        if group is not None:
            key = tuple(r[: group + 1])
            if before and key[0] != before[0]: out.append("\\addlinespace[3pt]")
            for g in range(group + 1):                                # do not repeat a label that is the same as in the row above
                if before and key[: g + 1] == before[: g + 1]: c[g] = ""
            before = key
        out.append(" & ".join(c) + " \\\\")
    pathlib.Path("tables", name + ".tex").write_text("\n".join(out + ["\\bottomrule", "\\end{tabular}"]) + "\n", encoding="utf-8", newline="\n")
    print(name, len(rows), "rows")


M = " & ".join("\\multicolumn{1}{c}{%s}" % m for m in ("GPT-2 S", "GPT-2 M", "GPT-2 L", "Pythia", "OPT"))
T = "T1: human-like & T2: $-$ unexpected & T3: emotion $-$ appearance"
added, before_subtraction = "늘어난 효과 ({})", "일치 효과 (멀리)"

# Tables in the main text
write("exp1", "lcc", "Model & Love song & Plain song", [[n, *(interval(main.loc[m, "실험1", s]) for s in SONGS)] for m, n in MODELS.items()], size="\\small", sep="8pt")
write("exp2", "lccc", "Model & " + T, [[n, *(interval(main.loc[m, "본실험", k]) for k in "㉠㉡㉢")] for m, n in MODELS.items()], size="\\small", sep="6pt")
write("followup", "llccc", "Model & Other object & " + T, [[n, OTHER[s], *(interval(main.loc[m, s, k]) for k in "㉠㉡㉢")] for m, n in MODELS.items() for s in ("그대로", "벽")], 0)
three = {"사랑노래": ("love song", "노래: 사랑노래"), "그냥노래": ("plain song", "노래: 그냥노래"), "사람 심리": ("human-like actions", "행동: 사람 심리")}
write("exp3", "llccc", "Model & Action & T4: two frames & T5: separated & Separated, before subtraction",
      [[n, label, interval(exp3.loc[m, added.format("평균"), k]), interval(exp3.loc[m, added.format("멀리"), k]), interval(exp3.loc[m, before_subtraction, raw])]
       for m, n in MODELS.items() for k, (label, raw) in three.items()], 0, sep="3.2pt")

# Appendix A
write("items", "rllll", "No. & Objects (posture) & Event & Emotion & Appearance", [[q.번호, f"{q.사물1} / {q.사물2} ({q.자세})", q.공통사건, q.심리, q.물리] for q in items.itertuples()], size="\\scriptsize")
write("actions", "rlllll", "No. & Speech & Thought & Physical action & Unexpected event & Minor motion", [[q.번호, q.말, q.마음, q.몸, q.뜻밖, q.기준] for q in items.itertuples()], size="\\scriptsize", sep="3pt")

# Appendix B
write("b1", "llrrrrr", "Song & Actor & " + M, [[SONGS[a], ORDER[o], *(short(main.loc[m, "실험1", f"{a} ({o})"]) for m in MODELS)] for a in SONGS for o in ORDER], 0)
write("b2", "lllrrrrr", "Other object & Action & Actor & " + M,
      [[OTHER[s], ACTIONS[a], ORDER[o], *(short(main.loc[m, s, f"{a}: 심리 ({o})"]) for m in MODELS)]
       for s in OTHER for a in ACTIONS if (s, a) != ("본실험", "조금") for o in ORDER], 1, size="\\scriptsize")
write("b3", "lccc", "Model & Love song & Plain song & Nobody sang", [[n, *(interval(extra.loc[m, "실험1", "탐색: 순서", k]) for k in ("사랑노래", "그냥노래", "노래없음"))] for m, n in MODELS.items()], sep="8pt")
write("b4", "llrrrrrrr", "Model & Other object & T1 & T2 & T3 & Speech & Thought & Unexp. & Moved",
      [[n, OTHER[s], *(short(extra.loc[m, s, "네 문항 뺌", k]) for k in ("㉠", "㉡", "㉢", "말", "마음", "뜻밖", "조금"))] for m, n in MODELS.items() for s in ("그대로", "벽")], 0)
pairs = {("상호작용", "몸 - 마음"): "order: phys.\\ $-$ thought", ("상호작용", "몸 - 말"): "order: phys.\\ $-$ speech", ("상호작용", "말 - 마음"): "order: speech $-$ thought",
         ("평균 효과의 차이", "마음 - 몸"): "mean: thought $-$ phys.", ("평균 효과의 차이", "말 - 몸"): "mean: speech $-$ phys.", ("평균 효과의 차이", "마음 - 말"): "mean: thought $-$ speech"}
write("b5", "llrrrrr", "Comparison & Other object & " + M,
      [[label, OTHER.get(s, "moved a little"), *(short(actions.loc[m, s, w, k]) + ("$^{\\dagger}$" if holm.loc[m, s, w, k].보정p < .05 else "") for m in MODELS)]
       for (w, k), label in pairs.items() for s in ("조금 움직임", "그대로", "벽")], 0)
kinds = [("love song", "\\emph{in love}", "사랑노래"), ("plain song", "\\emph{in love}", "그냥노래"), *((ACTIONS[a], "emotion", f"{a} 심리") for a in ("말", "마음", "몸", "뜻밖")),
         ("human-like actions", "emotion", "사람 심리"), ("human-like actions", "appearance", "사람 물리")]
write("b6", "lllrrrrr", "Action & Final words & Actor & " + M,
      [[a, w, actor, *(short(exp3.loc[m, added.format(t), k]) for m in MODELS)] for a, w, k in kinds for t, actor in (("바로앞", "adjacent"), ("멀리", "separated"))], 1)
rows = []
for a in ("뜻밖", "밋밋", "조금"):
    for label, w, others in (("congruence effect", "일치 효과", OTHER), ("surprisal, other", "낮아진 surprisal: 다른 사물", ("그대로", "벽")), ("surprisal, actor", "낮아진 surprisal: 행동한 사물", ("그대로", "벽"))):
        rows += [[ACTIONS[a], label, OTHER[s], *(short(negative.loc[m, a, s, w]) for m in MODELS)] for s in others if ("gpt2", a, s, w) in negative.index]
write("b7", "lllrrrrr", "Action & Value & Other object & " + M, rows, 1)

# Tables B.8 and B.9, added after the first version of the manuscript
new = pd.read_csv("../exploratory/story_and_phrases/results.csv").set_index(["모델", "값이름"])
def value(m, k): return num(new.loc[(m, k), "값"])
def with_interval(m, k): r = new.loc[(m, k)]; return f"{num(r['값'])} [{num(r['아래'])}, {num(r['위'])}]"
write("b8", "llccc", "Song & Model & Story as a whole & Congruence effect & Difference",
      [[label, n, with_interval(m, f"{s} 이야기 전체"), value(m, f"{s} 누가"), with_interval(m, f"{s} 전체-누가")]
       for s, label in (("사랑노래", "love song"), ("그냥노래", "plain song")) for m, n in MODELS.items()], 0, sep="6pt")
three_models = ("gpt2", "gpt2-medium", "pythia-410m")
write("b9", "lccc", "Action & " + " & ".join(MODELS[m] for m in three_models),
      [[ACTIONS[a], *(f"{new.loc[(m, a + ' 표현 surprisal'), '값']:.1f} ({value(m, a + ' 일치 효과')})" for m in three_models)] for a in ("말", "마음", "몸", "뜻밖", "밋밋")]
      + [["\\midrule\ncorrelation", *(with_interval(m, "행동 안 상관 모든 행동") for m in three_models)]], sep="8pt")
