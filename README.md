# Reproducing data in "Surgical landmarks for identification of the thoracodorsal pedicle during axillary dissection in carcinoma breast patients: a prospective observational study" with a random number generator

**Summary**

- 27 of the 30 values in column "C" (pectoralis minor to thoracodorsal pedicle, mm) of the paper's supplementary workbook equal the output of `np.random.seed(42); np.random.normal(28.7, 12.6, 30)`, rounded to one decimal. They are cases 1-13 and 16-30 except 20, consecutive stream positions of one call.
- The paper presents these values as intra-operative vernier-caliper measurements of 30 patients. It does not say any value was simulated or generated.
- The three other values in the column (cases 14, 15 and 20) are whole numbers, 14.0, 17.0 and 18.0. The generator gives 4.6, 7.0 and 10.9 for those cases, which are three of its four smallest values.
- Column "B" (axillary vein-LTV junction to pedicle) is not reproduced by any generator in the screen. The paper's summary for B (13.1 ± 12.5 mm) does not match the B column of the workbook (mean 13.17, SD 4.73).

## Paper

Singh A. K., Kuraria V., Khera D., Hoda I. U., Dhawaria M., Raju H., Singamsetty M., Kumar A., Saini Y.
"Surgical landmarks for identification of the thoracodorsal pedicle during axillary dissection in
carcinoma breast patients: a prospective observational study." *BMC Surgery* 2026; 26: article 30
(published online 9 December 2025).
[doi:10.1186/s12893-025-03407-5](https://doi.org/10.1186/s12893-025-03407-5) ·
[Europe PMC](https://europepmc.org/article/PMC/PMC12801858).

## Important

Findings discussed in this README file are presented for informational purposes only. Nothing shown or expressed is intended to be an accusation of misconduct against any party, nor should be used in place of an independent investigation by responsible authorities. We believe the material included here is accurate; however, this material has not been independently verified, audited, or tested. We cannot and do not guarantee that it is error-free. Everything here is based on publicly available information, which may be incomplete or in error. Additional information, such as raw data or clarification by the authors, could affect the information presented and any concerns expressed. So far as we know, none of the authors involved in the production of this material have any financial conflicts of interest with the research or researchers discussed.

## Dataset

The supplementary file `12893_2025_3407_MOESM1_ESM.xlsx` has two sheets. `Sheet1` has 30 cases and three
columns: Case Number, `"C" Pec Minor to Thoracodorsal Pedicle (mm)` and
`"B" Axillary Vein - LTV Junction to Thoracodorsal Pedicle (mm)`. The other sheet,
`Updated_Statistical_Analysis_wi...`, lists mean, SD, SE and 95% CI for C, B and A = C - B.
`thoracodorsal_pedicle_sheet1.csv` and `supplementary_stats_sheet.csv` are transcriptions.

What the paper says they are:

- Abstract, Methods: "During surgery, anatomical distances from the thoracodorsal pedicle (TDP) to key landmarks, the Lateral Thoracic Vein (LTV), and the pectoralis minor muscle were measured using vernier calipers."
- Methodology: "The thoracodorsal pedicle’s location was then studied by measuring the following distances using a vernier caliper in millimeters". Distance (c) is "Thoracodorsal pedicle from axillary vein and pectoralis minor intersection (intraoperative tissue pliability and retraction may influence exact measurements, and therefore some variability is expected)."
- Table 1 caption: "Summary of statistics showing mean, standard deviation, confidence interval and skewness of points A, B and C".
- Data availability: "The dataset supporting the conclusions of this article is(are) included in the supplementary file."
- The Methods and Results text contain no mention of simulation, random numbers or a seed.

## Finding

Column "C" of `Sheet1` is reproduced, case by case, by NumPy's legacy generator:

```python
import numpy as np
np.random.seed(42)
C = np.round(np.random.normal(28.7, 12.6, 30), 1)     # case n takes draw n-1
```

- **27 of 30 cells** equal the generated value at the printed precision (one decimal). The
  largest difference between a published value and the unrounded draw is 0.0499 mm.
- The mean 28.7 and SD 12.6 are not the paper's mean and SD of C (27.2 ± 10.0; Table 1: 27, 10).
- Stream positions 0-29 are consecutive, one draw per case in row order, so the workbook's row order is the stream order.
- Cases 1 and 2 are printed as `35` and `27`, which are the generated 34.96 and 26.96 at one decimal.
- **Not reproduced: cases 14, 15 and 20** (see "Not explained").
- The paper does not say the values were generated or simulated.

Run `python replay.py` (NumPy only). It writes `compare.csv` and prints:

    cases not reproduced by the stream: [14, 15, 20]
      case 14: published 14, generated 4.6
      case 15: published 17, generated 7.0
      case 20: published 18, generated 10.9

    27 of 27 reproduced cells equal the published value at one decimal (column C, cases 1-30 except [14, 15, 20]).

## Published vs generated values

Built from `compare.csv`. Bold rows are the three cases that are not reproduced.

<table>
<tr><th rowspan="2">Case Number</th><th colspan="2">"C" Pec Minor to Thoracodorsal Pedicle (mm)</th><th rowspan="2">published − generated</th></tr>
<tr><th>published</th><th>generated (1 decimal)</th></tr>
<tr><td>1</td><td>35.0</td><td>35.0</td><td>+0.04</td></tr>
<tr><td>2</td><td>27.0</td><td>27.0</td><td>+0.04</td></tr>
<tr><td>3</td><td>36.9</td><td>36.9</td><td>+0.04</td></tr>
<tr><td>4</td><td>47.9</td><td>47.9</td><td>+0.01</td></tr>
<tr><td>5</td><td>25.7</td><td>25.7</td><td>-0.05</td></tr>
<tr><td>6</td><td>25.7</td><td>25.7</td><td>-0.05</td></tr>
<tr><td>7</td><td>48.6</td><td>48.6</td><td>+0.00</td></tr>
<tr><td>8</td><td>38.4</td><td>38.4</td><td>+0.03</td></tr>
<tr><td>9</td><td>22.8</td><td>22.8</td><td>+0.02</td></tr>
<tr><td>10</td><td>35.5</td><td>35.5</td><td>-0.04</td></tr>
<tr><td>11</td><td>22.9</td><td>22.9</td><td>+0.04</td></tr>
<tr><td>12</td><td>22.8</td><td>22.8</td><td>-0.03</td></tr>
<tr><td>13</td><td>31.7</td><td>31.7</td><td>-0.05</td></tr>
<tr><td>14</td><td><b>14.0</b></td><td><b>4.6</b></td><td><b>+9.41</b></td></tr>
<tr><td>15</td><td><b>17.0</b></td><td><b>7.0</b></td><td><b>+10.03</b></td></tr>
<tr><td>16</td><td>21.6</td><td>21.6</td><td>-0.02</td></tr>
<tr><td>17</td><td>15.9</td><td>15.9</td><td>-0.04</td></tr>
<tr><td>18</td><td>32.7</td><td>32.7</td><td>+0.04</td></tr>
<tr><td>19</td><td>17.3</td><td>17.3</td><td>+0.04</td></tr>
<tr><td>20</td><td><b>18.0</b></td><td><b>10.9</b></td><td><b>+7.10</b></td></tr>
<tr><td>21</td><td>47.2</td><td>47.2</td><td>+0.03</td></tr>
<tr><td>22</td><td>25.9</td><td>25.9</td><td>+0.04</td></tr>
<tr><td>23</td><td>29.6</td><td>29.6</td><td>+0.05</td></tr>
<tr><td>24</td><td>10.7</td><td>10.7</td><td>-0.05</td></tr>
<tr><td>25</td><td>21.8</td><td>21.8</td><td>-0.04</td></tr>
<tr><td>26</td><td>30.1</td><td>30.1</td><td>+0.00</td></tr>
<tr><td>27</td><td>14.2</td><td>14.2</td><td>+0.00</td></tr>
<tr><td>28</td><td>33.4</td><td>33.4</td><td>-0.03</td></tr>
<tr><td>29</td><td>21.1</td><td>21.1</td><td>-0.03</td></tr>
<tr><td>30</td><td>25.0</td><td>25.0</td><td>-0.02</td></tr>
</table>

`compare.csv` holds the unrounded generated values and the differences.

## Supporting observations (`python checks.py`)

1. **The generator's parameters are not the paper's summary.**
   - The 30 unedited generated values have mean 26.33 and SD 11.34. The published column has mean 27.21 and SD 10.06; the paper reports 27.2 ± 10.0.
   - The replacement of cases 14, 15 and 20 by larger whole numbers raises the mean and lowers the SD towards the reported values. Why those three cells differ is not known.
2. **The paper's summary of B does not match the B column.**
   - The paper reports B as 13.1 ± 12.5 mm (Abstract; Table 1 "13", "12"). In `Sheet1` the B column has mean 13.17 and SD 4.73, range 5.1-23.9.
   - The paper's 95% CI for B is 8-17; the data give 11.4-14.9.
3. **The paper's summary of A = C - B does not match the data.** The paper reports 14.1 ± 16.0. The data give a mean of 14.04 and an SD of 10.55. The reported SD, 16.0, equals sqrt(10.0² + 12.5²) = 16.00781, the SD of a difference of two independent variables with the reported SDs. The correlation of C and B in `Sheet1` is 0.128.
4. **The statistics sheet is built from typed-in values.** In the workbook's statistics sheet, each SE equals the SD divided by sqrt(30), and each CI equals mean ± 1.96 SE, using the SDs 10, 12.5 and 16.00781059. The SD column does not come from `Sheet1` for B or A.
5. **Skewness and Shapiro-Wilk values differ from Sheet1.** Recomputed for C, B and A: skewness 0.56, 0.62, 0.59 (Table 1: 0.50, 0.30, 0.06); Shapiro-Wilk W 0.953, 0.952, 0.959 with p = 0.20, 0.20, 0.30 (Table 1: W 0.969, 0.983, 0.978 and p = 0.52, 0.90, 0.79).
6. **Rounding.** All values of C and B have at most one decimal. Whole numbers are 6 of 30 in C (35, 27, 14, 17, 18, 25) and 11 of 30 in B.
7. **Column B against the stream.** The best 30-draw window of the seed-42 normal stream (first 400 draws) has |r| = 0.60 with B, the uniform stream 0.51 (a match would give |r| near 1). `rngdetect screen` of B (shortlist matchers, CPU) reports no hit (`screen/out_B`).

## Technical notes

- `np.random.seed(42)` seeds NumPy's legacy Mersenne Twister (`RandomState`). `np.random.normal(28.7, 12.6, 30)` is `28.7 + 12.6 * z` for the first 30 standard normals of that stream, which come from its polar method starting at an even position (no earlier draw). The detector's name for this stream is `numpy_legacy:normal:even`, seed 42.
- The detector's own fit found two blocks in column C (positions 0-12 and 20-29, `screen/out_C_all`); the 27 cells here join them with cases 16-19, which also match. The original screen filed only the first block (13 values), so the "Generator details" table below lists 13 of 13; `replay.py` reproduces all 27.

## Not explained

- **Cases 14, 15 and 20 of column C.** Published 14.0, 17.0, 18.0; generated 4.6, 7.0, 10.9 (differences +9.4, +10.0, +7.1). All other cases equal the generated value to one decimal. No simple map explains the three: they are whole numbers, and their generated values rank 1st, 2nd and 4th from the bottom of the 30. Possible explanations include later edits to those cells or a second source; the repository cannot tell.
- **Column "B".** Not reproduced by any generator in the screen (`screen/out_B`, observation 7). The screen used the CPU shortlist matchers; an exhaustive search of every indexed seed was not run for B.
- **The parameters 28.7 and 12.6.** They do not equal any summary statistic in the paper.
- **The paper's summaries of B and A** (observations 2, 3 and 5) are not computed from `Sheet1`; their source is unknown.
- **Table 1 for C** (27 ± 10, CI 23-30, skewness 0.50, Shapiro-Wilk 0.969, p = 0.52) matches `Sheet1` only for the mean and SD.

## Open checks

- An earlier version of this work (a dissertation, thesis or preprint by the same authors) was not searched for.
- The paper's figures were not examined for plotted values; the captions of Figs. 3 and 4 describe a diagram and a clock-face position.
- An exhaustive screen of column B against every indexed seed was not run.

## Status

- Found with `rngdetect` version 0.1.0 (PMC Open Access supplementary-spreadsheet screen, 2026-11-13).
- Reviewer verdict: *pending*.
- The authors and the journal have not been contacted.
- This repository documents a reproducible numerical match and does not establish how or why the values entered the paper.

## About this reproduction

> This repository documents one paper. A short script reproduces values that the paper
> presents as data or results exactly from a standard random-number generator with a
> well-known seed. The scripts are self-contained (NumPy, and MATLAB/GNU Octave or R where the
> authors probably used that language), so you do not need to trust any detection tool: run
> them and compare the output with the published values.
>
> The match was replayed independently and reviewed against the paper's text. The scripts and
> this write-up were prepared with AI assistance (Claude Sonnet 5.5); `replay.py` fails unless every
> cell it reports as reproduced equals the published value, and any published cell that does
> not reproduce is listed under "Not explained".
>
> **Reading it.** A reproduced column shows that the published numbers equal a generator's
> output. It does not show how they got there. There can be innocent explanations, such as a
> placeholder table left in by mistake, a disclosed simulation we missed, or undisclosed
> anonymisation. The sections above state what the paper says about the values and what is
> still unexplained.

<!-- rngdetect-kit:start -->
## Generator details

Every block the `rngdetect` screen matched in this paper, with the call that regenerates it.
`rngdetect_replay_kit/` replays each block in a fresh session and checks it cell by cell against the
published values (`published_values.csv` gives each value's sheet and cell). The kit is
written automatically from the screen's fits and covers only those blocks; the sections above
cover the rest of the reproduction.

| block | where | Python (NumPy) | MATLAB / R | stream positions | values reproduced |
|---|---|---|---|---|---|
| F1B1 | 12893_2025_3407_MOESM1_ESM.xlsx [Sheet1], column '"C" Pec Minor to Thoracodorsal Pedicle (mm)' | `np.random.seed(42)`, then `np.random.normal(28.7, 12.6, 13)` | — | 0–12 | 13 of 13 |

- **Stream positions** are 0-based draws after seeding. A block starting at position *k* takes
  the values that follow the first *k* draws; the code draws through the block's last position
  and keeps the block's slice (see `replay.py`).
- **Consecutive blocks.** Blocks under one seed whose positions follow on from each other are
  consistent with one run of the generator drawing them in order.
- **Normal draws** count standard-normal values (NumPy's legacy polar method, generated in pairs).
<!-- rngdetect-kit:end -->

## Files

| file | contents |
|---|---|
| `README.md` | this write-up |
| `thoracodorsal_pedicle_sheet1.csv` | `Sheet1` of the supplementary workbook, transcribed |
| `supplementary_stats_sheet.csv` | the workbook's statistics sheet, transcribed |
| `replay.py` | regenerates column C with NumPy and compares every cell; writes `compare.csv` |
| `compare.csv` | published, generated (unrounded) and difference for each case of column C |
| `checks.py` | recomputed summaries, rounding patterns, comparison of the paper's statistics with `Sheet1` |
| `screen/` | `rngdetect screen` inputs (`B.csv`, `C_all.csv`) and JSON output (`out_B/`, `out_C_all/`) |
| `requirements.txt` | `numpy`, `scipy` |
| `rngdetect_replay_kit/` | the `rngdetect` replay kit: `published_values.csv` (each matched value with its sheet and cell), `replay.py`, and the `compare.csv` they write |

## Run

```
pip install -r requirements.txt
python replay.py
python checks.py
cd rngdetect_replay_kit && python replay.py
```

**Funding stated** (Funding). "No fundings/grants was provided for this research."
