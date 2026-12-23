# Blueprint: FM_yield_curve (week 3)

Design document for the rewrite of `/home/user/FM_yield_curve`. Written 23 December 2026 on top of the
**first-pass fixes**, which were uncommitted in the working tree when I read them and were committed by
another session as `1c65943` while this document was being written. I re-read the committed
`instrument_classes.py` (one change since my first reading: `Bond._reprice` no longer calls
`self.set_ytm`); "working tree" and "first pass" below mean that commit. Nothing in any repository was
edited to produce this document.

Builder resources (all under `/tmp/claude-0/s/423323922360/scratchpad/work/yc_blueprint/`):

| Path | What it is |
|---|---|
| `rba/f1-data.csv`, `rba/f2-data.csv` (also `f1.1`, `f2.1`) | RBA statistical tables as downloaded on 23 December 2026 (untrusted raw downloads: read with `python3 -I`) |
| `data/rba_yields_2026-12-16.csv`, `data/bootstrap_inputs_2026-12-16.csv`, `data/zero_curve_2026-12-16.csv` | The three data files to commit, already built |
| `tools/build_data.py` | Script that builds the first two data files from the RBA tables (ran here with `--offline rba`) |
| `tools/make_class_diagram.py`, `images/class_diagram.png` | Script and its output: the corrected class diagram, Matplotlib only |
| `proto/instrument_classes.py`, `proto/curve_classes_and_functions.py` | A working **prototype** of the module API in section 3. It is a reference for behaviour and numbers, not the final text: it has no docstrings and is not written to the code-style standard. The existing 42 tests pass against it except the one named in section 3.6 |
| `tools/blueprint_numbers.py`, `tools/exercise_numbers.py` | The scripts that produced every number in this document (ran here) |

Conventions in this document: "Ran" means I executed it here; numbers are quoted to the precision a
notebook should print. Decision numbers (C1 to C18, and 1 to 14 for this repository) are those in
`/home/user/FM_intro/COURSE_DECISIONS.md`.

---

## 1. Week summary

Week 3 has two aims and says so: **object-oriented programming is the method and a bootstrapped zero curve
is the product** (Decision 1). Students arrive with week 1 Python (functions, modules, pandas and pyplot
basics, a bond PV function) and week 2 pandas practice. They have never seen `class`. The week first
teaches the interest-rate arithmetic the curve needs, using functions only (notebooks 1 and 2); then
teaches classes from zero in two sittings, building cash flows, bank bills and bonds (notebooks 3 and 4);
then builds a zero curve class and values instruments on it (notebook 5); bootstraps a curve from bill and
bond yields, first by hand and then from Reserve Bank of Australia data (notebook 6); and finally uses the
curve for risk (DV01 and duration by bumping the curve, with Silicon Valley Bank as the episode) and turns
the week's `assert` checks into `pytest` tests (notebook 7).

**Total student time: about 10.5 hours** (seven notebooks: 75 + 75 + 90 + 110 + 90 + 100 + 90 minutes),
of which about 1 hour is marked optional (the general bootstrap in notebook 6 and the harder exercise in
each notebook). The reference page and README are not counted.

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
| `README.md` | R | To the week 1 standard: what the week is, who it is for, prerequisites, Codespace start, contents with times, how other repositories install the modules, AI policy (C5), glossary additions, where the labs live. Section 4.9 |
| `1_rates_and_compounding.ipynb` | M+R from `time_value_of_money/1_intro_to_compound_frequency.ipynb` | Simple interest and bank bills (days, actual/365), compounding frequency, EAR, continuous compounding, conversions, discount and accumulation factors. Functions only |
| `2_zero_rates_forwards_and_interpolation.ipynb` | M+R from `time_value_of_money/2_time_weighted_averages.ipynb`; absorbs `3_exponential_interpolation` and `4_discount_vs_atmat` | Zero rates, forward rates, log-linear interpolation, first plots of a curve. Functions only |
| `3_classes_and_objects.ipynb` | M+R from `0_OOP_intro_financial_instruments.ipynb` (first half) | Classes from zero: `class`, `__init__`, `self`, methods, `__repr__`, `raise`; builds `CashFlows` |
| `4_inheritance_bills_and_bonds.ipynb` | N (second half of old notebook 0) | Inheritance, overriding, `BankBill`, `Bond`, yield from price with `brentq`, polymorphism, `Portfolio`, hand-over to the module |
| `5_the_zero_curve_class.ipynb` | M+R from `1_adding_a_zero_curve.ipynb` | `ZeroCurve`: nodes, rules, plotting, PV and NPV of flows, instruments and portfolios |
| `6_bootstrapping_a_zero_curve.ipynb` | M+R from `2_curve_enhancement_bootstrap.ipynb` | Bootstrap by hand, `YieldCurve`, RBA data, par/zero/forward, simplifications, general bootstrap as an extension |
| `7_duration_dv01_and_testing.ipynb` | N | Bumping the curve, DV01, duration, Silicon Valley Bank, `assert` to `pytest`, "Using AI well" |
| `class_reference.md` | N (replaces `OVERVIEW_OF_CLASSES.ipynb`) | Reference page: class diagram image, one table per class, old and new names, conventions. Markdown so GitHub renders it and nothing needs to run |
| `OVERVIEW_OF_CLASSES.ipynb` | D | Replaced by `class_reference.md` (Decision 2, 4) |
| `time_value_of_money/3_exponential_interpolation.ipynb`, `time_value_of_money/4_discount_vs_atmat.ipynb`, folder `time_value_of_money/` | D | Content merged into notebooks 1 and 2 |
| `instrument_classes.py` | R | `CashFlows`, `BankBill` (alias `Bank_bill`), `Bond`, `Portfolio`. API in section 3.2 |
| `curve_classes_and_functions.py` | R | `exp_interp`, `ZeroCurve`, `YieldCurve`, `dv01`, `curve_duration`, `zero_curve_from_csv`. API in section 3.3 |
| `rate_tools.py` | N | The small functions written in notebooks 1 and 2 (bill price, conversions, discount factor, forward rate). API in section 3.1 |
| `tests/test_instruments.py`, `tests/test_curves.py` | R (extend) | Existing 42 tests kept; one changed; new tests for the new API. Section 3.6 |
| `tests/test_rate_tools.py`, `tests/test_data.py` | N | Tests for `rate_tools.py`; a test that bootstrapping `data/bootstrap_inputs_2026-12-16.csv` reproduces `data/zero_curve_2026-12-16.csv` |
| `data/rba_yields_2026-12-16.csv` | N | Seven published yields on 16 December 2026 (three bank bill rates, four government bond yields). Section 2.2 |
| `data/bootstrap_inputs_2026-12-16.csv` | N | Two bills and nine par bonds on a half-year grid, derived from the snapshot. Section 2.2 |
| `data/zero_curve_2026-12-16.csv` | N | The bootstrapped zero curve (11 nodes). Read by notebook 7 and available to week 6 |
| `data/README.md` | N | Source, date retrieved, series identifiers, how each file is built, what is interpolated |
| `tools/build_data.py` | N | Rebuilds the first two data files from the RBA tables; `--offline DIR` reads saved copies |
| `tools/make_class_diagram.py` | N | Draws `images/class_diagram.png` with Matplotlib (no Graphviz) |
| `images/class_diagram.png` | N | Committed, corrected class diagram |
| `requirements.txt` | R | `ipykernel`, `numpy>=2.0`, `pandas>=2.2`, `matplotlib>=3.8`, `scipy>=1.11`, `pytest>=8`. No `graphviz`, no `tabulate`, no `math`. Comment line with versions last tested |
| `pyproject.toml` | R | Real metadata; three modules; dependency `scipy` only. Section 3.5 |
| `.devcontainer/devcontainer.json` | N | Course-standard devcontainer: `"postCreateCommand": "pip install -r requirements.txt"`, Python and Jupyter extensions. Use the same image line as the other weeks (coordinator to supply; default `mcr.microsoft.com/devcontainers/python:3.13`) |
| `.gitignore` | R | Working-tree version, minus the `class_diagram.png` line (nothing writes it any more); keeps `output/`, `.env`, `*.egg-info/`, `.pytest_cache/` |
| `output/` | not committed | Notebook 7 writes practice test files here; gitignored |
| `CONTENT_REVIEW.md` | K, then updated | The implementation pass adds a status table (as week 1 did) |
| `LICENSE`, `CODEOWNERS` | K | Unchanged |

Nothing writes to the repository root when a notebook runs. No notebook needs the network: the one live
download (notebook 6, section 6) is shown inside a function that is not called by default.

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

Context value, quoted once in notebook 6: Cash Rate Target `FIRMMCRTD` = 4.85 on the same date.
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
continuously compounded). The stage 0 builder regenerates it with the final module and
`tests/test_data.py` asserts agreement to 1e-7.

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

`data/README.md` records: the two URLs, the retrieval date (23 December 2026), the snapshot date, the
series identifiers, the statement that seven numbers are published and six are interpolated, and the
commands `python3 tools/build_data.py` (live) and `python3 tools/build_data.py --offline <folder>`.
It carries the line "Source: Reserve Bank of Australia, Statistical Tables F1 and F2". (Owner to confirm
any attribution wording the RBA's copyright notice requires; I did not read that notice.)

### 2.3 The class diagram

`images/class_diagram.png` is produced by `python3 tools/make_class_diagram.py` (Matplotlib patches and
arrows, 150 dpi, about 95 KB; prototype output inspected here). It corrects E21: inheritance arrows are
solid and point from child to parent (`BankBill`, `Bond`, `Portfolio` to `CashFlows`; `YieldCurve` to
`ZeroCurve`); three dashed "uses" arrows are labelled "contains (has a list of)" (`Portfolio` to
`BankBill` and `Bond`), "is built from" (`YieldCurve` to `Portfolio`) and "values (npv, pv)" (`ZeroCurve`
to `CashFlows`); the two module names sit above the two groups. The image is committed and embedded in
`class_reference.md`, the README and the recap of notebook 6 with
`![Class diagram](images/class_diagram.png)`. No notebook draws it.

---

## 3. Shared module API

Three modules sit in the repository root. All three are importable from a notebook in the same folder and
installable from another repository through `pyproject.toml`.

General rules for all module code: module, class and public-method docstrings in the week 1 style
(one-line summary, then parameters with units); double quotes; no `lambda`, no decorators, no type hints,
no f-string tricks beyond week 1; private helpers start with one underscore; no printing; no plotting
(Matplotlib is not a dependency of the modules). Errors on bad input are `ValueError` with a message that
names the offending value, except `TypeError` where stated.

**Subclass safety (binding on the stage 0 builder).** Labs write subclasses of these classes (git history
shows a corporate bond lab and a forward bank bill tutorial), and a subclass may override `set_ytm`,
`set_price` or `set_cash_flows`, possibly with a different signature or using attributes it sets only
after `super().__init__()` returns. So **no constructor and no setter in the base classes may call an
overridable public method on `self`.** Internally they call private helpers only: `_price_from_ytm(ytm)`
for pricing and a private `_build_cash_flows()` for the cash flow list; the public `set_ytm`, `set_price`
and `set_cash_flows()` are thin wrappers around those helpers. Wherever this document says a constructor
or setter "calls `set_cash_flows()`" or "reprices", read "calls the private helper". The first-pass
commit (`1c65943`, made while this blueprint was being written) already applies this rule in
`Bond._reprice`; the rewrite applies it everywhere, including `BankBill.set_face_value` and
`set_maturity`, which still call `self.set_ytm` there. The prototype does **not** follow this rule and
must not be copied on this point. Add a test: a subclass of `Bond` whose `set_ytm(self, ytm, spread)` and
`set_cash_flows` need an attribute set after `super().__init__()` can still be constructed and have its
maturity changed.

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

Class statement names: `CashFlows`, **`BankBill`**, `Bond`, `Portfolio`. Immediately after the `BankBill`
class the module has

```python
# The class was first written as Bank_bill. Older code and the labs use that
# name, so it is kept: both names refer to the same class.
Bank_bill = BankBill
```

so `from instrument_classes import Bank_bill` and `inst.Bank_bill(...)` keep working. I chose the PEP 8
name for the `class` statement (so `repr`, `type(x).__name__` and tracebacks show `BankBill`) and the old
name as the alias. The brief's example runs the other way (`BankBill = Bank_bill`); the only observable
difference is `Bank_bill.__name__`, which becomes `"BankBill"`. If the owner knows of lab code that
tests the class name as a string, swap the direction (open question Q2).

**`CashFlows`** (taught NB3 s9)

| Member | Signature and behaviour |
|---|---|
| attributes | `maturities` (list of float, years), `amounts` (list of float). Public, as now |
| `__init__(self)` | two empty lists |
| `__repr__(self)` | `"CashFlows(3 cash flows)"` |
| `add_cash_flow(self, maturity, amount)` | appends; `ValueError` if `maturity < 0` (new check) |
| `get_cash_flow(self, maturity)` | amount at the first matching maturity, or `None` (unchanged; docstring says exact match and first match only) |
| `get_maturities(self)`, `get_amounts(self)` | copies of the lists (unchanged) |
| `get_cash_flows(self)` | list of `(maturity, amount)` tuples in insertion order (unchanged) |
| `clear_cash_flows(self)` | empties both lists (first-pass addition, kept) |
| `set_cash_flows(self)` | **new on the base class**: does nothing and returns `None` ("a plain list has nothing to rebuild; child classes override this"). Gives notebook 4 a real example of overriding (G5) and lets any `CashFlows` be passed where instruments are |

**`BankBill(CashFlows)`**, alias `Bank_bill` (taught NB4 s1 to s2)

`__init__(self, face_value=100, maturity=0.25, ytm=None, price=None, days=None)`

- `days` is new and last, so every existing positional call is unchanged. If `days` is given,
  `maturity = days / 365` and `self.days = days`; otherwise `self.days = None`.
- `ValueError` if `face_value <= 0` or the resulting `maturity <= 0`.
- Yield and price (first-pass behaviour, kept): `ytm` only: price calculated; `price` only: yield
  calculated; neither: `ytm = 0.0`; both: stored as given, not checked.
- **New:** the constructor ends by calling `self.set_cash_flows()`, and so does every setter, so the cash
  flow list always matches the bill (see section 3.7, change 1).

| Method | Behaviour |
|---|---|
| `__repr__` | `BankBill(face_value=100, maturity=0.2466, ytm=4.9400%, price=98.7966)` (maturity `.4f`, ytm `.4%`, price `.4f`) |
| `set_ytm(ytm)` | simple yield to price: `face_value / (1 + ytm * maturity)`; rebuilds cash flows |
| `set_price(price)` | price to simple yield; `ValueError` if `price <= 0`; rebuilds cash flows |
| `set_face_value(face_value)`, `set_maturity(maturity)` | reprice at the current yield (first pass); `set_maturity` sets `days = None` |
| `set_days(days)` | new: `maturity = days / 365`, reprice |
| `get_price()`, `get_face_value()`, `get_maturity()`, `get_ytm()` | kept unchanged; docstring: "kept for older code; in new code read the attribute" |
| `set_cash_flows()` | overrides the base method: clears, then `(0, -price)` and `(maturity, face_value)` |

**`Bond(CashFlows)`** (taught NB4 s3 to s4)

`__init__(self, face_value=100, maturity=3, coupon=0, frequency=4, ytm=None, price=None)`: signature
and defaults unchanged, including `frequency=4` (see Q3).

- `coupon` is the annual coupon **rate** as a decimal; **new:** `ValueError` if `coupon >= 1` or
  `coupon < 0`, with the message "coupon is a rate written as a decimal (0.05 for 5%), not a dollar
  amount" (cross-course C10: week 1's `bond_valuation` takes a dollar coupon).
- `ValueError` if `face_value <= 0`, or `frequency` is not a positive whole number, or
  `maturity * frequency` is not a whole number of periods (first pass).
- `ytm` only: price calculated. Neither: `ytm = 0.0`. Both: stored as given. **Changed:** `price` only now
  **solves for the yield** with `brentq` (the first pass leaves `ytm = None`).
- Ends with `set_cash_flows()`.

| Method | Behaviour |
|---|---|
| `__repr__` | `Bond(face_value=100, maturity=3, coupon=4.5000%, frequency=2, ytm=4.5000%, price=100.0000)`; shows `ytm=None` or `price=None` when unknown |
| `coupon_payment()` | new: `face_value * coupon / frequency` |
| `set_ytm(ytm)` | price as the **sum of each future cash flow discounted at `ytm / frequency` per period** (a loop over the cash flows, which works at zero and negative yields with no special case and is what notebook 4 teaches); rebuilds cash flows |
| `set_price(price)` | **new** (E16): finds `ytm` with `scipy.optimize.brentq` on `price_at(y) - price` over the bracket `[-0.9, 10.0]`, `xtol=1e-12`; stores `price` exactly as given; `ValueError` if `price <= 0` or no yield in the bracket gives that price; rebuilds cash flows |
| `set_face_value`, `set_maturity`, `set_coupon`, `set_frequency` | reprice at the current yield. **Changed:** if `maturity * frequency` is not whole after the change, set `price = None` and clear the cash flows (the first pass silently keeps the old price; see 3.7, change 3) |
| `get_price`, `get_face_value`, `get_maturity`, `get_coupon_rate`, `get_frequency`, `get_ytm` | kept unchanged |
| `set_cash_flows()` | clears; `(0, -price)`; coupons at `i / frequency` for `i = 1 .. n - 1`; `(maturity, face_value + coupon_payment)`. `ValueError` if the price is unknown |

**`Portfolio(CashFlows)`** (taught NB4 s6)

| Member | Behaviour |
|---|---|
| attributes | `bonds`, `bank_bills` (lists; kept) |
| `__repr__` | `Portfolio(2 bank bills, 2 bonds)` |
| `add_bond(bond)`, `add_bank_bill(bank_bill)` | append (kept), return `None`, then call `self.set_cash_flows()` (new: the portfolio's list is always current when instruments are added) |
| `add_instrument(instrument)` | new: routes with `isinstance` to `add_bank_bill` or `add_bond`; `TypeError` for anything else |
| `get_bonds()`, `get_bank_bills()` | kept |
| `get_instruments()` | new: one list, bank bills then bonds, in the order added |
| `total_value()` | new in the module (it existed only in the old notebook class, S5): sum of `price` over all instruments |
| `set_cash_flows()` | clears; copies every `(maturity, amount)` of every bond, then every bank bill (unnetted, Decision 6). Still public: call it again if an instrument is changed after it was added (documented) |

Netting by date is **not** in the module: it is exercise 4 of notebook 4 (Decision 6).

### 3.3 `curve_classes_and_functions.py`

**`exp_interp(xs, ys, x)`** (taught NB2 s4): name, argument order and behaviour as in the working tree:
log-linear interpolation; `ValueError` if fewer than two points, lengths differ, `xs` not strictly
increasing, any `y <= 0`, or `x` outside `[xs[0], xs[-1]]`; returns a Python `float`. **Change:**
implement with `bisect` and `math` instead of NumPy (identical results; removes `np.searchsorted`, which
is taught nowhere, and removes NumPy from the module's imports).

**`ZeroCurve`** (taught NB5)

| Member | Signature and behaviour |
|---|---|
| attributes | `maturities`, `zero_rates`, `AtMats`, `discount_factors`: four parallel lists, sorted by maturity, always starting with the time-0 node `(0, first node's rate, 1.0, 1.0)`. Names kept, including `AtMats` |
| `__init__(self)` | time-0 node only |
| `__repr__` | `ZeroCurve(5 nodes, last at 5 years)`; uses `type(self).__name__` so a `YieldCurve` prints as `YieldCurve(...)` |
| `add_zero_rate(maturity, zero_rate)` | continuous zero rate; any order; same maturity replaces; `maturity == 0` accepted and ignored only for a discount factor of 1 (first pass); `ValueError` if `maturity < 0` |
| `add_discount_factor(maturity, discount_factor)` | `ValueError` if `discount_factor <= 0`, or `maturity == 0` with a factor other than 1 |
| `get_discount_factor(maturity)` | **the method week 6 relies on.** Float. Exact node value at a node; log-linear between nodes (flat zero rate from 0 to the first node); `1.0` at 0; `ValueError` if `maturity < 0` or beyond the last node, with the message "maturity 6 is outside the curve, which runs from 0 to 5 years. Add a node at or beyond 6 first." |
| `get_accumulation_factor(maturity)` | new PEP 8 name; `1 / discount factor`, same rules |
| `get_AtMat(maturity)` | kept; returns `self.get_accumulation_factor(maturity)` |
| `get_zero_rate(maturity)` | continuous zero rate; at 0 returns the first node's rate; `ValueError` on an empty curve or outside the range |
| `get_forward_rate(start, end)` | **new** (G8): `log(DF(start) / DF(end)) / (end - start)`; `ValueError` if `end <= start` or either date is outside the curve |
| `get_zero_curve()` | kept: `(maturities, discount_factors)` including the time-0 node |
| `get_nodes()` | new: list of `(maturity, zero_rate, discount_factor)` tuples **excluding** the time-0 node; what the notebooks use to build tables |
| `npv(cash_flows)` | kept: sum over every `(maturity, amount)` pair of `amount * DF(maturity)`, time-0 flows included |
| `pv(cash_flows)` | **new** (E20): the same sum over flows with `maturity > 0` only, so for an instrument it is the value of what the buyer receives. `npv(instrument) == pv(instrument) - instrument.price` |
| `shifted(shift)` | **new**: returns a new plain `ZeroCurve` with the same node maturities and every zero rate increased by `shift` (a parallel shift; `shift` may be negative). The original is not changed |

**Module functions** (taught NB7)

| Function | Behaviour |
|---|---|
| `dv01(curve, cash_flows)` | `(curve.shifted(-0.0001).pv(cash_flows) - curve.shifted(0.0001).pv(cash_flows)) / 2`: the fall in PV, in currency, for a one basis point parallel rise in zero rates. Positive for a long bond |
| `curve_duration(curve, cash_flows)` | `dv01 / 0.0001 / curve.pv(cash_flows)`, in years. For a single future cash flow it equals its maturity. `ValueError` if the PV is zero |
| `zero_curve_from_csv(path)` | reads a CSV with columns `maturity_years` and `zero_rate` (other columns ignored) using the `csv` module and returns a `ZeroCurve`. `ValueError` if a column is missing. Used by notebook 7 and by week 6 |

**`YieldCurve(ZeroCurve)`** (taught NB6): name kept (see section 5 for how the name is explained).
`__init__`, `set_constituent_portfolio(portfolio)` and `bootstrap()` exactly as in the working tree:
sorts by maturity, empties the curve first, bill discount factor `price / face_value`, bond discount
factor `(price - PV of earlier flows) / final flow`; `ValueError` when no portfolio is set, when two
instruments share a maturity, when an instrument has a maturity `<= 0`, and when a bond has a cash flow
beyond the last node ("cannot bootstrap the bond maturing at 2.5 years: its cash flow at 2.0 years is
beyond the last curve node (1.5 years). Add an instrument that matures at 2.0 years."). The "bond has no
cash flows" error can no longer occur and is removed.

### 3.4 What week 6 (FM_options) can rely on

Guaranteed stable from tag `v1.0.0` on:

1. `from curve_classes_and_functions import ZeroCurve, zero_curve_from_csv`.
2. `ZeroCurve().add_zero_rate(maturity_years, continuous_rate)` in any order.
3. `curve.get_discount_factor(T)` returns a float for `0 <= T <= last node`, is exactly `1.0` at `T = 0`,
   and raises `ValueError` beyond the last node (it never extrapolates silently).
4. `curve.get_zero_rate(T)` returns the continuously compounded zero rate, which is the `r` in
   `black_scholes_call(S, K, T, r, sigma)` for expiry `T`.
5. `data/zero_curve_2026-12-16.csv` has columns `maturity_years, zero_rate, discount_factor` and runs to
   5 years. Week 6 should commit its own copy in its `data/` folder and load it with
   `zero_curve_from_csv`, so that it does not depend on files inside an installed package.
6. The modules import only `math`, `bisect`, `csv` and `scipy.optimize`.

### 3.5 Packaging: `pyproject.toml`

```toml
# Lets other course repositories install the three modules in this repository with pip:
#   pip install "fm-yield-curve @ git+https://github.com/howesrichard/FM_yield_curve@v1.0.0"
[build-system]
requires = ["setuptools>=61.0"]
build-backend = "setuptools.build_meta"

[project]
name = "fm-yield-curve"
version = "1.0.0"
description = "Teaching classes for bank bills, bonds, zero curves and a zero curve bootstrap (Financial Modelling course, week 3)"
readme = "README.md"
requires-python = ">=3.10"
license = {text = "MIT"}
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
(no module imports them); `scipy` added; licence, URL and author filled from `LICENSE`, the git remote
and `CODEOWNERS`; version 1.0.0. Creating the git tag `v1.0.0` after the rewrite is merged is an owner
action (Q5). The README documents the install line; week 6 puts it in its `requirements.txt`.
The stage 0 builder must run `pip install .` in a clean virtual environment and import the three modules
from outside the repository folder.

### 3.6 Tests

Keep both existing files and all 42 tests. One test changes:
`test_bootstrap_without_a_portfolio_or_cash_flows_gives_clear_errors` loses its second half (a bond whose
`set_cash_flows()` was never called), because cash flows are now always built; rename it
`test_bootstrap_without_a_portfolio_gives_a_clear_error`. Tests keep using the name `Bank_bill` in
`tests/test_curves.py` (so the alias is exercised) and use `BankBill` in new tests.

New tests (names fixed so notebook 7 can point at them):

| File | Test | Checks |
|---|---|---|
| `test_instruments.py` | `test_old_and_new_class_names_are_the_same_class` | `Bank_bill is BankBill` |
| | `test_bill_priced_by_days_matches_the_asx_example` | `BankBill(face_value=1_000_000, days=90, ytm=0.05).price` rounds to 987821.38 |
| | `test_cash_flows_are_built_without_calling_set_cash_flows` | a new bill and a new bond have 2 and `n + 1` cash flows |
| | `test_cash_flows_follow_a_change_of_yield` | after `set_ytm`, the time-0 flow equals minus the new price |
| | `test_bond_yield_from_price_round_trip` | `Bond(100, 3, 0.045, 2, price=98.50).ytm` is 0.0504506 to 1e-7, and repricing at it gives 98.50 |
| | `test_bond_rejects_a_dollar_coupon` | `Bond(coupon=50)` raises `ValueError` |
| | `test_bond_matches_week_1_bond_valuation` | `Bond(1000, 10, 0.05, 1, ytm=0.06).price` is 926.3991 |
| | `test_portfolio_add_instrument_and_total_value` | routing by type; `TypeError` for a string; total equals the sum of prices |
| `test_curves.py` | `test_accumulation_factor_has_two_names` | `get_AtMat(t) == get_accumulation_factor(t)` |
| | `test_forward_rates_on_the_teaching_curve` | 4.00, 4.40, 4.80, 5.10, 5.45% between nodes; 4.95% from 1 to 3 |
| | `test_zero_rate_is_the_time_weighted_average_of_forwards` | on the teaching curve |
| | `test_pv_minus_price_is_npv` | for a bill and a bond |
| | `test_shifted_moves_every_zero_rate_and_leaves_the_original` | |
| | `test_dv01_and_duration_of_a_single_cash_flow` | duration of 100 paid in 5 years is 5.0 to 1e-5 |
| | `test_zero_curve_from_csv` | loads `data/zero_curve_2026-12-16.csv`; 11 nodes; DF(2) is 0.9157233 to 1e-6 |
| `test_rate_tools.py` | one test per function | values from notebook 1 (section 4.1) |
| `test_data.py` | `test_bootstrap_inputs_reproduce_the_committed_zero_curve` | to 1e-7; and every input reprices to `abs(npv) < 1e-9` |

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
6. **`BankBill` is the class name, `Bank_bill` the alias** (section 3.2).
7. **`requirements.txt` and the README drop Graphviz** (the first pass kept the cell with a text fallback).

Two things in the first pass the verifier and the owner should know about, which I have kept:

- **A plain `ZeroCurve` now always contains the time-0 node**, so `get_zero_curve()` returns one more
  element than before for curves built with `add_zero_rate` (before, only a bootstrapped `YieldCurve` had
  it). Lab code that zips `get_zero_curve()` against its own list of maturities would be off by one. This
  is the right design (Decision 12) but it is a behaviour change visible to `FM_labs`. New code should use
  `get_nodes()`, which excludes time 0.
- **Yield and price both given are stored unchecked.** This preserves old calls such as
  `Bank_bill(100, 0.25, 0.02, 100)` but still allows an object whose yield and price disagree. I would
  not tighten it without seeing `FM_labs` (Q4).

---

## 4. Per-notebook specification

### 4.0 Rules common to all seven notebooks

- **Template** (week 1 standard, checked against reviewed notebooks 6 and 8): title `# N. Topic`; one
  paragraph of motivation; "**By the end of this notebook you will be able to:**" (3 to 5 bullets);
  `## Before you start` (prerequisites with pointers, and the time estimate); numbered `## 1.` sections,
  one idea per code cell, a "**What happened**" note after cells whose output needs reading; the
  "Predict the output" prompts listed below, each worded "**Predict the output** before you run the next
  cell."; `## Your turn` with the five exercises below, each followed by an empty code cell
  `# Exercise n: write your code here` and a markdown cell
  `<details><summary>Solution</summary> ...python... </details>` whose code the builder has executed;
  `## Recap` (bullets) and `## Next` (one paragraph naming the next notebook). One level-1 heading only.
- **Runs from a fresh kernel, top to bottom, offline.** Outputs committed. Kernel metadata "Python 3".
  A cell that fails on purpose is announced in the markdown cell before it ("**The next cell raises an
  error on purpose.**") and has the comment `# Deliberate error: ...` on its first line; the notebook is
  executed with `--allow-errors` and no other cell may error.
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

  No `importlib.reload` (week 1 teaches that it does not refresh `from` imports; the advice here is
  "restart the kernel after editing a module").
- **Names.** Notebooks use `BankBill` and `get_accumulation_factor`. The old names appear only in the two
  explanation boxes (NB4 section 7, NB5 section 2) and in `class_reference.md`. Notebooks read plain
  attributes (`bill.price`, `bond.ytm`, `bond.maturity`) and never call the `get_price()`-style getters
  on instruments; they do call the curve's `get_...(maturity)` methods, which calculate something.
- **Style.** Double quotes; f-strings with format specs for every printed number (`:,.2f` for money,
  `.4%` or `.2%` for rates, `.6f` for discount factors); negative money as `-$100.00`, never `$-100`
  (X14); no `"..." + str(x)`; no `inplace=True`; no ANSI escape codes; `snake_case`; Australian spelling
  ("cash flow" two words, "modelling", "visualise"); no em dashes; plain register (no "powerful",
  "elegant", "beautifully").
- **Plotting** uses the week 1 `plt.figure(figsize=(8, 4))` / `plt.plot` / labels / `plt.grid(True)` /
  `plt.show()` recipe. One chart per figure (no subplot grids). `plt.step` and `plt.xscale("log")` get one
  sentence each at first use.
- **Python not taught in week 1 and introduced here**, each with a two-or-three-sentence explanation at
  first use: `assert` (NB1 s2), `math.isclose` (NB1 s5), `zip` (NB2 s1), `enumerate` (NB3 s9),
  `raise` (NB3 s6), `isinstance` and `type(x).__name__` (NB4 s5). Week 2 is being designed in parallel,
  so do not assume it taught any of them; if it did, the explanation is a harmless reminder.
- **The teaching curve** (illustrative, used in NB2, NB5, tests and exercises). Continuously compounded
  zero rates:

  | Maturity (years) | 0.5 | 1 | 2 | 3 | 5 |
  |---|---|---|---|---|---|
  | Zero rate | 4.00% | 4.20% | 4.50% | 4.70% | 5.00% |
  | Discount factor | 0.980199 | 0.958870 | 0.913931 | 0.868489 | 0.778801 |
  | Accumulation factor | 1.020201 | 1.042894 | 1.094174 | 1.151425 | 1.284025 |
  | Forward rate from previous node | 4.00% | 4.40% | 4.80% | 5.10% | 5.45% |

  Variable names: `teaching_maturities = [0.5, 1, 2, 3, 5]`,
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
  Using AI well: **one** section for the week, NB7 s7. No other notebook has an AI section; each notebook's
  "Before you start" has the single line "AI assistants: see the policy in the README."

---

### 4.1 Notebook 1: `1_rates_and_compounding.ipynb` (75 minutes)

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
| 2 | Simple interest and the bank bill | What a bank bill is (pay a price today, receive the face value at maturity, no coupon). Simple interest: `interest = principal * rate * days / 365`. Australian bank bill formula `P = F / (1 + y * d / 365)`, cited to the ASX guide (URL in section 4.10). Write `bill_price(face_value, ytm, days)`. ASX's own example: $1,000,000 face, 90 days, 5.00% gives **$987,821.38**. Introduce `assert`: `assert round(bill_price(1_000_000, 0.05, 90), 2) == 987821.38`; then a labelled deliberately failing assert so students see `AssertionError`. Then "why days matter": using 0.25 years gives $987,654.32, a $167.06 difference on $1m, because 0.25 years is 91.25 days. Write `bill_yield(face_value, price, days)` and show it undoes `bill_price`. One sentence, sourced to the same guide: US bills are quoted on a discount basis instead. Define **yield to maturity** here (G6): the single rate that makes the price equal the value of what is received |
| 3 | Compounding m times a year and the effective annual rate | `effective_annual_rate(rate, frequency)`; the five EARs for 4.80%: 4.8000, 4.8576, 4.8871, 4.9070, 4.9167%. One term only: "effective annual rate (EAR)" |
| 4 | Continuous compounding | As `m` grows the value approaches `PV * exp(r * t)`: $10,491.71, EAR 4.9171%. Chart: value after one year against `m` for `[1, 2, 4, 12, 52, 365, 8760]` with a log x-axis (`plt.xscale("log")`, one sentence) and a dashed horizontal line at the continuous limit. Why the course cares: "the zero curve in notebook 5 stores continuously compounded rates, because they add up over consecutive periods (notebook 2)". Link to week 1: the `exp(-r * T)` in `black_scholes_call` is a continuous discount factor; a log return is a continuously compounded return |
| 5 | Converting between bases | `to_continuous`, `from_continuous`, `convert_frequency`, `simple_to_continuous`, each with a docstring. Examples (Ran): 5% annual is 4.8790% continuous; a 4.465% semi-annual bond yield is 4.4159% continuous and 4.4404% quarterly; 4.5% continuous is 4.5510% semi-annual; a 90-day bill at 4.94% simple is 4.9102% continuous. Introduce `math.isclose` for the round-trip check and recall week 1's float caution. **Conventions table** (G18): bank bill yield: simple, actual/365; bond yield: compounded at the coupon frequency; zero rate on our curve: continuous |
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
| 4 | Convert 4.465% semi-annual to quarterly and back with `convert_frequency`; assert the round trip with `math.isclose` | conversions | 4.4404% |
| 5 (harder) | What simple yield on a 90-day bill gives the same discount factor as a 4.50% continuous rate? Write `continuous_to_simple(rate, years)` and check it against `simple_to_continuous` | algebra; inverse functions | 4.5251% |

**Sanity-check asserts.** ASX bill price to the cent; `bill_yield(100, bill_price(100, y, d), d)` is `y`;
`discount_factor * accumulation_factor == 1` (isclose); conversion round trips.

**Findings closed here.** G6, G20, G9 (part), G12 (bill part), G18, E19, P14, P16, S3, S4, X3, X12, X22.

---

### 4.2 Notebook 2: `2_zero_rates_forwards_and_interpolation.ipynb` (75 minutes)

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
| 4 | Write `zero_rate_from_forwards(forward_rates, period_lengths)` and recover the 5-year zero rate from the five forwards | `zip`, weighted average | 5.00% |
| 5 (harder) | A forward bill: the price agreed today for a 6-month bill that starts in 1 year is `face * DF(1.5)/DF(1)`. Find the price per 100 and its simple yield | forward discount factor; links to bills | 97.6286; 4.8581% |

**Sanity-check asserts.** Product of the segment factors `exp(-f * dt)` equals `DF(5)`; `exp_interp` at a
node returns the node; reciprocal check; `rate_tools.forward_rate` agrees with `(z2*t2 - z1*t1)/(t2 - t1)`.

**Findings closed here.** G8, G9, E22 (a, b, c), E23 (teaching text), P15, P20, P22, S3, S4, X22, P14.

---

### 4.3 Notebook 3: `3_classes_and_objects.ipynb` (90 minutes)

**Objectives.** (1) Explain class, object (instance), attribute and method, and point to objects already
used in weeks 1 and 2; (2) write a class with `__init__`, attributes and methods, and explain `self`;
(3) give a class a readable `__repr__` and reject bad input with `raise`; (4) build the `CashFlows` class
that the rest of the week uses.

**Before you start.** Week 1 notebooks 5 (lists, dictionaries) and 6 (functions, defaults, docstrings,
modules); notebook 1 of this week (simple interest). "No earlier notebook used the word `class`. This one
starts from nothing."

| # | Section | Worked example and content |
|---|---|---|
| 1 | You have been using objects since week 1 | `prices = [45.2, 45.6]`, `prices.append(44.9)`; `"bhp".upper()`; `df.head()`. `type(prices)`. A list is an **object**: data plus functions that belong to it (**methods**), reached with a dot (G1) |
| 2 | The problem classes solve | A term deposit as a dictionary `{"principal": 50_000, "rate": 0.045, "days": 180}` plus a function `deposit_interest(deposit)`. Add a second kind of thing (a bill, with different keys) and every function needs to know which kind it was given; data and functions travel separately; a mistyped key fails only when the line runs (P5) |
| 3 | The smallest class | `class TermDeposit:` with only `__init__(self, principal, rate, days)` storing three attributes. Two objects: `deposit_a = TermDeposit(50_000, 0.045, 180)`, `deposit_b = TermDeposit(20_000, 0.047, 90)`. Read attributes with a dot; each object has its own data. Vocabulary introduced one at a time: class (the definition), object or instance (one thing made from it), attribute. Prediction 1 |
| 4 | Methods and `self` | Add `interest(self)`: `principal * rate * days / 365` and `maturity_value(self)`. `deposit_a.interest()` is $1,109.59; `deposit_b.interest()` is $231.78. Show that `deposit_a.interest()` and `TermDeposit.interest(deposit_a)` are the same call: `self` is the object before the dot. What `self.principal = principal` does: stores the argument on this object. Deliberate error: a method written without `self` gives `TypeError: ... takes 0 positional arguments but 1 was given`. Note (week 1 rule): after re-running a class cell, objects made earlier still belong to the old version, so re-create them |
| 5 | A readable `__repr__` | `print(deposit_a)` gives `<__main__.TermDeposit object at 0x...>`. Add `__repr__` returning `TermDeposit(principal=50000, rate=4.50%, days=180)`. Methods with double underscores are called by Python itself: `__init__` when an object is created, `__repr__` when it is displayed (G4) |
| 6 | Rejecting bad input with `raise` | `if days <= 0: raise ValueError("days must be positive")` in `__init__`. Deliberate error cell `TermDeposit(50_000, 0.045, -30)`. Tie to week 1 notebook 9: this is the kind of error you caught there with `try`/`except`; now you are the one raising it |
| 7 | Attributes or methods? What Python does | Python has no private data. Convention (G15, P10): read plain data as an attribute (`deposit_a.rate`); write a method when something must be calculated or kept consistent; a leading underscore (`_helper`) means "internal, please do not call". One sentence: "Some older code in this repository has `get_price()`-style methods that only return an attribute. They are kept so older code still runs; you do not need them." |
| 8 | Building `CashFlows`, step 1 and 2 | The class every instrument this week is built on. Step 1: `__init__` with two empty lists, `maturities` and `amounts`. Step 2: `add_cash_flow(self, maturity, amount)` with the `maturity < 0` check. Example object `flows`: -100.00 today, 2.25 at 0.5 years, 102.25 at 1 year. **Sign convention** stated: the buyer's side, money paid is negative |
| 9 | `CashFlows`, step 3 | `get_cash_flows()` returning `list(zip(...))`; `get_maturities()`, `get_amounts()`, `get_cash_flow(maturity)`, `clear_cash_flows()`, `__repr__`. **`enumerate`** introduced to print a numbered list of the flows. Float caution (G14): `flows.get_cash_flow(0.1 * 3)` after adding a flow at 0.3 returns `None` because `0.1 * 3 != 0.3` (pointer to week 1 notebook 2); lookups by exact maturity are safe for the halves and quarters used this week, and `get_cash_flows()` avoids the problem |
| 10 | A function that takes an object | `present_value(cash_flows, zero_rate)`: sum of `amount * exp(-zero_rate * maturity)` over future flows (`maturity > 0`) at one flat continuous rate. For `flows` at 4.5%: 99.9507. Bridge: "one flat rate is a poor model; notebook 5 replaces it with a curve object". The module: "the finished `CashFlows` is saved in `instrument_classes.py`; notebook 4 imports it" |

**Predict the output.** (1) s3: after `deposit_b.principal = 25_000`, what is `deposit_a.principal`?
(2) s4: does `deposit_a.interest() == TermDeposit.interest(deposit_a)` print `True` or `False`?
(3) s9: what does `flows.get_cash_flow(0.75)` return when there is no flow at 0.75? (`None`, pointer to
week 1 notebook 6 on `None`.)

**Your turn.**

| # | Exercise | Tests | Answer |
|---|---|---|---|
| 1 | Write a class `Holding` with `ticker`, `quantity`, `price` and a method `value()`. Create `Holding("BHP.AX", 200, 45.20)` and `Holding("CBA.AX", 50, 118.40)` (illustrative prices) and print the total value | class, `__init__`, method | 9,040.00 + 5,920.00 = 14,960.00 |
| 2 | Add `__repr__` to `Holding` so a list of holdings prints readably | `__repr__` | e.g. `Holding(BHP.AX, 200 @ 45.20)` |
| 3 | Make `Holding` raise `ValueError` for a quantity that is not positive; show the error being caught with `try`/`except` | `raise` | |
| 4 | Add a method `total()` to your copy of `CashFlows` (sum of the amounts). Why must `flows` be created again after you re-run the class cell? | methods; class versus object | 4.50 for the example |
| 5 (harder) | Write a class `Loan(principal, annual_rate, years)` with monthly repayments: `payment()` uses `P * r / (1 - (1 + r) ** -n)` with `r = annual_rate / 12`; `schedule()` returns a `CashFlows` object with the principal received today and the payments going out. For $20,000 at 7.2% over 3 years, find the payment and total paid. Check with an `assert` that the payments discounted monthly at the loan rate are worth the principal | a class that builds another object | 619.37 a month; 22,297.41 in total |

**Sanity-check asserts.** `deposit_a.interest()` rounds to 1109.59; `present_value(flows, 0.0)` equals
the sum of the future amounts (104.50); the loan check in exercise 5.

**What is restored from the `2025` branch here.** Nothing is copied. Its `0_beginners_intro_to_OOP`
(animals, pet shop) is not restored: finance objects serve better and the README no longer promises
"simple animal examples". The idea behind section 8 of `2_OOP_Concepts_wrt_FM_yield_curve` ("Constructor
and Self Reference") is what sections 3 and 4 above teach properly.

**Findings closed here.** G1, G2 (part), G4, G14, G15, P4 (first sitting), P5, P10 (teaching), X14.

---

### 4.4 Notebook 4: `4_inheritance_bills_and_bonds.ipynb` (110 minutes)

**Objectives.** (1) Write a child class with inheritance and `super().__init__()`, and override a method;
(2) price a bank bill by days and a coupon bond from its yield, and check the bond price two ways;
(3) find a bond's yield from its price with `scipy.optimize.brentq`; (4) treat different instruments
through the same calls (polymorphism) and collect them in a `Portfolio` (composition); (5) import the
finished classes from a module and explain why a class can have two names.

**Before you start.** Notebook 3 (classes); notebook 1 (bill formula, compounding at a frequency); week 1
notebook 6 section 4 (`bond_valuation`) and section 11 (modules).

| # | Section | Worked example and content |
|---|---|---|
| 1 | Inheritance: a bank bill is a list of cash flows that knows more | `from instrument_classes import CashFlows` (the class from notebook 3, now in the module; G13). `class BankBill(CashFlows):` first version with `__init__(self, face_value, maturity, ytm)` calling `super().__init__()`, storing attributes and computing `price`. Parent and child vocabulary. The child gets `add_cash_flow` and `get_cash_flows` for free. Deliberate error (G3): a throwaway `class BrokenBill(CashFlows)` whose `__init__` omits `super().__init__()`; calling `add_cash_flow` gives `AttributeError: 'BrokenBill' object has no attribute 'maturities'` |
| 2 | Overriding, and finishing `BankBill` | `CashFlows.set_cash_flows()` does nothing. `BankBill` **overrides** it: clear, `(0, -price)`, `(maturity, face_value)` (G5). Add `days=None`, `set_ytm`, `set_price`, `__repr__`; the constructor and both setters end with `self.set_cash_flows()` so the object never disagrees with itself (E17). Examples: `BankBill(face_value=1_000_000, days=90, ytm=0.05).price` is 987,821.38 (the ASX example again); `bill = BankBill(face_value=100, days=90, ytm=0.0494)`: price 98.7966, cash flows `[(0, -98.7966), (0.2466, 100)]`; `bill.set_price(98.80)` gives a yield of 4.9258% and the time-0 flow follows. `__init__` and `__repr__` were overrides all along (of the versions every class starts with) |
| 3 | A coupon bond | Recap and warning: week 1's `bond_valuation(coupon, rate, years, face_value)` took the coupon in **dollars** once a year; `Bond` takes a coupon **rate** and a `frequency`. Build `Bond(CashFlows)` in the notebook: `__init__` (with the `coupon >= 1` guard and its message), `coupon_payment()`, `set_cash_flows()`, `set_ytm()` pricing as **the sum of each future cash flow divided by `(1 + ytm/frequency) ** k`**. Example: 3 years, 4.5% coupon paid semi-annually, face 100: flows 2.25 at 0.5 to 2.5 and 102.25 at 3. At 5.00%: 98.6230. Check 1 (G7): the annuity formula from week 1, per period, gives the same number (`assert math.isclose`). Check 2: yield equal to the coupon rate prices at par, 100.0000 (`assert`). At 4.00%: 101.4004; at 0%: 113.50 (no special case needed). Link to week 1: `Bond(face_value=1000, maturity=10, coupon=0.05, frequency=1, ytm=0.06).price` is 926.40, the number `bond_valuation(50, 0.06, 10, 1000)` gave. State the simplification: the bond is valued on a coupon date (a whole number of periods to maturity). Always pass `frequency` (most examples use 2; Australian Government bonds pay half-yearly, sourced to the ASX guide) |
| 4 | Yield from price: solving numerically | For a bill the yield formula can be rearranged. For a bond it cannot: the yield appears in every term. Idea: define `price_gap(ytm)` = price at that yield minus the target price, and find where it crosses zero. Chart of `price_gap` for yields 0% to 10% with a horizontal line at 0. `from scipy.optimize import brentq`; `brentq(price_gap, 0.0, 0.20)`: it needs two yields that give gaps of opposite sign (a bracket) and returns the yield between them where the gap is zero. Target 98.50 gives **5.0451%**; reprice to confirm. Deliberate error: a bracket that does not contain the answer, `brentq(price_gap, 0.06, 0.20)`, raises `ValueError: f(a) and f(b) must have different signs`. Compare with the closed form on a bill (thread requirement): for the 90-day bill at 98.80, `brentq` on the bill's gap returns 4.925776%, equal to `bill.ytm` (`assert math.isclose`). Then `Bond.set_price(price)` does exactly this inside the class: `Bond(face_value=100, maturity=3, coupon=0.045, frequency=2, price=98.50).ytm`. Sentence for later weeks: "`scipy.optimize` returns in week 5 (best portfolio) and week 6 (implied volatility)" |
| 5 | Polymorphism | `instruments = [BankBill(face_value=100, days=90, ytm=0.0494), Bond(face_value=100, maturity=3, coupon=0.045, frequency=2, ytm=0.045)]`; a loop that calls `set_ytm(0.045)` on each and prints the object and its price: 98.9026 and 100.0000. Same call, different formula inside. `type(x).__name__` and `isinstance(x, Bond)` with one sentence each; `isinstance(bill, CashFlows)` is `True` |
| 6 | Composition: a `Portfolio` | Imported from the module (shown in a markdown code block, about 25 lines, then imported). It **is a** `CashFlows` (inherits) and **has** instruments (two lists): both relations named (P6). `add_instrument`, `get_instruments()`, `total_value()`, `set_cash_flows()`. Example portfolio `my_portfolio`: 90-day bill at 4.94% (98.7966), 180-day bill at 5.22% (97.4904), 2-year 4.5% semi-annual bond at 4.465% (100.0663), 3-year 4.5% bond at 4.326% (100.4847); `total_value()` 396.84; 16 cash flows, with time 0 appearing four times (not netted: that is exercise 4) |
| 7 | From the notebook to the module, and two names for one class | Hand-over (S5): "the classes you built are saved, with fuller docstrings and input checks, in `instrument_classes.py`. Open it and compare." `from instrument_classes import CashFlows, BankBill, Bond, Portfolio` replaces the notebook versions; objects are re-created. **Naming box** (Decision 5): Python's style guide, PEP 8, writes class names in CapWords: `BankBill`. This class was first written as `Bank_bill`, and the labs and older code use that name. The module keeps both with one line, `Bank_bill = BankBill`; show `Bank_bill is BankBill` printing `True`. "Use `BankBill` in new code; expect to see `Bank_bill` in the labs." The same box lists the `get_...()` methods as the other old-style feature, and the `frequency=4` default as a reason to always pass `frequency` |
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
| 4 | Net the portfolio's cash flows by date: write `net_cash_flows(cash_flows)` returning a sorted list of `(maturity, total)` using a dictionary and `.get(key, 0)` (week 1 notebook 7). How many dates are there? | Decision 6; dictionaries | 9 dates from 16 flows; first is `(0, -396.84)` |
| 5 (harder) | Write your own solver `solve_by_bisection(function, low, high, tolerance=1e-10)` (halve the bracket until it is narrower than the tolerance) and use it on the section 4 bond. Count the steps and compare with `brentq` | how a root finder works | 5.0451% after about 31 halvings; `brentq` needs fewer than 10 function calls |

**Sanity-check asserts.** ASX bill to the cent; formula price equals summed price; par bond at par;
`brentq` round trip (price at the solved yield equals the target to 1e-8); bill `brentq` equals closed
form; `total_value()` equals the sum of the four prices; week 1's 926.40.

**What is restored from the `2025` branch here.** Section 4 of `2_OOP_Concepts_wrt_FM_yield_curve`
("Method Overriding": a `set_cash_flows` on `CashFlows` that children override) is restored as a real
design feature of the module (section 2 above), not as a separate summary notebook. Its section 9 (method
chaining) and sections 10 and 11 (benefit lists) are not restored.

**Findings closed here.** G2, G3, G5, G7, G12 (bond part, box), G13, E12, E16, E17, E18, P4 (second
sitting), P6, P7, P13, S5, S7, X2, X14.

---

### 4.5 Notebook 5: `5_the_zero_curve_class.ipynb` (90 minutes)

**Objectives.** (1) Explain why a curve is better as a class than as lists and functions; (2) build and
query a `ZeroCurve`: discount factor, zero rate, accumulation factor and forward rate at any maturity;
(3) state what the curve does at time 0, between nodes and beyond its last node; (4) value cash flows,
instruments and a portfolio, and distinguish PV from NPV; (5) plot the zero and forward curves.

**Before you start.** Notebook 2 (zero rates, forwards, `exp_interp`); notebooks 3 and 4 (classes,
`BankBill`, `Bond`, `Portfolio`).

| # | Section | Worked example and content |
|---|---|---|
| 1 | A first curve class | `class MiniCurve:` (a draft with its own name, so it never shadows the real class): `__init__` with `maturities = [0]`, `discount_factors = [1.0]`; `add_zero_rate(maturity, zero_rate)` appending; `get_discount_factor(maturity)` calling `exp_interp`. On the teaching curve, `DF(1.5)` is 0.936131. Then break it on purpose: add a 4-year node after the 5-year node and ask for `DF(4.5)`: `ValueError: xs must be sorted in strictly increasing order`. "A curve people can rely on needs rules. The finished class has them." |
| 2 | `ZeroCurve` from the module | Import; build `teaching_curve` with five `add_zero_rate` calls, **deliberately out of order** to show it sorts. `print(teaching_curve)`; `pd.DataFrame(teaching_curve.get_nodes(), columns=["maturity", "zero_rate", "discount_factor"])`. One cell per rule (P8), each with a labelled f-string: (a) today: `get_discount_factor(0)` is 1.000000; (b) at a node: `get_zero_rate(2)` is 4.50%; (c) between nodes: `get_zero_rate(2.5)` is 4.62% (not 4.60%: prediction 1, then the P20 sentence); (d) below the first node the zero rate is flat: `get_zero_rate(0.25)` is 4.00%; (e) adding a maturity again replaces the node (demonstrated on a copy made with `teaching_curve.shifted(0)`); (f) beyond the last node: deliberate error, `get_discount_factor(6)` raises the `ValueError` quoted in section 3.3, and why raising beats guessing. `get_accumulation_factor(2)` is 1.094174; **naming box**: `get_AtMat` is the older name for the same method and `AtMats` the stored list, kept for older code. `get_forward_rate(1, 3)` is 4.95% |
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
| 4 | Write `ForwardBankBill(BankBill)` with `__init__(self, face_value, start, maturity, curve)`: its price is `face_value * DF(start + maturity) / DF(start)`, set through `super().__init__(..., price=...)`; store `start`. For `start=1`, `maturity=0.5` on the teaching curve | inheritance using a curve object (the 2025 tutorial, restored as an exercise) | price 97.6286, yield 4.8581% |
| 5 (harder) | Try to value a 7-year 5% semi-annual bond on the teaching curve; read the error. Add a 7-year node at 5.10% to a copy of the curve and value it. What forward rate did you just assume for years 5 to 7? | the beyond-the-last-node rule | error names 5.5 years; pv 99.2528; forward 5.35% |

**Sanity-check asserts.** `DF(0) == 1`; node values round-trip; PV minus price equals NPV; portfolio
additivity; exercise 3's average.

**Findings closed here.** E2, E3, E4, E5, E11, E14, E15, E20, E23, G10 (first half), G14, P8, P9, P11,
P17, P20, S2, S6, X4, X8, X9, X12, X13, X15.

---

### 4.6 Notebook 6: `6_bootstrapping_a_zero_curve.ipynb` (100 minutes; section 10 and exercise 5 optional)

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
| 8 | A curve from Reserve Bank of Australia data | Read `data/rba_yields_2026-12-16.csv` and display it; say what each series is using the RBA's titles (section 2.2), with the cash rate target of 4.85% on that date for context. Show, **without calling it**, a function `download_rba_table(url)` using `pd.read_csv` on the F2 URL in a `try`/`except` (C8: live download shown; committed file is the default; week 1 notebook 9 pattern). Read `data/bootstrap_inputs_2026-12-16.csv`; explain the three sources of numbers (published, interpolated, and the 0.25/0.5-year simplification for the bills). Loop over the rows creating `BankBill` or par `Bond` objects into `input_portfolio`; `rba_curve = YieldCurve()`; bootstrap; assert every input reprices; table and two charts (below). Discussion: the curve rises to 5.15% at 6 months and falls to about 4.26% at 3 years. Part of that step is that the short rates are for bank paper and the longer ones for government bonds: two borrowers. "A practitioner would not mix them in one curve; we do, and say so." The interpolated points between 6 months and 2 years carry the step across, which is why forwards there are low |
| 9 | Par, zero and forward | Par yield (G19): the coupon rate at which a bond prices at par on the curve, `m * (1 - DF(T)) / sum of DF(k/m)`. Write `par_yield(curve, maturity, frequency=2)` in the notebook; it returns the inputs: 4.968% at 1 year, 4.465% at 2, 4.326% at 3, 4.340% at 5 (`assert` to 1e-9). Chart: par yields (inputs), zero rates and forward rates on one figure. Using the curve on a bond that was not an input: a 4-year 3% semi-annual bond has `rba_curve.pv` of 95.1638; `Bond(..., price=95.1638).ytm` is 4.3298%, close to but slightly below the 4-year par yield of 4.333%, because a low-coupon bond puts less weight on the early coupons, which this curve discounts at its highest rates |
| 10 | (Optional) The general bootstrap | When a bond's earlier coupon dates are not all nodes, the unknown final discount factor also changes the interpolated ones, so the equation is solved numerically: choose `DF(T)`, build a trial curve, compute the bond's NPV, and let `brentq` find the `DF(T)` that makes it zero. Set as exercise 5 with a full solution |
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
| 4 | Days against years: price the two bills with `days=90` and `days=180` and compare their discount factors with the 0.25 and 0.5-year versions. Then try to bootstrap the day-based bills with the 1-year bond and explain the error | the cost of a simplification; reading an error | 0.987966 against 0.987801; 0.974904 against 0.974564; `ValueError`: the 0.5-year coupon is beyond the 0.4932-year node |
| 5 (optional, harder) | The general bootstrap: write `bootstrap_general(instruments)` that handles the raw snapshot in `data/rba_yields_2026-12-16.csv` (bills at 30, 90, 180 days; par bonds at 2, 3, 5, 10 years, semi-annual) using `brentq` over the bracket `[0.01, 1.5]` for each bond's final discount factor. Assert every bond reprices to within 1e-8 | root finding inside a model (Decision 13) | zero rates 4.8005, 4.9102, 5.1539, 4.4078, 4.2686, 4.2877, 4.6530% at 0.0822, 0.2466, 0.4932, 2, 3, 5, 10 years |

**Sanity-check asserts.** Hand DFs equal class DFs; every input reprices (`abs(npv) < 1e-9`) for both
curves; portfolio NPV zero; `par_yield` returns the inputs; exercise 5's repricing.

**Findings closed here.** E7 (file gone), E13, E21 (image in recap), G10, G11, G17, G18, G19, P12, P18,
P21, S8, X1, X21, and Decision 9, 13, 14.

---

### 4.7 Notebook 7: `7_duration_dv01_and_testing.ipynb` (90 minutes)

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
| 4 | How good is the rule of thumb? | Table for `bond_5y` at shifts of +1 bp, +100, +200, +300, -100 bp: actual change -0.045%, -4.44%, -8.67%, -12.71%, +4.66% against duration times shift -0.045%, -4.55%, -9.10%, -13.65%, +4.55%. The straight-line estimate overstates losses and understates gains; the curvature is called convexity (named only) |
| 5 | Episode: Silicon Valley Bank, March 2023 | Facts box (section 4.10 lists each fact, its status and its source). Illustration with our own numbers, labelled as an illustration and not a model of the bank: hold 100 of `bond_5y` funded by 92 of deposits that can leave at once; after a +2% shift the bonds are worth 91.33, less than the deposits. Two lessons in plain words: duration measures the loss before it happens; a loss on bonds held to maturity is real once depositors want their money back |
| 6 | From `assert` to `pytest` | Every notebook this week used `assert`. A **test** is an assert inside a function whose name starts with `test_`, in a file whose name starts with `test_`; `pytest` finds and runs them all. Open `tests/test_instruments.py`; read `test_par_bond_prices_at_face_value` and `test_bill_priced_by_days_matches_the_asx_example`. Run the suite from the notebook with `!python3 -m pytest -q` (one sentence on `!`) and in the terminal. Write a first test: the notebook writes `output/test_first.py` with `%%writefile` (one sentence) containing two tests (portfolio NPV equals the sum of its parts; a bootstrapped curve reprices its inputs) and runs `!python3 -m pytest output/test_first.py -q`. `pytest.approx` for floats and `pytest.raises(ValueError)` for errors. A deliberately failing test (labelled) so students can read a failure report. Why this matters, with the repository's own history: before this year's review the portfolio NPV in this week's notebook printed -3,199.38 where the right answer was 38.51, and a three-line test would have caught it (verified figures from `CONTENT_REVIEW.md`, E3) |
| 7 | Using AI well | The week's one AI section, fixed format (C15). **Task**: a function `macaulay_duration(bond)` returning the Macaulay duration of a `Bond` in years. **How to specify it**: say what goes in (a `Bond` object from `instrument_classes.py` with attributes `face_value`, `maturity`, `coupon` as a rate, `frequency`, `ytm` compounded at the coupon frequency), what comes out (years, a float), the definition to use (present-value-weighted average time of the future cash flows, discounting at `ytm / frequency` per period), what not to do (no new libraries; do not change the class), and give one worked value. **Known value to check against**: for `bond_5y` the answer is 4.5482 years, and dividing by `1 + ytm / frequency` gives a modified duration of 4.4516; a single payment must return its maturity. **Write the test first**: put those values in `output/test_duration.py` before asking. **When it fails**: read the code before re-prompting; check the usual suspects in this week's material (coupon as dollars or rate, periods or years, compounding basis, whether the price at time 0 was included); give the assistant the failing test and its output, not "it doesn't work"; if two attempts fail, write it yourself from the definition. **Disclose**: one line in your submission saying which tool, for what, and what you checked. Pointer to the AI policy in the README |
| 8 | What you built this week | The class diagram image; one paragraph; the modules are installable and week 6 imports `ZeroCurve` to discount option payoffs |

**Predict the output.** (1) s1: rates rise by 1 percentage point: which loses more per $100, the 6-month
bill or the 5-year bond, and roughly how many times more? (2) s2: what is the DV01 of $2,000,000 face of
`bond_5y` if $1,000,000 has $455? (3) s3: what is the duration of a single payment due in 3 years?

**Your turn.**

| # | Exercise | Tests | Answer (Ran) |
|---|---|---|---|
| 1 | DV01 and duration of the 4-year 3% semi-annual bond from notebook 6 | the two functions | PV 95.1638; DV01 0.0361; duration 3.79 |
| 2 | You hold $1,000,000 face of `bond_5y`. What face value of `bond_3y` has the same DV01? | DV01 as a hedge ratio | about $1,598,400 |
| 3 | Write `bump_node(curve, maturity, shift)` returning a new curve with one node's zero rate moved. Bump the 1, 3 and 5-year nodes by 1 bp in turn and find the change in the PV of `bond_5y`. Assert that bumping all eleven nodes one at a time adds up to the parallel shift | where the risk sits | -0.0002, -0.0006, -0.0412 per 100; the eleven add to -0.0455 |
| 4 | Write three tests for `ZeroCurve.get_forward_rate` in `output/test_forward.py` on the teaching curve: a value (1 to 3 years is 4.95%), an error (`end <= start` raises `ValueError`), and a property (the five node-to-node forwards weighted by period length average to 5.00%). Run them | writing tests | 3 passed |
| 5 (harder) | Do the task in section 7, with or without an assistant, test first. If you used an assistant, write the one-line disclosure | specifying and checking | 4.5482 and 4.4516 |

**Sanity-check asserts.** Portfolio DV01 equals the sum; single-payment duration equals maturity;
`shifted(0)` reproduces every discount factor; the node bumps add up.

**Findings closed here.** G12 (duration and DV01), G16, P22, Decision 10, C15 (threads 2 and 3), C18.

---

### 4.8 `class_reference.md`

Not a teaching page. Contents, in order: one paragraph ("where each class is taught"); the image
`images/class_diagram.png` with a two-line key; a table of the three modules; then one section per class
(`CashFlows`, `BankBill`, `Bond`, `Portfolio`, `ZeroCurve`, `YieldCurve`) with: one-sentence purpose,
"inherits from", attributes table (name, meaning, unit), methods table (signature, what it returns,
errors raised), a three-line usage example; a table of module functions (`exp_interp`, `dv01`,
`curve_duration`, `zero_curve_from_csv`, and the ten in `rate_tools.py`); an **"Old and new names"** table
(`Bank_bill` and `BankBill`; `get_AtMat` and `get_accumulation_factor`; `AtMats` attribute; the
`get_...()` getters and the attributes they return); the conventions list (units, signs, compounding
bases, the three curve rules); the simplifications list from notebook 6. It corrects the statements in the
old overview that E16, E21 and X20 flagged: no "setters and getters for all attributes"; `exp_interp`
interpolates factors, not rates; a `Portfolio` is passed to a `YieldCurve`, it does not create one;
nothing about forecasting.

### 4.9 `README.md`

Sections: title "FM_yield_curve: classes, bonds and a zero curve (week 3)"; what the week is (both aims,
Decision 1); who it is for and prerequisites (weeks 1 and 2; no classes assumed); getting started in a
Codespace (the week 1 wording; the devcontainer installs the libraries, with `pip install -r
requirements.txt` as the fallback); contents table with the seven notebooks, one line and the time for
each, total about 10.5 hours; the modules, tests (`python3 -m pytest`), data and tools; "Using these
classes from another repository" with the `pip install "fm-yield-curve @ git+...@v1.0.0"` line and a
three-line example; **AI policy** (below); conventions and simplifications; where the labs live
(`FM_labs`, not part of this repository); getting help (restart the kernel after editing a module;
`ModuleNotFoundError`; a `ValueError` from the curve usually means a maturity beyond the last node);
glossary additions (section 5); licence. No "Contributing" boilerplate, no "Created by" line (X19).

AI policy paragraph (C5; use the coordinator's course-wide wording if one is supplied, otherwise this):

> **Using AI assistants.** From week 2 you may use AI assistants (for example GitHub Copilot or a chat
> assistant) in this course, with disclosure. Two rules apply to everything you submit. You must
> understand your code and be able to explain any line of it. You must state how you used AI: which
> tool, for which parts, and what you checked or changed. Notebook 7 has a short section on using an
> assistant well: specify the task precisely, check the answer against a value you already know, and
> write the test first.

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
before it goes into the notebook**, and cite the URL in the cell.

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

Every finding ID in `CONTENT_REVIEW.md`. "First pass" means the uncommitted working-tree fix already does
it and the rewrite keeps it. NB = notebook number in the new sequence; s = section.

### Errors

| ID | Resolved by |
|---|---|
| E1 | `requirements.txt` in section 2.1 (no `math`; complete list) |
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
| E17 | Constructors price (first pass); cash flows rebuilt in the constructor and every setter (section 3.7, change 1); invalid bond state gives `price = None` (change 3); NB4 s2 |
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
| G2 | `zip` NB2 s1; `enumerate` NB3 s9; `type(x).__name__` and `isinstance` NB4 s5. `list.index` is not used in any notebook cell (it remains inside the module with a comment) |
| G3 | NB4 s1 deliberate `AttributeError` without `super().__init__()` |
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
| G16 | `tests/` kept and extended (section 3.6); NB7 s6 |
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
| P3 | Five exercises and two or three predictions in every notebook; solutions collapsed and executed. The review's candidates are all placed: `__repr__` (NB3 ex 2), zero-coupon bond class (NB4 ex 1), solver by bisection (NB4 ex 5), forward rates (NB5 ex 3), bill from a price (NB1 ex 2), bootstrap from a table and plot (NB6 s8, ex 2), break the one-new-maturity rule (NB6 s7, ex 4), par yield (NB6 s9) |
| P4 | Two sittings (NB3, NB4); each term introduced where it is demonstrated |
| P5 | NB3 s2 |
| P6 | NB4 s6 (is-a and has-a both named); `add_instrument`; `add_bond` returns nothing |
| P7 | NB4 s6 says the list is not netted; netting is NB4 exercise 4 (Decision 6) |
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
| X2 | `BankBill` with `Bank_bill` kept as an alias; "Bond_Corporate" sentence gone |
| X3 | `get_accumulation_factor` added; one term ("accumulation factor") in text; "AtMat" explained once (NB1 s6, NB5 s2). The `AtMats` attribute and `get_AtMat` stay (C2) |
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
| X16 | `pyproject.toml` (section 3.5); purpose documented in the README |
| X17 | `.gitignore` (first pass, kept) |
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
| 5 | Sections 3.2, 3.3; NB4 s7; NB5 s2; `class_reference.md` |
| 6 | Unnetted list; NB4 exercise 4 |
| 7, 8 | No action (C10). Selected ideas from `2025` are rebuilt, not restored as files: overriding (NB4 s2), constructor and `self` (NB3 s3 to s4), the forward bank bill tutorial (NB2 ex 5, NB5 ex 4) |
| 9 | Section 2.2; NB6 s8, exercises 3 to 5; NB7 |
| 10 | Section 3.6; NB7 s6 |
| 11 | Classes from zero (NB3); week 2 not assumed for Python constructs |
| 12 | First pass, kept |
| 13 | First pass minimum fix; NB6 s10 and exercise 5 |
| 14 | Option (b): NB1 s2, NB4 s2 and s8, NB6 s11; unconfirmed conventions absent (section 4.10) |

---

## 7. Assessment material

This repository holds **no assessed work**: the labs and the tutorial were moved to `FM_labs`, which is
out of scope (C2). Nothing assessed is changed, and every exercise added here is practice with a published
solution.

> **Owner to confirm**
>
> 1. **`FM_labs` must be run against the new modules before the rewrite is released.** Names are
>    preserved, but these behaviours differ from `main`: a `ZeroCurve` always has a time-0 node (so
>    `get_zero_curve()` returns one more element for hand-built curves); a maturity beyond the last node
>    raises `ValueError`; constructors price from the yield; cash flows are built automatically;
>    `Bond(price=...)` solves for the yield; `Bond(coupon>=1)` raises; `Bank_bill.__name__` is
>    `"BankBill"`. Lab solutions that relied on the old wrap-around or on the old portfolio NPV will
>    print different (correct) numbers.
> 2. **Overlap with labs I cannot see.** Git history shows a corporate bond lab, a yield curve hedge lab
>    and a forward bank bill tutorial. Three practice exercises here are close to those titles: NB7
>    exercise 2 (DV01 hedge ratio), NB2 exercise 5 and NB5 exercise 4 (forward bill). If any of those
>    labs is assessed, drop or change the matching exercise. I deliberately set no corporate bond
>    exercise.
> 3. **If the hedging lab uses DV01**, notebook 7 now defines it (parallel shift of continuously
>    compounded zero rates, central difference of one basis point). Check the lab uses the same
>    definition.
> 4. **Old lab solutions remain in this repository's git history** (review Decision 7). No action taken.
> 5. **Git tag `v1.0.0`** for other repositories to pin (section 3.5).

---

## 8. Build order and parallelism

**Stage 0 (one builder, first; everything else depends on it).**

1. `rate_tools.py`, `instrument_classes.py`, `curve_classes_and_functions.py` to the API in section 3
   (start from the working tree; the prototype shows one way to meet the API).
2. `tests/` (section 3.6). `python3 -m pytest` passes; `pycodestyle --max-line-length=100` is clean.
3. `data/` (copy the three built CSVs; regenerate `zero_curve_2026-12-16.csv` with the final module and
   confirm it matches section 2.2 to 1e-7), `data/README.md`, `tools/build_data.py`.
4. `tools/make_class_diagram.py` and `images/class_diagram.png`.
5. `requirements.txt`, `pyproject.toml`, `.devcontainer/devcontainer.json`, `.gitignore`;
   `pip install .` checked in a clean virtual environment.
6. Re-run `tools/blueprint_numbers.py` and `tools/exercise_numbers.py` against the final modules (change
   the `sys.path` line) and confirm that every number in section 4 is reproduced. Any difference is
   reported to the coordinator before stage 1 starts, because seven builders will quote these numbers.
7. `git mv` the old notebooks to their new names (section 2.1) so stage 1 builders rewrite in place.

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

**Stage 2 (one checker).** Execute all seven notebooks in place from a fresh kernel with
`jupyter nbconvert --to notebook --execute --allow-errors --inplace`, in a clean environment made from
`requirements.txt` only and with the network off; confirm the only errors are the labelled deliberate
ones; run every collapsed solution; cross-check each quoted number against section 4; check links and
that `git status` is clean after a run except for `output/`; spelling pass; update `CONTENT_REVIEW.md`
with a status table. An independent finance check of notebooks 1, 2, 6 and 7 is worth a separate pass.

---

## 9. Open questions and risks

| # | Question or risk | Recommended default |
|---|---|---|
| Q1 | **Length.** About 10.5 hours is at the top of what week 1 asks (about 11) and this week is harder | Keep the seven notebooks; mark NB6 s10, NB6 exercise 5 and each "harder" exercise optional (about 1 hour). If the owner wants it shorter, cut NB7 s4 and NB6 s9's bond example, not the classes notebooks |
| Q2 | **Direction of the alias.** `class BankBill` with `Bank_bill = BankBill`, or the reverse | As designed (PEP 8 name is the real one), unless lab code compares the class name as a string |
| Q3 | **`Bond` default `frequency=4`.** Unusual, but changing a default silently changes any lab that relies on it | Keep 4; every notebook passes `frequency`; say so in NB4 s7. Change to 2 only together with `FM_labs` |
| Q4 | **Yield and price both given** are stored without a consistency check | Keep (compatibility with old positional calls). Revisit with `FM_labs` |
| Q5 | **Tag and install line.** Other repositories should pin a tag. The week 6 blueprint suggests the tag name `v2026.1` and reads `curve.maturities`, `curve.zero_rates`, `add_zero_rate`, `add_discount_factor` and `get_discount_factor`, all of which are preserved here | Owner creates one tag after merge; coordinator picks one name (`v1.0.0` here, `v2026.1` in week 6) and both blueprints use it |
| Q6 | **Decision 14(b) against Decision 13.** Bills priced by days do not land on the half-year coupon grid (180 days is 0.4932 years), so the simple bootstrap rejects a 1-year semi-annual bond after day-based bills. The core bootstrap therefore uses 0.25 and 0.5-year bills; days are taught in NB1 and NB4, and NB6 exercises 4 and 5 show the effect and the cure | As designed. The alternative (make the general root-finding bootstrap the core method) contradicts Decision 13 |
| Q7 | **Real data shape.** The only current short-end series in RBA table F1 are bank bill rates (the OIS and Treasury Note columns stopped in 2022 and 2013), so a real-data curve mixes bank and government paper and has a step between 6 months and 2 years | Keep the real snapshot and explain the step from the RBA's own series titles (it is a good lesson). Fallback if the owner dislikes it: bootstrap government bonds only from an illustrative short end, labelled |
| Q8 | **Six of the eleven bootstrap inputs are interpolated by us**, and the RBA's own 2, 3 and 5-year yields are themselves interpolated | Labelled in the CSV, `data/README.md` and NB6 s8 and s11 |
| Q9 | **SVB figures** were read through a summarising fetch tool; the held-to-maturity dollar figures are unconfirmed | Builder G opens the two Federal Reserve pages, checks each number, cites the URL; fact 9 stays out unless sourced |
| Q10 | **ASX guide** was confirmed by the review, not re-read by me; the AOFM page is still unread | State only the confirmed conventions (section 4.10) |
| Q11 | **RBA attribution.** I did not read the RBA's copyright and disclaimer notice | Owner or builder H checks the notice and adjusts the source line in `data/README.md` |
| Q12 | **What week 2 teaches** (designed in parallel). `zip`, `enumerate`, `assert` or `fig, ax` may already be taught there or added to week 1 | Teach each in two sentences here regardless; trim to a pointer once the other blueprints are known |
| Q13 | **Course-wide items I guessed**: the devcontainer image line and the AI policy wording | Coordinator supplies one version for all weeks |
| Q14 | **Week 6 and data files.** A pip-installed module does not carry `data/` | Week 6 commits its own copy of `zero_curve_2026-12-16.csv` and calls `zero_curve_from_csv` (section 3.4) |
| Q15 | **IPython magics in NB7** (`!python3 -m pytest`, `%%writefile`) are new to students and write a file | Kept, with one sentence each, writing only to gitignored `output/`. Alternative: run pytest in the terminal only |
| Q16 | **No CI.** A GitHub Actions job that installs requirements, runs pytest and executes the notebooks would keep this week from drifting again | Not in the file plan (not requested); recommended as a follow-up |
| Q17 | **The first-pass notebooks are superseded.** The verifier is checking eight notebooks that this plan rewrites or deletes; the module and test fixes carry over, the notebook fixes mostly do not | The first pass is now its own commit (`1c65943`), so the corrected numbers are on record; rewrite on top of it |
