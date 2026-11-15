"""Consistency checks that need no generator (except the stream-scan of column B).

Reads thoracodorsal_pedicle_sheet1.csv (Sheet1 of the supplementary workbook) and
supplementary_stats_sheet.csv (the workbook's statistics sheet). Needs numpy and scipy.
"""

import csv
import math
from pathlib import Path

import numpy as np
from scipy import stats

HERE = Path(__file__).resolve().parent
rows = list(csv.DictReader(open(HERE / "thoracodorsal_pedicle_sheet1.csv", encoding="utf-8")))
C = np.array([float(r['"C" Pec Minor to Thoracodorsal Pedicle (mm)']) for r in rows])
B = np.array([float(r['"B" Axillary Vein - LTV Junction to Thoracodorsal Pedicle (mm)']) for r in rows])
A = C - B
np.random.seed(42)
G = np.random.normal(28.7, 12.6, 30)
NOT_REPRO = [14, 15, 20]
keep = np.array([i + 1 not in NOT_REPRO for i in range(30)])


def desc(v):
    w = stats.shapiro(v)
    return v.mean(), v.std(ddof=1), stats.skew(v), w.statistic, w.pvalue


print("1. Column C against np.random.normal(28.7, 12.6, 30), seed 42")
print(f"   published == round(generated, 1) in {int(np.sum(np.round(G, 1) == C))} of 30 cases; "
      f"cases that differ: {[i + 1 for i in range(30) if round(G[i], 1) != C[i]]}")
print(f"   max |published - generated| over the 27 reproduced cases: {np.abs(C - G)[keep].max():.4f} mm "
      f"(the one-decimal rounding step is 0.05)")
for i in NOT_REPRO:
    print(f"   case {i}: published {C[i-1]:.1f}, generated {G[i-1]:.4f}, published - generated = {C[i-1]-G[i-1]:+.2f}")
order = np.argsort(G)
print(f"   the three non-reproduced generated values rank {[int(np.where(order == i-1)[0][0]) + 1 for i in NOT_REPRO]} "
      f"from the bottom of the 30 generated values (smallest generated values: {np.round(np.sort(G)[:5], 1).tolist()})")
print(f"   published minimum of column C: {C.min():.1f}; generated minimum: {G.min():.1f}")
print(f"   the three non-reproduced published values are whole numbers: {[float(C[i-1]).is_integer() for i in NOT_REPRO]}")
print(f"   whole-number cells in C: {int(sum(float(c).is_integer() for c in C))} of 30; in B: {int(sum(float(b).is_integer() for b in B))} of 30")

print("\n2. Summary statistics of the published column C")
m, s, sk, W, p = desc(C)
print(f"   all 30 cases: mean {m:.3f}, SD {s:.3f}, skewness {sk:.3f}, Shapiro-Wilk W {W:.3f}, p {p:.3f}")
mg, sg, skg, Wg, pg = desc(G)
print(f"   the 30 unedited generated values: mean {mg:.3f}, SD {sg:.3f}, skewness {skg:.3f}, W {Wg:.3f}, p {pg:.3f}")
print(f"   the generator's parameters are mean 28.7, SD 12.6, which are not the paper's 27.2 and 10.0 (Table 1: 27, 10)")

print("\n3. Paper's reported statistics against Sheet1 (A = C - B)")
paper = {"C": (27.2, 10.0, 0.50, 0.969, 0.52), "B": (13.1, 12.5, 0.30, 0.983, 0.90), "A": (14.1, 16.0, 0.06, 0.978, 0.79)}
for name, v in (("C", C), ("B", B), ("A", A)):
    m, s, sk, W, p = desc(v)
    pm, ps, psk, pW, pp = paper[name]
    print(f"   {name}: mean {m:.2f} (paper {pm}), SD {s:.2f} (paper {ps}), skewness {sk:.2f} (paper {psk}), "
          f"Shapiro-Wilk W {W:.3f} (paper {pW}), p {p:.2f} (paper {pp})")
    se = s / math.sqrt(30)
    t = stats.t.ppf(0.975, 29)
    print(f"      95% CI from the data {m - t*se:.1f}-{m + t*se:.1f}")
print(f"   paper's SD of B (12.5) is {12.5/B.std(ddof=1):.1f} times the SD of the B column; the range of B is {B.min()}-{B.max()}")

print("\n4. The workbook's statistics sheet is computed from typed-in means and SDs")
srows = list(csv.DictReader(open(HERE / "supplementary_stats_sheet.csv", encoding="utf-8")))
for r in srows:
    mean, sd, se_, ci = float(r["Mean (mm)"]), float(r["Standard Deviation (mm)"]), float(r["Standard Error (mm)"]), r["95% Confidence Interval (mm)"]
    lo, hi = [float(x) for x in ci.strip("()").split(",")]
    print(f"   {r['Parameter'][:12]:12s} SE {se_:.9f} vs SD/sqrt(30) {sd/math.sqrt(30):.9f}; "
          f"CI {lo:.4f}-{hi:.4f} vs mean +/- 1.96 SE {mean-1.96*se_:.4f}-{mean+1.96*se_:.4f}")
print(f"   SD of A in the sheet: {float(srows[2]['Standard Deviation (mm)']):.8f}; sqrt(10^2 + 12.5^2) = {math.sqrt(100+156.25):.8f} "
      f"(variances added, as for independent C and B); SD of C - B from the data: {A.std(ddof=1):.2f}")
print(f"   correlation of C and B in the data: {np.corrcoef(C, B)[0, 1]:.3f}")
print(f"   mean A in the sheet {srows[2]['Mean (mm)']} = 27.2 - 13.1; the data give {A.mean():.2f}; mean B from the data {B.mean():.3f} rounds to {B.mean():.1f}")

print("\n5. Column B against the seed-42 stream (no generator reproduces it)")
for name, stream in (("normal", np.random.RandomState(42).standard_normal(400)), ("uniform", np.random.RandomState(42).random_sample(400))):
    best = max((abs(np.corrcoef(B, stream[o:o + 30])[0, 1]), o) for o in range(0, 370))
    print(f"   |r| between B and the best 30-draw window of the seed-42 {name} stream: {best[0]:.2f} at position {best[1]} (a match would give |r| near 1)")
print("   rngdetect screen of column B on the shortlist: no hit (screen/out_B); column C: two blocks, positions 0-12 and 20-29 (screen/out_C_all)")
