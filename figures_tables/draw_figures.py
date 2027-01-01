"""Draws Figures 1-7 of the English paper. All numbers are read from the result files.
Run inside this folder: python draw_figures.py"""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import pandas as pd
from matplotlib.patches import Arc, Circle, Ellipse, FancyBboxPatch, Rectangle

plt.rcParams.update({"font.family": "Arial", "font.size": 7.5, "pdf.fonttype": 42})
INK, GRAY, LINE = "#222222", "#555555", "#DDDDDD"
BLUE, ORANGE, GREEN = "#257de0", "#f47230", "#00b894"
W = 5.33                                                    # text width of the journal, in inches
MODELS = {"gpt2": "GPT-2 small", "gpt2-medium": "GPT-2 medium", "gpt2-large": "GPT-2 large", "pythia-410m": "Pythia-410M", "opt-2.7b": "OPT-2.7B"}
ACTIONS = {"말": "speech", "마음": "thought", "몸": "physical action", "뜻밖": "unexpected event", "밋밋": "minor motion"}
ROOT = "../"
main = pd.read_csv(ROOT + "added_models/results_all5models.csv").set_index(["모델", "상대", "비교"])
exp3 = pd.read_csv(ROOT + "exp3/results.csv").set_index(["모델", "비교", "무엇"])
raw = pd.read_csv(ROOT + "exp1_exp2/surprisal_first3models.csv", dtype={"문항": str})


def save(fig, name): fig.savefig("figures/" + name, metadata={"Creator": None, "Producer": None, "CreationDate": None})   # no file properties


def num(v): return f"{v:.2f}".replace("-", "\u2212")


# ---------- small drawing tools for Figures 1 and 2 ----------
def canvas(h):
    fig, ax = plt.subplots(figsize=(W, h)); ax.set_xlim(0, 100); ax.set_ylim(0, h * 100 / W); ax.axis("off"); fig.subplots_adjust(0, 0, 1, 1)
    return fig, ax


def text(ax, x, y, s, size=7.5, bold=False, color=INK, ha="center", **k):
    ax.text(x, y, s, fontsize=size, weight="bold" if bold else "normal", color=color, ha=ha, va="center", linespacing=1.35, **k)


def box(ax, x, y, w, h, fc="white", ec="#BBBBBB"):
    ax.add_patch(FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0,rounding_size=1.2", fc=fc, ec=ec, lw=0.9))


def note(ax, x, y):                                         # an eighth note, drawn by hand
    ax.add_patch(Ellipse((x, y), 1.3, 1.0, angle=20, fc=BLUE, ec="none", zorder=6))
    ax.plot([x + 0.55, x + 0.55, x + 1.6], [y, y + 2.9, y + 1.9], color=BLUE, lw=1.1, zorder=6)


def face(ax, x, y):
    for d in (-0.9, 0.9): ax.add_patch(Circle((x + d, y + 0.5), 0.28, fc=INK, ec="none", zorder=5))
    ax.add_patch(Arc((x, y - 0.3), 1.9, 1.5, theta1=200, theta2=340, color=INK, lw=0.9, zorder=5))


def mirror(ax, x, y, sings):
    ax.plot([x, x], [y - 4.4, y - 2], color="#8A5A33", lw=2.4, zorder=2)
    ax.add_patch(Ellipse((x, y + 0.8), 5, 6.4, fc="#DCEBF3", ec="#8A5A33", lw=1.6, zorder=3))
    if sings: face(ax, x, y + 0.8); note(ax, x + 3, y + 3)
    else: ax.plot([x - 1, x + 0.6], [y + 0.2, y + 2], color="white", lw=1.5, zorder=4)


def poster(ax, x, y, sings):
    ax.add_patch(Rectangle((x - 2.5, y - 4), 5, 7.8, fc="#F7E3A1", ec=INK, lw=0.9, zorder=3))
    if sings: face(ax, x, y + 0.6); note(ax, x + 3.3, y + 3)
    else:
        for k in (1.8, 0, -1.8): ax.plot([x - 1.5, x + 1.5], [y + k, y + k], color="#B79B45", lw=1, zorder=4)


def arrow(ax, a, b, style="-|>"): ax.annotate("", b, a, arrowprops=dict(arrowstyle=style, color=INK, lw=1, shrinkA=0, shrinkB=0, mutation_scale=7))


# ---------- Figure 1: one object or two ----------
fig, ax = canvas(2.55); top = 2.55 * 100 / W
text(ax, 24, top - 2.2, "One object", 8.5, True); text(ax, 76, top - 2.2, "Two objects (this study)", 8.5, True)
box(ax, 1, 1, 46, top - 5.5); box(ax, 53, 1, 46, top - 5.5)
mirror(ax, 24, 36, True); text(ax, 24, 28.5, "The mirror sang a love song."); arrow(ax, (24, 26.5), (24, 22.5)); text(ax, 24, 20, "The mirror was in love.", bold=True)
text(ax, 24, 9.8, "If in love is expected, is it because\n(a) the mirror is treated as animate, or\n(b) this is a love story?\nThe two are hard to tell apart.", 7)
mirror(ax, 64.5, 36, True); poster(ax, 87.5, 36, False)
text(ax, 64.5, 28.5, "The mirror sang."); text(ax, 87.5, 28.5, "The poster lay there.")
for x, s in ((64.5, "The mirror\nwas in love."), (87.5, "The poster\nwas in love.")): arrow(ax, (x, 26.5), (x, 22.5)); text(ax, x, 19.4, s, bold=True)
text(ax, 76, 8.8, "The story is the same for both sentences.\nIf the prediction follows the object that sang,\n(b) alone is not enough.", 7)
save(fig, "fig1_design.pdf"); plt.close()

# ---------- Figure 2: how the congruence effect is computed ----------
t = raw[(raw.모델 == "gpt2") & (raw.실험.astype(str) == "1") & (raw.문항 == "1") & (raw.행동 == "그냥노래")]
v = t.set_index(["순서", "기준사물", "주어"]).놀람도          # object 1 = mirror, 2 = poster
stories = [("먼저", 1), ("먼저", 2), ("나중", 1), ("나중", 2)]  # (position of the singer, singer)
diff = [v[o, s, 3 - s] - v[o, s, s] for o, s in stories]; mean = sum(diff) / 4
print("Figure 2:", [round(d, 3) for d in diff], round(mean, 3))
fig, ax = canvas(3.55)
text(ax, 1, 64, "1. Compare the surprisal of two sentences after the same story", 8.5, True, ha="left")
box(ax, 1, 39, 27, 22); mirror(ax, 9, 54, True); poster(ax, 20, 54, False); text(ax, 14.5, 44, "The mirror sang and\nthe poster lay by the wall")
other, singer = v["먼저", 1, 2], v["먼저", 1, 1]; left, unit = 58, 1.95
for y, s, d, x, c in ((56, "The poster was in love.", "the other object", other, ORANGE), (47, "The mirror was in love.", "the object that sang", singer, BLUE)):
    text(ax, 56.5, y + 1.3, s, 7.5, True, ha="right"); text(ax, 56.5, y - 1.8, d, 7, color=GRAY, ha="right")
    ax.add_patch(Rectangle((left, y - 2.4), x * unit, 4.8, fc=c, ec="none")); text(ax, left + 1.5, y, f"{x:.1f} bits", 8, True, "white", "left")
a, b = left + other * unit, left + singer * unit
ax.plot([b, b], [44.6, 49.4], color=INK, lw=0.8); ax.plot([a, a], [44.6, 58.4], color=INK, lw=0.8, ls=":"); arrow(ax, (b, 47), (a, 47), "<|-|>")
text(ax, a + 1.2, 47, f"difference\n{diff[0]:.1f} bits", 7.5, True, ha="left"); text(ax, left, 41, "A shorter bar means more expected", 7, color=GRAY, ha="left")
text(ax, 1, 33.5, "2. Swap the singer and the order, then average the four differences", 8.5, True, ha="left")
for k, ((o, s), d) in enumerate(zip(stories, diff)):
    x = 1 + k * 19.2; box(ax, x, 8, 17.2, 22); first = s if o == "먼저" else 3 - s
    for px, obj in ((x + 4.4, first), (x + 12.2, 3 - first)): (mirror if obj == 1 else poster)(ax, px, 23, obj == s)
    text(ax, x + 8.6, 15.6, "mirror sings" if s == 1 else "poster sings"); text(ax, x + 8.6, 11.2, f"{d:.1f} bits", 8.5, True)
arrow(ax, (76.8, 19), (81.5, 19)); box(ax, 82, 8, 17, 22, "#E6F0FC", BLUE)
text(ax, 90.5, 24, "Congruence\neffect", 8, True); text(ax, 90.5, 17.4, f"{mean:.1f} bits", 11, True, "#1a5fb0"); text(ax, 90.5, 11.4, "mean of four", 7, color=GRAY)
text(ax, 50, 3, "Above zero: in love is more expected for the object that sang", 8, True)
save(fig, "fig2_effect.pdf"); plt.close()


# ---------- tools for the result figures ----------
def tidy(ax):
    for s in ("top", "right", "left"): ax.spines[s].set_visible(False)
    ax.spines["bottom"].set_color(LINE); ax.tick_params(length=0, colors=INK); ax.grid(axis="x", color=LINE, lw=0.5); ax.set_axisbelow(True)


def panels(height, xlim, rows, names, ticks=(-2, 0, 2)):
    fig, axs = plt.subplots(1, 5, figsize=(W, height), sharey=True, sharex=True)
    for ax, name in zip(axs, MODELS.values()):
        tidy(ax); ax.axvline(0, color=GRAY, lw=0.8); ax.set_title(name, fontsize=7.2, weight="bold"); ax.set_xlim(*xlim)
        ax.set_xticks([x for x in ticks if xlim[0] < x < xlim[1]]); ax.set_ylim(-0.6, rows - 0.4)
    axs[0].set_yticks(range(rows - 1, -1, -1), names)
    return fig, axs


def point(ax, r, y, color, marker="o", label=False):
    ax.plot([r.아래, r.위], [y, y], color=color, lw=1.5, solid_capstyle="round"); ax.plot(r.평균, y, marker, color=color, ms=5, mec="white", mew=0.7)
    if label:
        pos = (max(r.위 + 0.15, r.평균 + 0.38), y) if r.평균 > 0 else (min(r.아래 - 0.15, r.평균 - 0.38), y)
        ax.text(*pos, num(r.평균), va="center", ha="left" if r.평균 > 0 else "right", color=INK, fontsize=7)


def finish(fig, handles, labels, xlabel, name, top, **k):
    handles = [plt.Line2D([], [], color=c, marker=m, ms=5, lw=w) for c, m, w in handles]
    fig.legend(handles, labels, loc="upper center", ncol=len(labels), frameon=False, fontsize=7.2, handletextpad=0.5, columnspacing=1.4, **k)
    fig.supxlabel(xlabel, fontsize=7.2, color=GRAY); fig.tight_layout(rect=(0, 0, 1, top), pad=0.3, w_pad=0.4); save(fig, name); plt.close()


# ---------- Figure 3: Experiment 1 by order ----------
fig, axs = panels(1.85, (-1.6, 4.0), 2, ["love song", "plain song"])
for ax, m in zip(axs, MODELS):
    for y, k in ((1, "사랑노래"), (0, "그냥노래")):
        point(ax, main.loc[(m, "실험1", k + " (먼저)")], y + 0.18, BLUE, "o", True); point(ax, main.loc[(m, "실험1", k + " (나중)")], y - 0.18, ORANGE, "s", True)
finish(fig, [(BLUE, "o", 1.5), (ORANGE, "s", 1.5)], ["object that sang comes first", "object that sang comes second"], "Congruence effect (bits)", "fig3_exp1_order.pdf", 0.842)

# ---------- Figure 4: surprisal of "in love", plain song ----------
fig, ax = plt.subplots(figsize=(W, 2.3)); tidy(ax)
for y, m in zip((4, 3, 2, 1, 0), MODELS):
    x = [main.loc[(m, "실험1", k)].평균 for k in ("그냥노래: 노래한 사물의 놀람도", "그냥노래: 다른 사물의 놀람도", "노래없음의 놀람도")]
    ax.plot([x[0], x[2]], [y, y], color=LINE, lw=1.6, zorder=1)
    for q, c, k in zip(x, (BLUE, ORANGE, GRAY), "osD"): ax.plot(q, y, k, color=c, ms=5.5, mec="white", mew=0.8); ax.text(q, y + 0.27, f"{q:.1f}", ha="center", fontsize=7, color=INK)
ax.set_yticks([4, 3, 2, 1, 0], MODELS.values()); ax.set_ylim(-0.4, 4.7)
finish(fig, [(BLUE, "o", 0), (ORANGE, "s", 0), (GRAY, "D", 0)], ["object that sang", "object that did not sing", "story in which nobody sang"], "Surprisal of in love (bits); further left = more expected", "fig4_exp1_surprisal.pdf", 0.92)

# ---------- Figure 5: Experiment 2 by action ----------
fig, axs = panels(3.0, (-3.0, 5.0), 5, ACTIONS.values())
for ax, m in zip(axs, MODELS):
    ax.axhline(1.5, color=LINE, lw=0.8)
    for i, k in enumerate(ACTIONS): point(ax, main.loc[(m, "본실험", f"{k}: 심리")], 4 - i + 0.17, BLUE, "o", True); point(ax, main.loc[(m, "본실험", f"{k}: 물리")], 4 - i - 0.2, ORANGE, "s")
finish(fig, [(BLUE, "o", 1.5), (ORANGE, "s", 1.5)], ["emotion words (e.g., scared)", "appearance words (e.g., square)"], "Congruence effect (bits)", "fig5_exp2_actions.pdf", 0.904)

# ---------- Figure 6: follow-up experiment ----------
six = {**ACTIONS, "조금": "moved a little"}
phrases = {"본실험": ("moved a little (Exp. 2)", BLUE, "o", 0.24), "그대로": ("stayed in place", ORANGE, "s", 0), "벽": ("lay/stood by the wall", GREEN, "D", -0.24)}
fig, axs = panels(3.3, (-1.5, 3.4), 6, six.values())
for ax, m in zip(axs, MODELS):
    for y in (0.5, 1.5, 2.5, 3.5, 4.5): ax.axhline(y, color=LINE, lw=0.5)
    for i, a in enumerate(six):
        for s, (_, c, k, dy) in phrases.items():
            if (m, s, f"{a}: 심리") in main.index: point(ax, main.loc[(m, s, f"{a}: 심리")], 5 - i + dy, c, k)
finish(fig, [(c, k, 1.5) for _, c, k, _ in phrases.values()], [p[0] for p in phrases.values()], "Congruence effect for emotion words (bits)", "fig6_followup.pdf", 0.873, title="What the other object did", title_fontsize=7.2)

# ---------- Figure 7: Experiment 3 ----------
rows = {"사랑노래": "love song", "그냥노래": "plain song", "사람 심리": "human-like\nactions"}
fig, axs = panels(2.25, (-3.3, 4.6), 3, rows.values())
for ax, m in zip(axs, MODELS):
    for y, k in zip((2, 1, 0), rows):
        point(ax, exp3.loc[(m, "늘어난 효과 (바로앞)", k)], y + 0.18, BLUE, "o", True); point(ax, exp3.loc[(m, "늘어난 효과 (멀리)", k)], y - 0.18, ORANGE, "s", True)
finish(fig, [(BLUE, "o", 1.5), (ORANGE, "s", 1.5)], ["acting object adjacent to the verb", "acting object separated from the verb"], "Added effect (bits)", "fig7_exp3.pdf", 0.87)
