# Blueprint: FM_yield_curve (week 3)

Design document for the rewrite of `/home/user/FM_yield_curve`. Written 23 December 2026 on top of the
**first-pass fixes**, which were uncommitted in the working tree when I read them and were committed by
another session as `1c65943` while this document was being written. I re-read the committed
`instrument_classes.py` (one change since my first reading: `Bond._reprice` no longer calls
`self.set_ytm`); "working tree" and "first pass" below mean that commit. Nothing in any repository was
edited to produce this document.

**Amended 23 December 2026** against `blueprints/CROSS_CHECK.md` (amendments A1 to A41, the workload
table, the standard AI texts and the defaults in its Part 4.2), the rules given to every builder, and
the repository-specific rules for this week (module compatibility, subclass safety, alias direction,
packaging, and the verification items V1 to V15 in `reviews/FM_yield_curve_verify1.md`). The changes
are worked into the sections they touch; section 10 lists each amendment, where it landed, and what
was not applied and why. Where this document and an older copy disagree, this document is the
specification. **Updated by the stage 0 builder on 23 December 2026:** section 11 records what was
built, what was checked, and the few places where the built code differs from the text above it
(all additions: extra input checks and one extra output of the data script). Sections 2.1, 2.2 and
8 were corrected in place where a notebook builder would otherwise read something untrue. The copy as it stood before amendment is
`/tmp/claude-0/s/423323922360/scratchpad/work/yc_amend/FM_yield_curve.blueprint.before_amend.md`.

Builder resources (all under `/tmp/claude-0/s/423323922360/scratchpad/work/yc_blueprint/`):

| Path | What it is |
|---|---|
| `rba/f1-data.csv`, `rba/f2-data.csv` (also `f1.1`, `f2.1`) | RBA statistical tables as downloaded on 23 December 2026 (untrusted raw downloads: read with `python3 -I`) |
| `data/rba_yields_2026-12-16.csv`, `data/bootstrap_inputs_2026-12-16.csv`, `data/zero_curve_2026-12-16.csv` | The three data files to commit, already built |
| `tools/build_data.py` | Script that builds the first two data files from the RBA tables (ran here with `--offline rba`) |
| `tools/make_class_diagram.py`, `images/class_diagram.png` | Script and its output: the corrected class diagram, Matplotlib only |
| `proto/instrument_classes.py`, `proto/curve_classes_and_functions.py` | A working **prototype** of the module API in section 3 as first designed. It is a reference for numbers, not the final text: it has no docstrings, is not written to the code-style standard, and differs from the amended specification in four places: the alias runs the wrong way (`class BankBill`, section 3.2), it calls overridable methods from constructors and setters (section 3), it has no quote memory (section 3.2), and `exp_interp` rejects a list or array `x` (section 3.3). The existing 42 tests pass against it except the one named in section 3.6 |
| `tools/blueprint_numbers.py`, `tools/exercise_numbers.py` | The scripts that produced every number in this document (ran here) |

Conventions in this document: "Ran" means I executed it here; numbers are quoted to the precision a
notebook should print. Decision numbers (C1 to C18, and 1 to 14 for this repository) are those in
`/home/user/FM_intro/COURSE_DECISIONS.md`.

---

## 1. Week summary

Week 3 has two aims and says so: **object-oriented programming is the method and a bootstrapped zero curve
is the product** (Decision 1). Students arrive with week 1 Python (functions, modules, pandas and pyplot
basics, a bond PV function) and week 2 pandas practice, `assert` and `raise`. They have copied one class
as a recipe in week 2 (`ReportPDF`) and have never written one. The week first
teaches the interest-rate arithmetic the curve needs, using functions only (notebooks 1 and 2); then
teaches classes from zero in two sittings, building cash flows, bank bills and bonds (notebooks 3 and 4);
then builds a zero curve class and values instruments on it (notebook 5); bootstraps a curve from bill and
bond yields, first by hand and then from Reserve Bank of Australia data (notebook 6); and finally uses the
curve for risk (DV01 and duration by bumping the curve, with Silicon Valley Bank as the episode) and turns
the week's `assert` checks into `pytest` tests (notebook 7).

**Total student time: about 8.25 hours of core work, about 10.5 hours with the optional material**
(CROSS_CHECK Part 2; the split is an estimate, not a measurement).

| Notebook | 1 | 2 | 3 | 4 | 5 | 6 | 7 | Total |
|---|---|---|---|---|---|---|---|---|
| Core (minutes) | 60 | 60 | 75 | 90 | 75 | 75 | 60 | 495 (8.25 h) |
| With optional (minutes) | 75 | 75 | 90 | 110 | 90 | 100 | 90 | 630 (10.5 h) |

Optional, and labelled "optional" in its heading wherever it appears: exercises 4 and 5 of every
notebook; notebook 6 section 10 (the general bootstrap) and the off-curve bond example in notebook 6
section 9; notebook 7 section 4 (the rule of thumb and convexity). Nothing is deleted for workload
reasons. Never optional: every numbered section of notebooks 3 and 4 (classes), notebook 6 sections 1
to 8, notebook 7 sections 5 to 7 (the episode, `pytest`, "Using AI well"), and exercises 1 to 3 of
every notebook. The reference page and README are not counted.

At the end of the week a student can:

- state the compounding basis of any rate and convert between simple, m-times-a-year and continuous rates;
  price an Australian bank bill by days on an actual/365 basis;
- compute discount factors, zero rates and forward rates, and interpolate a discount factor log-linearly,
  knowing that this makes forward rates piecewise constant;
- write a class with `__init__`, attributes, methods and `__repr__`; use inheritance, `super()`, overriding,
  polymorphism and composition; read and import classes from a module;
- price a bond from its yield and solve for its yield from its price with `scipy.optimize.brentq`;
- build a zero curve by bootstrapping, check that it reprices its inputs to zero, plot zero, par and
  forward curves, and say which simplifications were made;
- measure DV01 and duration by bumping a curve and explain why a holder of long bonds loses when rates rise;
- write and run a `pytest` test, and specify a coding task to an AI assistant with a known value to check.

---

## 2. File plan

Status: **K** kept, **R** rewritten in place, **N** new, **D** deleted, **M** moved/renamed (use `git mv`
so history follows). Module and class names that `FM_labs` may import are all preserved (C2).

### 2.1 Repository after the rewrite

| Path | Status | One line |
|---|---|---|
| `README.md` | R | To the week 1 standard and in the common section order of CROSS_CHECK A28: what the week is, where it fits, before you start, Codespace start, contents with Core and With optional times, data, the modules and how other repositories install them, the standard AI paragraph (C5, A11), getting help, glossary additions, licence. Section 4.9 |
| `1_rates_and_compounding.ipynb` | M+R from `time_value_of_money/1_intro_to_compound_frequency.ipynb` | Simple interest and bank bills (days, actual/365), compounding frequency, EAR, continuous compounding, conversions, discount and accumulation factors. Functions only |
| `2_zero_rates_forwards_and_interpolation.ipynb` | M+R from `time_value_of_money/2_time_weighted_averages.ipynb`; absorbs `3_exponential_interpolation` and `4_discount_vs_atmat` | Zero rates, forward rates, log-linear interpolation, first plots of a curve. Functions only |
| `3_classes_and_objects.ipynb` | M+R from `0_OOP_intro_financial_instruments.ipynb` (first half) | Classes from zero, starting from the one class students copied in week 2: `class`, `__init__`, `self`, methods, `__repr__`, `raise` (reminder); builds `CashFlows` |
| `4_inheritance_bills_and_bonds.ipynb` | N (second half of old notebook 0) | Inheritance, overriding, the bank bill class, `Bond`, yield from price with `brentq`, polymorphism, `Portfolio`, hand-over to the module and its two names for one class |
| `5_the_zero_curve_class.ipynb` | M+R from `1_adding_a_zero_curve.ipynb` | `ZeroCurve`: nodes, rules, plotting, PV and NPV of flows, instruments and portfolios |
| `6_bootstrapping_a_zero_curve.ipynb` | M+R from `2_curve_enhancement_bootstrap.ipynb` | Bootstrap by hand, `YieldCurve`, RBA data, par/zero/forward, simplifications; the general bootstrap as an optional extension |
| `7_duration_dv01_and_testing.ipynb` | N | Bumping the curve, DV01, duration, Silicon Valley Bank, `assert` to `pytest`, "Using AI well" |
| `class_reference.md` | N (replaces `OVERVIEW_OF_CLASSES.ipynb`) | Reference page: class diagram image, one table per class, old and new names, conventions. Markdown so GitHub renders it and nothing needs to run |
| `OVERVIEW_OF_CLASSES.ipynb` | D | Replaced by `class_reference.md` (Decision 2, 4) |
| `time_value_of_money/3_exponential_interpolation.ipynb`, `time_value_of_money/4_discount_vs_atmat.ipynb`, folder `time_value_of_money/` | D | Content merged into notebooks 1 and 2 |
| `instrument_classes.py` | R | `CashFlows`, `Bank_bill` (PEP 8 alias `BankBill`), `Bond`, `Portfolio`. API in section 3.2 |
| `curve_classes_and_functions.py` | R | `exp_interp`, `ZeroCurve`, `YieldCurve`, `dv01`, `curve_duration`, `zero_curve_from_csv`. API in section 3.3 |
| `rate_tools.py` | N | The small functions written in notebooks 1 and 2 (bill price, conversions, discount factor, forward rate). API in section 3.1 |
| `tests/test_instruments.py`, `tests/test_curves.py` | R (extend) | Existing 42 tests kept; one changed; new tests for the new API, for subclass safety and for the older call patterns in section 3.8. Section 3.6 |
| `tests/test_rate_tools.py`, `tests/test_data.py` | N | Tests for `rate_tools.py`; a test that bootstrapping `data/bootstrap_inputs_2026-12-16.csv` reproduces `data/zero_curve_2026-12-16.csv` |
| `data/rba_yields_2026-12-16.csv` | N | Seven published yields on 16 December 2026 (three bank bill rates, four government bond yields). Section 2.2 |
| `data/bootstrap_inputs_2026-12-16.csv` | N | Two bills and nine par bonds on a half-year grid, derived from the snapshot. Section 2.2 |
| `data/zero_curve_2026-12-16.csv` | N | The bootstrapped zero curve (11 nodes). Read by notebook 7. Week 6 commits a byte-for-byte copy (A2), so this file is committed exactly as staged: SHA-256 `5d838994ce043eefdcf17b1209602e26b96ff0957e8126208a030e31e33592d0` |
| `data/README.md` | N | One block per file in the course template (CROSS_CHECK Part 3.3): source, retrieval and snapshot dates, how it was made, shape, columns and units, missing values, caveats; redistribution terms are for the course owner to confirm. Section 2.2 |
| `tools/build_data.py` | N | Maintainers only (the README says so): rebuilds all three data files from the RBA tables (the third by bootstrapping the second with `YieldCurve`); `--offline DIR` reads saved copies; `--output DIR` writes somewhere other than `data/`. Same path as the other weeks (A26). Stage 0 ran it both ways and each run reproduced the three committed files byte for byte (section 11) |
| `tools/make_class_diagram.py` | N | Maintainers only: draws `images/class_diagram.png` with Matplotlib (no Graphviz) |
| `images/class_diagram.png` | N | Committed, corrected class diagram |
| `requirements.txt` | R | The course core block only (A10), in this order: `ipykernel`, `numpy>=2.0`, `pandas>=2.2`, `matplotlib>=3.8`, `scipy>=1.11`, `pytest>=8`. Week 3 has no extras: no `yfinance` (it downloads nothing from Yahoo), no `requests` (the optional RBA download uses pandas), no `graphviz`, no `tabulate`, no `math`. First lines are comments: what the file is for and the versions last tested |
| `pyproject.toml` | R | Real metadata; three modules; dependency `scipy` only; `pip install /home/user/FM_yield_curve` must work. Section 3.5 |
| `.devcontainer/devcontainer.json` | N | The one course devcontainer (A9), exactly the JSON below this table |
| `.gitignore` | R | The course core list (A27), one pattern per line: `output/`, `*.html`, `*.pdf`, `__pycache__/`, `*.pyc`, `.ipynb_checkpoints/`, `.venv/`, `.env`, `.pytest_cache/`, `.DS_Store`; plus this week's two: `*.egg-info/` and `build/` (both are written by `pip install .`). The first-pass line `class_diagram.png` must go: it would also ignore `images/class_diagram.png` |
| `output/` | not committed | Notebook 7 writes practice test files here; gitignored |
| `CONTENT_REVIEW.md` | K, then updated | The implementation pass adds a status table (as week 1 did) |
| `LICENSE`, `CODEOWNERS` | K | Unchanged. `CODEOWNERS` stays at the root (A38: harmless; the owner may want one location for all weeks) |

```json
{
  "name": "FM_yield_curve",
  "image": "mcr.microsoft.com/devcontainers/python:3.13",
  "postCreateCommand": "pip install -r requirements.txt",
  "customizations": {
    "vscode": { "extensions": ["ms-python.python", "ms-toolsai.jupyter"] }
  }
}
```

Nothing writes to the repository root when a notebook runs. No notebook needs the network: every
notebook reads the committed files in `data/` by default, and the one live download (notebook 6,
section 8) sits in a cell guarded by `USE_LIVE_DATA = False`, the switch name used in every week (A7),
so it is shown and not executed. Every notebook file stays under 1 MB and no cell prints more than 12
table rows (A39).

### 2.2 Data files (real RBA data was obtained)

**Fetched here on 23 December 2026, HTTP 200**, with
`curl -L -A "Mozilla/5.0" https://www.rba.gov.au/statistics/tables/csv/<name>.csv`:

| Table | File | Used |
|---|---|---|
| F1 Interest Rates and Yields: Money Market: Daily | `f1-data.csv` (publication date in file: 23-Dec-2026) | Yes |
| F2 Capital Market Yields: Government Bonds: Daily | `f2-data.csv` (publication date in file: 18-Dec-2026) | Yes |
| F1.1 and F2.1 (monthly versions) | `f1.1-data.csv`, `f2.1-data.csv` | No (fetched to check; daily tables are enough) |

Layout of both files: line 1 is the table title; then rows labelled `Title`, `Description`, `Frequency`,
`Type`, `Units`, two blank rows, `Source`, `Publication date`, `Series ID`; then one row per date
(`dd-Mon-yyyy` in the daily files). Columns are found by **Series ID**, never by position.

**Snapshot date: 16 December 2026**, the latest date present in both daily tables when fetched.

| Series ID | Table | RBA title | Value (per cent) | Used as |
|---|---|---|---|---|
| `FIRMMBAB30D` | F1 | EOD 1-month BABs/NCDs | 4.81 | bank bill, 30 days |
| `FIRMMBAB90D` | F1 | EOD 3-month BABs/NCDs | 4.94 | bank bill, 90 days |
| `FIRMMBAB180D` | F1 | EOD 6-month BABs/NCDs | 5.22 | bank bill, 180 days |
| `FCMYGBAG2D` | F2 | Australian Government 2 year bond | 4.465 | par bond, 2 years |
| `FCMYGBAG3D` | F2 | Australian Government 3 year bond | 4.326 | par bond, 3 years |
| `FCMYGBAG5D` | F2 | Australian Government 5 year bond | 4.340 | par bond, 5 years |
| `FCMYGBAG10D` | F2 | Australian Government 10 year bond | 4.668 | par bond, 10 years (general bootstrap exercise only) |

Context value, for maintainers only: Cash Rate Target `FIRMMCRTD` = 4.85 on the same date. It is in no
committed file, so no notebook quotes it (section 10, item 4).
Not usable: the OIS columns end on 1 December 2022 and the Treasury Note columns end in 2013 (checked),
so the only current short-end series in F1 are the bank bill rates. The F1 "Source" row gives ASX for the
bill rates and the F2 row gives RBA for the bond yields; F2 describes the yields as "interpolated".

What may and may not be said about these numbers in teaching text:

- May say: what the RBA titles say; that the short rates are for bank paper ("Bank Accepted Bills /
  Negotiable Certificates of Deposit") and the longer ones for Australian Government bonds, so the two
  groups are different borrowers and the step between 6 months and 2 years is not purely a term effect.
- May say (confirmed in the ASX *Interest Rate Derivatives Price and Valuation Guide*, the source the
  review read): bank bills are priced with simple interest on an actual/365 basis,
  `P = F / (1 + y * d / 365)`; Treasury bonds pay half-yearly and their formula uses `i = yield / 200`.
- Must not say: which instruments market participants put in which curve; the ex-interest period; price
  rounding (all marked unconfirmed in the review).
- The mapping of "1-month, 3-month, 6-month" to 30, 90 and 180 days comes from the RBA series
  identifiers. Say "nominal 30, 90 and 180 days".

**File 1: `data/rba_yields_2026-12-16.csv`** (built; 7 rows). Columns:
`date, instrument, tenor, maturity_years, days, yield_percent, yield_basis, rba_table, series_id`.

```
date,instrument,tenor,maturity_years,days,yield_percent,yield_basis,rba_table,series_id
16-Dec-2026,bank_bill,1 month,0.082192,30,4.81,"simple interest, actual/365",F1,FIRMMBAB30D
16-Dec-2026,bank_bill,3 months,0.246575,90,4.94,"simple interest, actual/365",F1,FIRMMBAB90D
16-Dec-2026,bank_bill,6 months,0.493151,180,5.22,"simple interest, actual/365",F1,FIRMMBAB180D
16-Dec-2026,government_bond,2 years,2.000000,,4.465,compounded twice a year,F2,FCMYGBAG2D
16-Dec-2026,government_bond,3 years,3.000000,,4.326,compounded twice a year,F2,FCMYGBAG3D
16-Dec-2026,government_bond,5 years,5.000000,,4.340,compounded twice a year,F2,FCMYGBAG5D
16-Dec-2026,government_bond,10 years,10.000000,,4.668,compounded twice a year,F2,FCMYGBAG10D
```

**File 2: `data/bootstrap_inputs_2026-12-16.csv`** (built; 11 rows). The simple bootstrap needs every
coupon date to be a curve node, so this file puts the instruments on a half-year grid. The two bills use
maturities of exactly 0.25 and 0.5 years (a stated simplification; exercise 4 of notebook 6 measures it).
Each bond is a **par bond**: coupon rate equal to its yield, semi-annual, face 100, so its price is 100.
Yields at grid points the RBA does not publish are **linearly interpolated in maturity** between the
neighbouring published yields (0.5-year bill, 2, 3 and 5-year bonds), rounded to three decimals, and
labelled `interpolated` in the file.

```
instrument,maturity_years,yield_percent,coupon_percent,frequency,source
bank_bill,0.25,4.94,,,RBA F1 FIRMMBAB90D
bank_bill,0.50,5.22,,,RBA F1 FIRMMBAB180D
par_bond,1.00,4.968,4.968,2,interpolated
par_bond,1.50,4.717,4.717,2,interpolated
par_bond,2.00,4.465,4.465,2,RBA F2 FCMYGBAG2D
par_bond,2.50,4.396,4.396,2,interpolated
par_bond,3.00,4.326,4.326,2,RBA F2 FCMYGBAG3D
par_bond,3.50,4.330,4.330,2,interpolated
par_bond,4.00,4.333,4.333,2,interpolated
par_bond,4.50,4.337,4.337,2,interpolated
par_bond,5.00,4.340,4.340,2,RBA F2 FCMYGBAG5D
```

**File 3: `data/zero_curve_2026-12-16.csv`** (built): the result of bootstrapping file 2 with
`YieldCurve`. Columns `maturity_years, zero_rate, discount_factor` (decimals, 8 places; zero rates
continuously compounded). The stage 0 builder commits the staged file **byte for byte** (FM_options
already holds a copy with the same SHA-256, A2), regenerates the curve with the final module, and
`tests/test_data.py` asserts agreement to 1e-7. If the regenerated values would print differently at
8 decimals, the builder does not overwrite the file: it stops and reports to the coordinator.

```
maturity_years,zero_rate,discount_factor
0.25,0.04909744,0.98780066
0.50,0.05153042,0.97456388
1.00,0.04904250,0.95214066
1.50,0.04654489,0.93256415
2.00,0.04402052,0.91572330
2.50,0.04334469,0.89730296
3.00,0.04264677,0.87990590
3.50,0.04271014,0.86115093
4.00,0.04275771,0.84279557
4.50,0.04281251,0.82476541
5.00,0.04285423,0.80712948
```

`data/README.md` follows the course template (CROSS_CHECK Part 3.3, A29): one block per file, with
these labels in this order, then one closing paragraph.

```text
### <file name>
What it is:        one sentence.
Source:            organisation and page or library call.
Retrieved:         date. (Snapshot date, if different: date.)
How it was made:   the exact call, or "python3 tools/build_data.py".
Shape:             rows by columns; first and last date.
Columns and units: each column, currency, decimals or per cent.
Price basis:       "not a price file" for all three files this week.
Missing values:    how many and where; "left empty in the file, never filled".
Caveats:           terms of use, known traps, "illustrative" or "fictional" where it applies.
```

Content for the three blocks:

| Label | `rba_yields_2026-12-16.csv` | `bootstrap_inputs_2026-12-16.csv` | `zero_curve_2026-12-16.csv` |
|---|---|---|---|
| Source | Reserve Bank of Australia, Statistical Tables F1 and F2, the two CSV URLs in this section, with the seven series identifiers | Derived from the first file | Derived from the second file |
| Retrieved | 23 December 2026. Snapshot date: 16 December 2026 | same | same |
| How it was made | `python3 tools/build_data.py` (live) or `python3 tools/build_data.py --offline <folder>` | the same script | the same script, which bootstraps the second file with `YieldCurve` (the same loop is in notebook 6 section 8 and in `tests/test_data.py`) |
| Shape | 7 rows by 9 columns; one date | 11 rows by 6 columns | 11 rows by 3 columns |
| Columns and units | as listed above; yields in per cent a year; `maturity_years` in years; `days` nominal | yields and coupons in per cent a year; `frequency` in coupons a year | `zero_rate` a decimal, continuously compounded; `discount_factor` a number; 8 decimals |
| Missing values | `days` is empty for the four bonds | `coupon_percent` and `frequency` are empty for the two bills | none |
| Caveats | Bank paper and government bonds are different borrowers; the RBA describes the bond yields as interpolated | Five of the eleven numbers are published (the 3-month and 6-month bill rates and the 2, 3 and 5-year bond yields) and six are interpolated by us (rows labelled `interpolated`); bill maturities of 0.25 and 0.5 years stand for nominal 90 and 180 days. (The first design said "seven published": seven is the row count of the first file, not of this one. Corrected at stage 0; notebook 6 must say five and six) | A teaching curve with the simplifications listed in notebook 6 section 11. FM_options holds a byte-for-byte copy (SHA-256 above): if this file is ever rebuilt, both weeks change together |

Every block's caveats also carry this sentence: "Redistribution and attribution terms for RBA data are
for the course owner to confirm." (The stage 0 builder read the RBA's Copyright and Disclaimer
Notice at `https://www.rba.gov.au/copyright/` on 23 December 2026 and recorded what it says in a
"Terms of use" section of `data/README.md`: attribution in the form "Source: Reserve Bank of
Australia [year]"; financial data has its own terms; **material with a third-party source needs
that party's consent, and table F1 gives ASX as the source of the three bank bill series**. That
last point is an owner question: Q11, section 11.)
Closing paragraph, common to all weeks: the notebooks run from these files; the live download in
notebook 6 is optional (`USE_LIVE_DATA = True`) and gives different numbers on a later date; rerunning
the build script changes the numbers quoted in the notebooks. The course refreshes all snapshots
together once a year and recomputes the number tables (CROSS_CHECK default D9).

### 2.3 The class diagram

`images/class_diagram.png` is produced by `python3 tools/make_class_diagram.py` (Matplotlib patches and
arrows, 150 dpi, about 95 KB; prototype output inspected here). It corrects E21: inheritance arrows are
solid and point from child to parent (`BankBill`, `Bond`, `Portfolio` to `CashFlows`; `YieldCurve` to
`ZeroCurve`); three dashed "uses" arrows are labelled "contains (has a list of)" (`Portfolio` to
`BankBill` and `Bond`), "is built from" (`YieldCurve` to `Portfolio`) and "values (npv, pv)" (`ZeroCurve`
to `CashFlows`); the two module names sit above the two groups. The image is committed and embedded in
`class_reference.md`, the README and the recap of notebook 6 with
`![Class diagram](images/class_diagram.png)`. No notebook draws it. The bank bill box is labelled
`BankBill` with `Bank_bill` in smaller type under it (the staged script and image label it `BankBill`
only; the stage 0 builder adds the second line and regenerates the image).

---

## 3. Shared module API

Three modules sit in the repository root. All three are importable from a notebook in the same folder and
installable from another repository through `pyproject.toml`.

General rules for all module code: module, class and public-method docstrings in the week 1 style
(one-line summary, then parameters with units); double quotes; no `lambda`, no decorators, no type hints,
no f-string tricks beyond week 1; private helpers start with one underscore; no printing; no plotting
(Matplotlib is not a dependency of the modules). Errors on bad input are `ValueError` with a message that
names the offending value, except `TypeError` where stated.

**Compatibility (binding on the stage 0 builder).** A separate labs repository imports these modules.
Every public name that exists at commit `1c65943` (module, class, method, function, attribute,
argument name and positional order) stays importable and keeps working for calls that were valid
before. New names are added beside old ones; where the new name is only a PEP 8 spelling of an old
one, **the old name stays the real definition and the new name is the alias** (`BankBill = Bank_bill`,
`get_accumulation_factor` beside `get_AtMat`). Section 3.8 lists the older call patterns the
verification found and how each must behave.

**Subclass safety (binding on the stage 0 builder).** Labs write subclasses of these classes (git
history shows a corporate bond lab that writes `class CorporateBond(Bond)` with `def set_ytm(self):`
taking no argument, and a lab whose students write their own `bootstrap`), and this week teaches
overriding with `set_cash_flows` and `__repr__`. A subclass may override any state-changing public
method, possibly with a different signature or using attributes it sets only after
`super().__init__()` returns. So **base-class code never calls, on `self`, a public method that
changes state**: no `self.set_ytm`, `self.set_price`, `self.set_cash_flows`, `self.set_...`,
`self.add_cash_flow`, `self.clear_cash_flows`, `self.add_bond`, `self.add_bank_bill`,
`self.add_zero_rate`, `self.add_discount_factor` or `self.bootstrap` anywhere inside the three
modules. Constructors, setters and `bootstrap` call private helpers only: `_price_from_ytm(ytm)`,
`_ytm_from_price(price)`, `_reprice()`, `_build_cash_flows()` (which writes the two lists directly),
`_add_node(...)`. The public `set_ytm`, `set_price`, `set_cash_flows()`, `add_zero_rate` and
`add_discount_factor` are thin wrappers around those helpers. Wherever this document says a
constructor or setter "calls `set_cash_flows()`" or "reprices", read "calls the private helper".
Two kinds of call are deliberately left public, because there the override *should* win: reading
methods on the curve (`npv`, `pv`, `get_zero_rate` and `get_forward_rate` go through
`self.get_discount_factor` or `self.get_AtMat`, as at `1c65943`), and calls on *other* objects
(`Portfolio` reads each instrument with `instrument.get_cash_flows()`, and `bootstrap` reads
`get_price()`, `get_face_value()`, `get_maturity()` and `get_cash_flows()` of each instrument, so a
lab's `CorporateBond` is used as its author wrote it). The first-pass commit already applies the rule
in `Bond._reprice` and in the two `Bank_bill` setters; the rewrite applies it everywhere. The
prototype does **not** follow this rule and must not be copied on this point. Tests (names in section
3.6): a `Bond` subclass with `set_ytm(self)` taking no argument can be built with setters, as the
corporate bond lab does; a `Bond` subclass whose `set_ytm(self, ytm)` adds a spread has the spread
applied once however many setters follow; a subclass whose `set_cash_flows` needs an attribute set
after `super().__init__()` can be constructed and have its maturity changed.

Units everywhere: time in **years** as a float (`maturity`), or **days** as an int where a parameter is
called `days` (converted with `days / 365`); rates and yields as **decimals per year** (0.05 is 5%);
money in currency units; cash flows from the **buyer's side** (price paid is negative at time 0).

### 3.1 `rate_tools.py` (new; taught in notebooks 1 and 2)

| Function | Returns | Behaviour | Taught in |
|---|---|---|---|
| `bill_price(face_value, ytm, days)` | float: `face_value / (1 + ytm * days / 365)` | `ValueError` if `days <= 0` or `face_value <= 0` | NB1 s2 |
| `bill_yield(face_value, price, days)` | float: `(face_value / price - 1) * 365 / days` (simple, actual/365) | `ValueError` if `days <= 0` or `price <= 0` | NB1 s2 |
| `effective_annual_rate(rate, frequency)` | float: `(1 + rate / frequency) ** frequency - 1` | `frequency` is compounding periods per year, a positive int; `ValueError` otherwise | NB1 s3 |
| `to_continuous(rate, frequency)` | float: `frequency * log(1 + rate / frequency)` | rate compounded `frequency` times a year to the equivalent continuous rate | NB1 s5 |
| `from_continuous(rate, frequency)` | float: `frequency * (exp(rate / frequency) - 1)` | inverse of `to_continuous` | NB1 s5 |
| `convert_frequency(rate, from_frequency, to_frequency)` | float | `from_continuous(to_continuous(rate, from_frequency), to_frequency)` | NB1 s5 |
| `simple_to_continuous(rate, years)` | float: `log(1 + rate * years) / years` | simple rate over a term of `years` to the continuous zero rate for that term; `ValueError` if `years <= 0` | NB1 s5 |
| `discount_factor(zero_rate, years)` | float: `exp(-zero_rate * years)` | `zero_rate` continuous | NB1 s6 |
| `accumulation_factor(zero_rate, years)` | float: `exp(zero_rate * years)` | reciprocal of the discount factor | NB1 s6 |
| `forward_rate(discount_factor_start, discount_factor_end, start, end)` | float: `log(df_start / df_end) / (end - start)` | continuous forward rate between two dates; `ValueError` if `end <= start` | NB2 s3 |

Imports `math` only. Notebooks import it as `import rate_tools` (week 1 "form 1") in notebooks 1 and 2
after the functions have been written in cells, and as `from rate_tools import ...` afterwards.

### 3.2 `instrument_classes.py`

Class statement names: `CashFlows`, **`Bank_bill`**, `Bond`, `Portfolio`, unchanged from `1c65943`.
Immediately after the `Bank_bill` class the module has

```python
# PEP 8, Python's style guide, writes class names in CapWords. This class was
# first written as Bank_bill, and the labs and older code use that name, so
# it stays. BankBill is a second name for the same class: use it in new code.
BankBill = Bank_bill
```

so `from instrument_classes import BankBill` works and every older import is untouched. **This is the
reverse of the first design of this blueprint** (`class BankBill` with `Bank_bill = BankBill`). The
repository rule for this rewrite is that PEP 8 names are added beside old names by alias, which is
also the literal wording of Decision 5 ("Add PEP 8 aliases (`BankBill`)"); it keeps
`Bank_bill.__name__`, `type(bill).__name__` and the class name in tracebacks exactly as lab code has
always seen them, so CROSS_CHECK A34's question to the owner (does lab code test the class name?) no
longer needs an answer. The cost is cosmetic and is handled in two places: `__repr__` writes the
preferred name (below), and notebook 4 section 7 shows and explains `BankBill.__name__`.
"`BankBill`" in the rest of this document means the class reached through either name; notebooks and
new tests use `BankBill`.

**Quote memory (settles V2 and V3 of the verification; binding).** A bill or bond remembers what the
user quoted for it, in a private attribute `_quote`, and the structural setters (`set_face_value`,
`set_maturity`, `set_days`, `set_coupon`, `set_frequency`) recalculate only what was *not* quoted.

| `_quote` | How the object gets there | What a structural setter then does |
|---|---|---|
| `"par"` | constructor called with neither `ytm` nor `price` | the instrument stays at par: `price = face_value`; `ytm` is the coupon rate for a bond and `0.0` for a bill |
| `"ytm"` | constructor with `ytm` only; the base `set_ytm(ytm)` | keeps the yield, recalculates the price (the E17 fix; pinned by two existing tests) |
| `"price"` | constructor with `price` only; the base `set_price(price)` | keeps the price, recalculates the yield (closed form for a bill, `brentq` for a bond; `ytm = None` if no yield in the bracket gives that price) |
| `"as given"` | constructor with both `ytm` and `price`; **or** the base class finds that `ytm` or `price` is no longer the value it last wrote (a subclass method or a direct assignment such as `bond.price = 95` changed it) | changes neither: both stay exactly as they are, which is what every setter did before the first pass |

Implementation: the base class records `self._written = (self.ytm, self.price)` every time it writes
them; `_reprice()` starts with `if (self.ytm, self.price) != self._written: self._quote = "as given"`.
After any structural setter the cash flow list is rebuilt from the current price by
`_build_cash_flows()` (cleared if the price is `None` or the bond's periods are not whole). The class
docstrings state the rule in one sentence ("the instrument remembers whether you quoted a yield or a
price, and keeps that fixed when you change anything else") and `class_reference.md` gives the table.
Why: with this rule the price-first call orders in V2 give the prices they gave before the first
pass (`Bank_bill(); set_price(98.75); set_maturity(0.5)` keeps 98.75; `b = Bond(); b.price = 95;`
then three setters keeps 95), a bond given a coupon and no quote is priced at 100 per 100 face as it
was (V3), every object the base class prices is internally consistent (E17), and a subclass that
prices itself is left alone.

**`CashFlows`** (taught NB3 s9)

| Member | Signature and behaviour |
|---|---|
| attributes | `maturities` (list of float, years), `amounts` (list of float). Public, as now |
| `__init__(self)` | two empty lists |
| `__repr__(self)` | `"CashFlows(3 cash flows)"` |
| `add_cash_flow(self, maturity, amount)` | appends; `ValueError` if `maturity < 0` (new check; listed in section 3.8) |
| `get_cash_flow(self, maturity)` | amount at the first matching maturity, or `None` (unchanged; docstring says exact match and first match only) |
| `get_maturities(self)`, `get_amounts(self)` | copies of the lists (unchanged) |
| `get_cash_flows(self)` | list of `(maturity, amount)` tuples in insertion order (unchanged) |
| `clear_cash_flows(self)` | empties both lists (first-pass addition, kept) |
| `set_cash_flows(self)` | **new on the base class**: does nothing and returns `None` ("a plain list has nothing to rebuild; child classes override this"). Gives notebook 4 a real example of overriding (G5) and lets any `CashFlows` be passed where instruments are. No base-class code calls it |

**`Bank_bill(CashFlows)`**, PEP 8 alias `BankBill` (taught NB4 s1 to s2)

`__init__(self, face_value=100, maturity=0.25, ytm=None, price=None, days=None)`

- `days` is new and last, so every existing positional call is unchanged. If `days` is given,
  `maturity = days / 365` and `self.days = days`; otherwise `self.days = None`.
- `ValueError` if `face_value <= 0` or the resulting `maturity <= 0`.
- Yield and price: `ytm` only: price calculated; `price` only: yield calculated; neither: at par
  (`ytm = 0.0`, `price = face_value`); both: stored as given, not checked. `_quote` is set as in the
  table above.
- **New:** the constructor ends by building the cash flow list with the private
  `_build_cash_flows()`, and so does every setter, so the list always matches the bill (see section
  3.7, change 1).

| Method | Behaviour |
|---|---|
| `__repr__` | `BankBill(face_value=100, maturity=0.2466, ytm=4.9400%, price=98.7966)` (maturity `.4f`, ytm `.4%`, price `.4f`). The name printed is `type(self).__name__`, except that the class itself prints its preferred name `BankBill`; a subclass prints its own name |
| `set_ytm(ytm)` | simple yield to price: `face_value / (1 + ytm * maturity)`; `_quote = "ytm"`; rebuilds cash flows |
| `set_price(price)` | price to simple yield; `ValueError` if `price <= 0`; `_quote = "price"`; rebuilds cash flows |
| `set_face_value(face_value)`, `set_maturity(maturity)` | structural setters: recalculate according to the quote memory; `set_maturity` sets `days = None` |
| `set_days(days)` | new: `maturity = days / 365`, then as `set_maturity` (keeps `days`) |
| `get_price()`, `get_face_value()`, `get_maturity()`, `get_ytm()` | kept unchanged; docstring: "kept for older code; in new code read the attribute" |
| `set_cash_flows()` | overrides the base method: clears, then `(0, -price)` and `(maturity, face_value)`. A public wrapper around `_build_cash_flows()`; harmless to call again |

**`Bond(CashFlows)`** (taught NB4 s3 to s4)

`__init__(self, face_value=100, maturity=3, coupon=0, frequency=4, ytm=None, price=None)`: signature
and defaults unchanged, including `frequency=4` (see Q3).

- `coupon` is the annual coupon **rate** as a decimal; **new:** `ValueError` if `coupon >= 1` or
  `coupon < 0`, with the message "coupon is a rate written as a decimal (0.05 for 5%), not a dollar
  amount" (cross-course C10: week 1's `bond_valuation` takes a dollar coupon).
- `ValueError` if `face_value <= 0`, or `frequency` is not a positive whole number, or
  `maturity * frequency` is not a whole number of periods (first pass).
- `ytm` only: price calculated. Both: stored as given. **Changed:** `price` only now **solves for the
  yield** with `brentq` (the first pass leaves `ytm = None`); if no yield in the bracket gives that
  price the constructor does not raise, it stores the price and leaves `ytm = None` as the first pass
  did. **Changed (V3):** neither given: the bond is at par, `price = face_value` and `ytm = coupon`
  (the first pass set `ytm = 0.0`, which priced a 5% two-year bond at 110 where it had always been
  100; for the default `coupon=0` the two rules agree). `_quote` is set as in the table above.
- Ends by building the cash flow list with the private `_build_cash_flows()`.

| Method | Behaviour |
|---|---|
| `__repr__` | `Bond(face_value=100, maturity=3, coupon=4.5000%, frequency=2, ytm=4.5000%, price=100.0000)`; shows `ytm=None` or `price=None` when unknown |
| `coupon_payment()` | new: `face_value * coupon / frequency` |
| `set_ytm(ytm)` | price as the **sum of each future cash flow discounted at `ytm / frequency` per period** (a loop over the cash flows, which works at zero and negative yields with no special case and is what notebook 4 teaches); `_quote = "ytm"`; rebuilds cash flows |
| `set_price(price)` | **new** (E16): finds `ytm` with `scipy.optimize.brentq` on `_price_from_ytm(y) - price` over the bracket `[-0.9, 10.0]`, `xtol=1e-12`; stores `price` exactly as given; `ValueError` if `price <= 0` or no yield in the bracket gives that price; `_quote = "price"`; rebuilds cash flows |
| `set_face_value`, `set_maturity`, `set_coupon`, `set_frequency` | structural setters: recalculate according to the quote memory. **Changed:** if `maturity * frequency` is not whole after the change, the calculated quantity is set to `None` (the price when a yield was quoted, the yield when a price was quoted; nothing when `"par"` or `"as given"`) and the cash flows are cleared; the next setter that makes the bond whole recalculates. The first pass silently keeps the old price; see 3.7, change 3. `set_coupon` applies the constructor's `coupon` check |
| `get_price`, `get_face_value`, `get_maturity`, `get_coupon_rate`, `get_frequency`, `get_ytm` | kept unchanged |
| `set_cash_flows()` | clears; `(0, -price)`; coupons at `i / frequency` for `i = 1 .. n - 1`; `(maturity, face_value + coupon_payment)`. `ValueError` if the price is unknown or the periods are not whole. A public wrapper around `_build_cash_flows()` |

**`Portfolio(CashFlows)`** (taught NB4 s6)

| Member | Behaviour |
|---|---|
| attributes | `bonds`, `bank_bills` (lists; kept) |
| `__repr__` | `Portfolio(2 bank bills, 2 bonds)` |
| `add_bond(bond)`, `add_bank_bill(bank_bill)` | append (kept), return `None`, then rebuild the portfolio's list with the private `_build_cash_flows()` (new: the list is always current when instruments are added) |
| `add_instrument(instrument)` | new: appends to `bank_bills` if `isinstance(instrument, Bank_bill)`, to `bonds` if `isinstance(instrument, Bond)`, then rebuilds; `TypeError` for anything else. It does not call `self.add_bond` or `self.add_bank_bill` |
| `get_bonds()`, `get_bank_bills()` | kept |
| `get_instruments()` | new: one list, bank bills then bonds, in the order added |
| `total_value()` | new in the module (it existed only in the old notebook class, S5): sum of `price` over all instruments |
| `set_cash_flows()` | clears; copies every `(maturity, amount)` of every bond, then every bank bill (unnetted, Decision 6), reading each with `instrument.get_cash_flows()`. Still public: call it again if an instrument is changed after it was added (documented). A wrapper around `_build_cash_flows()` |

Netting by date is **not** in the module: it is exercise 4 of notebook 4 (Decision 6).

### 3.3 `curve_classes_and_functions.py`

**`exp_interp(xs, ys, x)`** (taught NB2 s4): name, argument order and behaviour as in the working tree:
log-linear interpolation; `ValueError` if fewer than two points, lengths differ, `xs` not strictly
increasing, any `y <= 0`, or `x` outside `[xs[0], xs[-1]]`; returns a Python `float`. **Change:**
implement the single-point calculation with `bisect` and `math` instead of NumPy (identical results;
removes `np.searchsorted`, which is taught nowhere, and NumPy from the top of the module).
**Restored (V5):** before the first pass an array `x` returned an array. If `x` is a list, tuple,
NumPy array or pandas Series, each element is interpolated in turn and the results are returned as a
NumPy array (`import numpy` inside that branch only; NumPy is always present because SciPy needs it).
Not restored: a two-point call with `x` below the first point used to return an extrapolated value
(by the wrap-around that E2 and E14 removed) and now raises `ValueError`; an existing test pins this.

**`ZeroCurve`** (taught NB5)

| Member | Signature and behaviour |
|---|---|
| attributes | `maturities`, `zero_rates`, `AtMats`, `discount_factors`: four parallel lists, sorted by maturity, always starting with the time-0 node `(0, first node's rate, 1.0, 1.0)`. Names kept, including `AtMats` |
| `__init__(self)` | time-0 node only |
| `__repr__` | `ZeroCurve(5 nodes, last at 5 years)`; uses `type(self).__name__` so a `YieldCurve` prints as `YieldCurve(...)` |
| `add_zero_rate(maturity, zero_rate)` | continuous zero rate; any order; same maturity replaces; `maturity == 0` accepted and ignored only for a discount factor of 1 (first pass); `ValueError` if `maturity < 0` |
| `add_discount_factor(maturity, discount_factor)` | `ValueError` if `discount_factor <= 0`, or `maturity == 0` with a factor other than 1 |
| `get_discount_factor(maturity)` | **the method week 6 relies on.** Float. Exact node value at a node; log-linear between nodes (flat zero rate from 0 to the first node); `1.0` at 0; `ValueError` if `maturity < 0` or beyond the last node, with the message "maturity 6 is outside the curve, which runs from 0 to 5 years. Add a node at or beyond 6 first." |
| `get_AtMat(maturity)` | kept as the real definition: `1 / discount factor` at any maturity, same rules as `get_discount_factor` |
| `get_accumulation_factor(maturity)` | new PEP 8 name beside the old one: `return self.get_AtMat(maturity)`, with its own docstring ("the preferred name; `get_AtMat` is the older name for the same thing") |
| `get_zero_rate(maturity)` | continuous zero rate; at 0 returns the first node's rate; `ValueError` on an empty curve or outside the range |
| `get_forward_rate(start, end)` | **new** (G8): `log(DF(start) / DF(end)) / (end - start)`; `ValueError` if `end <= start` or either date is outside the curve |
| `get_zero_curve()` | kept: `(maturities, discount_factors)` including the time-0 node |
| `get_nodes()` | new: list of `(maturity, zero_rate, discount_factor)` tuples **excluding** the time-0 node; what the notebooks use to build tables |
| `npv(cash_flows)` | kept: sum over every `(maturity, amount)` pair of `amount * DF(maturity)`, time-0 flows included. Pairs come from `cash_flows.get_cash_flows()`. **Restored (V7):** an object that has no `get_cash_flows` but has the two methods the old `npv` used (`get_maturities()` and `get_cash_flow(maturity)`) is still accepted, through a private helper `_cash_flow_pairs(cash_flows)` |
| `pv(cash_flows)` | **new** (E20): the same sum over flows with `maturity > 0` only, so for an instrument it is the value of what the buyer receives. `npv(instrument) == pv(instrument) - instrument.price` |
| `shifted(shift)` | **new**: returns a new plain `ZeroCurve` with the same node maturities and every zero rate increased by `shift` (a parallel shift; `shift` may be negative). The original is not changed |

**Module functions** (taught NB7)

| Function | Behaviour |
|---|---|
| `dv01(curve, cash_flows)` | `(curve.shifted(-0.0001).pv(cash_flows) - curve.shifted(0.0001).pv(cash_flows)) / 2`: the fall in PV, in currency, for a one basis point parallel rise in zero rates. Positive for a long bond |
| `curve_duration(curve, cash_flows)` | `dv01 / 0.0001 / curve.pv(cash_flows)`, in years. For a single future cash flow it equals its maturity. `ValueError` if the PV is zero |
| `zero_curve_from_csv(path)` | reads a CSV with columns `maturity_years` and `zero_rate` (other columns ignored) using the `csv` module and returns a `ZeroCurve`. `ValueError` if a column is missing. Used by notebook 7 and by week 6 |

**`YieldCurve(ZeroCurve)`** (taught NB6): name kept (see section 5 for how the name is explained).
`__init__`, `set_constituent_portfolio(portfolio)` and `bootstrap()` behave exactly as in the working
tree, with internal calls routed to `_add_node` (not `self.add_discount_factor`) and no `lambda` in the
sort (use a small named function or sort a list of tuples whose first element is the maturity):
sorts by maturity, empties the curve first, bill discount factor `price / face_value`, bond discount
factor `(price - PV of earlier flows) / final flow`; `ValueError` when no portfolio is set, when two
instruments share a maturity, when an instrument has a maturity `<= 0`, and when a bond has a cash flow
beyond the last node ("cannot bootstrap the bond maturing at 2.5 years: its cash flow at 2.0 years is
beyond the last curve node (1.5 years). Add an instrument that matures at 2.0 years."). The "bond has no
cash flows" error can no longer occur and is removed.

### 3.4 What week 6 (FM_options) can rely on

Guaranteed stable from the merge commit of this rewrite, which the owner then tags `v1.0.0` (A1; the
one tag name used by both weeks; builders never create a tag):

1. `from curve_classes_and_functions import ZeroCurve, zero_curve_from_csv`; the distribution is
   called `fm-yield-curve` and ships three top-level modules: `instrument_classes`,
   `curve_classes_and_functions` and `rate_tools`.
2. `ZeroCurve().add_zero_rate(maturity_years, continuous_rate)` in any order; also
   `add_discount_factor`, and the attributes `maturities` and `zero_rates` (each starts with the time-0
   node).
3. `curve.get_discount_factor(T)` returns a float for `0 <= T <= last node`, is exactly `1.0` at `T = 0`,
   and raises `ValueError` beyond the last node (it never extrapolates silently).
4. `curve.get_zero_rate(T)` returns the continuously compounded zero rate, which is the `r` in
   `black_scholes_call(S, K, T, r, sigma)` for expiry `T`.
5. `data/zero_curve_2026-12-16.csv` has columns `maturity_years, zero_rate, discount_factor` and runs to
   5 years. Week 6 commits a **byte-for-byte copy** under the same name in its own `data/` folder (A2;
   SHA-256 in section 2.1), so that it does not depend on files inside an installed package and so
   that week 6 discounts with a week 3 curve and not a third set of numbers. If week 6 ever wants an
   upward-sloping picture instead, it uses this document's teaching curve exactly (section 4.0) under
   the name `teaching_curve`.
6. The modules import only `math`, `bisect`, `csv` and `scipy.optimize` at the top (NumPy only inside
   the array branch of `exp_interp`).
7. `rate_tools.discount_factor(zero_rate, years)` keeps its name; week 6 names its own curve functions
   `curve_discount_factor` and `curve_zero_rate` so the two cannot be confused (A7).

### 3.5 Packaging: `pyproject.toml`

```toml
# Lets other course repositories install the three modules in this repository with pip:
#   pip install "fm-yield-curve @ git+https://github.com/howesrichard/FM_yield_curve@v1.0.0"
[build-system]
requires = ["setuptools>=77.0"]
build-backend = "setuptools.build_meta"

[project]
name = "fm-yield-curve"
version = "1.0.0"
description = "Teaching classes for bank bills, bonds, zero curves and a zero curve bootstrap (Financial Modelling course, week 3)"
readme = "README.md"
requires-python = ">=3.10"
license = "MIT"
license-files = ["LICENSE"]
authors = [{name = "howesrichard"}]
dependencies = ["scipy>=1.11"]

[project.urls]
Repository = "https://github.com/howesrichard/FM_yield_curve"

[tool.setuptools]
py-modules = ["instrument_classes", "curve_classes_and_functions", "rate_tools"]

[tool.pytest.ini_options]
pythonpath = ["."]
testpaths = ["tests"]
```

Changes from the working tree: `rate_tools` added; `pandas` and `numpy` removed from the dependencies
(no module imports them at the top; SciPy brings NumPy); `scipy` added; licence, URL and author filled
from `LICENSE`, the git remote and `CODEOWNERS`; version 1.0.0; the licence written as an SPDX string
with `license-files` (the table form `license = {text = ...}` is deprecated in current setuptools), which
needs `setuptools>=77`. The explicit `py-modules` list also stops setuptools trying to treat `data/`,
`tools/`, `images/`, `tests/` or `output/` as packages. **Checked during amendment:** this exact file,
with the prototype modules and a stub `rate_tools.py` beside those five folders, installed with
`pip install <folder>` into a fresh Python 3.13 virtual environment (setuptools 84.2.1 fetched by pip),
and the three modules imported from another directory.

The pytest settings stay in `pyproject.toml` (week 3 needs no separate `pytest.ini`, A25); the one
command in the README is `python3 -m pytest`.

The tag `v1.0.0` is created by the owner after the rewrite is merged (CROSS_CHECK O8). **No builder
creates a git tag.** Until the tag exists, another repository pins the merge commit; the README shows
the tagged install line and says the tag is created at release.

The stage 0 builder must run `pip install /home/user/FM_yield_curve` into a clean virtual environment
(not the shared build venv) and import the three modules from outside the repository folder, then
delete the `build/` and `fm_yield_curve.egg-info/` folders that pip leaves in the repository.

### 3.6 Tests

Keep both existing files and all 42 tests. One test changes:
`test_bootstrap_without_a_portfolio_or_cash_flows_gives_clear_errors` loses its second half (a bond whose
`set_cash_flows()` was never called), because cash flows are now always built; rename it
`test_bootstrap_without_a_portfolio_gives_a_clear_error`. Existing tests keep using the name `Bank_bill`
(the original name) and new tests use `BankBill` (so the alias is exercised). Tests that read a file in
`data/` build the path from `os.path.dirname(os.path.abspath(__file__))`, so `python3 -m pytest` works
from any directory.

New tests (names fixed so notebook 7 can point at them):

| File | Test | Checks |
|---|---|---|
| `test_instruments.py` | `test_old_and_new_class_names_are_the_same_class` | `BankBill is Bank_bill`; `Bank_bill.__name__ == "Bank_bill"`; `repr(BankBill())` starts with `"BankBill("` |
| | `test_bill_priced_by_days_matches_the_asx_example` | `BankBill(face_value=1_000_000, days=90, ytm=0.05).price` rounds to 987821.38 |
| | `test_cash_flows_are_built_without_calling_set_cash_flows` | a new bill and a new bond have 2 and `n + 1` cash flows |
| | `test_cash_flows_follow_a_change_of_yield` | after `set_ytm`, the time-0 flow equals minus the new price |
| | `test_bond_yield_from_price_round_trip` | `Bond(100, 3, 0.045, 2, price=98.50).ytm` is 0.0504506 to 1e-7, and repricing at it gives 98.50 |
| | `test_bond_rejects_a_dollar_coupon` | `Bond(coupon=50)` raises `ValueError` |
| | `test_bond_matches_week_1_bond_valuation` | `Bond(1000, 10, 0.05, 1, ytm=0.06).price` is 926.3991 |
| | `test_portfolio_add_instrument_and_total_value` | routing by type; `TypeError` for a string; total equals the sum of prices |
| | `test_subclass_with_a_no_argument_set_ytm_can_use_the_setters` | the corporate bond lab's shape (V1): `class CorporateBond(Bond)` with `def set_ytm(self):`; `set_face_value`, `set_maturity`, `set_coupon`, `set_frequency` then `set_ytm()` and `set_cash_flows()` run without error |
| | `test_subclass_spread_is_applied_once` | a `Bond` subclass whose `set_ytm(self, ytm)` adds a spread: after `set_ytm` then `set_coupon`, `ytm` and `price` are what the subclass set |
| | `test_subclass_set_cash_flows_is_not_called_by_the_base_class` | a subclass whose `set_cash_flows` needs an attribute set after `super().__init__()` can be constructed and have its maturity changed |
| | `test_price_quoted_bill_keeps_its_price` | V2: `Bank_bill(); set_price(98.75); set_maturity(0.5)` has price 98.75 and yield `(100 / 98.75 - 1) / 0.5` |
| | `test_price_assigned_directly_is_left_alone` | V2: `b = Bond(); b.price = 95; b.set_maturity(2); b.set_coupon(0.06); b.set_frequency(2); b.set_cash_flows()` has first cash flow -95 |
| | `test_unquoted_bond_is_at_par` | V3: `Bond(coupon=0.05, maturity=2, frequency=2).price` is 100 and its `ytm` is 0.05; after `set_face_value(1000)` the price is 1000 |
| | `test_price_only_bond_has_a_yield` | V3: `Bond(price=95).get_ytm()` is a float and repricing at it gives 95 |
| | `test_yield_and_price_both_given_are_kept` | `Bank_bill(100, 0.25, 0.02, 100)` and `Bond(100, 3, 0.05, 2, 0.05, 100)` store what was given, before and after `set_maturity` |
| `test_curves.py` | `test_accumulation_factor_has_two_names` | `get_AtMat(t) == get_accumulation_factor(t)` |
| | `test_forward_rates_on_the_teaching_curve` | 4.00, 4.40, 4.80, 5.10, 5.45% between nodes; 4.95% from 1 to 3 |
| | `test_zero_rate_is_the_time_weighted_average_of_forwards` | on the teaching curve |
| | `test_pv_minus_price_is_npv` | for a bill and a bond |
| | `test_shifted_moves_every_zero_rate_and_leaves_the_original` | |
| | `test_dv01_and_duration_of_a_single_cash_flow` | duration of 100 paid in 5 years is 5.0 to 1e-5 |
| | `test_zero_curve_from_csv` | loads `data/zero_curve_2026-12-16.csv`; 11 nodes; DF(2) is 0.9157233 to 1e-6 |
| | `test_exp_interp_accepts_a_list_or_array` | V5: `exp_interp([1, 2, 3], [0.97, 0.93, 0.88], [1.5, 2.5])` returns a NumPy array of two values equal to the two single-point calls |
| | `test_npv_accepts_an_object_with_only_the_older_methods` | V7: a small class with `get_maturities()` and `get_cash_flow(maturity)` and no `get_cash_flows` |
| | `test_overriding_get_discount_factor_changes_npv` | a `ZeroCurve` subclass whose `get_discount_factor` always returns 1.0 gives `npv` equal to the plain sum |
| `test_rate_tools.py` | one test per function | values from notebook 1 (section 4.1) |
| `test_data.py` | `test_bootstrap_inputs_reproduce_the_committed_zero_curve` | to 1e-7; and every input reprices to `abs(npv) < 1e-9` |
| | `test_zero_curve_file_is_the_one_week_6_copied` | the file's SHA-256 is the value in section 2.1 (read in binary with `hashlib`) |

### 3.7 What the rewrite changes in the first-pass module behaviour, and why

The first-pass behaviour is the baseline. These are the places where I think the full rewrite should go
further. Each is implemented in the prototype and all are compatible with existing calls.

1. **Cash flows are built automatically.** In the working tree, `zc.npv(bill)` on a bill whose
   `set_cash_flows()` was never called returns `0.0` with no error, and `set_ytm` after `set_cash_flows`
   leaves the old price in the list (the residue of E17). Building the list in the constructor and in
   every setter removes both silent failures. `set_cash_flows()` stays public and harmless to call, so
   lab code that calls it still works.
2. **`Bond(price=...)` solves for the yield** instead of leaving `ytm = None`. This is where `brentq`
   enters the module (C15) and it closes E16 properly.
3. **A bond in an invalid half-changed state has `price = None`**, not a stale price, when
   `maturity * frequency` is not whole after a setter. A wrong number that looks right is worse than
   `None`, which fails loudly when used.
4. **`exp_interp` in pure Python.** Same results, no NumPy in the package.
5. **`coupon >= 1` raises.** A week 1 habit (`coupon=50`) otherwise gives a 5,000% coupon silently.
6. **`BankBill` is added as a second name for `Bank_bill`** (`BankBill = Bank_bill`; section 3.2), and
   `get_accumulation_factor` beside `get_AtMat` (section 3.3). The class statement keeps its name.
7. **`requirements.txt` and the README drop Graphviz** (the first pass kept the cell with a text fallback).
8. **Quote memory** (section 3.2): structural setters recalculate only what the user did not quote,
   and an unquoted bond sits at par. This replaces the first pass's "always reprice at the current
   yield" and its `ytm = 0.0` default, and restores the prices older call orders used to give.
9. **`exp_interp` accepts a list or array `x` again; `npv` accepts the older duck-typed object again**
   (section 3.3).

Two things in the first pass the verifier and the owner should know about, which I have kept:

- **A plain `ZeroCurve` now always contains the time-0 node**, so `get_zero_curve()` returns one more
  element than before for curves built with `add_zero_rate` (before, only a bootstrapped `YieldCurve` had
  it). Lab code that zips `get_zero_curve()` against its own list of maturities would be off by one. This
  is the right design (Decision 12) but it is a behaviour change visible to `FM_labs`. New code should use
  `get_nodes()`, which excludes time 0.
- **Yield and price both given are stored unchecked.** This preserves old calls such as
  `Bank_bill(100, 0.25, 0.02, 100)` but still allows an object whose yield and price disagree. I would
  not tighten it without seeing `FM_labs` (Q4; CROSS_CHECK default D12: keep).

### 3.8 The verification items V1 to V15 and what the rewrite does with each

`reviews/FM_yield_curve_verify1.md` checked the first pass against the modules as they were before it
("HEAD" there is `38579e8`). Its items are settled as follows. "Note" means the item goes into the
list at the end of this section.

| Item | What it found | Settled by |
|---|---|---|
| V1 | Setters called the overridable `set_ytm`, breaking the corporate bond lab | Fixed in `1c65943` for `Bond` and `Bank_bill`; made a rule for all three modules (section 3) with three tests |
| V2 | Price-first call orders gave different prices with no error | Quote memory (section 3.2); two tests. Not a note any more: the old prices are back |
| V3 | A bond with a coupon and no yield priced at 110, not 100; `Bond(price=95).get_ytm()` was `None` | Unquoted bond at par; `Bond(price=...)` solves for the yield; two tests. Note: `get_ytm()` of an unquoted bond is now its coupon rate, where it was 0 |
| V4 | The status record misstated E19, X16 and X14 | The status table added to `CONTENT_REVIEW.md` in stage 2 is written from section 6 of this document and checked against the files, not copied from the first-pass hand-over. X16 is closed by section 3.5; X14 by the money-format rule in section 4.0 |
| V5 | `exp_interp` rejected an array `x` and a two-point call below the range | Array and list `x` restored; below-range stays an error (it was the E2 wrap-around). Note |
| V6 | A plain `ZeroCurve` has one more leading element (the time-0 node) | Kept (Decision 12). New code uses `get_nodes()`. Note |
| V7 | `npv` needed `get_cash_flows()` | Older two-method objects accepted again (section 3.3); one test |
| V8 | The notebook copy and the module copy of `Bond` behaved differently | The notebook classes of notebooks 3 and 4 are stated subsets of the module classes: section 4.4, section 7 of notebook 4 re-creates every object from the module and asserts the same prices and cash flows |
| V9 | In-place execution added timestamps to every code cell | Every notebook is executed with `--ExecutePreprocessor.record_timing=False` (section 4.0) |
| V10 to V12, V15 | Wording, names and formats in notebooks that this rewrite replaces | The old cells are gone; the rules they broke are in section 4.0 ("cash flow" in names as `cash_flows`, money with two decimals) |
| V13 | A bond left with part periods kept a stale price | Section 3.7, change 3, as refined by the quote memory |
| V14 | `.gitignore` ignored `class_diagram.png` | Line removed (section 2.1) |

**Behaviour that still differs from the modules before the first pass** (for the pull request
description, the status section of `CONTENT_REVIEW.md` and whoever updates `FM_labs`; not for the
student README, A28):

1. Constructors price: `Bank_bill(ytm=0.05).price` is 98.7654, not 100, and `Bank_bill(price=98)` has a
   yield (E17).
2. After a yield has been quoted, changing the maturity, face value, coupon or frequency reprices at
   that yield (E17). After a price has been quoted the price is kept and the yield recalculated.
3. Cash flow lists are built automatically and `set_cash_flows()` replaces the list instead of
   appending to it (E13, E17). Cash flows added by hand to an instrument are lost at the next rebuild.
4. A `ZeroCurve` always starts with the time-0 node, so `maturities`, `zero_rates`, `AtMats`,
   `discount_factors` and `get_zero_curve()` have one more leading element for hand-built curves, and
   `get_zero_rate(0)` is the first node's rate, not 0 (E2, E23, V6).
5. A maturity beyond the last node raises `ValueError` (it was an `IndexError` or a wrong number);
   nodes are sorted and a repeated maturity replaces the node (E14).
6. `npv` counts every cash flow on a repeated date (E3), so portfolio NPVs differ from old printed
   answers.
7. `bootstrap()` empties the curve first, sorts the instruments and rejects two instruments with one
   maturity (E13).
8. `Bond` rejects part coupon periods at construction, a `coupon` of 1 or more or below 0, and a face
   value that is not positive; `Bank_bill` rejects a face value or maturity that is not positive;
   `add_cash_flow` rejects a negative maturity. Each was accepted before and gave a meaningless
   result or failed later.
9. `Bond(price=95).get_ytm()` is the solved yield (it was 0); an unquoted bond's `get_ytm()` is its
   coupon rate (it was 0).
10. `exp_interp` raises outside the range of `xs`, including below the first of two points (V5).
11. Interpolated getters return a Python `float`, not `numpy.float64`.

---

## 4. Per-notebook specification

### 4.0 Rules common to all seven notebooks

- **Template** (week 1 standard, checked against reviewed notebooks 6 and 8): title `# N. Topic`; one
  paragraph of motivation; "**By the end of this notebook you will be able to:**" (3 to 5 bullets);
  `## Before you start` (prerequisites with pointers, and the time estimate written as "About 60 minutes,
  or 75 with the optional parts", from the table in section 1); numbered `## 1.` sections,
  one idea per code cell, a "**What happened**" note after cells whose output needs reading; the
  "Predict the output" prompts listed below, each worded "**Predict the output** before you run the next
  cell."; `## Your turn` with the five exercises below, each followed by an empty code cell
  `# Exercise n: write your code here` and a markdown cell
  `<details><summary>Solution</summary> ...python... </details>` whose code the builder has executed
  separately and seen produce the stated answer;
  `## Recap` (bullets) and `## Next` (one paragraph naming the next notebook). One level-1 heading only.
- **Optional material** (CROSS_CHECK Part 2). An optional section carries "(optional)" at the end of its
  heading (`## 10. The general bootstrap (optional)`); an optional part of a core section sits under a
  level-3 heading that starts "Optional:"; exercises 4 and 5 of every notebook are headed
  "**Exercise 4 (optional)**" and "**Exercise 5 (optional, harder)**". "Your turn" opens with one
  sentence: "Exercises 1 to 3 are the core; 4 and 5 are optional." No core cell depends on a variable
  created in an optional cell, so a student who skips optional cells can still run everything else
  (the notebook is still committed fully executed).
- **Runs from a fresh kernel, top to bottom, offline.** Outputs committed and equal to a fresh run.
  Kernel metadata is the plain `python3` kernel (display name "Python 3", name `python3`), with no local
  path anywhere in the metadata. A cell that fails on purpose is announced in the markdown cell before
  it ("**The next cell raises an error on purpose.**"), has the comment `# Deliberate error: ...` on its
  first line, and carries the cell tag `raises-exception`. A cell that runs but gives a wrong answer on
  purpose is announced with "**This cell is wrong on purpose.**" (A40: the same two labels in every
  week). The notebook is executed from the repository root with

  ```
  <venv>/bin/jupyter nbconvert --to notebook --execute --inplace \
      --ExecutePreprocessor.record_timing=False --ExecutePreprocessor.timeout=900 <notebook>
  ```

  with **no** `--allow-errors`: the tagged cells are the only ones allowed to raise, and
  `record_timing=False` keeps run timestamps out of the file (V9). `<venv>` is the shared build
  environment `/tmp/claude-0/s/423323922360/scratchpad/work/build/FM_yield_curve/venv`; notebook
  builders do not `pip install` into it and report any missing package instead. For notebook 7 put
  `<venv>/bin` first on `PATH` for the run, so that its `!python3 -m pytest` lines use the same Python
  as the kernel. After a run remove `__pycache__`, `.pytest_cache`, `.ipynb_checkpoints` and anything
  written outside `data/` and the gitignored `output/`.
- **Size and tables** (A39). Each notebook file is under 1 MB; no cell prints more than 12 table rows
  (show `.head()` or the first rows and the count).
- **Numbers in prose** come from the output of a cell in the same notebook or from a committed data
  file, and match it to the digits printed. No market convention, statistic, historical figure or
  citation is stated as fact unless section 4.10 marks it confirmed with a source or the builder
  confirms it against a source and cites it; otherwise it is left out or labelled illustrative.
- **Random numbers.** No notebook this week draws any. If a builder ever needs one, it is
  `np.random.default_rng(seed)` passed explicitly (C7).
- **Imports** in one cell at the top. Fixed import lines (use exactly these, so notebooks agree):

  ```python
  import math
  import numpy as np            # only where a grid is needed (NB1, NB5, NB6, NB7)
  import pandas as pd           # only where a table is shown
  import matplotlib.pyplot as plt
  from scipy.optimize import brentq          # NB4, NB6

  import rate_tools                                           # NB1 (after section 6), NB2
  from instrument_classes import CashFlows, BankBill, Bond, Portfolio
  from curve_classes_and_functions import ZeroCurve, YieldCurve, exp_interp
  from curve_classes_and_functions import dv01, curve_duration, zero_curve_from_csv   # NB7
  ```

  `Bank_bill` is imported only in the naming box of notebook 4 section 7
  (`from instrument_classes import Bank_bill`).

  No `importlib.reload` (week 1 teaches that it does not refresh `from` imports; the advice here is
  "restart the kernel after editing a module").
- **Names.** Notebooks use `BankBill` and `get_accumulation_factor`, the preferred (PEP 8) names, which
  the module provides as aliases of the original names. The old names appear only in the two
  explanation boxes (NB4 section 7, NB5 section 2) and in `class_reference.md`. Notebooks read plain
  attributes (`bill.price`, `bond.ytm`, `bond.maturity`) and never call the `get_price()`-style getters
  on instruments; they do call the curve's `get_...(maturity)` methods, which calculate something.
  Prose says "share", not "stock" (A41), and "maturity" for bills and bonds.
- **Style.** Double quotes; f-strings with format specs for every printed number (`:,.2f` for money,
  `.4%` or `.2%` for rates, `.6f` for discount factors); negative money as `-$100.00`, never `$-100`
  (X14); no `"..." + str(x)`; no `inplace=True`; no ANSI escape codes; `snake_case`; Australian spelling
  ("cash flow" two words, "modelling", "visualise"); no em dashes; plain register (no "powerful",
  "elegant", "beautifully").
- **Plotting** uses the week 1 `plt.figure(figsize=(8, 4))` / `plt.plot` / labels / `plt.grid(True)` /
  `plt.show()` recipe. One chart per figure (no subplot grids), and the `plt.` interface only: the
  course rule (A5) is that weeks 1 to 3 use `plt.`, week 4 teaches `fig, ax`, and weeks 5 and 6 use
  both. `plt.step` and `plt.xscale("log")` get one sentence each at first use.
- **Python introduced here**, each with a two-or-three-sentence explanation at first use:
  `math.isclose` (NB1 s5), `zip` (NB2 s1), `enumerate` (NB3 s9), `isinstance` and `type(x).__name__`
  (NB4 s5), `brentq` (NB4 s4), `pytest` (NB7 s6). **Taught in week 2 and only recalled here** (A3,
  CROSS_CHECK default D5), each with a two-line reminder and a pointer: `assert` (NB1 s2: "you first
  used `assert` in week 2 notebook 1") and `raise` (NB3 s6: "you first used `raise` in week 2 notebook
  2"). Week 2 also uses `np.isclose` and `np.allclose` in its asserts (A24), so `math.isclose` is
  introduced as "the plain-Python counterpart of `np.isclose`". Not used anywhere this week: type hints,
  `lambda`, decorators, `fig, ax`.
- **The teaching curve** (illustrative, used in NB2, NB5, tests and exercises). Continuously compounded
  zero rates:

  | Maturity (years) | 0.5 | 1 | 2 | 3 | 5 |
  |---|---|---|---|---|---|
  | Zero rate | 4.00% | 4.20% | 4.50% | 4.70% | 5.00% |
  | Discount factor | 0.980199 | 0.958870 | 0.913931 | 0.868489 | 0.778801 |
  | Accumulation factor | 1.020201 | 1.042894 | 1.094174 | 1.151425 | 1.284025 |
  | Forward rate from previous node | 4.00% | 4.40% | 4.80% | 5.10% | 5.45% |

  This is the only illustrative curve in the course: if week 6 wants an upward-sloping curve it uses
  these five numbers under the same name (A2). Variable names: `teaching_maturities = [0.5, 1, 2, 3, 5]`,
  `teaching_zero_rates = [0.040, 0.042, 0.045, 0.047, 0.050]`, curve object `teaching_curve`.
  Interpolated values (Ran): `DF(0.25) = 0.990050` (zero 4.0000%), `DF(0.75) = 0.969476` (4.1333%),
  `DF(1.5) = 0.936131` (4.4000%), `DF(2.5) = 0.890921` (4.6200%), `DF(4) = 0.822423` (4.8875%);
  forward 1 to 3 years 4.95%.
- **The RBA curve**: object `rba_curve`, built in NB6 from `data/bootstrap_inputs_2026-12-16.csv`, loaded
  in NB7 from `data/zero_curve_2026-12-16.csv`. Values in section 4.6.
- **Curve grid helper**, defined in a cell (identical text) in NB5, NB6 and NB7:

  ```python
  def curve_grid(curve, step=0.05):
      """Return maturities, zero rates and forward rates on an even grid along a curve."""
      last = curve.maturities[-1]
      grid = [round(step * i, 10) for i in range(1, round(last / step) + 1)]
      zero_rates = [curve.get_zero_rate(t) for t in grid]
      forward_rates = [curve.get_forward_rate(round(t - step, 10), t) for t in grid]
      return grid, zero_rates, forward_rates
  ```

  Every node used in the week is a multiple of 0.05, so each grid interval lies inside one curve segment
  and the forward rates plotted are exactly the segment forwards.
- **Threads** (C15). Numerical solving: NB4 s4 (introduced), NB6 exercise 5, `Bond.set_price`.
  Checking a model: at least one `assert` in every notebook (listed per notebook), `pytest` in NB7 s6.
  Using AI well: **one** section for the week, NB7 s7, in the course's four-part format (A11). No other
  notebook has an AI section or an AI line; the policy is in the README.

---

### 4.1 Notebook 1: `1_rates_and_compounding.ipynb` (core 60 minutes; 75 with optional exercises 4 and 5)

**Objectives.** By the end the student can: (1) price a bank bill from its yield using simple interest and
actual days over 365, and find the yield from the price; (2) explain why a quoted rate means nothing
without its compounding basis, and compute an effective annual rate; (3) convert a rate between
compounding frequencies and to and from continuous compounding; (4) compute a discount factor and an
accumulation factor and explain how they are related.

**Before you start.** Week 1 notebook 2 (compounding once a year), notebook 6 (functions, docstrings,
`math.exp`, `math.log`, writing a module), notebook 8 (line charts). Opening line (cross-course C15):
"In week 1 you compounded once a year with `(1 + rate) ** years`. Real rates are quoted on several
different bases, and the zero curve you build this week stores rates on a basis you have not used yet."

| # | Section | Worked example and content |
|---|---|---|
| 1 | The same 4.80% is not the same 4.80% | A $10,000 one-year term deposit at a quoted 4.80% (illustrative). Dictionary `{"Annual": 1, "Semi-annual": 2, "Quarterly": 4, "Monthly": 12, "Daily": 365}` (P16), loop printing value after a year: 10,480.00; 10,485.76; 10,488.71; 10,490.70; 10,491.67. Formula `FV = PV * (1 + r/m) ** (m*t)`. Prediction 1 sits before the loop |
| 2 | Simple interest and the bank bill | What a bank bill is (pay a price today, receive the face value at maturity, no coupon). Simple interest: `interest = principal * rate * days / 365`. Australian bank bill formula `P = F / (1 + y * d / 365)`, cited to the ASX guide (URL in section 4.10). Write `bill_price(face_value, ytm, days)`. ASX's own example: $1,000,000 face, 90 days, 5.00% gives **$987,821.38**. Recall `assert` in two lines ("you first used `assert` in week 2 notebook 1: it does nothing when the condition is true and stops with `AssertionError` when it is false"): `assert round(bill_price(1_000_000, 0.05, 90), 2) == 987821.38`; then one labelled deliberately failing assert (kept: it costs one cell). Then "why days matter": using 0.25 years gives $987,654.32, a $167.06 difference on $1m, because 0.25 years is 91.25 days. Write `bill_yield(face_value, price, days)` and show it undoes `bill_price`. One sentence, sourced to the same guide: US bills are quoted on a discount basis instead. Define **yield to maturity** here (G6): the single rate that makes the price equal the value of what is received |
| 3 | Compounding m times a year and the effective annual rate | `effective_annual_rate(rate, frequency)`; the five EARs for 4.80%: 4.8000, 4.8576, 4.8871, 4.9070, 4.9167%. One term only: "effective annual rate (EAR)" |
| 4 | Continuous compounding | As `m` grows the value approaches `PV * exp(r * t)`: $10,491.71, EAR 4.9171%. Chart: value after one year against `m` for `[1, 2, 4, 12, 52, 365, 8760]` with a log x-axis (`plt.xscale("log")`, one sentence) and a dashed horizontal line at the continuous limit. Why the course cares: "the zero curve in notebook 5 stores continuously compounded rates, because they add up over consecutive periods (notebook 2)". Link to week 1: the `exp(-r * T)` in `black_scholes_call` is a continuous discount factor; a log return is a continuously compounded return |
| 5 | Converting between bases | `to_continuous`, `from_continuous`, `convert_frequency`, `simple_to_continuous`, each with a docstring. Examples (Ran): 5% annual is 4.8790% continuous; a 4.465% semi-annual bond yield is 4.4159% continuous and 4.4404% quarterly; 4.5% continuous is 4.5510% semi-annual; a 90-day bill at 4.94% simple is 4.9102% continuous. Introduce `math.isclose` for the round-trip check ("the plain-Python counterpart of `np.isclose`, which you used in week 2") and recall week 1's float caution. **Conventions table** (G18): bank bill yield: simple, actual/365; bond yield: compounded at the coupon frequency; zero rate on our curve: continuous |
| 6 | Discount factors and accumulation factors | `discount_factor(zero_rate, years) = exp(-z t)`: present value of 1 paid at `t`. `accumulation_factor = exp(z t) = 1 / DF`. Example: 5% continuous for 2 years: DF 0.904837, accumulation factor 1.105171. A bill's discount factor is `price / face_value` whatever basis its yield is quoted on: 90 days at 4.94% gives 0.987966. Naming box (X3): "This repository's code calls the accumulation factor **AtMat** (amount at maturity). Other names: future value factor, capitalisation factor. We say accumulation factor." Slip to avoid (from E19): the accumulation factor for a discount factor of 0.96 is 1/0.96 = 1.041667, not 1.04. Two charts: DF against years 0 to 5 for 3%, 5%, 7%; accumulation factor likewise |
| 7 | Saving the functions | "As in week 1 notebook 6 section 11, these functions are saved in a module, `rate_tools.py`." `import rate_tools`; `help(rate_tools.bill_price)`; one call |

**Predict the output.** (1) s1: "Will monthly compounding earn more or less than quarterly on $10,000, and
by roughly how much: cents, dollars or tens of dollars?" (2) s5: "Is the continuous rate equivalent to 5%
compounded annually above or below 5%?"

**Your turn.**

| # | Exercise | Tests | Answer (Ran) |
|---|---|---|---|
| 1 | Price a 180-day bank bill, face $500,000, yield 5.22% | the bill formula | $487,451.79 |
| 2 | A 90-day bill with face 100 trades at 98.80. Find its yield; check by repricing with an `assert` | inverse; `assert` | 4.9258% |
| 3 | Bank A quotes 4.75% compounded monthly, Bank B 4.80% compounded semi-annually. Which pays more over a year? | EAR | A 4.8548%, B 4.8576%: B, by 0.3 of a basis point |
| 4 (optional) | Convert 4.465% semi-annual to quarterly and back with `convert_frequency`; assert the round trip with `math.isclose` | conversions | 4.4404% |
| 5 (optional, harder) | What simple yield on a 90-day bill gives the same discount factor as a 4.50% continuous rate? Write `continuous_to_simple(rate, years)` and check it against `simple_to_continuous` | algebra; inverse functions | 4.5251% |

**Sanity-check asserts.** ASX bill price to the cent; `bill_yield(100, bill_price(100, y, d), d)` is `y`;
`discount_factor * accumulation_factor == 1` (isclose); conversion round trips.

**Findings closed here.** G6, G20, G9 (part), G12 (bill part), G18, E19, P14, P16, S3, S4, X3, X12, X22.

---

### 4.2 Notebook 2: `2_zero_rates_forwards_and_interpolation.ipynb` (core 60 minutes; 75 with optional exercises 4 and 5)

**Objectives.** (1) Read a table of zero rates as a table of discount factors; (2) compute the forward
rate between two future dates and explain a zero rate as the time-weighted average of forward rates;
(3) interpolate a discount factor between two known points and say what the method assumes; (4) plot zero
rates, discount factors and forward rates and describe the shape of each.

**Before you start.** Notebook 1 (continuous rates, discount factors); week 1 notebook 5 (lists, tuple
unpacking), notebook 8 (DataFrame from a dictionary, line charts).

| # | Section | Worked example and content |
|---|---|---|
| 1 | Zero rates: one rate for each maturity | Definition (G9): the zero rate for maturity `t` is the continuously compounded rate `z(t)` with `DF(t) = exp(-z(t) * t)`; "zero" because it is the yield on an instrument with no coupons. The teaching curve as two lists; **`zip`** introduced ("pairs up two lists item by item") to compute the discount factors; shown as a DataFrame with columns `maturity`, `zero_rate`, `discount_factor`. "Term structure" defined in one sentence |
| 2 | Rates for back-to-back periods | Invest for 2 years at 4.5% then for 3 more years at a rate `f`: `exp(0.045*2) * exp(f*3) = exp(0.05*5)`, so `f = (0.05*5 - 0.045*2)/3 = 5.3333%`. Check by compounding $1,000 both ways. Rule: with continuous rates, the rate over the whole period is the time-weighted average of the rates over consecutive pieces. Two warnings (P15): it applies only to back-to-back periods (never average the 2-year and 3-year zero rates); it fails for annually compounded rates: 4.5% for 2 years then 5.3333% for 3 gives 4.9992% a year, not 5.0000% |
| 3 | Forward rates | Name what `f` was: the **forward rate** from year 2 to year 5 implied by today's curve. `f(t1, t2) = ln(DF(t1)/DF(t2)) / (t2 - t1) = (z2*t2 - z1*t1)/(t2 - t1)`. Write `forward_rate(discount_factor_start, discount_factor_end, start, end)`. Forwards between the teaching nodes: 4.00, 4.40, 4.80, 5.10, 5.45%. Statement to include: a forward rate is implied by today's prices; it is not a forecast. Statement of the key relation: `z(T) * T` is the sum of forward rate times period length. Prediction 1 before the 3-to-5-year forward |
| 4 | Between the nodes: interpolation | We need `DF(1.5)`. Assumption chosen for the whole week: **the forward rate is constant between two neighbouring nodes.** Then `DF(t) = DF1 * (DF2/DF1) ** ((t - t1)/(t2 - t1))`. Write a two-point `interpolate_discount_factor(t1, df1, t2, df2, t)`: `DF(1.5) = 0.936131`, zero rate 4.4000%. Compare with interpolating the **rates** linearly (4.35%): different, and worth a sentence (P20); the method is linear in `z*t`, not in `z`. Then the module function that handles a whole list: `exp_interp(xs, ys, x)`, with the time-0 point added (`[0] + teaching_maturities`, `[1.0] + discount_factors`): 0.990050 at 0.25, 0.969476 at 0.75, 0.890921 at 2.5, 0.822423 at 4. Interpolating accumulation factors gives the reciprocal (one cell, `assert math.isclose`). Deliberate error: `exp_interp(..., 6)` raises `ValueError` ("outside the range") |
| 5 | Plotting the curve | Grid `np.arange(0.05, 5.0001, 0.05)`; three figures: zero rate against maturity; discount factor against maturity; forward rate over each 0.05-year step, drawn with `plt.step`. **What happened** (E22 corrected): the discount curve is continuous with a kink at each node; the zero curve is continuous; the forward curve is a staircase, flat between nodes and jumping at each node. "This is the method's known weakness. Its strengths: simple, local (moving one node changes only the neighbouring segments), and forwards stay positive whenever discount factors fall with maturity. Other methods (for example splines) give smoother forwards; they are named here only." |
| 6 | The two ends of the curve | Today: `DF(0) = 1`, so between today and the first node the zero rate is flat at the first node's rate (4.00%). A zero rate **at** `t = 0` is not defined (0/0), which is why the charts start at 0.05 (E23). Beyond the last node the curve has no information and we do not extrapolate |

**Predict the output.** (1) s3: "The zero rate rises from 4.70% at 3 years to 5.00% at 5 years. Is the
forward rate from year 3 to year 5 below 4.70%, between 4.70% and 5.00%, or above 5.00%?" (5.45%.)
(2) s4: "Will `DF(1.5)` be exactly half way between `DF(1)` and `DF(2)`?" (No: 0.936131 against 0.936400.)

**Your turn.**

| # | Exercise | Tests | Answer (Ran) |
|---|---|---|---|
| 1 | Zero rates of 3.0%, 3.5%, 4.0% at 1, 2 and 4 years: build the table of discount factors with `zip` | DF from zero rate | 0.970446, 0.932394, 0.852144 |
| 2 | On the teaching curve compute the forward rate from year 1 to year 3; show it is the time-weighted average of the 1-to-2 and 2-to-3 forwards | forward rates | 4.95% |
| 3 | Interpolate the 4-year zero rate; compare with the straight average of the 3 and 5-year rates; explain the gap in one sentence | interpolation | 4.8875% against 4.85% |
| 4 (optional) | Write `zero_rate_from_forwards(forward_rates, period_lengths)` and recover the 5-year zero rate from the five forwards | `zip`, weighted average | 5.00% |
| 5 (optional, harder) | A forward bill: the price agreed today for a 6-month bill that starts in 1 year is `face * DF(1.5)/DF(1)`. Find the price per 100 and its simple yield | forward discount factor; links to bills | 97.6286; 4.8581% |

**Sanity-check asserts.** Product of the segment factors `exp(-f * dt)` equals `DF(5)`; `exp_interp` at a
node returns the node; reciprocal check; `rate_tools.forward_rate` agrees with `(z2*t2 - z1*t1)/(t2 - t1)`.

**Findings closed here.** G8, G9, E22 (a, b, c), E23 (teaching text), P15, P20, P22, S3, S4, X22, P14.

---

### 4.3 Notebook 3: `3_classes_and_objects.ipynb` (core 75 minutes; 90 with optional exercises 4 and 5)

**Objectives.** (1) Explain class, object (instance), attribute and method, and point to objects already
used in weeks 1 and 2; (2) write a class with `__init__`, attributes and methods, and explain `self`;
(3) give a class a readable `__repr__` and reject bad input with `raise`; (4) build the `CashFlows` class
that the rest of the week uses.

**Before you start.** Week 1 notebooks 5 (lists, dictionaries) and 6 (functions, defaults, docstrings,
modules); notebook 1 of this week (simple interest); week 2 notebook 2 (`raise`). Opening (A4,
CROSS_CHECK default D7): "In week 2 you copied one class as a recipe (`ReportPDF`). This notebook
explains what that block was, starting from nothing." The notebook does not import `fpdf` and does not
run `ReportPDF`: the name is mentioned, and its header line `class ReportPDF(FPDF):` is shown once in a
markdown code block.

| # | Section | Worked example and content |
|---|---|---|
| 1 | You have been using objects since week 1 | `prices = [45.2, 45.6]`, `prices.append(44.9)`; `"bhp".upper()`; `df.head()`. `type(prices)`. A list is an **object**: data plus functions that belong to it (**methods**), reached with a dot (G1) |
| 2 | The problem classes solve | A term deposit as a dictionary `{"principal": 50_000, "rate": 0.045, "days": 180}` plus a function `deposit_interest(deposit)`. Add a second kind of thing (a bill, with different keys) and every function needs to know which kind it was given; data and functions travel separately; a mistyped key fails only when the line runs (P5) |
| 3 | The smallest class | `class TermDeposit:` with only `__init__(self, principal, rate, days)` storing three attributes. Two objects: `deposit_a = TermDeposit(50_000, 0.045, 180)`, `deposit_b = TermDeposit(20_000, 0.047, 90)`. Read attributes with a dot; each object has its own data. Vocabulary introduced one at a time: class (the definition), object or instance (one thing made from it), attribute. Prediction 1 |
| 4 | Methods and `self` | Add `interest(self)`: `principal * rate * days / 365` and `maturity_value(self)`. `deposit_a.interest()` is $1,109.59; `deposit_b.interest()` is $231.78. Show that `deposit_a.interest()` and `TermDeposit.interest(deposit_a)` are the same call: `self` is the object before the dot. What `self.principal = principal` does: stores the argument on this object. Deliberate error: a method written without `self` gives `TypeError: ... takes 0 positional arguments but 1 was given`. Note (week 1 rule): after re-running a class cell, objects made earlier still belong to the old version, so re-create them |
| 5 | A readable `__repr__` | `print(deposit_a)` gives `<__main__.TermDeposit object at 0x...>`. Add `__repr__` returning `TermDeposit(principal=50000, rate=4.50%, days=180)`. Methods with double underscores are called by Python itself: `__init__` when an object is created, `__repr__` when it is displayed (G4) |
| 6 | Rejecting bad input with `raise` | Two-line reminder ("you first used `raise` in week 2 notebook 2"), then its use inside a class: `if days <= 0: raise ValueError("days must be positive")` in `__init__`. Deliberate error cell `TermDeposit(50_000, 0.045, -30)`. Tie to week 1 notebook 9: this is the kind of error you caught there with `try`/`except`; now you are the one raising it |
| 7 | Attributes or methods? What Python does | Python has no private data. Convention (G15, P10): read plain data as an attribute (`deposit_a.rate`); write a method when something must be calculated or kept consistent; a leading underscore (`_helper`) means "internal, please do not call". One sentence: "Some older code in this repository has `get_price()`-style methods that only return an attribute. They are kept so older code still runs; you do not need them." |
| 8 | Building `CashFlows`, step 1 and 2 | The class every instrument this week is built on. Step 1: `__init__` with two empty lists, `maturities` and `amounts`. Step 2: `add_cash_flow(self, maturity, amount)` with the `maturity < 0` check. Example object `flows`: -100.00 today, 2.25 at 0.5 years, 102.25 at 1 year. **Sign convention** stated: the buyer's side, money paid is negative |
| 9 | `CashFlows`, step 3 | `get_cash_flows()` returning `list(zip(...))`; `get_maturities()`, `get_amounts()`, `get_cash_flow(maturity)`, `clear_cash_flows()`, `__repr__`. **`enumerate`** introduced to print a numbered list of the flows. Float caution (G14): `flows.get_cash_flow(0.1 * 3)` after adding a flow at 0.3 returns `None` because `0.1 * 3 != 0.3` (pointer to week 1 notebook 2); lookups by exact maturity are safe for the halves and quarters used this week, and `get_cash_flows()` avoids the problem |
| 10 | A function that takes an object | `present_value_flat_rate(cash_flows, zero_rate)` (named so that it cannot be confused with week 2's `dcf.present_value(cash_flows, rate)`, which compounds annually on a plain list; A7): sum of `amount * exp(-zero_rate * maturity)` over future flows (`maturity > 0`) at one flat continuous rate. For `flows` at 4.5%: 99.9507. One sentence on the difference from week 2's function. Bridge: "one flat rate is a poor model; notebook 5 replaces it with a curve object". The module: "the finished `CashFlows` is saved in `instrument_classes.py`; notebook 4 imports it" |

**Predict the output.** (1) s3: after `deposit_b.principal = 25_000`, what is `deposit_a.principal`?
(2) s4: does `deposit_a.interest() == TermDeposit.interest(deposit_a)` print `True` or `False`?
(3) s9: what does `flows.get_cash_flow(0.75)` return when there is no flow at 0.75? (`None`, pointer to
week 1 notebook 6 on `None`.)

**Your turn.**

| # | Exercise | Tests | Answer |
|---|---|---|---|
| 1 | Write a class `Holding` with `ticker`, `quantity`, `price` and a method `value()`. Create `Holding("BHP.AX", 200, 57.55)` and `Holding("CBA.AX", 50, 158.74)` (illustrative share prices, the same two used in week 2; A37; the notebook says only "illustrative prices") and print the total value | class, `__init__`, method | 11,510.00 + 7,937.00 = 19,447.00 |
| 2 | Add `__repr__` to `Holding` so a list of holdings prints readably | `__repr__` | e.g. `Holding(BHP.AX, 200 @ 57.55)` |
| 3 | Make `Holding` raise `ValueError` for a quantity that is not positive; show the error being caught with `try`/`except` | `raise` | |
| 4 (optional) | Add a method `total()` to your copy of `CashFlows` (sum of the amounts). Why must `flows` be created again after you re-run the class cell? | methods; class versus object | 4.50 for the example |
| 5 (optional, harder) | Write a class `Loan(principal, annual_rate, years)` with monthly repayments: `payment()` uses `P * r / (1 - (1 + r) ** -n)` with `r = annual_rate / 12`; `schedule()` returns a `CashFlows` object with the principal received today and the payments going out. For $20,000 at 7.2% over 3 years, find the payment and total paid. Check with an `assert` that the payments discounted monthly at the loan rate are worth the principal | a class that builds another object | 619.37 a month; 22,297.41 in total |

**Sanity-check asserts.** `deposit_a.interest()` rounds to 1109.59; `present_value_flat_rate(flows, 0.0)` equals
the sum of the future amounts (104.50); the loan check in exercise 5.

**What is restored from the `2025` branch here.** Nothing is copied. Its `0_beginners_intro_to_OOP`
(animals, pet shop) is not restored: finance objects serve better and the README no longer promises
"simple animal examples". The idea behind section 8 of `2_OOP_Concepts_wrt_FM_yield_curve` ("Constructor
and Self Reference") is what sections 3 and 4 above teach properly.

**Findings closed here.** G1, G2 (part), G4, G14, G15, P4 (first sitting), P5, P10 (teaching), X14.

---

### 4.4 Notebook 4: `4_inheritance_bills_and_bonds.ipynb` (core 90 minutes; 110 with optional exercises 4 and 5)

**Objectives.** (1) Write a child class with inheritance and `super().__init__()`, and override a method;
(2) price a bank bill by days and a coupon bond from its yield, and check the bond price two ways;
(3) find a bond's yield from its price with `scipy.optimize.brentq`; (4) treat different instruments
through the same calls (polymorphism) and collect them in a `Portfolio` (composition); (5) import the
finished classes from a module and explain why a class can have two names.

**Before you start.** Notebook 3 (classes); notebook 1 (bill formula, compounding at a frequency); week 1
notebook 6 section 4 (`bond_valuation`) and section 11 (modules).

**Notebook classes and module classes (V8).** Sections 1 to 3 build `BankBill` and `Bond` in cells so
that every line is seen once. Those notebook classes are simple on purpose: their constructors and
setters end with `self.set_cash_flows()`, and they have no quote memory. They are stated subsets of the
module classes: every call the notebook makes on a notebook class gives the same price, yield and cash
flows on the module class, and section 7 proves it with asserts after the import. The notebook never
shows a call on which the two would differ (an unquoted bond, or a structural setter after
`set_price`).

| # | Section | Worked example and content |
|---|---|---|
| 1 | Inheritance: a bank bill is a list of cash flows that knows more | `from instrument_classes import CashFlows` (the class from notebook 3, now in the module; G13). `class BankBill(CashFlows):` first version with `__init__(self, face_value, maturity, ytm)` calling `super().__init__()`, storing attributes and computing `price`. Parent and child vocabulary. The child gets `add_cash_flow` and `get_cash_flows` for free. Deliberate error (G3): a throwaway `class BrokenBill(CashFlows)` whose `__init__` omits `super().__init__()`; calling `add_cash_flow` gives `AttributeError: 'BrokenBill' object has no attribute 'maturities'`. One sentence back to week 2 (A4): "`class ReportPDF(FPDF):` was the same thing: an `FPDF` that knows more, with `header` and `footer` overriding the empty versions `FPDF` starts with" (the second half of that sentence may instead open section 2) |
| 2 | Overriding, and finishing `BankBill` | `CashFlows.set_cash_flows()` does nothing. `BankBill` **overrides** it: clear, `(0, -price)`, `(maturity, face_value)` (G5). Add `days=None`, `set_ytm`, `set_price`, `__repr__`; the constructor and both setters end with `self.set_cash_flows()` so the object never disagrees with itself (E17). Examples: `BankBill(face_value=1_000_000, days=90, ytm=0.05).price` is 987,821.38 (the ASX example again); `bill = BankBill(face_value=100, days=90, ytm=0.0494)`: price 98.7966, cash flows `[(0, -98.7966), (0.2466, 100)]`; `bill.set_price(98.80)` gives a yield of 4.9258% and the time-0 flow follows. `__init__` and `__repr__` were overrides all along (of the versions every class starts with) |
| 3 | A coupon bond | Recap and warning: week 1's `bond_valuation(coupon, rate, years, face_value)` took the coupon in **dollars** once a year; `Bond` takes a coupon **rate** and a `frequency`. Build `Bond(CashFlows)` in the notebook: `__init__` (with the `coupon >= 1` guard and its message), `coupon_payment()`, `set_cash_flows()`, `set_ytm()` pricing as **the sum of each future cash flow divided by `(1 + ytm/frequency) ** k`**. Example: 3 years, 4.5% coupon paid semi-annually, face 100: flows 2.25 at 0.5 to 2.5 and 102.25 at 3. At 5.00%: 98.6230. Check 1 (G7): the annuity formula from week 1, per period, gives the same number (`assert math.isclose`). Check 2: yield equal to the coupon rate prices at par, 100.0000 (`assert`). At 4.00%: 101.4004; at 0%: 113.50 (no special case needed). Link to week 1: `Bond(face_value=1000, maturity=10, coupon=0.05, frequency=1, ytm=0.06).price` is 926.40, the number `bond_valuation(50, 0.06, 10, 1000)` gave. State the simplification: the bond is valued on a coupon date (a whole number of periods to maturity). Always pass `frequency` (most examples use 2; Australian Government bonds pay half-yearly, sourced to the ASX guide) |
| 4 | Yield from price: solving numerically | For a bill the yield formula can be rearranged. For a bond it cannot: the yield appears in every term. Idea: define `price_gap(ytm)` = price at that yield minus the target price, and find where it crosses zero. Chart of `price_gap` for yields 0% to 10% with a horizontal line at 0. `from scipy.optimize import brentq`; `brentq(price_gap, 0.0, 0.20)`: it needs two yields that give gaps of opposite sign (a bracket) and returns the yield between them where the gap is zero. Target 98.50 gives **5.0451%**; reprice to confirm. Deliberate error: a bracket that does not contain the answer, `brentq(price_gap, 0.06, 0.20)`, raises `ValueError: f(a) and f(b) must have different signs`. Compare with the closed form on a bill (thread requirement): for the 90-day bill at 98.80, `brentq` on the bill's gap returns 4.925776%, equal to `bill.ytm` (`assert math.isclose`). Then `Bond.set_price(price)` does exactly this inside the class: `Bond(face_value=100, maturity=3, coupon=0.045, frequency=2, price=98.50).ytm`. Sentence for later weeks (A23): "`scipy.optimize` returns in week 4 (break-even trading cost), week 5 (best portfolio) and week 6 (implied volatility)". Pointer back: week 2 notebook 3 answered a question like this by trying a grid of values |
| 5 | Polymorphism | `instruments = [BankBill(face_value=100, days=90, ytm=0.0494), Bond(face_value=100, maturity=3, coupon=0.045, frequency=2, ytm=0.045)]`; a loop that calls `set_ytm(0.045)` on each and prints the object and its price: 98.9026 and 100.0000. Same call, different formula inside. `type(x).__name__` and `isinstance(x, Bond)` with one sentence each; `isinstance(bill, CashFlows)` is `True` |
| 6 | Composition: a `Portfolio` | Imported from the module (shown in a markdown code block, about 25 lines, then imported). It **is a** `CashFlows` (inherits) and **has** instruments (two lists): both relations named (P6). `add_instrument`, `get_instruments()`, `total_value()`, `set_cash_flows()`. Example portfolio `my_portfolio`: 90-day bill at 4.94% (98.7966), 180-day bill at 5.22% (97.4904), 2-year 4.5% semi-annual bond at 4.465% (100.0663), 3-year 4.5% bond at 4.326% (100.4847); `total_value()` 396.84; 16 cash flows, with time 0 appearing four times (not netted: that is the optional exercise 4). Print the count and the first eight flows, not all 16 (A39) |
| 7 | From the notebook to the module, and two names for one class | Hand-over (S5): "the classes you built are saved, with fuller docstrings and input checks, in `instrument_classes.py`. Open it and compare." `from instrument_classes import CashFlows, BankBill, Bond, Portfolio` replaces the notebook versions; objects are re-created and a cell asserts that each has the same price and cash flows as its notebook-built twin (V8). Three differences a reader will see in the file, one sentence each: the module builds cash flows through a helper whose name starts with an underscore, so that a child class that overrides `set_cash_flows` cannot break its parent's constructor; an instrument remembers whether you quoted a yield or a price and keeps that fixed when you change anything else; and the class has two names. **Naming box** (Decision 5): Python's style guide, PEP 8, writes class names in CapWords: `BankBill`. This class was first written as `Bank_bill`, and the labs and older code use that name. The module keeps the original `class Bank_bill` statement and adds the preferred name with one line, `BankBill = Bank_bill`. Show `from instrument_classes import Bank_bill`, `Bank_bill is BankBill` printing `True`, and `BankBill.__name__` printing `Bank_bill` ("a class keeps the name in its `class` statement, so that is what `type(bill).__name__` and error messages show; `print(bill)` shows `BankBill(...)` because its `__repr__` writes the preferred name"). "Use `BankBill` in new code; expect to see `Bank_bill` in the labs." The same box lists the `get_...()` methods as the other old-style feature, and the `frequency=4` default as a reason to always pass `frequency` (CROSS_CHECK default D12) |
| 8 | Simplifications we are making | Box (first appearance; repeated in full in notebook 6 and the README): time is a float in years; bills can be given in days on actual/365, bonds cannot; a bond is valued on a coupon date, so there is no accrued interest and no clean or dirty price; no settlement delay; no business-day adjustment of payment dates; yields are entered by hand. "A real bond pricer handles each of these. None changes the ideas in this week." |

**Predict the output.** (1) s3: the bond pays a 4.5% coupon and yields 4.00%: is the price above or below
100? (2) s4: a price of 101.25 is above par: is the yield above or below 4.5%? (4.0533%.)
(3) s5: what does `isinstance(bill, CashFlows)` print?

**Your turn.**

| # | Exercise | Tests | Answer (Ran) |
|---|---|---|---|
| 1 | Write `ZeroCouponBond(Bond)` whose `__init__(self, face_value, maturity, ytm)` passes `coupon=0, frequency=1` to `super().__init__` and which overrides `__repr__`. Price a 5-year one at 4.34% | `super()` with arguments; overriding | 80.8623 |
| 2 | Price a 5-year 4.34% semi-annual bond at yields of 3.34%, 4.34% and 5.34%. Which way does the price move, and is the move symmetric? | bond pricing; par check | 104.5698, 100.0000, 95.6622 |
| 3 | A 10-year 3% semi-annual bond trades at 87.00. Find its yield with `brentq`, then confirm with `Bond(..., price=87.00)` | root finding | 4.6396% |
| 4 (optional) | Net the portfolio's cash flows by date: write `net_cash_flows(cash_flows)` returning a sorted list of `(maturity, total)` using a dictionary and `.get(key, 0)` (week 1 notebook 7). How many dates are there? | Decision 6; dictionaries | 9 dates from 16 flows; first is `(0, -396.84)` |
| 5 (optional, harder) | Write your own solver `solve_by_bisection(function, low, high, tolerance=1e-10)` (halve the bracket until it is narrower than the tolerance) and use it on the section 4 bond. Count the steps and compare with `brentq` | how a root finder works | 5.0451% after about 31 halvings; `brentq` needs fewer than 10 function calls |

**Sanity-check asserts.** ASX bill to the cent; formula price equals summed price; par bond at par;
`brentq` round trip (price at the solved yield equals the target to 1e-8); bill `brentq` equals closed
form; `total_value()` equals the sum of the four prices; week 1's 926.40; module objects equal their notebook-built twins (section 7).

**What is restored from the `2025` branch here.** Section 4 of `2_OOP_Concepts_wrt_FM_yield_curve`
("Method Overriding": a `set_cash_flows` on `CashFlows` that children override) is restored as a real
design feature of the module (section 2 above), not as a separate summary notebook. Its section 9 (method
chaining) and sections 10 and 11 (benefit lists) are not restored.

**Findings closed here.** G2, G3, G5, G7, G12 (bond part, box), G13, E12, E16, E17, E18, P4 (second
sitting), P6, P7, P13, S5, S7, X2, X14.

---

### 4.5 Notebook 5: `5_the_zero_curve_class.ipynb` (core 75 minutes; 90 with optional exercises 4 and 5)

**Objectives.** (1) Explain why a curve is better as a class than as lists and functions; (2) build and
query a `ZeroCurve`: discount factor, zero rate, accumulation factor and forward rate at any maturity;
(3) state what the curve does at time 0, between nodes and beyond its last node; (4) value cash flows,
instruments and a portfolio, and distinguish PV from NPV; (5) plot the zero and forward curves.

**Before you start.** Notebook 2 (zero rates, forwards, `exp_interp`); notebooks 3 and 4 (classes,
`BankBill`, `Bond`, `Portfolio`).

| # | Section | Worked example and content |
|---|---|---|
| 1 | A first curve class | `class MiniCurve:` (a draft with its own name, so it never shadows the real class): `__init__` with `maturities = [0]`, `discount_factors = [1.0]`; `add_zero_rate(maturity, zero_rate)` appending; `get_discount_factor(maturity)` calling `exp_interp`. On the teaching curve, `DF(1.5)` is 0.936131. Then break it on purpose: add a 4-year node after the 5-year node and ask for `DF(4.5)`: `ValueError: xs must be sorted in strictly increasing order`. "A curve people can rely on needs rules. The finished class has them." |
| 2 | `ZeroCurve` from the module | Import; build `teaching_curve` with five `add_zero_rate` calls, **deliberately out of order** to show it sorts. `print(teaching_curve)`; `pd.DataFrame(teaching_curve.get_nodes(), columns=["maturity", "zero_rate", "discount_factor"])`. One cell per rule (P8), each with a labelled f-string: (a) today: `get_discount_factor(0)` is 1.000000; (b) at a node: `get_zero_rate(2)` is 4.50%; (c) between nodes: `get_zero_rate(2.5)` is 4.62% (not 4.60%: prediction 1, then the P20 sentence); (d) below the first node the zero rate is flat: `get_zero_rate(0.25)` is 4.00%; (e) adding a maturity again replaces the node (demonstrated on a copy made with `teaching_curve.shifted(0)`); (f) beyond the last node: deliberate error, `get_discount_factor(6)` raises the `ValueError` quoted in section 3.3, and why raising beats guessing. `get_accumulation_factor(2)` is 1.094174; **naming box**: `get_AtMat` is the original name for the same calculation and `AtMats` the stored list; both are kept because older code uses them, and `get_accumulation_factor` is the preferred name added beside them (one cell: the two calls print the same number). `get_forward_rate(1, 3)` is 4.95% |
| 3 | Plotting the curve | `curve_grid` helper (section 4.0). Figure 1: zero rate against maturity with the five nodes marked (`marker="o"` on a second `plt.plot`). Figure 2: forward rate with `plt.step`, and the zero curve on the same axes for comparison. **What happened**: the staircase from notebook 2; the zero rate at any maturity is the average of the forward rates up to it, so it rises more slowly than they do |
| 4 | Valuing a list of cash flows | `simple_flows = CashFlows()` with 1,000 at 1 year and 1,500 at 2.5 years. `teaching_curve.npv(simple_flows)` is 2,295.25; shown by hand as `1000 * 0.958870 + 1500 * 0.890921` |
| 5 | PV and NPV of an instrument | (E20, P9.) An instrument's cash flow list starts with the price paid, so `npv` is value minus price and `pv` is the value of what you receive. Instruments chosen to sit near the curve: `bill_a = BankBill(face_value=100, maturity=0.25, ytm=0.041)`: price 98.9854, `pv` 99.0050, `npv` 0.0196. `bond_a = Bond(face_value=100, maturity=2, coupon=0.05, frequency=2, ytm=0.046)`: price 100.7560, `pv` 100.8659, `npv` 0.1099. Interpretation: the curve values the flows slightly above the quoted price because the quoted yields are slightly above the curve; a non-zero NPV means the quote and the curve disagree, nothing more. `assert math.isclose(curve.pv(x) - x.price, curve.npv(x))` |
| 6 | A portfolio | Add `bond_b = Bond(face_value=100, maturity=3, coupon=0.04, frequency=2, ytm=0.0475)` (price 97.9258, pv 97.9460, npv 0.0202) and `bill_b = BankBill(face_value=100, maturity=0.5, ytm=0.0405)` (price 98.0152, pv 98.0199, npv 0.0047). `curve_portfolio` holds all four: `total_value()` 395.6824, `pv` 395.8368, `npv` 0.1544. **Check** (E3, E5): `npv(portfolio)` equals the sum of the four NPVs (`assert math.isclose`). "The same `npv` call works on a hand-made list, a bill, a bond and a portfolio, because each of them is a `CashFlows`": three plain sentences on encapsulation, abstraction and polymorphism tied to this code (P11), no analogy |
| 7 | What the class hides, and one caution | The curve stores four lists and keeps them consistent; you never touch them. Caution (G14): a maturity is matched to a node by exact equality, otherwise interpolated, so a maturity that misses a node by a rounding error is interpolated and gives the same answer to many decimals |

**Predict the output.** (1) s2(c): the zero rates at 2 and 3 years are 4.50% and 4.70%: will
`get_zero_rate(2.5)` print 4.60%? (2) s2(d): is `DF(0.25)` larger or smaller than `DF(0.5)`?
(3) s5: the bill yields 4.10% and the curve's zero rate to 3 months is 4.00%: is the bill's NPV positive
or negative?

**Your turn.**

| # | Exercise | Tests | Answer (Ran) |
|---|---|---|---|
| 1 | Build a curve from discount factors 0.990, 0.975, 0.950 at 0.25, 0.5, 1 year with `add_discount_factor`; print the zero rates; plot them | the other way in | 4.0201%, 5.0636%, 5.1293% |
| 2 | Value a payment of 1,000 at the end of each of the next three years on the teaching curve | `CashFlows` plus `pv` | 2,741.29 |
| 3 | Tabulate the one-year forward rates starting at years 0, 1, 2, 3, 4; assert that their average is the 5-year zero rate | `get_forward_rate`; zero as average of forwards | 4.20, 4.80, 5.10, 5.45, 5.45%; average 5.00% |
| 4 (optional) | Write `ForwardBankBill(BankBill)` with `__init__(self, face_value, start, maturity, curve)`: its price is `face_value * DF(start + maturity) / DF(start)`, set through `super().__init__(..., price=...)`; store `start`. For `start=1`, `maturity=0.5` on the teaching curve | inheritance using a curve object (the 2025 tutorial, restored as an exercise) | price 97.6286, yield 4.8581% |
| 5 (optional, harder) | Try to value a 7-year 5% semi-annual bond on the teaching curve; read the error. Add a 7-year node at 5.10% to a copy of the curve and value it. What forward rate did you just assume for years 5 to 7? | the beyond-the-last-node rule | error names 5.5 years; pv 99.2528; forward 5.35% |

**Sanity-check asserts.** `DF(0) == 1`; node values round-trip; PV minus price equals NPV; portfolio
additivity; exercise 3's average.

**Findings closed here.** E2, E3, E4, E5, E11, E14, E15, E20, E23, G10 (first half), G14, P8, P9, P11,
P17, P20, S2, S6, X4, X8, X9, X12, X13, X15.

---

### 4.6 Notebook 6: `6_bootstrapping_a_zero_curve.ipynb` (core 75 minutes; 100 with the optional parts: the bond example in section 9, section 10, exercises 4 and 5)

**Objectives.** (1) Explain why zero rates beyond the short end have to be inferred from coupon bonds;
(2) bootstrap a zero curve by hand, one instrument at a time; (3) use `YieldCurve.bootstrap()` and check
that the curve reprices every input to zero; (4) build and plot a curve from Reserve Bank of Australia
yields, and compare par, zero and forward rates; (5) list the simplifications in this week's curve.

**Before you start.** Notebooks 4 (instruments, `brentq`) and 5 (`ZeroCurve`).

**Illustrative hand example** (round numbers, labelled illustrative):

| Name | Instrument | Yield | Price | Gives |
|---|---|---|---|---|
| `bill_3m` | `BankBill(100, maturity=0.25, ytm=0.040)` | 4.00% simple | 99.0099 | DF(0.25) = 0.990099; zero 3.9801% |
| `bill_6m` | `BankBill(100, maturity=0.5, ytm=0.042)` | 4.20% simple | 97.9432 | DF(0.5) = 0.979432; zero 4.1565% |
| `bond_1y` | `Bond(100, maturity=1, coupon=0.04, frequency=2, ytm=0.044)` | 4.40% | 99.6128 | DF(1) = 0.957392; zero 4.3543% |
| `bond_18m` | `Bond(100, maturity=1.5, coupon=0.05, frequency=2, ytm=0.046)` | 4.60% | 100.5734 | DF(1.5) = 0.933965; zero 4.5545% |

Forward rates between these nodes: 3.9801, 4.3329, 4.5520, 4.9548%.

| # | Section | Worked example and content |
|---|---|---|
| 1 | The problem | A bill is a single payment, so its price gives a discount factor directly. A coupon bond's yield is one blended number for several payments on different dates. "Beyond the short end, zero rates are not directly observable" (P21). Par yield, zero rate and forward rate named as three ways to describe one term structure (G9, G19); defined properly in section 7 |
| 2 | Bills: discount factors straight from prices | `bill_3m`, `bill_6m`; `DF = price / face_value`. Note (G18): the bill is entered at 4.00% simple and the zero rate comes out at 3.9801% continuous; both are right (pointer to notebook 1 section 5) |
| 3 | The first bond, by hand | `bond_1y.get_cash_flows()`: -99.6128, 2.00 at 0.5, 102.00 at 1. Equation with the numbers (P12): `99.6128 = 2.00 * 0.979432 + 102.00 * DF(1)`, so `DF(1) = (99.6128 - 1.9589) / 102 = 0.957392`. One code cell doing exactly that arithmetic. Prediction 1 before it |
| 4 | The second bond, and the pattern | `bond_18m`: `100.5734 = 2.5 * 0.979432 + 2.5 * 0.957392 + 102.5 * DF(1.5)`, so 0.933965. General rule: `DF(T) = (price - PV of earlier flows) / final flow`. A short loop that does this for a list of bonds using a `ZeroCurve` and `add_discount_factor` (S8: one idea per cell) |
| 5 | `YieldCurve`: a curve that builds itself | `class YieldCurve(ZeroCurve)`: inheritance again; it adds `set_constituent_portfolio` and `bootstrap`. **Naming note** (P18): in the market "yield curve" usually means a curve of bond yields; this class holds zero rates bootstrapped from yields. The name is kept because other course code uses it. Build `hand_portfolio` in **descending** maturity order to show that order does not matter; `hand_curve.bootstrap()`; table of nodes equals the hand results |
| 6 | Checking the curve | The definition of a correct bootstrap (G17): every input reprices to zero. `for instrument in hand_portfolio.get_instruments(): assert abs(hand_curve.npv(instrument)) < 1e-9`, and the portfolio as a whole. Print the four NPVs |
| 7 | What the simple bootstrap cannot do | Deliberate error (E13): add `Bond(100, maturity=2.5, coupon=0.05, frequency=2, ytm=0.047)` with no 2-year instrument and bootstrap: the `ValueError` names the uncovered coupon date. Rule: each bond may reach one new maturity. Mention the other clear errors (two instruments at one maturity; no portfolio set). Section 10 shows the general method |
| 8 | A curve from Reserve Bank of Australia data | Read `data/rba_yields_2026-12-16.csv` and display it; say what each series is using the RBA's titles (section 2.2), with no other market figure quoted (the cash rate target in section 2.2 is not in a committed file, so it is left out of the notebook; the builder may add one sentence naming it only if `tools/build_data.py` and `data/README.md` are extended to record it, which is not planned). **Optional live download** (C8, A7): a cell that starts with `USE_LIVE_DATA = False` and continues `if USE_LIVE_DATA:`, inside which `download_rba_table(url)` (defined in the same cell with `pd.read_csv` on the F2 URL in a `try`/`except`, the week 1 notebook 9 pattern, sending a `User-Agent` header through `storage_options`, the idea from week 2 notebook 4 section 7) is called and the latest row printed. The cell is committed with the flag `False`, so it runs and prints nothing; the markdown before it says so and says that a live download gives a later date and different numbers. The builder runs the cell once with the flag `True` outside the committed notebook if the network allows and reports whether it worked. Read `data/bootstrap_inputs_2026-12-16.csv`; explain the three sources of numbers (published, interpolated, and the 0.25/0.5-year simplification for the bills). Loop over the rows creating `BankBill` or par `Bond` objects into `input_portfolio`; `rba_curve = YieldCurve()`; bootstrap; assert every input reprices; table and two charts (below). Discussion: the curve rises to 5.15% at 6 months and falls to about 4.26% at 3 years. Part of that step is that the short rates are for bank paper and the longer ones for government bonds: two borrowers. "A practitioner would not mix them in one curve; we do, and say so." The interpolated points between 6 months and 2 years carry the step across, which is why forwards there are low |
| 9 | Par, zero and forward | Par yield (G19): the coupon rate at which a bond prices at par on the curve, `m * (1 - DF(T)) / sum of DF(k/m)`. Write `par_yield(curve, maturity, frequency=2)` in the notebook; it returns the inputs: 4.968% at 1 year, 4.465% at 2, 4.326% at 3, 4.340% at 5 (`assert` to 1e-9). Chart: par yields (inputs), zero rates and forward rates on one figure. Then, under the level-3 heading "Optional: a bond that was not an input": a 4-year 3% semi-annual bond has `rba_curve.pv` of 95.1638; `Bond(..., price=95.1638).ytm` is 4.3298%, close to but slightly below the 4-year par yield of 4.333%, because a low-coupon bond puts less weight on the early coupons, which this curve discounts at its highest rates |
| 10 | The general bootstrap (optional) | When a bond's earlier coupon dates are not all nodes, the unknown final discount factor also changes the interpolated ones, so the equation is solved numerically: choose `DF(T)`, build a trial curve, compute the bond's NPV, and let `brentq` find the `DF(T)` that makes it zero. Set as exercise 5 with a full solution |
| 11 | Simplifications in this week's curve | The full box (Decision 14): (1) bank bills and government bonds are mixed in one curve; (2) bill maturities of 0.25 and 0.5 years stand for nominal 90 and 180-day bills; (3) the RBA's interpolated 2, 3 and 5-year yields are treated as par bonds with exactly those maturities, and the other grid points are our own linear interpolation; (4) bonds are valued on a coupon date: no accrued interest, no clean and dirty prices, no ex-interest period; (5) no settlement delay and no business-day adjustment; (6) log-linear interpolation, so forward rates jump at nodes; (7) no extrapolation beyond 5 years. "Each is a decision a real curve builder makes explicitly. The labs build on this curve." |

RBA curve results (Ran with the prototype; the builder's table must match to the precision shown):

| Maturity | Input yield | Zero rate (cont.) | Discount factor | Forward from previous node |
|---|---|---|---|---|
| 0.25 | 4.940% (bill) | 4.9097% | 0.987801 | 4.9097% |
| 0.50 | 5.220% (bill) | 5.1530% | 0.974564 | 5.3963% |
| 1.00 | 4.968% | 4.9043% | 0.952141 | 4.6555% |
| 1.50 | 4.717% | 4.6545% | 0.932564 | 4.1550% |
| 2.00 | 4.465% | 4.4021% | 0.915723 | 3.6447% |
| 2.50 | 4.396% | 4.3345% | 0.897303 | 4.0641% |
| 3.00 | 4.326% | 4.2647% | 0.879906 | 3.9157% |
| 3.50 | 4.330% | 4.2710% | 0.861151 | 4.3090% |
| 4.00 | 4.333% | 4.2758% | 0.842796 | 4.3091% |
| 4.50 | 4.337% | 4.2813% | 0.824765 | 4.3251% |
| 5.00 | 4.340% | 4.2854% | 0.807129 | 4.3230% |

Charts in section 8: (a) zero rate against maturity from `curve_grid`, with the 11 nodes marked and the
input yields as separate markers; (b) forward rate staircase. Titles include "16 December 2026" and the
axis label "Maturity (years)"; y-axes in per cent.

**Predict the output.** (1) s3: is `DF(1)` larger or smaller than `DF(0.5)`? (2) s3: if `bond_1y` cost
more, would `DF(1)` be higher or lower? (3) s9: before running `par_yield(rba_curve, 2)`,
what number do you expect, and why? (4.465%, the 2-year input: the curve was built to reprice it.)

**Your turn.**

| # | Exercise | Tests | Answer (Ran) |
|---|---|---|---|
| 1 | Extend the hand example with a 2-year 4.5% semi-annual bond at a 4.70% yield. Find `DF(2)` and the zero rate by hand, then with `YieldCurve` | the bootstrap equation | price 99.6224; DF(2) 0.911131; zero 4.6534% |
| 2 | Bootstrap bills at 5% (0.25 years) and 6% (0.5 years), a 1-year 6% semi-annual bond at 7% and a 2-year 8% **annual** bond at 9%. Tabulate zero rates and assert every input reprices to zero | the class; annual coupons | DFs 0.987654, 0.970874, 0.933374, 0.840499; zeros 4.9690, 5.9118, 6.8949, 8.6880% |
| 3 | Raise the 3-year input yield (and coupon) by 10 basis points and bootstrap again. Which zero rates change, and what happens to the forward rates either side of 3 years? | locality of the method | zeros to 2.5 years unchanged; 3-year zero up 10.3 bp; later zeros down 0.1 to 0.2 bp; forward 2.5 to 3 rises from 3.92% to 4.53%, forward 3 to 3.5 falls from 4.31% to 3.68% |
| 4 (optional) | Days against years: price the two bills with `days=90` and `days=180` and compare their discount factors with the 0.25 and 0.5-year versions. Then try to bootstrap the day-based bills with the 1-year bond and explain the error | the cost of a simplification; reading an error | 0.987966 against 0.987801; 0.974904 against 0.974564; `ValueError`: the 0.5-year coupon is beyond the 0.4932-year node |
| 5 (optional, harder) | The general bootstrap: write `bootstrap_general(instruments)` that handles the raw snapshot in `data/rba_yields_2026-12-16.csv` (bills at 30, 90, 180 days; par bonds at 2, 3, 5, 10 years, semi-annual) using `brentq` over the bracket `[0.01, 1.5]` for each bond's final discount factor. Assert every bond reprices to within 1e-8 | root finding inside a model (Decision 13) | zero rates 4.8005, 4.9102, 5.1539, 4.4078, 4.2686, 4.2877, 4.6530% at 0.0822, 0.2466, 0.4932, 2, 3, 5, 10 years |

**Sanity-check asserts.** Hand DFs equal class DFs; every input reprices (`abs(npv) < 1e-9`) for both
curves; portfolio NPV zero; `par_yield` returns the inputs; exercise 5's repricing.

**Findings closed here.** E7 (file gone), E13, E21 (image in recap), G10, G11, G17, G18, G19, P12, P18,
P21, S8, X1, X21, and Decision 9, 13, 14.

---

### 4.7 Notebook 7: `7_duration_dv01_and_testing.ipynb` (core 60 minutes; 90 with the optional section 4 and exercises 4 and 5)

**Objectives.** (1) Measure how much an instrument's value changes when the curve moves, by bumping the
curve; (2) compute DV01 and duration and explain why longer instruments have more of both; (3) relate
this to what happened at Silicon Valley Bank in 2023; (4) turn a sanity check into a `pytest` test and
run a test file; (5) specify a coding task for an AI assistant and check the result against a known value.

**Before you start.** Notebooks 5 and 6. Curve loaded with
`rba_curve = zero_curve_from_csv("data/zero_curve_2026-12-16.csv")`.

Instruments (all face 100): `bill_6m = BankBill(100, maturity=0.5, ytm=0.0522)`;
`bond_1y = Bond(100, 1, 0.04968, 2, ytm=0.04968)`; `bond_3y = Bond(100, 3, 0.04326, 2, ytm=0.04326)`;
`bond_5y = Bond(100, 5, 0.0434, 2, ytm=0.0434)`.

| # | Section | Worked example and content |
|---|---|---|
| 1 | What if rates rise? | `rba_curve.shifted(0.01)` is a new curve with every zero rate 1 percentage point higher (a **parallel shift**); chart of both curves. `bond_5y`: PV 100.00 now, 95.56 after +1% (a fall of 4.44%); `bill_6m`: 97.46 to 96.97 (a fall of 0.50%). Prediction 1 before the cell |
| 2 | DV01 | Definition: the fall in value, in dollars, for a one basis point (0.01%) rise in rates. By hand in a cell: `(curve.shifted(-0.0001).pv(x) - curve.shifted(0.0001).pv(x)) / 2`. Then the module's `dv01(curve, cash_flows)`. Table per 100 face: bill 0.0049; 1-year 0.0099; 3-year 0.0285; 5-year 0.0455. On $1,000,000 face of the 5-year bond: about $455 per basis point. DV01 adds up across a portfolio (assert) |
| 3 | Duration | `curve_duration = dv01 / 0.0001 / pv`: the percentage fall in value for a 1 percentage point rise, in years. 0.50, 0.99, 2.85, 4.55. For a single payment it equals the time to the payment (check: 100 paid in 5 years has duration 5.00, `assert`); for a coupon bond it is a value-weighted average of the payment dates, so it is below the maturity. Precise statement: this is duration with respect to a parallel shift in continuously compounded zero rates; textbooks define Macaulay and modified duration from the bond's own yield, which give similar numbers (named only) |
| 4 | How good is the rule of thumb? (optional) | Table for `bond_5y` at shifts of +1 bp, +100, +200, +300, -100 bp: actual change -0.045%, -4.44%, -8.67%, -12.71%, +4.66% against duration times shift -0.045%, -4.55%, -9.10%, -13.65%, +4.55%. The straight-line estimate overstates losses and understates gains; the curvature is called convexity (named only) |
| 5 | Episode: Silicon Valley Bank, March 2023 | Facts box (section 4.10 lists each fact, its status and its source). Illustration with our own numbers, labelled as an illustration and not a model of the bank: hold 100 of `bond_5y` funded by 92 of deposits that can leave at once; after a +2% shift the bonds are worth 91.33, less than the deposits. Two lessons in plain words: duration measures the loss before it happens; a loss on bonds held to maturity is real once depositors want their money back |
| 6 | From `assert` to `pytest` | Every notebook this week used `assert`. A **test** is an assert inside a function whose name starts with `test_`, in a file whose name starts with `test_`; `pytest` finds and runs them all. Open `tests/test_instruments.py`; read `test_par_bond_prices_at_face_value` and `test_bill_priced_by_days_matches_the_asx_example`. Run the suite from the notebook with `!python3 -m pytest -q` (one sentence on `!`; the same command, `python3 -m pytest`, in the terminal; CROSS_CHECK default D14 keeps the two IPython features). Write a first test: the notebook writes `output/test_first.py` with `%%writefile` (one sentence) containing two tests (portfolio NPV equals the sum of its parts; a bootstrapped curve reprices its inputs) and runs `!python3 -m pytest output/test_first.py -q`. `pytest.approx` for floats and `pytest.raises(ValueError)` for errors. A deliberately failing test, announced with "**This cell is wrong on purpose.**" and written to `output/test_wrong_on_purpose.py`, so students can read a failure report (the `!` line prints the report and does not raise in the kernel, so the cell needs no `raises-exception` tag). The cell's first line is `os.makedirs("output", exist_ok=True)` wherever a file is first written. Prose near pytest output says "all the tests pass" and never quotes the run time or a count that the output does not show. Why this matters, with the repository's own history: before this year's review the portfolio NPV in this week's notebook printed -3,199.38 where the right answer was 38.51, and a three-line test would have caught it (verified figures from `CONTENT_REVIEW.md`, E3) |
| 7 | Using AI well | The week's one AI section, heading `## 7. Using AI well`, about 15 minutes, in the course's fixed format (C15, A11, CROSS_CHECK Part 3.2): four parts with exactly these bold labels in this order, then one closing line. **The task.** One function from this week, with its full signature: `macaulay_duration(bond)`, returning the Macaulay duration of a `Bond` in years. **How to specify it.** What goes in, with types and units (a `Bond` object from `instrument_classes.py` with attributes `face_value`, `maturity` in years, `coupon` as a rate, `frequency`, `ytm` compounded at the coupon frequency); what comes out (years, a float); the definition in one line (present-value-weighted average time of the future cash flows, discounting at `ytm / frequency` per period); the edge cases (a single payment; the price paid at time 0 is not a future cash flow); what not to do (no new libraries; do not change the class). Shown as one weak prompt ("write a duration function for my bond class") beside one specified prompt of about six lines. **A known value to check against.** Written as a `pytest` test in `output/test_duration.py` **before** the assistant is asked (this is where "write the test first" lives): for `bond_5y` the answer is 4.5482 years; dividing by `1 + ytm / frequency` gives a modified duration of 4.4516; a single payment returns its maturity. **When it fails.** Do not paste the error back and hope. Shrink to the smallest case that fails (the single payment); compare intermediate numbers with the notebook (the cash flow list, the discount factors); name this week's usual faults (coupon as dollars or as a rate, periods or years, the compounding basis, whether the price at time 0 was included); give the assistant the failing test and its output; keep nothing you cannot explain line by line. Closing line, word for word: "Say in your submission how you used the assistant: see the AI policy in the README." The notebook contains no assistant output: the reference implementation is in the collapsed solution of exercise 5 |
| 8 | What you built this week | The class diagram image; one paragraph; the modules are installable and week 6 imports `ZeroCurve` to discount option payoffs with the curve file built in notebook 6. This section is the notebook's Recap. **Next** (A28): "Week 4, FM_momentum: backtesting a trading rule properly. You will keep using `assert`, `pytest` and `brentq` there." The curve returns in week 6 |

**Predict the output.** (1) s1: rates rise by 1 percentage point: which loses more per $100, the 6-month
bill or the 5-year bond, and roughly how many times more? (2) s2: what is the DV01 of $2,000,000 face of
`bond_5y` if $1,000,000 has $455? (3) s3: what is the duration of a single payment due in 3 years?

**Your turn.**

| # | Exercise | Tests | Answer (Ran) |
|---|---|---|---|
| 1 | DV01 and duration of a 4-year 3% semi-annual bond, face 100, on `rba_curve` (the bond of the optional example in notebook 6 section 9; the exercise states it in full) | the two functions | PV 95.1638; DV01 0.0361; duration 3.79 |
| 2 | You hold $1,000,000 face of `bond_5y`. What face value of `bond_3y` has the same DV01? | DV01 as a hedge ratio | about $1,598,400 |
| 3 | Write `bump_node(curve, maturity, shift)` returning a new curve with one node's zero rate moved. Bump the 1, 3 and 5-year nodes by 1 bp in turn and find the change in the PV of `bond_5y`. Assert that bumping all eleven nodes one at a time adds up to the parallel shift | where the risk sits | -0.0002, -0.0006, -0.0412 per 100; the eleven add to -0.0455 |
| 4 (optional) | Write three tests for `ZeroCurve.get_forward_rate` in `output/test_forward.py` on the teaching curve: a value (1 to 3 years is 4.95%), an error (`end <= start` raises `ValueError`), and a property (the five node-to-node forwards weighted by period length average to 5.00%). Run them | writing tests | 3 passed |
| 5 (optional, harder) | Do the task in section 7, with or without an assistant, test first. If you used an assistant, write the one-line statement of how you used it | specifying and checking | 4.5482 and 4.4516 |

**Sanity-check asserts.** Portfolio DV01 equals the sum; single-payment duration equals maturity;
`shifted(0)` reproduces every discount factor; the node bumps add up.

**Findings closed here.** G12 (duration and DV01), G16, P22, Decision 10, C15 (threads 2 and 3), C18.

---

### 4.8 `class_reference.md`

Not a teaching page. Contents, in order: one paragraph ("where each class is taught"); the image
`images/class_diagram.png` with a two-line key; a table of the three modules; then one section per class
(`CashFlows`, `BankBill` (written `class Bank_bill` in the module), `Bond`, `Portfolio`, `ZeroCurve`,
`YieldCurve`) with: one-sentence purpose,
"inherits from", attributes table (name, meaning, unit), methods table (signature, what it returns,
errors raised), a three-line usage example; a table of module functions (`exp_interp`, `dv01`,
`curve_duration`, `zero_curve_from_csv`, and the ten in `rate_tools.py`); an **"Old and new names"** table
(`Bank_bill` and `BankBill`; `get_AtMat` and `get_accumulation_factor`; `AtMats` attribute; in each pair
the first is the original name and the definition, the second the preferred name for new code; the
`get_...()` getters and the attributes they return); the conventions list (units, signs, compounding
bases, the three curve rules, and the quote-memory table of section 3.2 under the heading "What an
instrument keeps fixed"); the simplifications list from notebook 6. It corrects the statements in the
old overview that E16, E21 and X20 flagged: no "setters and getters for all attributes"; `exp_interp`
interpolates factors, not rates; a `Portfolio` is passed to a `YieldCurve`, it does not create one;
nothing about forecasting.

### 4.9 `README.md`

Sections, in the one order used by all five rewritten weeks (A28), with this week's two extra sections
placed after "Data":

1. **Title and paragraph.** "FM_yield_curve: classes, bonds and a zero curve (week 3)"; what the week
   is (both aims, Decision 1).
2. **Where this fits.** "Week 3 of 6. Before: FM_equity_research. After: FM_momentum." One more
   sentence: the curve built here discounts option payoffs in week 6 (FM_options).
3. **Before you start.** Weeks 1 and 2. From week 2 this week uses `assert`, `raise` and the one class
   copied as a recipe (`ReportPDF`); no knowledge of classes is assumed.
4. **Getting started in a Codespace.** The week 1 wording; the devcontainer installs the libraries,
   with `pip install -r requirements.txt` as the fallback.
5. **Contents.** A table with the seven notebooks, one line each, and **two time columns, "Core" and
   "With optional"**, using the minutes in section 1 and the totals "about 8 hours 15 minutes" and
   "about 10 hours 30 minutes"; one sentence saying what "optional" means and how it is labelled; then
   `class_reference.md`.
6. **Data.** Three files in `data/`, one line each, a link to `data/README.md`, and the sentence that
   every notebook runs from these files without the network.
7. **The modules, tests and tools** (week-specific). The three modules; `python3 -m pytest` (the one
   test command, A25); `tools/` is for maintainers and students do not need it (A26); conventions
   (units, signs, compounding bases; "an instrument remembers whether you quoted a yield or a price")
   and the simplifications list; where the labs live (`FM_labs`, not part of this repository).
8. **Using these classes from another repository** (week-specific). The line
   `pip install "fm-yield-curve @ git+https://github.com/howesrichard/FM_yield_curve@v1.0.0"`, the
   sentence "the tag `v1.0.0` is created when this version is released", and a three-line example.
9. **Using AI assistants.** The standard paragraph below, word for word.
10. **Getting help.** Restart the kernel after editing a module; `ModuleNotFoundError`; a `ValueError`
    from the curve usually means a maturity beyond the last node.
11. **Glossary additions** (section 5).
12. **Licence.**

No "Contributing" boilerplate, no "Created by" line (X19), no "What changed" section and no notes for
the course owner (A28: those belong in the pull request description; the list is in section 3.8).

AI policy paragraph (C5): the course-wide text of CROSS_CHECK Part 3.1 with the notebook number 7, used
**word for word**. This repository has no task sheet, so the README is the only place it appears.

> **Using AI assistants.** In week 1 you were asked not to use AI coding assistants. From week 2
> onward you may use them, for example GitHub Copilot or a chat assistant, on two conditions. You must
> understand your code and be able to explain any line of it when asked. And anything you submit must
> say how you used AI: which tool, for what, and how you checked the result. Never paste API keys,
> passwords or other people's personal information into an assistant. Notebook 7 has a short section,
> "Using AI well", on how to specify a task, check the answer against a value you already know, and
> what to do when the answer is wrong.

### 4.10 Sources and facts for teaching text

**Conventions** (may be stated, with the source named in the notebook):

| Statement | Source | Status |
|---|---|---|
| Bank bills: simple interest, `P = F / (1 + y * d/365)`, actual/365; ASX worked example $987,821.38 | ASX, *Interest Rate Derivatives Price and Valuation Guide*, `https://www.asx.com.au/content/dam/asx/participants/derivatives-market/ird/ird-pricing-guide.pdf` | Confirmed by the review's merge check on 23 December 2026 (not re-fetched by me) |
| US bills are quoted on a discount basis | same | Confirmed by the review |
| Australian Treasury bonds pay half-yearly; yield enters the formula as `i = yield / 200` | same | Confirmed by the review. The full formula with the fractional first period is **not** taught; say only "half-yearly coupons" |
| RBA series titles, values and dates in section 2.2 | RBA tables F1 and F2 | Fetched and read by me on 23 December 2026 |
| 7-day ex-interest period; price rounding to three decimals; which instruments go in which curve | none | **Not confirmed: do not state** |

**Silicon Valley Bank facts** for notebook 7 section 5. Source A: Board of Governors of the Federal
Reserve System, *Review of the Federal Reserve's Supervision and Regulation of Silicon Valley Bank*
(April 2023), section "Evolution of Silicon Valley Bank",
`https://www.federalreserve.gov/publications/2023-April-SVB-Evolution-of-Silicon-Valley-Bank.htm`.
Source B: Federal Reserve, "Open Market Operations" table of target range changes,
`https://www.federalreserve.gov/monetarypolicy/openmarket.htm`. I retrieved both on 23 December 2026
through a fetch tool that returns a summary of the page, not the page text, so every item marked
"confirmed" below is confirmed at that level: **the builder must open the page and check the exact figure
before it goes into the notebook**, and cite the URL in the cell (A35, CROSS_CHECK default D26). A fact
the builder cannot open and read at the source is left out; if the pages cannot be reached at all, the
facts box is cut to the items the builder could confirm, the section keeps the illustration with our
own numbers, and the builder reports exactly which facts were confirmed and how.

| # | Fact intended for the notebook | Status |
|---|---|---|
| 1 | Silicon Valley Bank was closed by its California regulator on 10 March 2023 and the FDIC was appointed receiver | Confirmed (A) |
| 2 | At the end of 2022 the group had about $212 billion in total assets | Confirmed (A) |
| 3 | Held-to-maturity securities were 78% of its securities at the end of 2022, mostly agency mortgage-backed securities with maturities of 10 years or more, with a weighted-average duration of 6.2 years | Confirmed (A) |
| 4 | About 94% of its deposits were uninsured at the end of 2022 | Confirmed (A) |
| 5 | The federal funds target range rose from 0.25 to 0.50% after the 17 March 2022 decision to 4.50 to 4.75% after 2 February 2023 | Confirmed (B). The range before March 2022 (0 to 0.25%) is to be confirmed on the same page |
| 6 | On 8 March 2023 it announced the sale of $21 billion of available-for-sale securities at an after-tax loss of $1.8 billion and a planned $2.25 billion equity raising | Confirmed (A) |
| 7 | Deposit outflows were over $40 billion on 9 March 2023, with over $100 billion more expected on 10 March | Confirmed (A) |
| 8 | The report says the bank did not manage its interest-rate risk effectively and removed hedges as rates were rising | Confirmed (A); quote exactly from the page or paraphrase without quotation marks |
| 9 | Dollar size of the held-to-maturity portfolio and the dollar unrealised loss on it at the end of 2022 | **To be confirmed against a source** (the page shows them only in a chart). Leave out unless confirmed, for example from the bank's 2022 annual report |
| 10 | "A portfolio with a duration of 6.2 years loses roughly 6% of its value for each 1 percentage point rise in rates" | Arithmetic from fact 3 and the definition of duration; present it as a rule-of-thumb calculation, not as the bank's actual loss |

No other historical figure or statistic is to be added by a builder without a source.

---

## 5. Notation and glossary

### 5.1 Symbols and variable names

| Symbol in text | Name in code | Meaning | Unit |
|---|---|---|---|
| `t`, `T` | `maturity`, `start`, `end` | time from today | years (float) |
| `d` | `days` | time from today for a bill | days (int), converted with `days / 365` |
| `F` | `face_value` | amount repaid at maturity | currency |
| `P` | `price` | price paid today | currency |
| `y` | `ytm` | yield to maturity; basis depends on the instrument | decimal per year |
| `c` | `coupon` | annual coupon **rate** | decimal per year |
| `m` | `frequency` | coupons, or compounding periods, per year | whole number |
| | `coupon_payment()` | `F * c / m`, the dollar coupon each period | currency |
| `z(t)` | `zero_rate` | continuously compounded zero rate for maturity `t` | decimal per year |
| `DF(t)` | `discount_factor` | value today of 1 paid at `t`; `exp(-z(t) * t)` | number |
| `AF(t)` | `accumulation_factor` (older code: `AtMat`) | value at `t` of 1 invested today; `1 / DF(t)` | number |
| `f(t1, t2)` | `forward_rate` | continuously compounded rate between two future dates implied by the curve | decimal per year |
| `EAR` | `effective_annual_rate` | annually compounded rate that earns the same over one year | decimal |
| `PV`, `NPV` | `pv`, `npv` | value of future cash flows; that value minus the price paid | currency |
| `DV01` | `dv01` | fall in PV for a one basis point parallel rise in zero rates | currency |
| | `curve_duration` | `DV01 / 0.0001 / PV` | years |
| `bp` | | basis point, 0.01% = 0.0001 | |

Consistent with week 1: rates are decimals (`0.05`), `r` in `black_scholes_call` is a continuously
compounded rate (the same basis as `z`), money is printed with `:,.2f`. Different from week 1, and said so
in notebook 4: week 1's `bond_valuation` takes `coupon` in dollars once a year; `Bond` takes a rate and a
frequency.

Object names fixed across notebooks: `teaching_curve`, `rba_curve`, `hand_curve`; `bill_3m`, `bill_6m`,
`bond_1y`, `bond_18m` (hand bootstrap); `bill_a`, `bill_b`, `bond_a`, `bond_b`, `curve_portfolio`
(notebook 5); `my_portfolio` (notebook 4); `input_portfolio` (RBA inputs); `bond_3y`, `bond_5y`
(notebook 7).

Names fixed so that they do not clash with another week (A7): the notebook 3 function is
`present_value_flat_rate` (week 2 has `dcf.present_value` with annual compounding);
`rate_tools.discount_factor(zero_rate, years)` keeps its name and week 6 calls its own
`curve_discount_factor`; the live-data switch is `USE_LIVE_DATA`. Symbols `y`, `z(t)` and `DF(t)` are the
same in week 6 (A18). Time to maturity for bills is calendar days over 365; the 252 trading days of
the equity weeks are for return statistics only (A15).

### 5.2 Glossary additions (for the README, reused verbatim in notebooks at first use)

| Term | Meaning in this course |
|---|---|
| **class** | A definition of a kind of object: what data it holds and what it can do. |
| **object** (instance) | One thing made from a class. `bill = BankBill(...)` makes an object. |
| **attribute** | A piece of data stored on an object, read with a dot: `bill.price`. |
| **method** | A function that belongs to an object, called with a dot: `bill.set_ytm(0.05)`. |
| **inheritance** | Writing a class as a special kind of another class. `BankBill(CashFlows)` gets everything `CashFlows` has. The original is the parent, the new one the child. |
| **override** | A child class defining a method its parent already has, so the child's version is used. |
| **polymorphism** | Different kinds of object answering the same method call in their own way. |
| **composition** | An object that holds other objects, as a `Portfolio` holds bills and bonds. |
| **bank bill** | A short-term instrument with one payment: you pay the price today and receive the face value at maturity. In Australia its yield is a simple interest rate on an actual/365 basis. |
| **coupon rate / coupon payment** | The annual rate as a decimal; the dollar amount paid each period (`face_value * coupon / frequency`). |
| **yield to maturity** | The single rate that makes the value of an instrument's payments equal its price. Always quoted with a basis. |
| **compounding basis** | How a quoted rate turns into interest: simple, compounded `m` times a year, or continuous. A rate without its basis is incomplete. |
| **effective annual rate (EAR)** | The annually compounded rate that earns the same over one year. |
| **discount factor** `DF(t)` | The value today of 1 paid at time `t`. |
| **accumulation factor** | The value at time `t` of 1 invested today; `1 / DF(t)`. Older code in this repository calls it **AtMat**. |
| **zero rate** | The continuously compounded rate `z(t)` with `DF(t) = exp(-z(t) * t)`: the yield on a single payment at `t`. |
| **zero curve** | Zero rates (equivalently discount factors) for a range of maturities. The points we know are its **nodes**. |
| **forward rate** | The rate between two future dates implied by today's curve. Not a forecast. |
| **par yield** | The coupon rate at which a bond of a given maturity is priced at its face value. |
| **yield curve** | In the market, usually yields of bonds against maturity. The class `YieldCurve` in this repository holds a zero curve bootstrapped from such yields. |
| **term structure** | How interest rates differ by maturity. |
| **bootstrapping** | Building a zero curve one maturity at a time from instrument prices, shortest first. |
| **interpolation** | Estimating a value between two nodes. This week: log-linear in the discount factor, which holds the forward rate constant between nodes. |
| **PV / NPV** | Present value of the cash flows received; that value minus the price paid. |
| **basis point** | One hundredth of one per cent: 0.0001. |
| **DV01** | The dollar fall in value for a one basis point rise in rates. |
| **duration** | The percentage fall in value for a one percentage point rise in rates, in years. |
| **root finding** | Finding the input at which a function equals zero, here with `scipy.optimize.brentq`. |
| **test** | A function containing `assert` statements that `pytest` runs to check code against known answers. |

"Library", "module" and "package" keep their week 1 meanings: the three `.py` files are modules; the thing
another repository installs with pip is a package.

---

## 6. Finding coverage

Every finding ID in `CONTENT_REVIEW.md`. "First pass" means commit `1c65943` already does it and the
rewrite keeps it. NB = notebook number in the new sequence; s = section.

### Errors

| ID | Resolved by |
|---|---|
| E1 | `requirements.txt` in section 2.1 (no `math`; the course core block, complete for this week) |
| E2 | First pass (`ZeroCurve` holds DF(0) = 1; `ValueError` outside the range); NB5 s2 rules (a), (d), (f); tests |
| E3 | First pass (`npv` over pairs); NB5 s6 additivity `assert`; `test_portfolio_npv_equals_sum_of_instrument_npvs` |
| E4 | NB5 s5 to s6 rewritten: each instrument is valued under its own name in its own labelled line |
| E5 | NB5 s6: the sentence is kept and backed by the `assert` |
| E6 | README rewritten (section 4.9) |
| E7 | `OVERVIEW_OF_CLASSES.ipynb` deleted; `class_reference.md` has no file pointers that can go stale except the seven notebooks |
| E8 | Graphviz cell removed; committed `images/class_diagram.png` from `tools/make_class_diagram.py` (Decision 4) |
| E9 | No notebook writes to the root; NB7 writes to gitignored `output/` |
| E10 | `matplotlib` in requirements; imports in their own first cell in every notebook |
| E11 | Section 4.0 style rule: no `inplace=True`; DataFrames built with columns or `set_index` assigned |
| E12 | First pass (`_number_of_periods`); NB4 s3; 1.5-year bond used in NB6 |
| E13 | First pass (sort, reset, duplicates, clear errors); NB6 s7 shows the error; general method in NB6 exercise 5 (Decision 13) |
| E14 | First pass (sorted insert, `ValueError` beyond the last node, floats returned); NB5 s2; `exp_interp` input checks |
| E15 | NB5 s1 to s2: a separately named `MiniCurve` draft, then the module class is imported; no second copy of `ZeroCurve` |
| E16 | `Bond.set_price` with `brentq` (section 3.2); NB4 s4; `class_reference.md` states what each class has |
| E17 | Constructors price (first pass); cash flows rebuilt in the constructor and every setter (section 3.7, change 1); quote memory keeps every object the base class prices consistent (section 3.2); invalid bond state gives `None` for the calculated quantity (change 3); NB4 s2 |
| E18 | `Bond.set_ytm` prices as a sum of discounted flows, so a zero yield needs no special case; `test_bond_at_zero_yield_...` |
| E19 | First pass fixed the cell; in the rewrite NB1 s6 carries the 1/0.96 note and NB2 s4 asserts the reciprocal relation |
| E20 | `ZeroCurve.pv` added; NB5 s5 defines PV and NPV and interprets the sign |
| E21 | Diagram redrawn (section 2.3); wording in `class_reference.md` |
| E22 | NB2 s5 text (piecewise-constant forwards, jumps at nodes, what the method does guarantee, other methods named); forward staircase plotted in NB2, NB5, NB6 |
| E23 | "DF(0) = 1" wording in NB2 s6 and NB6; `get_zero_rate(0)` returns the first-segment rate (first pass); charts start at 0.05 |

### Gaps

| ID | Resolved by |
|---|---|
| G1 | NB3 s1 to s4 (objects already used; three-attribute class; two instances; `self` shown as the object before the dot) |
| G2 | `zip` NB2 s1; `enumerate` NB3 s9; `type(x).__name__` and `isinstance` NB4 s5 and s7. `list.index` is not used in any notebook cell (it remains inside the module with a comment) |
| G3 | NB4 s1 deliberate `AttributeError` without `super().__init__()`; week 2's `ReportPDF(FPDF)` named as a second example of inheritance |
| G4 | NB3 s5; every module class has `__repr__`; `isinstance` in NB4 s5 |
| G5 | `CashFlows.set_cash_flows` base method overridden in children; NB4 s2; exercise 1 of NB4 overrides `__repr__` |
| G6 | NB1 s2 (simple interest, bill formula, yield to maturity defined) |
| G7 | NB4 s3 (week 1 function referenced; price as a sum; equality with the closed form asserted) |
| G8 | NB2 s3; `rate_tools.forward_rate`; `ZeroCurve.get_forward_rate`; staircase plots; NB2 exercise 5 and NB5 exercise 4 (forward bill) |
| G9 | Glossary (section 5.2) in the README; each term defined at first use (NB1 s2, s6; NB2 s1, s3; NB6 s1, s9) |
| G10 | NB2 s5, NB5 s3, NB6 s8 and s9 |
| G11 | RBA snapshot (section 2.2); NB6 s8; Australian bill convention NB1 s2 |
| G12 | Bills by days: NB1 s2, `BankBill(days=...)` NB4 s2. Simplifications box: NB4 s8, NB6 s11, README. Duration and DV01: NB7 s1 to s4. Accrued interest, clean and dirty prices, the Treasury bond formula: named as out of scope in the box (Decision 14 option b) |
| G13 | NB4 s1 and s7 (pointer to week 1 notebook 6 section 11; "module" used correctly; restart the kernel after editing) |
| G14 | NB3 s9 and NB5 s7 |
| G15 | NB3 s7 |
| G16 | `tests/` kept and extended (section 3.6); NB7 s6; `assert` itself is recalled from week 2 |
| G17 | NB6 s6 (reprice to zero), s8 (zero rates tabulated and plotted), s9 (a bond that was not an input; forwards) |
| G18 | NB1 s5 conventions table and conversion functions; NB6 s2 note |
| G19 | NB6 s9 (`par_yield`, the three curves on one chart) |
| G20 | NB1 s5; `rate_tools.py` with docstrings |

### Sequencing

| ID | Resolved by |
|---|---|
| S1 | One numbered sequence 1 to 7 (Decision 2) |
| S2 | The rate notebooks come first; each "Before you start" names its prerequisites |
| S3 | Discount and accumulation factors defined in NB1 s6, before interpolation in NB2 s4 |
| S4 | Four notebooks merged into two |
| S5 | The module is the superset and the end state (`total_value` moved into it; no methods that vanish); hand-over in NB4 s7 |
| S6 | No inline copy of `ZeroCurve` or `exp_interp` |
| S7 | `Portfolio` is NB4 s6, before the single Recap |
| S8 | NB6 s2 to s6: one step per cell with the numbers in the markdown |
| S9 | `class_reference.md`, linked from the README and from the Recap of NB6 |

### Pedagogy

| ID | Resolved by |
|---|---|
| P1 | README (section 4.9) |
| P2 | Template (section 4.0) |
| P3 | Five exercises (three core, two optional) and two or three predictions in every notebook; solutions collapsed and executed. The review's candidates are all placed: `__repr__` (NB3 ex 2), zero-coupon bond class (NB4 ex 1), solver by bisection (NB4 ex 5, optional), forward rates (NB5 ex 3), bill from a price (NB1 ex 2), bootstrap from a table and plot (NB6 s8, ex 2), break the one-new-maturity rule (NB6 s7, ex 4), par yield (NB6 s9) |
| P4 | Two sittings (NB3, NB4); each term introduced where it is demonstrated |
| P5 | NB3 s2 |
| P6 | NB4 s6 (is-a and has-a both named); `add_instrument`; `add_bond` returns nothing |
| P7 | NB4 s6 says the list is not netted; netting is NB4 exercise 4, optional (Decision 6: "netting is an exercise") |
| P8 | NB5 s2: one cell per rule, labelled output, compounding basis stated |
| P9 | NB5 s5 to s6: instruments whose yields sit near the curve; every output labelled and interpreted; face values all 100 |
| P10 | Taught honestly in NB3 s7; notebooks read attributes. **Partly addressed**: the getters stay in the module because of C2 |
| P11 | NB5 s6: three plain sentences; no analogy boxes anywhere |
| P12 | NB6 s3 to s8 |
| P13 | All examples pass `frequency` and most are semi-annual. **Partly addressed**: the default stays 4 (C2; Q3) |
| P14 | NB1 and NB2 (term deposit example, non-flat curve, exercises, why continuous rates) |
| P15 | NB2 s2 to s3 |
| P16 | NB1 s1 (dictionary of frequencies; one term, EAR; no escape codes) |
| P17 | Module rules in section 3 (docstrings, no local `npv` shadowing, `portfolio = None`, f-strings). `set_cash_flows` and `get_zero_curve` keep their names (C2) with accurate docstrings; `get_nodes` added |
| P18 | Notebook renamed `6_bootstrapping_a_zero_curve`; `YieldCurve` name kept and explained in NB6 s5 (C2); bills-plus-bonds simplification stated from the RBA's own titles (NB6 s8, s11). No statement about market practice |
| P19 | Build stage 2: every notebook executed in place from a fresh kernel |
| P20 | NB2 s4 ("constant forward rate between nodes"; linear in `z*t`); NB5 s2(c) (4.62% against 4.60%); `z(t)` notation |
| P21 | NB6 s1 wording |
| P22 | The unsupported application lists are gone; duration is taught in NB7; the forward accumulation factor appears as the forward bill (NB2 ex 5) |

### Polish

| ID | Resolved by |
|---|---|
| X1 | Notebooks renamed to `N_snake_case.ipynb`. **Partly addressed**: module file names unchanged (C2) |
| X2 | `BankBill` added as the preferred name beside `Bank_bill` (alias `BankBill = Bank_bill`); notebooks and `repr` use `BankBill`; "Bond_Corporate" sentence gone. **Partly addressed** by design: the class statement keeps its original name (C2 and the compatibility rule in section 3) |
| X3 | `get_accumulation_factor` added beside `get_AtMat`; one term ("accumulation factor") in text; "AtMat" explained once (NB1 s6, NB5 s2). The `AtMats` attribute and `get_AtMat` stay (C2) |
| X4 | Fixed import lines (section 4.0) |
| X5, X6, X7 | Modules rewritten to the rules in section 3; the stage 0 builder runs `pycodestyle --max-line-length=100` to zero findings |
| X8 | Only the fixed imports, each used |
| X9 | All cells rewritten; consistent column names `maturity`, `amount`, `zero_rate`, `discount_factor` |
| X10 | Text rewritten; stage 2 includes a spelling pass |
| X11 | Australian spelling; "cash flow" as two words (section 4.0) |
| X12 | One level-1 title, numbered level-2 sections (template) |
| X13 | "Standard library" used only for `math`, `bisect`, `csv` |
| X14 | Money format rule in section 4.0 |
| X15 | `tabulate` dropped |
| X16 | `pyproject.toml` (section 3.5): real author, licence and URL, no unused dependencies, install checked; purpose documented in the README |
| X17 | `.gitignore`: the course core list plus `*.egg-info/` and `build/` (section 2.1) |
| X18 | Double quotes |
| X19 | README boilerplate removed |
| X20 | `class_reference.md` wording (section 4.8) |
| X21 | Object names fixed in section 5.1; leading zeros on decimals |
| X22 | Cells rewritten; f-strings only |

### The review's decisions

| Decision | Where implemented |
|---|---|
| 1 | Week summary; README |
| 2 | Sequence 1 to 7; `class_reference.md` |
| 3 | "Your turn" in every notebook |
| 4 | Section 2.3 |
| 5 | Sections 3.2, 3.3 (old names kept as the definitions, PEP 8 names added as aliases, preferred name stated); NB4 s7; NB5 s2; `class_reference.md` |
| 6 | Unnetted list; NB4 exercise 4 |
| 7, 8 | No action (C10). Selected ideas from `2025` are rebuilt, not restored as files: overriding (NB4 s2), constructor and `self` (NB3 s3 to s4), the forward bank bill tutorial (NB2 ex 5, NB5 ex 4) |
| 9 | Section 2.2; NB6 s8, exercises 3 to 5; NB7 |
| 10 | Section 3.6; NB7 s6 |
| 11 | Classes from zero (NB3), opening from the one recipe class of week 2. From week 2 only `assert`, `raise` and `np.isclose` are assumed, each with a pointer (A3, A24) |
| 12 | First pass, kept |
| 13 | First pass minimum fix; NB6 s10 and exercise 5 (both optional, as the decision's "extension exercise") |
| 14 | Option (b): NB1 s2, NB4 s2 and s8, NB6 s11; unconfirmed conventions absent (section 4.10) |

---

## 7. Assessment material

This repository holds **no assessed work**: the labs and the tutorial were moved to `FM_labs`, which is
out of scope (C2). Nothing assessed is changed, and every exercise added here is practice with a published
solution.

> **Owner to confirm**
>
> 1. **`FM_labs` must be run against the new modules before the rewrite is released.** Names are
>    preserved and the older call patterns found by the verification behave as before (section 3.8),
>    but the behaviours in the numbered list at the end of section 3.8 differ from `main`: constructors
>    price from the yield; cash flows are built automatically; a `ZeroCurve` always has a time-0 node
>    (so `get_zero_curve()` returns one more element for hand-built curves); a maturity beyond the last
>    node raises `ValueError`; `Bond(price=...)` solves for the yield; `Bond(coupon>=1)` raises. Lab
>    solutions that relied on the old wrap-around or on the old portfolio NPV will print different
>    (correct) numbers. `Bank_bill.__name__` is unchanged. The verification ran the lab notebooks in
>    this repository's history, not the current `FM_labs` (CROSS_CHECK O1).
> 2. **Overlap with labs I cannot see.** Git history shows a corporate bond lab, a yield curve hedge lab
>    and a forward bank bill tutorial. Three practice exercises here are close to those titles: NB7
>    exercise 2 (DV01 hedge ratio), NB2 exercise 5 and NB5 exercise 4 (forward bill). If any of those
>    labs is assessed, drop or change the matching exercise. I deliberately set no corporate bond
>    exercise.
> 3. **If the hedging lab uses DV01**, notebook 7 now defines it (parallel shift of continuously
>    compounded zero rates, central difference of one basis point). Check the lab uses the same
>    definition.
> 4. **Old lab solutions remain in this repository's git history** (review Decision 7). No action taken.
> 5. **Git tag `v1.0.0`** for other repositories to pin (section 3.5; CROSS_CHECK O8). Created by the
>    owner after merge; week 6 pins the merge commit until then.
> 6. **Register wording** (CROSS_CHECK A34, O12). Decision 5 can now record the direction: the old names
>    are the definitions and the PEP 8 names are aliases. Decision 14 should add "the bootstrap uses a
>    half-year grid; the difference between day-based and half-year bills is an exercise" (Q6).
> 7. **Workload** (CROSS_CHECK O11): about 8.25 hours of core work with the optional marking in
>    section 1. The minutes are estimates.
> 8. **Redistribution of the RBA data** and the attribution wording (CROSS_CHECK O6; Q11).
> 9. **The real RBA curve mixes bank and government paper** (CROSS_CHECK O14; Q7): kept and explained.

---

## 8. Build order and parallelism

**Rules for every stage.** No builder runs `git commit`, `git push`, `git tag`, `git stash`, `git reset`
or a checkout of another branch; files are edited in the working tree and the coordinator commits.
Each builder touches only the files its row names. No API key or other secret goes into any file.

**Stage 0 (one builder, first; everything else depends on it).**

0. Create the shared build environment: `python3 -m venv
   /tmp/claude-0/s/423323922360/scratchpad/work/build/FM_yield_curve/venv`, then install the new
   `requirements.txt` plus `jupyter`, `nbconvert`, `ipykernel` and `pytest` (and `pycodestyle` for step
   2). Later builders use it and do not install into it.

1. `rate_tools.py`, `instrument_classes.py`, `curve_classes_and_functions.py` to the API in section 3
   (start from the working tree; the prototype shows one way to meet the API).
2. `tests/` (section 3.6). `python3 -m pytest` passes; `pycodestyle --max-line-length=100` is clean.
3. `data/` (copy the three built CSVs; regenerate `zero_curve_2026-12-16.csv` with the final module and
   confirm it matches section 2.2 to 1e-7), `data/README.md`, `tools/build_data.py`.
4. `tools/make_class_diagram.py` and `images/class_diagram.png`.
5. `requirements.txt`, `pyproject.toml`, `.devcontainer/devcontainer.json`, `.gitignore`;
   `pip install /home/user/FM_yield_curve` checked in a separate clean virtual environment, the three
   modules imported from another directory, and the `build/` and `*.egg-info/` folders pip leaves in
   the repository removed. No git tag is created.
6. Re-run `tools/blueprint_numbers.py` and `tools/exercise_numbers.py` against the final modules (change
   the `sys.path` line) and confirm that every number in section 4 is reproduced. Any difference is
   reported to the coordinator before stage 1 starts, because seven builders will quote these numbers.
7. **As built (differs from the first plan):** the coordinator's instruction for stage 0 was to
   delete the old teaching notebooks and not to leave old content under the new names. So the
   three old root notebooks, `OVERVIEW_OF_CLASSES.ipynb` and the whole `time_value_of_money/`
   folder were removed with `git rm` (staged, not committed), and the seven numbered notebooks do
   not exist until their builders create them. Copies of every old notebook, of the first-pass
   modules and README, and of the three `2025`-branch notebooks are in
   `/tmp/claude-0/s/423323922360/scratchpad/work/build/FM_yield_curve/old/` for builders who want
   to read them. The "M+R from ..." entries in section 2.1 therefore describe where content
   comes from, not a file rename.

**Stage 1 (parallel, independent of one another given stage 0 and this document).**

| Builder | Deliverable | Needs from others |
|---|---|---|
| A | Notebook 1 | `rate_tools.py` |
| B | Notebook 2 | `rate_tools.py`, `exp_interp` |
| C | Notebook 3 | nothing but the `CashFlows` API (it defines its own classes) |
| D | Notebook 4 | `instrument_classes.py` |
| E | Notebook 5 | both class modules |
| F | Notebook 6 | both class modules, `data/` |
| G | Notebook 7 | both class modules, `data/zero_curve_2026-12-16.csv`, `tests/` |
| H | `class_reference.md`, `README.md`, `data/README.md` review | final module docstrings; times and titles from this document |

Notebooks do not import from each other and share only the names fixed in sections 4.0 and 5.1. Where a
notebook refers to another ("as in notebook 2, section 4"), use the section numbers in this document.
A builder who needs a number that is not in this document computes it with the stage 0 modules and
reports it; a builder who finds a number here that the modules do not reproduce stops and reports it.

**Stage 2 (one checker).** Execute all seven notebooks in place from a fresh kernel with the command in
section 4.0 (no `--allow-errors`, `record_timing=False`), in a clean environment made from
`requirements.txt` plus `jupyter nbconvert` and with the network off; confirm the only errors are in
cells tagged `raises-exception` and labelled as deliberate; run every collapsed solution; cross-check each quoted number against section 4; check links and
that `git status` is clean after a run except for `output/`; spelling pass; update `CONTENT_REVIEW.md`
with a status table. An independent finance check of notebooks 1, 2, 6 and 7 is worth a separate pass.

---

## 9. Open questions and risks

| # | Question or risk | Recommended default |
|---|---|---|
| Q1 | **Length.** About 10.5 hours with everything | **Settled by CROSS_CHECK Part 2:** core about 8.25 hours; exercises 4 and 5 of every notebook, NB6 s10, the NB6 s9 bond example and NB7 s4 are optional; nothing is deleted. Owner to accept (O11) |
| Q2 | **Direction of the alias.** | **Settled by the repository rule for this rewrite:** `class Bank_bill` stays and `BankBill = Bank_bill` is added (section 3.2). The first design ran the other way |
| Q3 | **`Bond` default `frequency=4`.** Unusual, but changing a default silently changes any lab that relies on it | **Settled (CROSS_CHECK default D12):** keep 4; every notebook passes `frequency`; said in NB4 s7. Change to 2 only together with `FM_labs` |
| Q4 | **Yield and price both given** are stored without a consistency check | **Settled (D12):** keep; the quote memory leaves such an object exactly as given. Revisit with `FM_labs` |
| Q5 | **Tag and install line.** | **Settled (A1, default D1):** `v1.0.0` in both weeks; the owner creates the tag after merge (O8); week 6 pins the merge commit until then. No builder creates a tag |
| Q6 | **Decision 14(b) against Decision 13.** Bills priced by days do not land on the half-year coupon grid (180 days is 0.4932 years), so the simple bootstrap rejects a 1-year semi-annual bond after day-based bills. The core bootstrap therefore uses 0.25 and 0.5-year bills; days are taught in NB1 and NB4, and NB6 exercises 4 and 5 show the effect and the cure | As designed. The alternative (make the general root-finding bootstrap the core method) contradicts Decision 13 |
| Q7 | **Real data shape.** The only current short-end series in RBA table F1 are bank bill rates (the OIS and Treasury Note columns stopped in 2022 and 2013), so a real-data curve mixes bank and government paper and has a step between 6 months and 2 years | Keep the real snapshot and explain the step from the RBA's own series titles (it is a good lesson). Fallback if the owner dislikes it: bootstrap government bonds only from an illustrative short end, labelled |
| Q8 | **Six of the eleven bootstrap inputs are interpolated by us**, and the RBA's own 2, 3 and 5-year yields are themselves interpolated | **Settled (default D13):** labelled in the CSV, `data/README.md` and NB6 s8 and s11 |
| Q9 | **SVB figures** were read through a summarising fetch tool; the held-to-maturity dollar figures are unconfirmed | Builder G opens the two Federal Reserve pages, checks each number, cites the URL; fact 9 stays out unless sourced |
| Q10 | **ASX guide** was confirmed by the review, not re-read by me; the AOFM page is still unread | State only the confirmed conventions (section 4.10) |
| Q11 | **RBA attribution.** I did not read the RBA's copyright and disclaimer notice | Owner or builder H checks the notice and adjusts the source line in `data/README.md` |
| Q12 | **What week 2 teaches** | **Settled (A3, A4, A24, default D5):** week 2 teaches `assert` (its notebook 1), `raise` (notebook 2), `np.isclose`, and shows one class as a recipe; this week recalls those in two lines each and teaches classes, `zip`, `enumerate`, `brentq` and `pytest`. `fig, ax` is week 4's (A5) |
| Q13 | **Course-wide items I guessed**: the devcontainer image line and the AI policy wording | **Settled (A9, A11, defaults D3 and D4):** the devcontainer in section 2.1 and the paragraph in section 4.9. The owner approves the paragraph (O9) |
| Q14 | **Week 6 and data files.** A pip-installed module does not carry `data/` | **Settled (A2, default D2):** week 6 commits a byte-for-byte copy of `zero_curve_2026-12-16.csv` (section 3.4) |
| Q15 | **IPython magics in NB7** (`!python3 -m pytest`, `%%writefile`) are new to students and write a file | **Settled (default D14):** kept, with one sentence each, writing only to gitignored `output/` |
| Q16 | **No CI.** A GitHub Actions job that installs requirements, runs pytest and executes the notebooks would keep this week from drifting again | Not in the file plan (not requested); recommended as a follow-up |
| Q17 | **The first-pass notebooks are superseded.** | **Settled (default D28):** rewrite on top of commit `1c65943` |
| Q18 | **Quote memory and the par default** (section 3.2) were added at amendment to meet the compatibility rule; they go further than the verifier's own suggestion for V2 and V3, which was to keep the first-pass behaviour and document it | As specified. Fallback if the stage 0 builder finds a case the rule cannot serve: keep the first-pass behaviour for that case, list it in section 3.8, and report it |
| Q19 | **Minutes for core and optional** are estimates split from the CROSS_CHECK total (about 135 minutes optional) | Use the table in section 1; the owner adjusts after the first teaching run |

---

## 10. Amendment log (CROSS_CHECK and repository rules)

Applied, with where each landed:

| Amendment | What changed here |
|---|---|
| A1, D1 | One tag name `v1.0.0`; owner creates it; merge commit until then; package described as three modules (sections 3.4, 3.5, 4.9, 7, Q5) |
| A2, D2 | Week 6 holds a byte copy of `zero_curve_2026-12-16.csv`; the file is committed as staged, with its SHA-256 and a test; the teaching curve is the only illustrative curve (sections 2.1, 2.2, 3.4, 3.6, 4.0) |
| A3, D5 | `assert` (NB1 s2) and `raise` (NB3 s6) become two-line reminders with pointers to week 2; the failing example stays (sections 4.0, 4.1, 4.3, 6, Q12) |
| A4, D7 | NB3 opens from `ReportPDF`; `ReportPDF(FPDF)` is a second example of inheritance and overriding in NB4 s1 (sections 1, 4.3, 4.4, 6) |
| A5 | Course plotting rule stated: `plt.` only in weeks 1 to 3 (section 4.0) |
| A7 | `present_value` renamed `present_value_flat_rate` (NB3 s10 and its assert); `rate_tools.discount_factor` keeps its name; live switch `USE_LIVE_DATA` (sections 2.1, 3.4, 4.3, 4.6, 5.1) |
| A9, D3 | The one devcontainer, verbatim (section 2.1) |
| A10, D4 | Requirements are the core block only (section 2.1) |
| A11 | README paragraph word for word with notebook 7; NB7 s7 in the four-part format, "write the test first" folded into the known-value part and "disclose" into the closing line; the per-notebook AI line dropped (sections 4.0, 4.7, 4.9) |
| A15, A18 | Day-count and symbol agreement recorded (section 5.1). No teaching change |
| A23 | NB4 s4 sentence now names week 4 as well (section 4.4) |
| A24 | `math.isclose` introduced as the counterpart of `np.isclose`; no type hints (sections 4.0, 4.1) |
| A25 | One test command, `python3 -m pytest`; configuration stays in `pyproject.toml` (sections 3.5, 4.9) |
| A26 | `tools/build_data.py` already at the common path; `tools/` said to be for maintainers (sections 2.1, 4.9) |
| A27 | `.gitignore` core list plus `*.egg-info/` and `build/` (section 2.1) |
| A28 | README order, "Where this fits", NB7 "Next" names FM_momentum, no owner notes in the README (sections 4.7, 4.9) |
| A29 | `data/README.md` in the course template (section 2.2) |
| A34 | Alias direction settled (see conflicts below); the two register wordings passed to the owner (section 7, item 6) |
| A35, D26 | Silicon Valley Bank facts: open the source, cite it, or leave the fact out (section 4.10) |
| A37 | NB3 exercise 1 uses 57.55 and 158.74, labelled illustrative (section 4.3) |
| A38 | `CODEOWNERS` stays at the root; noted for the owner (section 2.1) |
| A39 | Under 1 MB and at most 12 printed table rows (sections 2.1, 4.0, 4.4) |
| A40 | The two deliberate-error labels; plus the `raises-exception` tag required by the build rules (sections 4.0, 4.7) |
| A41 | "share" in prose (sections 4.0, 4.3) |
| Part 2 | Optional marking and two time columns (sections 1, 4.0 to 4.7, 4.9, Q1) |
| D9, D12, D13, D14, D28 | Snapshot refresh once a year with week 6; `frequency=4` and both-given kept; interpolated inputs labelled; magics kept; rewrite on `1c65943` (sections 2.2, 4.4, 4.7, 9) |
| Build rules | No `--allow-errors`; `record_timing=False`; `USE_LIVE_DATA` guard; shared venv; no tags or commits; redistribution line in `data/README.md` (sections 2.2, 4.0, 4.6, 8) |
| Repository rules | Compatibility and subclass-safety rules; aliases the right way round; quote memory; `exp_interp` and `npv` older calls restored; V1 to V15 settled; packaging fixed and checked (sections 3, 3.2, 3.3, 3.5, 3.6, 3.8) |

No change needed here (the amendment names this week only to say it already agrees, or concerns other
weeks): A6, A8, A12, A13, A14, A16, A17, A19, A20, A21, A22, A30, A31, A32, A33, A36; defaults D6, D8,
D10, D11 and D15 to D25, D27.

Conflicts and departures:

1. **Alias direction.** The first design, and CROSS_CHECK A34's description of it, had `class BankBill`
   with `Bank_bill` as the alias. The repository rule (PEP 8 names are added beside old names by
   alias) and the wording of Decision 5 run the other way. The repository rule wins: section 3.2.
2. **`--allow-errors`.** The first design executed notebooks with `--allow-errors`. The build rules
   forbid it except through `raises-exception` tags on labelled cells. The build rules win.
3. **README order (A28).** The common order is kept; this week's two extra sections (modules and
   tests; installing from another repository) are inserted after "Data" because no common slot holds
   them.
4. **Cash rate target.** The first design quoted 4.85% in notebook 6. It is not in a committed file,
   so under the rule that prose numbers come from the notebook's own output or committed data it is
   left out.
5. **Decision 14(b) and Decision 13** (Q6) and **C15 thread 3 "writing the test first"** against the
   four-part template of A11: unchanged in substance. The half-year grid stays as designed; "write
   the test first" is kept inside the known-value part of NB7 s7.

---

## 11. Stage 0 build record (added by the stage 0 builder, 23 December 2026)

What exists in `/home/user/FM_yield_curve` after stage 0, and what was run. Notebook builders can
rely on everything in sections 3 to 5; this section lists only what goes beyond them.

**Built.** `rate_tools.py`, `instrument_classes.py`, `curve_classes_and_functions.py`;
`tests/test_rate_tools.py`, `tests/test_instruments.py`, `tests/test_curves.py`,
`tests/test_data.py` (114 tests, every name in section 3.6 present); the three files in `data/`
and `data/README.md`; `tools/build_data.py`, `tools/make_class_diagram.py`;
`images/class_diagram.png`; `requirements.txt`, `pyproject.toml`, `.devcontainer/devcontainer.json`,
`.gitignore`; `README.md`; `class_reference.md`; `REWRITE_BLUEPRINT.md` (a copy of this document).
`CONTENT_REVIEW.md` is untouched (its status table is stage 2 work).

**Ran, with results.**

- `python3 -m pytest` in the shared build environment (Python 3.13.18, numpy 2.5.5, pandas 3.1.2,
  matplotlib 3.11.2, scipy 1.18.1, pytest 9.2.0): 114 passed. Also 114 passed in a second, throwaway
  environment made from `requirements.txt` alone.
- `pycodestyle --max-line-length=100` and `pyflakes` on the three modules, `tests/` and `tools/`:
  no findings.
- `tools/blueprint_numbers.py` and `tools/exercise_numbers.py` against the final modules:
  `exercise_numbers` output is identical to the prototype's, character for character;
  `blueprint_numbers` differs only in the sixteenth significant digit of one total and in `100`
  printing where the prototype printed `100.0`. Every number in section 4 is reproduced. (The
  script's one call to the prototype-only `net_cash_flows()` was replaced by an inline sum; that
  method is not part of the API and is not in the module.)
- The zero curve regenerated with the final module is byte-identical to
  `data/zero_curve_2026-12-16.csv` (SHA-256 unchanged).
- `tools/build_data.py --offline <the saved RBA tables>` and `tools/build_data.py` (live download,
  23 December 2026) each reproduced all three data files byte for byte.
- `pip install /home/user/FM_yield_curve` into a clean environment: installed `fm-yield-curve
  1.0.0`; the three modules imported from another directory; `build/` and `*.egg-info/` removed
  from the repository afterwards.
- The eight lab, solution and tutorial notebooks that the verification recovered from git history
  were executed against the final modules: no errors. The corporate bond lab solution gives the
  same output as it did on the verifier's corrected first pass; the others differ from the
  first-pass run only in a last float digit, a `-0.00`, and objects now printing through
  `__repr__`. The current `FM_labs` repository was not available and was not run.

**Where the built code goes beyond the text of section 3** (all are additions; no specified
behaviour was dropped):

1. *Extra input checks, each a `ValueError` naming the value.* `Bank_bill.set_face_value`,
   `set_maturity` and `set_days` reject a value that is not positive, as the constructor does;
   `Bond.set_face_value` likewise. `Bank_bill(price=p)` with only a price rejects `p <= 0`
   (the yield formula divides by it). `set_ytm` on a bill or bond rejects a yield so negative that
   `1 + ytm * maturity` or `1 + ytm / frequency` is not positive. `Bond.set_ytm` and
   `Bond.set_price` raise the "whole number of coupon periods" error if the bond is in the
   half-changed state. In `rate_tools`, `to_continuous`, `from_continuous` and `convert_frequency`
   apply the same positive-whole-number check on `frequency` as `effective_annual_rate`,
   `to_continuous` rejects `1 + rate / frequency <= 0`, and `forward_rate` rejects a discount
   factor that is not positive. `Bond(price=p)` with `p <= 0` follows the "no yield gives that
   price" rule: it does not raise, and `ytm` is `None`.
2. *`__repr__` details.* An empty curve prints `ZeroCurve(0 nodes)`; the last maturity is printed
   with `:g`, so 5.0 prints as `5`. `Bond.__repr__` uses `type(self).__name__`, so a subclass
   prints its own name. Counts are not made singular (`CashFlows(1 cash flows)`,
   `Portfolio(1 bank bills, 1 bonds)`).
3. *`exp_interp`* accepts an array `x` of any shape and returns an array of that shape.
4. *`npv` and `pv`* raise `TypeError` for an object that has neither `get_cash_flows()` nor the
   two older methods.
5. *`YieldCurve.bootstrap`* keeps a guard for an instrument with no future cash flows (reachable
   through a bond left in the half-changed state): `ValueError` "... has no future cash flows, so
   it cannot be bootstrapped". Section 3.3 said this error was removed; only its old wording
   (which told the reader to call `set_cash_flows()`) is gone.
6. *Private helper names.* `ZeroCurve._reset()`, `_add_node(...)`, `_add_zero_rate_node(...)`,
   `_add_discount_factor_node(...)`; `Bond._periods_are_whole()`, `_future_cash_flows()`,
   `_ytm_from_price_or_none(...)`, `_check_coupon(...)`; module function `_cash_flow_pairs(...)`.
   `bootstrap()` resets the curve with `self._reset()`, not `ZeroCurve.__init__(self)`.
   The base classes read `_quote` and `_written` with a default, so a subclass that never called
   the parent constructor is treated as "as given" instead of failing.
7. *`tools/build_data.py`* writes the zero curve file as well, and takes `--output`.
8. *The class diagram* labels the bank bill box `BankBill` with `(class Bank_bill)` under it.
9. *Tests.* 72 tests were added to the first pass's 42, which is more than section 3.6 lists:
   the extra ones pin the numbers of sections 4.1 to 4.7 that the modules produce (bill and bond
   prices, the teaching curve, the notebook 4 and 5 portfolios, the hand bootstrap, DV01 and
   duration on the RBA curve) and the subclass-safety rule for `Bank_bill`, `Portfolio` and the
   curve classes as well as `Bond`.

**One number for the notebook 7 builder (and week 6) to know.** `zero_curve_from_csv` rebuilds
each node from the `zero_rate` column, which the file holds to 8 decimals, so a curve loaded from
the file differs from the curve bootstrapped in notebook 6 by up to 2e-8 in a discount factor.
Checked at stage 0: every notebook 7 number in section 4.7 (PVs, the +1% and +2% values, DV01s,
durations, the section 4 table, exercises 1 to 3) is the same on both curves at the precision
shown. The one visible difference is the 5-year discount factor printed to six decimals:
**0.807130 on the loaded curve, 0.807129 on the bootstrapped curve and in the file's own
`discount_factor` column** (0.80712948). A notebook that prints the loaded curve's nodes to six
decimals will show 0.807130; print what the code gives and do not "correct" it to the notebook 6
table.

**For the owner (adds to section 7).** Q11 is now a concrete question: the RBA notice says
material with a third-party source may not be reproduced without that party's consent, and table
F1 names ASX as the source of the three bank bill rates in `data/rba_yields_2026-12-16.csv` (two
of which are also in `bootstrap_inputs_2026-12-16.csv`). The four government bond yields have
"RBA" as their source. `data/README.md` says this and leaves the decision to the owner.

**A slip to record.** While re-running `tools/blueprint_numbers.py` with the prototype, the script
rewrote the staged `work/yc_blueprint/data/zero_curve_2026-12-16.csv` in place (it writes that file
as a side effect). The rewritten file has the same SHA-256 as before, so nothing changed.
