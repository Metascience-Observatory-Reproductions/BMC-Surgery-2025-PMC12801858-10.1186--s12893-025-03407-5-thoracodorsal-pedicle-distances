"""Regenerate the "C" column of the supplementary workbook of PMC12801858 from np.random.seed(42).

Paper: "Surgical landmarks for identification of the thoracodorsal pedicle during axillary
dissection in carcinoma breast patients: a prospective observational study", BMC Surgery 2025.
https://doi.org/10.1186/s12893-025-03407-5

The workbook's Sheet1 (transcribed in thoracodorsal_pedicle_sheet1.csv) has 30 cases. Column
'"C" Pec Minor to Thoracodorsal Pedicle (mm)' is compared with

    np.random.seed(42); np.random.normal(28.7, 12.6, 30)      # one decimal

27 of the 30 cells equal the generated value at the printed precision (one decimal). Cases 14,
15 and 20 do not; they are listed below and in README.md ("Not explained"). Column "B" is not
reproduced by any generator in the screen (see screen/ and checks.py).

Run:  python replay.py      (needs only numpy; writes compare.csv; exits non-zero if any of the
                              27 expected cells fails, or if an expected non-match turns out to match)
"""

import csv
import sys
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
C_COL = '"C" Pec Minor to Thoracodorsal Pedicle (mm)'
NOT_REPRODUCED = {14, 15, 20}      # case numbers whose published value differs from the stream

# --- the generating recipe -----------------------------------------------------------------
np.random.seed(42)
gen = np.random.normal(28.7, 12.6, 30)       # stream positions 0-29, one value per case

# --- compare with the published values -----------------------------------------------------
rows = list(csv.DictReader(open(HERE / "thoracodorsal_pedicle_sheet1.csv", encoding="utf-8")))
assert len(rows) == 30
out, ok_cases, bad_cases = [], [], []
for r, g in zip(rows, gen):
    case, pub = int(r["Case Number"]), float(r[C_COL])
    g = float(g)
    d = pub - g
    out.append({"case_number": case, "C_published": r[C_COL], "C_generated": repr(g),
                "C_diff": "0" if d == 0 else f"{d:.2e}"})
    # reproduced = the published one-decimal value is the generated value rounded to one decimal
    (ok_cases if abs(pub - g) <= 0.05 + 1e-9 else bad_cases).append(case)

with open(HERE / "compare.csv", "w", newline="", encoding="utf-8") as f:
    w = csv.DictWriter(f, list(out[0]))
    w.writeheader()
    w.writerows(out)

print(f"cases not reproduced by the stream: {bad_cases}")
for r, g in zip(rows, gen):
    if int(r["Case Number"]) in bad_cases:
        print(f"  case {r['Case Number']}: published {r[C_COL]}, generated {g:.1f}")
n_ok, n_expected = len(ok_cases), 30 - len(NOT_REPRODUCED)
good = set(bad_cases) == NOT_REPRODUCED
print(f"\n{n_ok} of {n_expected} reproduced cells equal the published value at one decimal "
      f"(column C, cases 1-30 except {sorted(NOT_REPRODUCED)}).")
sys.exit(0 if good and n_ok == n_expected else 1)
