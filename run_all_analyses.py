"""Runs all analyses again from the saved surprisal values (no language model is needed) and compares
the new results with the ones in this package. Usage: python run_all_analyses.py"""
import hashlib, io, os, pathlib, subprocess, sys
import numpy as np
import pandas as pd

ROOT = pathlib.Path(__file__).resolve().parent
# folder, script and arguments, result tables that it writes, file with its printed output
STEPS = [
    ("items", "check_items.py items48.csv", [], None),
    ("exp1_exp2", "3_analyze.py", ["results.csv"], None),
    ("exp1_exp2", "4_recheck.py", [], None),
    ("exp1_exp2", "5_explore.py", [], "5_explore_output.txt"),
    ("followup", "3_analyze.py", ["results.csv"], None),
    ("followup", "4_recheck.py", [], None),
    ("followup", "5_explore.py", [], "5_explore_output.txt"),
    ("added_models", "2_analyze.py", ["results_all5models.csv"], None),
    ("added_models", "3_recheck.py gpt2-large", [], None),
    ("added_models", "3_recheck.py opt-2.7b", [], None),
    ("added_models", "4_explore_order.py", [], "4_explore_order_output.txt"),
    ("exp3", "3_analyze.py", ["results.csv"], None),
    ("exp3", "4_recheck.py", [], None),
    ("exp3", "5_explore.py", [], "5_explore_output.txt"),
    ("exploratory/action_order", "1_analyze.py", ["results.csv", "results_by_verb.csv"], None),
    ("exploratory/action_order", "2_recheck_and_holm.py", ["results_holm.csv"], None),
    ("exploratory/negative_effects", "1_analyze.py", ["results.csv"], None),
    ("exploratory/order_and_four_items", "1_analyze.py", ["results.csv"], None),
    ("exploratory/story_and_phrases", "1_analyze.py", ["results.csv"], None),
    ("pilot", "round1_2_analyze.py", [], "round1_2_analyze_output.txt"),
    ("pilot", "round1_3_explore.py", [], "round1_3_explore_output.txt"),
    ("pilot", "round2_2_analyze.py", [], "round2_2_analyze_output.txt"),
    ("pilot", "round2_3_explore.py", [], "round2_3_explore_output.txt"),
    ("figures_tables", "make_tables.py", [], None),
    ("figures_tables", "draw_figures.py", [], None),
]
# written criteria and texts, with the SHA-256 values recorded before the models were run
FINGERPRINTS = {
    "exp1_exp2/criteria_ko.md": "55147fa23b526754d4e69d4247f6054dcdbafc27fb581a17ea691e64e3953a42",
    "exp1_exp2/texts.csv": "d48c6cf53ac7c77a6d11d45723dcc7fad82fc31af336ac996beffc3808ff5e39",
    "followup/criteria_ko.md": "d8bd38d523b1cbe789ac7ecf8f3c58eb5ee9e67d2da82f424a75d636e4217840",
    "followup/texts.csv": "5e6470b5e2458abe602f2df71d551c8d95be004dca9fad9e746099886ebf5f8c",
    "added_models/criteria_gpt2-large_ko.md": "b78ba088574f651d28962006e3be26e0cceb68bb73bd7c1b1106525fd14fe262",
    "added_models/criteria_opt-2.7b_ko.md": "dd1608323ac60dd60b586230b4a61c28fe0cbf17db72e863d198926e66114fa4",
    "exp3/criteria_ko.md": "bda22fb529a5d8b2cba1b330f936db0efc44fbc00035a7bc78db643bec3185a7",
    "exp3/texts.csv": "8798571ca4f8ed3144e5f94e414721268911f9f3c5d266fc9bfb916108b0f627",
}


def same_table(old, new):
    """Same words, and numbers equal up to 0.000001"""
    a, b = (pd.read_csv(io.BytesIO(x)) for x in (old, new))
    if list(a.columns) != list(b.columns) or len(a) != len(b): return False
    return all(np.allclose(a[c], b[c], atol=1e-6, equal_nan=True) if pd.api.types.is_numeric_dtype(a[c]) else a[c].fillna("").eq(b[c].fillna("")).all() for c in a)


problems = 0
def report(ok, what):
    global problems
    problems += not ok; print("ok       " if ok else "DIFFERENT", what, flush=True)


for name, value in FINGERPRINTS.items(): report(hashlib.sha256((ROOT / name).read_bytes()).hexdigest() == value, name + " (SHA-256)")
env = {**os.environ, "PYTHONUTF8": "1", "PYTHONDONTWRITEBYTECODE": "1"}
for folder, command, tables, printed in STEPS:
    here = ROOT / folder; before = {t: (here / t).read_bytes() for t in tables}
    run = subprocess.run([sys.executable, *command.split()], cwd=here, env=env, capture_output=True, text=True, encoding="utf-8")
    report(run.returncode == 0, f"{folder}/{command} runs")
    if run.returncode: print(run.stderr); continue
    for t in tables: report(same_table(before[t], (here / t).read_bytes()), f"{folder}/{t} has the same values")
    if printed: report(run.stdout.split() == (here / printed).read_text(encoding="utf-8-sig").split(), f"{folder}/{printed} has the same values")
print("\nEverything is the same." if not problems else f"\n{problems} problem(s)")
