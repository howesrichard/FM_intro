# Cross-check of the five blueprints (weeks 2 to 6)

Written 23 December 2026. Read-only: nothing in any repository or blueprint was changed.

Read in full: `BLUEPRINT_BRIEF.md`, `COURSE_DECISIONS.md`, the five blueprints, and the reviewed
week 1 (README, `finance_tools.py`, `requirements.txt`, `.gitignore`, and a search of notebooks 0 to 9
for every construct listed in the task).

Abbreviations: ER = `FM_equity_research.md` (week 2), YC = `FM_yield_curve.md` (week 3),
MOM = `FM_momentum.md` (week 4), PO = `FM_portfolio_optimisation.md` (week 5), OPT = `FM_options.md`
(week 6). "NB3 s4" = notebook 3 section 4. "§" = a section of a blueprint.

How things were checked:

- **Week 1 content**: by searching the code and markdown cells of the reviewed notebooks. Week 1
  teaches `pct_change`, `ffill`, `groupby`, `loc`/`iloc`, rebasing to 100, `std` and `ddof`, `.corr()`,
  `np.dot`, 2-D arrays, `np.random.default_rng(seed=42)` with `rng.normal`, `plt.figure`/`plt.plot`/
  `plt.hist`/`savefig`, `try`/`except`, `importlib.reload`, `norm.cdf`, `exp(-r * T)`, one line on log
  returns (`np.log` on an array) and one line on annualising (`std() * np.sqrt(252)`). It does **not**
  teach `assert`, the `raise` statement, `zip`, `enumerate`, type hints, `fig, ax`/`subplots`, `shift`,
  `rolling`, `resample`, `cumprod`/`cumsum`, `axis=` (it appears once, unexplained, in
  `bhp.xs("BHP.AX", axis=1, ...)`), classes, or `pd.to_datetime`. `lambda` is mentioned in one sentence
  of notebook 7 and not used.
- **Snapshot overlap**: computed here from the staged files. ER `prices_adj_close.csv`, PO
  `asx_prices.csv` and OPT `bhp_prices.csv` agree on every overlapping date for BHP and CBA to a
  relative difference below 0.00001 (2,297 common days ER/PO; 1,264 PO/OPT). MOM has no built CSV yet
  (only a cached download), so its agreement is not verified (amendment A8).
- **Not checked**: no blueprint number was recomputed apart from the overlap test and the arithmetic
  quoted in A13; no notebook exists to run; `FM_labs` was not read (out of scope).

---

## Part 1. Amendments, in order of importance

### Group 1: things that would make two weeks disagree or break a build

**A1. One tag name for the week 3 package, and one description of what it contains. (YC, OPT)**
- YC §3.4: "Guaranteed stable from tag `v1.0.0` on"; §3.5 install line `...FM_yield_curve@v1.0.0`;
  §7 item 5; Q5 notes the clash itself.
- OPT §2.1 pins `...FM_yield_curve@c503301e0f068611270c785c9dd6609044a22263`; §3.6: "suggested tag
  `v2026.1`"; Q1 repeats it.
- Change: use **`v1.0.0`** everywhere (it matches `version = "1.0.0"` in YC's `pyproject.toml`).
  In OPT replace `v2026.1` with `v1.0.0` in §3.6 and Q1, and in §2.1 state: "pin to the merge commit
  of the week 3 rewrite until the owner creates the tag `v1.0.0`, then change the line to `@v1.0.0`".
  Do not pin to `c503301` (the pre-rewrite `main`): notebook 7 would then teach from a package that
  lacks `zero_curve_from_csv`, `get_forward_rate` and `rate_tools`.
- Also in OPT §3.6: "The fixed week 3 code is at present neither committed nor pushed" is out of date
  (YC header: first pass committed as `1c65943`); and "provides the top-level modules
  `curve_classes_and_functions` and `instrument_classes`" must add `rate_tools` (YC §3.5
  `py-modules`). OPT NB7 s2 "why the line names an exact commit" becomes "an exact tag".
- What already agrees (no change): distribution name `fm-yield-curve`; import
  `from curve_classes_and_functions import ZeroCurve`; `add_zero_rate`, `add_discount_factor`,
  `get_discount_factor`, attributes `maturities` and `zero_rates`; flat zero rate to the first node;
  `ValueError` beyond the last node; OPT's guarded import and flat-rate fallback. OPT's
  `discount_factor` skips nodes with maturity 0, so YC's always-present time-0 node does not break it.

**A2. Week 6 must discount with a week 3 curve, not a third curve. (OPT §2.3, §3.7 "Discounting", NB7; YC §3.4 item 5, Q14)**
- YC teaching curve (§4.0): 0.5: 4.00%, 1: 4.20%, 2: 4.50%, 3: 4.70%, 5: 5.00%.
  OPT `zero_curve_illustrative.csv`: 0.25: 4.00%, 0.5: 4.10%, 1: 4.25%, 2: 4.50%, 3: 4.70%, 5: 5.00%.
  Nearly the same and not the same: `DF(1)` is 0.958870 in week 3 and 0.958390 in week 6.
- YC §3.4: "Week 6 should commit its own copy [of `zero_curve_2026-12-16.csv`] in its `data/` folder
  and load it with `zero_curve_from_csv`". OPT does neither.
- Change (recommended): OPT commits a byte copy of YC `data/zero_curve_2026-12-16.csv` as
  `data/zero_curve_2026-12-16.csv`, NB7 uses it, and the "Discounting" table, NB7 numbers,
  `FLAT_RATE` and the NB7 predict prompt are recomputed (the RBA curve falls from 5.15% at 6 months to
  4.26% at 3 years, so the prompt becomes "is the three-year call worth more or less with the one-year
  rate?"). This is what C16 says ("the week 3 curve discounts option payoffs"). OPT's own loader can
  stay (it works with or without the package); its CSV columns already match.
- Fallback if the coordinator wants an upward-sloping picture: use the YC teaching curve exactly,
  under the name `teaching_curve`, never a third set of numbers.

**A3. Who teaches `assert`, `raise`, `DateOffset` and the polite web request first. (ER, YC, MOM, PO, OPT)**
- ER §4: "this week therefore teaches at first use: `assert` (notebook 1), `raise` (notebook 2) ...
  `pd.DateOffset` (notebook 2)"; NB4 s7 teaches `requests.get` with a `User-Agent` and choosing a
  `read_html` table by content.
- YC §4.0 teaches `assert` (NB1 s2) and `raise` (NB3 s6) again from nothing and says "do not assume
  [week 2] taught any of them".
- MOM §1: "notebook 1 gives each a short first-use explanation and points to week 3 for `assert`";
  §4.0: "you met it in week 3". MOM §1 also lists `DateOffset` as "taught here"; NB4 s2 re-teaches the
  User-Agent and select-by-content pattern.
- PO §2.4 item 3 and NB1 "Before you start": "FM_yield_curve (`assert`, ...)". OPT Q9: "week 3 teaches
  ... `assert`/`pytest`".
- Change: week 2 owns all four. YC NB1 s2 and NB3 s6 become a two-line reminder with the pointer
  "you first used `assert` in week 2 notebook 1" (keep the deliberately failing example, it costs one
  cell). MOM §1, §2.5 items 2 and 3 and the §4.0 sentence become "you met `assert` in week 2; week 3
  turned asserts into `pytest` tests". MOM NB1 s2 gives `DateOffset` a one-line pointer to ER NB2 s7;
  MOM NB4 s2 points to ER NB4 s7 and uses the same header pattern. PO and OPT pointers say
  "`assert` (week 2), `pytest` and `brentq` (week 3)".

**A4. Week 3 says no earlier notebook used `class`; week 2 does. (YC NB3; ER §3.4, NB5 s2)**
- YC NB3 "Before you start": "No earlier notebook used the word `class`. This one starts from nothing."
- ER NB5 s2: "`class ReportPDF(FPDF):` ... week 3 teaches classes properly, and for now this is a
  recipe to copy".
- Change YC NB3 opening to: "In week 2 you copied one class as a recipe (`ReportPDF`). This notebook
  explains what that block was, starting from nothing." Use `ReportPDF(FPDF)` as a second example of
  inheritance and overriding in YC NB4 s1 or s2 (one sentence).

**A5. `fig, ax` is taught once, in week 4. (MOM NB1 s8; OPT §4.0, NB1 s3, Q9; ER §4; YC §4.0; PO §3.2)**
- OPT §4.0: "`fig, axes = plt.subplots(...)` ... introduced in notebook 1 section 3"; Q9: "taught here
  at first use because no earlier week is committed to it". MOM NB1 s8 is committed to it.
- Change OPT NB1 s3: the "Two charts side by side" box becomes a three-line reminder pointing to
  MOM NB1 s8. Course rule to put in every blueprint's common rules: weeks 1 to 3 use the `plt.`
  interface only (ER and YC already do); week 4 teaches `fig, ax`; weeks 5 and 6 use `plt.` for one
  chart and `fig, ax` for panels. PO §3.2 "Charts are drawn in the notebooks with the `plt.` interface
  taught in FM_intro notebook 8" is compatible and needs no change.

**A6. `axis=` is used in week 4 before week 5 teaches it. (MOM NB1 s7, NB4 s1 and s4, NB4 exercise 5; PO NB1 s6)**
- MOM uses `pd.concat([...], axis=1)`, `prices.dropna(axis=1)`, `.sum(axis=1)` and
  `prices_full.pct_change().mean(axis=1)`. Week 1 never explains `axis`. PO NB1 s6 teaches it
  ("`axis=`: `returns_array.mean(axis=0)` has shape `(12,)` ...").
- Change: MOM NB1 s7 adds a two-sentence first-use note ("`axis=1` means work across the columns; week
  5 treats this properly") and MOM's first-use list in §1 adds `axis=`. PO NB1 s6 keeps the full NumPy
  treatment and adds "you used `axis=1` on DataFrames in week 4".

**A7. Functions with the same name and different behaviour in different weeks. (ER §3, YC §3.1 and NB3 s10, MOM §3, PO §3.2, OPT §3.5)**

| Name | Week and behaviour | Change |
|---|---|---|
| `sharpe_ratio` | MOM: `(returns, risk_free_rate=0.0, periods_per_year=252)` on a return series. PO: `(weights, mu, cov, rf)`, "`rf` has no default" | Rename PO's to `portfolio_sharpe_ratio` (it then matches `portfolio_return`, `portfolio_volatility`, `portfolio_stats`); name the argument `risk_free_rate` in both weeks; notebook variable `rf` can stay |
| `simple_returns`, `log_returns` | MOM: "first row `NaN`". PO: "`prices.pct_change().dropna()`" | Keep both; first line of each docstring says which; PO NB1 s4 adds one sentence ("week 4 kept the empty first row so returns lined up with prices; here we drop it") |
| `load_prices` | ER `(tickers=None, start=None, end=None, adjusted=False, live=False)`; MOM `(name, tickers=None, start=None, end=None)`; PO `(path="data/asx_prices.csv")`, "gaps forward-filled" | Keep the three signatures (one loader per week) but fix a common contract: `DatetimeIndex` named `Date`, module-relative data folder, and never fill. PO moves the `ffill` out of `load_prices` into NB1 s3 and the standard opening cell (`prices = pt.load_prices().ffill()`), or keeps it and says so in bold in the docstring and `data/README.md`. ER and MOM both say missing values are "never filled" |
| `download_prices` | MOM: Yahoo tickers (`"CBA.AX"`), raises `RuntimeError` if empty. PO: "ASX codes without suffix", raises `ValueError` | Rename PO's to `download_asx_prices(codes, start, end)` so nobody passes `"BHP.AX"` and requests `BHP.AX.AX`; same exception type in both (`RuntimeError`) |
| `present_value` | ER `dcf.present_value(cash_flows, rate)`: annual compounding on a list. YC NB3 s10 notebook function `present_value(cash_flows, zero_rate)`: continuous, takes a `CashFlows` object | Rename YC's notebook function `present_value_flat_rate` |
| `discount_factor`, `zero_rate` | YC `rate_tools.discount_factor(zero_rate, years)`. OPT `discounting.discount_factor(T, curve=None, flat_rate=None)` and `zero_rate(T, curve, flat_rate)`. Both are importable in week 6 because the package ships `rate_tools` | Rename OPT's `curve_discount_factor` and `curve_zero_rate` |
| data folder | ER and MOM: `DATA_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "data")`. PO and OPT: default paths relative to the working directory | PO and OPT adopt the `DATA_DIR` pattern |
| live-data switch | ER `LIVE = False`; MOM, PO, OPT `USE_LIVE_DATA = False` | ER uses `USE_LIVE_DATA` (the loaders' `live=` argument stays) |
| `TRADING_DAYS` | MOM and PO: 252 | Agrees |

**A8. Week 4's ASX snapshot must be cut from the same download as weeks 2, 5 and 6. (MOM §2.2)**
- MOM: "trial shape 4,045 rows by 6 columns ... A cached copy of the 23 December 2026 download may
  still exist". ER, PO and OPT have built files and they agree (checked above). Yahoo's adjusted prices
  change with every dividend, so a later download would give a different "CBA" in week 4 than in
  week 5.
- Change: MOM stage 0 builds `data/asx_prices.csv` from the cached 23 December 2026 download and adds
  a check to `tests/test_snapshot.py` or `tools/build_data.py`: for `BHP.AX`, `CBA.AX`, `CSL.AX`,
  `WES.AX`, `WOW.AX` from 2015-12-31 to 2025-12-31 the values equal PO's `data/asx_prices.csv` to
  1e-4. If the cache is gone, all four equity snapshots are rebuilt on one day and every blueprint's
  number table is recomputed. Each `data/README.md` gives the same retrieval date.

**A9. One devcontainer. (ER §2.4, YC §2.1, MOM §2.4, PO §2.5, OPT §2.2)**
- ER: `mcr.microsoft.com/devcontainers/python:3.13`; YC: default 3.13; MOM, PO, OPT: `python:3.12`.
  ER, PO and OPT computed every number on Python 3.13.
- Change: all five use the file below (only `name` differs). FM_intro has no devcontainer; adding the
  same file there is a cross-repository action for the owner.

```json
{
  "name": "<repository name>",
  "image": "mcr.microsoft.com/devcontainers/python:3.13",
  "postCreateCommand": "pip install -r requirements.txt",
  "customizations": {
    "vscode": { "extensions": ["ms-python.python", "ms-toolsai.jupyter"] }
  }
}
```

**A10. One requirements pattern. (ER §2.4, YC §2.1, MOM §2.4, PO §2.5, OPT §2.1)**

| Package | Week 1 | ER (2) | YC (3) | MOM (4) | PO (5) | OPT (6) |
|---|---|---|---|---|---|---|
| ipykernel | yes | yes | yes | yes | yes | yes |
| pandas | yes | >=2.2 | >=2.2 | >=2.2 | >=2.2 | no bound |
| numpy | yes | >=2.0 | >=2.0 | >=2.0 | >=2.0 | no bound |
| matplotlib | yes | >=3.8 | >=3.8 | no bound | >=3.8 | no bound |
| scipy | yes | absent | >=1.11 | no bound | >=1.11 | no bound |
| pytest | absent | absent | >=8 | no bound | >=7.0 | no bound |
| yfinance | yes | >=1.0 | absent | >=0.2.51 | >=0.2.50 | no bound |
| requests | yes | yes | absent | yes | absent | absent |
| lxml | yes | yes | absent | yes | absent | absent |
| fpdf2 | yes | >=2.8 | | | | |
| openpyxl | | >=3.1 | | | | |
| nbconvert | | | | yes | | |
| seaborn | yes | | | | >=0.13 | |
| ipywidgets | yes | dropped (D10) | | | >=8.0 | |
| scikit-learn | yes | | | | | |
| fm-yield-curve (Git) | | | | | | yes |

- Change: every week starts with the same core block, then its extras under a comment line:
  `ipykernel`, `numpy>=2.0`, `pandas>=2.2`, `matplotlib>=3.8`, `scipy>=1.11`, `pytest>=8`, and
  `yfinance>=1.0` where the week downloads (2, 4, 5, 6; all four were tested on 1.9.0). Extras: ER
  `requests`, `lxml`, `fpdf2>=2.8`, `openpyxl>=3.1`; MOM `requests`, `lxml`, `nbconvert`; PO
  `seaborn>=0.13`, `ipywidgets>=8.0`; OPT the Git line. ER gains `scipy` and `pytest` only if the
  coordinator wants the block identical (it imports neither; harmless).
- Needless divergence to remove: three different yfinance bounds; three different pytest bounds; OPT
  with no bounds at all. `seaborn` (one heat map) and `ipywidgets` (one optional slider) in PO are
  defensible because week 1 installs both; keep, or replace the heat map with `plt.imshow` and drop
  `seaborn`.

**A11. One AI policy paragraph and one "Using AI well" format.** Texts are in Part 3. Current state:

| Week | Policy paragraph | "Using AI well" section | Parts |
|---|---|---|---|
| ER | §7.3, names "GitHub Copilot, ChatGPT or Claude", disclosure in `AI_USE.md` | NB3 s9 "Using AI well" | task, how to specify, known value, when it fails (4) |
| YC | §4.9, disclosure "which tool, for which parts, and what you checked or changed" | NB7 s7 "Using AI well" | Task, How to specify, Known value, **Write the test first**, When it fails, **Disclose** (6) |
| MOM | §7.4, disclosure in 'a short "AI use" note' | NB6 s8 "Using AI well: specify, check, repair" | 4 |
| PO | §2.4 item 7 | NB3 s12 "Using AI well this week" | 4 |
| OPT | §4.9 item 5 | NB2 s9 "Using AI well" | 4 |

- Exactly one section per week in all five: agrees with the brief.
- Change: all five use the heading "Using AI well" and the four bold labels in Part 3. YC folds "Write
  the test first" into the known-value part and "Disclose" into the closing policy sentence. YC §4.0
  ("each notebook's 'Before you start' has the single line 'AI assistants: see the policy in the
  README.'") is dropped, because no other week does it. All five READMEs and the ER, MOM task sheets
  use the Part 3 paragraph word for word.

### Group 2: definitions and conventions

**A12. Sharpe ratio: same formula, two risk-free rates, and week 5 unsure whether week 4 defines it. (MOM §3.4, NB6 s4; PO §2.4 item 3, NB2 s8, Q7)**
- MOM: "`(returns.mean() * periods_per_year - risk_free_rate) / annualised_volatility(...)`", arithmetic
  mean, `RISK_FREE_RATE = 0.0` "stated as a simplification for this week (week 5 uses a sourced rate)".
- PO: `(mu_p - r_f) / sigma_p` with `mu` "the arithmetic mean of daily simple returns times 252";
  `RISK_FREE_RATE = 0.02`, "the average of the RBA cash rate target over January 2016 to December 2025
  (1.97%, rounded) ... table F1.1 ... as published 1 December 2026". PO §2.4: "the Sharpe ratio as a
  performance measure if that week defines it".
- The formulas agree (arithmetic, 252, sample standard deviation). Changes: PO §2.4 and Q7 become
  definite ("week 4 notebook 6 defined the Sharpe ratio"); PO NB2 s8 is retitled from "A first look at
  the Sharpe ratio" to a recall, and states the two differences: week 4 measured a realised ratio with
  the risk-free rate set to zero, week 5 uses expected returns and 2.0%. MOM NB6 s4 adds one sentence
  on size: subtracting 2% a year lowers the CBA buy-and-hold ratio by about 0.02 / 0.202, about 0.10.
- Other risk-free numbers in the course, each already labelled, no change needed: ER DCF 4%
  (illustrative), YC cash rate target 4.85% on 16 December 2026 (context), OPT `r = 0.05` (standard
  example) and 4% (illustrative BHP), MOM NB7 French `rf` (monthly decimal column, not an annual rate:
  say so in MOM NB3 s3 where `factors` is first shown).

**A13. CAGR is computed two ways. (MOM §3.4; PO NB1 s5 and inputs table)**
- MOM: "`cagr` ... `(1 + total_return) ** (periods_per_year / n) - 1`".
- PO: "compound growth rate (5.5143 ** (1/10) - 1) 18.62%" using calendar years; the table column is
  "compound rate".
- With week 4's formula the BHP figure is 5.5143 ** (252 / 2530) - 1 = 18.54% (my arithmetic), not
  18.62%.
- Change: PO calls it CAGR, uses week 4's convention, and recomputes that column; or keeps calendar
  years and says in NB1 s5 "week 4 annualised with 252 trading days; ten calendar years gives 18.62%".
  The first is simpler because PO already says "252 is the convention".

**A14. Simple against log returns and the half-variance drag are taught three times. (MOM NB1 s3; PO NB1 s4 and s5; OPT NB4 s2 and s4)**
- All three agree that simple returns are the default for portfolios and log returns add over time.
  MOM: "Rule for the week: simple returns ... log returns appear again in week 6". PO repeats the
  demonstration and adds `sigma^2 / 2`. OPT NB4 s4 derives "minus half sigma squared" again from
  "up 10% then down 10%".
- Change: MOM owns "simple returns compound, log returns add" (as written). PO NB1 s4 keeps only
  "Fact 2, across assets" in full and points to MOM for fact 1; PO NB1 s5 owns arithmetic mean against
  compound rate and `sigma^2 / 2`. OPT NB4 s4 opens with a pointer to PO NB1 s5 (BHP 20.92% against
  17.01%) and spends its time on mean against median. Saves about 10 minutes in each of weeks 5 and 6.
  MOM's sentence "log returns appear again in week 6" becomes "in weeks 5 and 6".

**A15. Annualisation and day counts.**
- 252 trading days and `sqrt(252)` in ER §3.6, MOM §3 and §5.1, PO §3.1, OPT NB4 s9: agree. Sample
  standard deviation (`ddof=1`) in all: agree.
- The reason for the square root is explained in PO NB1 s5 and OPT NB2 s4, and assumed in ER NB1 s5
  ("Recap of annualised volatility with a pointer to FM_intro notebook 8") and MOM NB1 s5
  ("annualisation from notebook 8"). Week 1 gives one sentence and one line of code. Change: ER NB1 s5
  adds two sentences (variance adds over days if daily returns are uncorrelated); weeks 4 to 6 point
  back.
- Time to maturity uses calendar days over 365 in YC (bills) and OPT (`T = days_to_expiry / 365`).
  Change: OPT NB6 s3 adds one sentence: "returns statistics use 252 trading days; time to expiry uses
  calendar days over 365, as bill maturities did in week 3".

**A16. Adjusted and unadjusted closes, and column names. (ER §2.3; MOM §2.2; PO §2.2; OPT §2.3)**

| Week | File | Basis | Price column names | Range |
|---|---|---|---|---|
| 1 | `sample_data/bhp_prices.csv` | adjusted, 2 dp | `Close` (with Open, High, Low, Volume) | 2024 |
| 2 | `prices_close.csv`, `prices_adj_close.csv` | both, `auto_adjust=False` | `BHP.AX`, `CBA.AX`, `^AXJO` | 2016-12-01 to 2026-12-22 |
| 4 | `asx_prices.csv` | adjusted | `BHP.AX`, `CBA.AX`, `CSL.AX`, `WES.AX`, `WOW.AX`, `STW.AX` | 2010-01-04 to 2025-12-31 |
| 5 | `asx_prices.csv` | adjusted, loader forward-fills | `BHP`, `CBA`, ... `VAF`, `GOLD` (no suffix) | 2015-12-31 to 2025-12-31 |
| 6 | `bhp_prices.csv` | adjusted | `Close` | 2021-01-04 to 2025-12-31 |

- The data agree where they overlap. The labels do not: the same file name `data/asx_prices.csv` has
  different columns in weeks 4 and 5, and week 6 calls an adjusted series `Close` one month after week
  2 taught (ER NB1 s4) that `Close` with `auto_adjust=False` is the unadjusted price.
- Change: (a) every `data/README.md` states the basis in the fixed words of the Part 3 template;
  (b) OPT renames the column `BHP.AX` (the course's convention for a ticker column) or keeps `Close`
  and adds to NB4 s9 "this `Close` is the adjusted close: see week 2 notebook 1 section 4";
  (c) PO either adopts `.AX` column names (no number changes; the SHA-256 and labels do) or keeps
  short codes and says in NB1 s2 "week 4's file used Yahoo tickers; this one uses ASX codes".
  Recommended: (b) rename, (c) keep short codes with the sentence.
- BHP's annualised volatility is 27.2% in week 2 (unadjusted, 2016-12 to 2026-12), 27.94% in week 5
  (adjusted, 2016 to 2025) and 25.5% in week 6 (log returns, 2021 to 2025). All correct for their
  sample (recomputed here: 27.15%, 27.94%, 25.54%). Each should name its sample where the number is
  printed; OPT NB4 s9 can add "week 5 found 27.9% over ten years".

**A17. Rebasing. (ER §5; MOM §5.1; week 1)**
- ER glossary: "**rebased price** ... Not called an 'index'." MOM §5.1 says the same and rebases to 1.
  Week 1 notebook 8 labels the axis `"Index (first day = 100)"`.
- Change: none in the five blueprints (MOM already says "to 1 this week ... week 1 rebased to 100").
  Cross-repository note for FM_intro: change that axis label to "Rebased price (first day = 100)".

**A18. Compounding symbols.** YC §5.1 (`y`, `z(t)`, `DF(t)`, continuous zero rates) and OPT §5.1
(`r`, `DF(T)`, `z(T)`, "week 3") agree, and both agree with week 1's `exp(-r * T)`. PO §5.1 says its
`rf` is a simple annual rate: fine. One clash inside ER §5: "tax rate `t`" and the time index `t` in
`cf_t / (1 + rate) ** t`. Change: write the tax rate as `tax_rate` in ER formulas.

**A19. Black-Scholes.** OPT §3.1 keeps `black_scholes_call(S, K, T, r, sigma)` returning
`(price, delta)` with week 1's assumptions sentence word for word: complies with C9. Two notes, no
change needed: the return type becomes `np.float64`; `black_scholes_put` returns a tuple where week 1
exercise 5 returned a price (OPT Q5, said in NB3 s1).

**A20. Seeds and generators.** `np.random.default_rng(42)` passed explicitly in PO §4 and OPT §4.0
(and seed 1 for one study); week 1 uses `default_rng(seed=42)`; ER uses seed 2027 only in the
maintainers' data script. Agrees with C7. No change.

**A21. Statistics used before they are defined inside week 4. (MOM NB3 s3, NB5 s7, NB7 s3)**
- NB3 s3 shows "mean monthly return and t-statistic by period"; the formula first appears in NB5 s7
  and the explanation in NB7 s3 ("`t = estimate / standard error`"). No earlier week teaches a
  t-statistic.
- Change: NB3 s3 adds three sentences at first use (standard error of a mean, t as the mean divided
  by it, "about 2 or more is the usual threshold"); NB5 and NB7 point back.

**A22. In-sample and out-of-sample. (PO NB4 "Before you start"; MOM NB2 exercise 2, NB6 exercise 5)**
- PO: "FM_momentum (in-sample against out-of-sample, look-ahead bias, `rolling`)". In MOM the idea
  appears only in two exercises, one marked harder.
- Change: PO NB4 s4 defines the two terms itself (its glossary already does) and the pointer becomes
  "week 4 notebook 6 exercise 5 met the idea".

**A23. `brentq` chain.** Consistent: ER NB3 s8 solves by grid and points forward ("week 3 introduces
`scipy.optimize.brentq`"); YC NB4 s4 introduces it; MOM NB6 s7 and the lab point back; PO NB3 "Before
you start" points back; OPT NB6 s2 recaps. One sentence to fix in YC NB4 s4: "`scipy.optimize` returns
in week 5 (best portfolio) and week 6 (implied volatility)" should add "week 4 (break-even trading
cost)". `scipy.optimize.minimize` is taught only in PO NB3 s5: nothing else uses it.

**A24. Small first-use gaps.**
- ER uses `np.isclose` and `np.allclose` in asserts (NB1 s5, NB2 s5, NB3 s4) without listing them in
  §4 "teaches at first use". Week 1 shows `np.isclose` only inside one exercise solution. Add them to
  the list (NB1 s5). YC's `math.isclose` introduction (NB1 s5) can then say "the plain-Python
  counterpart of `np.isclose`".
- OPT NB2 s7 uses `scipy.stats.binom.pmf` and "bell-shaped" one notebook before OPT NB3 s3 teaches
  the normal distribution, and `binom.pmf` is not in the §4.0 list of new Python. Add it to the list
  with one line, or compute the node probabilities with `math.comb`.
- Type hints: none are taught anywhere and YC §3 and MOM §3 forbid them in code; the only student-
  facing hints are the kept stubs in the MOM lab, which get one line of explanation (MOM §7.3 step 0).
  Consistent. Add the "no type hints" rule to ER §3, PO §3 and OPT §3 so builders do not add them.
- `zip` and `enumerate`: taught in YC NB2 s1 and NB3 s9; ER, MOM, PO and OPT do not use them. PO §4
  avoids them on purpose ("rather than with `zip` or `enumerate` loops"); it may now use them. No
  change required.

### Group 3: repository conventions

**A25. Test configuration and command. (YC §3.5; MOM §3.6; PO §2.1; OPT §2)**
- YC: `[tool.pytest.ini_options] pythonpath = ["."]` in `pyproject.toml`. PO: `pytest.ini` with
  `pythonpath = .`. OPT: "Run with `python3 -m pytest`". MOM: "run with `pytest` from the repository
  root" and no configuration, so `import backtest_tools` from `tests/` may fail.
- Change: MOM and OPT add the same `pytest.ini` as PO; every README gives the one command
  `python3 -m pytest`.

**A26. Where the data-building script lives.** ER `tools/make_data.py`; YC and MOM
`tools/build_data.py`; PO `data/download_snapshot.py`; OPT none (the call is in the blueprint only).
Change: `tools/build_data.py` in all five (ER renames, PO moves, OPT adds a ten-line script with the
BHP call and the md5 checks). `tools/` is for maintainers and is said so in each README.

**A27. `.gitignore`.** ER: FM_intro's list. YC: "keeps `output/`, `.env`, `*.egg-info/`,
`.pytest_cache/`" (not spelled out). MOM: omits `*.pyc`, `*.pdf`, `*.html`, adds `.DS_Store`,
`*.slides.html`. PO and OPT: FM_intro's list plus `.pytest_cache/`. Change: one core list in all five
(`output/`, `*.html`, `*.pdf`, `__pycache__/`, `*.pyc`, `.ipynb_checkpoints/`, `.venv/`, `.env`,
`.pytest_cache/`, `.DS_Store`), plus YC `*.egg-info/` and `build/`.

**A28. README sections and week pointers.**

| Week | "Where this fits" | Before | After | Last notebook's "Next" |
|---|---|---|---|---|
| ER | §7.1 item 2 | FM_intro: correct | FM_yield_curve: correct | not specified for NB6 |
| YC | none (§4.9 has "who it is for and prerequisites") | weeks 1 and 2: correct | not stated | NB7 s8 mentions week 6 only |
| MOM | §2.5 item 2 | FM_yield_curve: correct | FM_portfolio_optimisation: correct | "the lab, then the assessment; week 5": correct |
| PO | §2.4 item 2 | FM_momentum: correct | FM_options: correct | NB4 s9: FM_options: correct |
| OPT | §4.9 item 2 | all five listed: correct | none ("Week 6 of 6") | not specified for NB7 |

- Change: YC adds "Where this fits: week 3 of 6. Before: FM_equity_research. After: FM_momentum" and
  NB7 "Next" names FM_momentum. ER NB6 "Next" names `task_sheet.ipynb` and then FM_yield_curve. OPT
  NB7 "Next" names the optional notebook 8 and says a risk module follows later, without naming a
  repository (C17 location is open).
- One README order for all five: title and paragraph; Where this fits; Before you start; Getting
  started in a Codespace; Contents with times (core and optional in separate columns, see Part 2);
  Data; Using AI assistants; Getting help; Glossary additions; Licence. MOM's "What changed" section
  and OPT §4.9 item 8 "Notes for the course owner" belong in the pull request description, not a
  student README; remove them from the README outlines.

**A29. Snapshot policy and `data/README.md`.** All five default to committed files and keep live
calls optional: agrees with C8. Differences: missing values are never filled in ER and MOM files and
loaders, while PO's loader fills (A7); ER guards live cells with `if LIVE:`, the others with
`USE_LIVE_DATA` (A7). The five `data/README.md` descriptions each use a different layout: adopt the
template in Part 3.

**A30. How solutions are hidden.** All five use `<details><summary>Solution</summary>` with executed
code: agrees with C6. Assessed work: ER task sheet has no code; MOM lab solutions sit in a separate
commit that is withheld by default; YC, PO and OPT hold no assessed work. No change.

**A31. Numbering, folders, modules.** Notebooks are numbered from 1 in all five; `data/` and a
gitignored `output/` in all five. Module naming is by content in ER (4 files), YC (3, names fixed by
C2) and OPT (5), and `<topic>_tools.py` in MOM and PO: acceptable. MOM keeps `Lab/` and `Assessment/`
capitalised (MOM Q7): acceptable, it is the only week with those folders.

### Group 4: decisions compliance, assessment and facts

**A32. Published course code overlaps assessed criteria; the owner must rule before release. (ER §3.2 to §3.4, §7.5; MOM §3.3, §7.2 item I)**
- ER: the 2025 weights give 20% to "key ratios through an API, computed in functions imported from a
  `.py` file" and 20% to the PDF; the rewrite publishes `ratios.py`, `dcf.py` and
  `report_tools.build_report`. ER Q2 says so and writes a default into the sheet ("reuse is allowed if
  acknowledged").
- MOM: "`backtest_tools.py` contains a general `backtest_signal(prices, signal)`, `count_trades` and
  `plot_trades`. If teams may import it, Part A Step 2 ('Backtest framework') is done for them".
- Neither is a solution for an allocated company or an assessed indicator, and both follow owner
  decisions (C13, C14, ER D11, MOM decision 4). But both change what the criteria measure. Change:
  ER does not write its reuse default into the task sheet as a rule; it goes in the "Owner to confirm"
  box only, as MOM does. Raise both as one owner question (Part 4, O2).

**A33. ER's task sheet adds requirements beyond the register. (ER §7.2)**
- Covered by decisions: required-content list (D16), "internally consistent valuation" wording (D13),
  illustrative target history (D15), permitted-source table (D9), disclaimer footer (D14).
- Not covered, and written as rules: "at least four dated targets"; "a forecast of at least five years
  of free cash flow"; "one branch and one pull request per milestone ... no direct commits to `main`";
  "every member has merged pull requests"; the report "builds ... with no network"; `AI_USE.md` with a
  fixed table; the driver notebook name `analyst_report.ipynb`.
- Change: present these as guidance ("we suggest") or move them into the "Owner to confirm" box.
  The brief says marking criteria are never changed.

**A34. Places where a blueprint departs from `COURSE_DECISIONS.md`.**

| Blueprint | Decision | Departure | Better? | Register change |
|---|---|---|---|---|
| OPT §9 item 1 | D3: implied volatility in the optional notebook | Implied volatility is core (NB6) | Yes: C15 and C16 require it | D3 should read "other Greeks, implied volatility surfaces, delta hedging, barrier and further Asian options" |
| OPT §9 item 2, NB7 | C16: "the week 3 curve discounts option payoffs" | An invented curve is used; S&P 500 discount factors come from parity | The parity part is better. The invented curve is not (A2) | C16 adds: "the Australian curve is used on the illustrative examples; the S&P 500 exercise takes discount factors from put-call parity" |
| PO Q2, NB4 s7 | C18: "2022 bond and equity falls" | Framed as "bonds stopped cushioning shares, 2021 to 2022": the ten-share basket rose 9.6% in 2022 and the S&P/ASX 200 total return was about -1.1% | Yes: the register's wording is not true of Australian data | C18 week 5 should read "the 2021 to 2022 breakdown of the bond-share hedge" |
| YC §3.2, Q2 | Decision 5: "Add PEP 8 aliases (`BankBill`)" | `BankBill` is the class and `Bank_bill` the alias, so `Bank_bill.__name__` becomes `"BankBill"` | Probably, but only the owner can know whether lab code tests the name | Decision 5 should state the direction once the owner answers |
| YC Q6 | Decision 14(b): "bills priced on actual/365 by days" | Days are taught (NB1, NB4) but the core bootstrap uses 0.25 and 0.5 years, because day-based bills break the simple bootstrap of decision 13 | Yes, and it is explained | Decision 14 adds "the bootstrap uses a half-year grid; the difference is an exercise" |
| MOM Q1, Q2 | C14: "a ... bridging notebook"; decision 6 | Two bridging notebooks; `chained_windows` added so there is a return series to measure | Yes | None needed |
| MOM §7.1 | Decisions 7 and 8: brief not changed | Adds a "Before you start" cell and an "AI use" cell | Allowed by C5; flagged as item K | None |
| ER §4.3 | C15 thread 1 | No `scipy.optimize` in week 2 (a grid search with a forward pointer) | Yes: the brief says "where the week has a natural use", and it keeps week 3's introduction intact | None |

- No blueprint reproduces a secret; ER §2.2 and MOM §2.4 forbid copying the committed keys. No
  blueprint removes or renames an importable public name: ER, MOM and PO have no `.py` on `main`; YC
  keeps every name; OPT keeps `black_scholes.black_scholes`; MOM keeps the lab's function names.
  Behaviour (not names) changes in YC (§7 box item 1) and OPT (Q2): both listed for the owner.
- Risk module (C17): MOM teaches drawdown and maximum drawdown in full (NB6 s5) and PO NB4 s7 says
  "the risk module later in the course treats it properly". The brief only forbids pre-empting VaR, so
  this complies; PO's sentence should say "week 4 measured drawdown; the risk module returns to it".

**A35. Statements that must be confirmed or softened before a builder writes them as fact.**
Each blueprint already keeps a list; these are the items still presented as fact in teaching text or
code:

| Blueprint | Statement | Status in the blueprint | Change |
|---|---|---|---|
| ER NB2 s7, `ratios.calculate_grossed_up_yield(..., company_tax_rate=0.30)` | Company tax rate 30% and the gross-up formula | "To be confirmed against the ATO" | Confirm before build, or call the rate illustrative in the text and docstring |
| ER NB2 s5 | "CSL and ResMed are others" (US dollar reporters) | "not rechecked here" | Confirm or drop the names |
| ER NB1 s1, glossary | `^AXJO` is a price index | "to be confirmed against S&P Dow Jones Indices" | Confirm; until then "behaves as a price index in this data" |
| MOM NB3 s1, s8 | Average fees "about 1.35% and 16%"; Driehaus founded his firm in 1982 and died in March 2021 | Credited to the review; not in MOM's fact-status table | Add both to a status table with the source, or omit |
| OPT NB1 s2 | "exchange-traded options on individual shares are usually American; index options are usually European" | Hedged wording, source not confirmed (Q4c) | Confirm against ASX and Cboe specifications or cut to the definitions |
| OPT NB5 s8 | "averaging is how many commodity and currency contracts are settled" | "general statement; keep it this general" | Still a market-practice claim: confirm or remove |
| OPT NB1 s1 | contract size 100 shares | marked to be confirmed | Keep the marker; label illustrative |
| PO NB4 s6 | DeMiguel, Garlappi and Uppal (2009) | "To be confirmed against the source" | As the blueprint says: omit if not confirmed |
| YC NB7 s5 | Silicon Valley Bank facts 1 to 8 | Confirmed only from a tool's summary of the Federal Reserve page | As the blueprint says: builder opens the page and cites the URL |

### Group 5: smaller consistency points

**A36.** OPT NB4 "Before you start" and NB2 s4 cite week 1 for log returns and `sqrt(252)`; week 1
gives each one line. After A14 and A15 the pointers should name week 4 (returns) and week 2
(annualising) as well.

**A37.** Illustrative share prices: YC NB3 exercise 1 uses `Holding("BHP.AX", 200, 45.20)` and
`("CBA.AX", 50, 118.40)`; OPT uses BHP at 45.00; ER's snapshot has last closes of 57.55 and 158.74 on
22 December 2026. All are labelled illustrative. Optional change: YC and OPT use ER's two closes so a
student sees the same prices all course.

**A38.** ER §2.1 renames `LICENSE.txt` to `LICENSE` and keeps `.github/CODEOWNERS`; YC keeps
`CODEOWNERS` at the root; PO has none (Q6). Harmless; the owner may want one location.

**A39.** MOM §4.0 limits notebooks to 400 KB, PO §4 to 1 MB; ER, YC and OPT set no limit. Adopt
"under 1 MB, no cell prints more than 12 table rows" in all five.

**A40.** "Deliberate error" labels differ slightly: ER "Deliberate error"; YC "**The next cell raises
an error on purpose.**" plus `# Deliberate error: ...`; MOM "This cell is wrong on purpose"; OPT "**This
cell raises an error on purpose**". Use YC's pair (sentence before, comment on the first line) for a
cell that raises, and MOM's sentence for a cell that runs but is wrong.

**A41.** Word choices that differ between weeks for one thing: "share" (OPT rule, PO rule) against
"stock" in ER's variable `stock` and chart label; "expiry" (OPT) against "maturity" (YC, for bonds):
fine. "Feasible set", "equity curve", "rebased" are each used in one sense. Change: ER
`save_price_chart(stock, index, ...)` keeps its argument names but prose says "share".

---

## Part 2. Workload

Minutes per notebook as stated in the blueprints.

| Week | NB1 | NB2 | NB3 | NB4 | NB5 | NB6 | NB7 | NB8 | Core total | Extra |
|---|---|---|---|---|---|---|---|---|---|---|
| 2 ER | 100 | 100 | 110 | 90 | 45 | 80 | | | 525 min = 8.75 h | task sheet 20 min; assessed task |
| 3 YC | 75 | 75 | 90 | 110 | 90 | 100 | 90 | | 630 min = 10.5 h | about 1 h of that already marked optional |
| 4 MOM | 90 | 90 | 60 | 90 | 90 | 75 | 75 | | 570 min = 9.5 h | lab 90 min; assessment |
| 5 PO | 90 | 75 | 150 | 90 | | | | | 405 min = 6.75 h (7 h with setup) | none |
| 6 OPT | 75 | 105 | 90 | 80 | 100 | 90 | 45 | (120 optional) | 585 min = 9.75 h | NB8 2 h optional |

Proposals to bring each core to about 8 hours. The minutes saved are my estimates, not measured.

| Week | Mark optional | Saves | Core after | What is lost |
|---|---|---|---|---|
| 2 | NB5 (fpdf2 layout guide) becomes "read when your team builds the report", not core self-study | 45 | 8.0 h | Header, footer, DataFrame table and two-column layout for students who do not take the layout workstream; NB6 still calls `build_report` for everyone |
| 3 | Exercises 4 and 5 in every notebook (YC already marks each exercise 5 "harder"); NB6 s10 and exercise 5 (general bootstrap, already optional); NB7 s4 (rule of thumb and convexity); the off-curve bond example in NB6 s9 | about 135 | about 8.25 h | Netting exercise, bisection solver, forward bank bill class, node bumps, convexity named. Not to be cut: NB3 and NB4 (classes), NB6 s1 to s8, NB7 s5 (C18) to s7 (`pytest`, AI) |
| 4 | NB3 s1 and s8 (industry context, Driehaus); NB4 s2 (already optional); NB5 exercise 5 (stretch, decision 6); exercise 5 of NB1, NB2 and NB7; and count the lab as timetabled class time, not self-study | about 85 | about 8.1 h plus lab | Monthly overlapping-cohort rebalancing, the class-wrapping exercise, sub-period alpha. Keep NB6 exercise 5 (in-sample against out-of-sample): week 5 leans on it |
| 5 | Nothing. NB3 s13 (closed forms) is already optional. Split NB3 at section 7 into two sittings (PO Q10) without changing the total | 0 | 7 h | Nothing. Week 5 has about an hour of room; do not move content into it from weeks 3 or 4, because the order of ideas would break |
| 6 | NB7 s5 and s6 (Monte Carlo with the curve; the option market's own curve); NB4 s6 and the s4 derivation that A14 moves to week 5; NB5 s9 (Euler, already optional); NB6 s7 (four expiries: keep one); exercise 5 of each notebook | about 105 | about 8.0 h | Per-step forward drifts, the four-expiry comparison, the "find the bug" exercise in NB4 (the best checking exercise of the week: consider keeping it and dropping NB6 exercise 5 instead) |

A course-wide rule would make this visible: every README contents table has two time columns, "Core"
and "Optional", and every optional section or exercise carries "(optional)" in its heading.

---

## Part 3. Standard texts

### 3.1 AI policy paragraph (every README; ER and MOM task sheets; MOM lab)

Replace `N` with the week's notebook number (ER 3, YC 7, MOM 6, PO 3, OPT 2).

> **Using AI assistants.** In week 1 you were asked not to use AI coding assistants. From week 2
> onward you may use them, for example GitHub Copilot or a chat assistant, on two conditions. You must
> understand your code and be able to explain any line of it when asked. And anything you submit must
> say how you used AI: which tool, for what, and how you checked the result. Never paste API keys,
> passwords or other people's personal information into an assistant. Notebook N has a short section,
> "Using AI well", on how to specify a task, check the answer against a value you already know, and
> what to do when the answer is wrong.

Task sheets add one sentence saying where the statement goes. That sentence is the owner's to set
(ER proposes a file `AI_USE.md` with columns Date, Who, Tool, Used for, How it was checked; MOM
proposes 'a short "AI use" note'). Recommended single form: `AI_USE.md` in the team repository.

### 3.2 "Using AI well" section template (exactly one per week)

Heading: `## N. Using AI well`. About 15 minutes. Four parts with these bold labels, in this order,
then one closing line.

1. **The task.** One function from this week, named with its full signature.
2. **How to specify it.** What goes in, with types and units; what comes out; the method or definition
   in one line; the edge cases; what not to do (no new libraries, no changes to existing code). Shown
   as one weak prompt beside one specified prompt of about six lines.
3. **A known value to check against.** Two or three values from this week's notebooks, written as
   `assert` lines (or a `pytest` test from week 3 on) **before** the assistant is asked.
4. **When it fails.** Do not paste the error back and hope. Shrink to the smallest case that fails;
   compare intermediate numbers with the notebook; name this week's usual faults; give the assistant
   the failing check and its output; keep nothing you cannot explain line by line.

Closing line: "Say in your submission how you used the assistant: see the AI policy in the README."

| Week | Notebook and section | Task | Known values |
|---|---|---|---|
| 2 | NB3 s9 | `sensitivity_table(...)` | 3.6283; corners 3.8060 and 3.4583; level perpetuity 1,000 |
| 3 | NB7 s7 | `macaulay_duration(bond)` | 4.5482 years; modified 4.4516; single payment returns its maturity |
| 4 | NB6 s8 | `max_drawdown(returns)` | -0.5 for equity 100, 120, 90, 108, 60, 75; 0.0 for all-positive returns |
| 5 | NB3 s12 | `max_sharpe_weights(...)` | weights 1/3 and 2/3, Sharpe 0.5164; twelve assets 1.488 |
| 6 | NB2 s9 | American put on a CRR tree | European converges to 5.5735; American 6.0896 at 1,000 steps; `r = 0` equal |

### 3.3 `data/README.md` template

One block per file, in this order:

```text
### <file name>
What it is:        one sentence.
Source:            organisation and page or library call.
Retrieved:         date. (Snapshot date, if different: date.)
How it was made:   the exact call, or "python3 tools/build_data.py".
Shape:             rows by columns; first and last date.
Columns and units: each column, currency, decimals or per cent.
Price basis:       "adjusted close (dividends and splits; not the price that traded on the day)"
                   or "unadjusted close" or "not a price file".
Missing values:    how many and where; "left empty in the file, never filled".
Caveats:           terms of use, known traps, "illustrative" or "fictional" where it applies.
```

Then one closing paragraph common to all weeks: the notebooks run from these files; live downloads are
optional (`USE_LIVE_DATA = True`) and give different numbers; rerunning the build script changes the
numbers quoted in the notebooks.

---

## Part 4. Open questions, consolidated

### 4.1 Needs the course owner

| # | Question | Raised in |
|---|---|---|
| O1 | **FM_labs.** What does it import from FM_yield_curve and FM_options, and does it still hold a portfolio "Lab 11" and option lab 10A? The rewritten modules keep every name but change behaviour (time-0 node on every `ZeroCurve`, cash flows built automatically, `Bond(price=...)` solves for the yield, `coupon >= 1` raises, `Bank_bill.__name__`, `black_scholes(..., "Call")` now prices a call). FM_labs should be run against them before release | YC §7 items 1 to 3, Q2 to Q4; PO §7 item 2; OPT Q2, §7 item 5; MOM §2.1 |
| O2 | **May teams import the published course modules in assessed work?** Week 2: `ratios.py`, `dcf.py`, `report_tools.py` against the ratio and PDF criteria. Week 4: `backtest_tools.backtest_signal` against Part A Step 2 | ER Q2, §7.5; MOM §7.2 item I, Q9 |
| O3 | **Which labs and assessments run in 2026 and which are assessed?** The dip-buying lab (decides whether its solutions are published); week 3 labs whose titles overlap three practice exercises; any week 5 assessment; the 2025 "trading desk" project for week 6, which needs a basket option and an up-and-in barrier that the week does not teach | MOM §7.2 item J; YC §7 item 2; PO §7 item 1; OPT §7 items 1 and 5 |
| O4 | **Contradictions in the momentum brief**, each with options written out: execution convention (A), Part B functions and scoring (B), ROC units (C), presentation date (D), the object-oriented criterion (E), background claims (F), deliverables (G), team size, weights and common ticker (H) | MOM §7.2 |
| O5 | **Equity research task sheet**: due date, team size, rubric, the "forked repo" sentence against "new private repository", the three overlapping submission mechanisms, whether BHP, CBA and financials are excluded from allocation, template repository or Classroom, and the added rules in A33 | ER §7.5, Q1 |
| O6 | **Redistribution of committed data**: Yahoo price and statement snapshots (all four equity weeks); Ken French factor file; the S&P 500 option chain, whose source and download date are unrecorded; RBA attribution wording; the Wikipedia table | ER Q3; MOM Q4; OPT Q3; YC Q11 |
| O7 | **Revoke the committed NewsAPI keys** (C11) | ER Q5; MOM §7.2 item L |
| O8 | **Create the tag `v1.0.0`** on FM_yield_curve after its rewrite is merged | YC Q5; OPT Q1 |
| O9 | **Approve the AI paragraph (Part 3.1) and choose the disclosure form** (`AI_USE.md` recommended) | all five |
| O10 | **Disclaimer wording** on student reports: check with the university if certainty is wanted | ER §7.4, §7.5 |
| O11 | **Workload**: accept about 8 hours of core per week with the optional marking in Part 2? Is lab time counted as self-study? | ER Q12; YC Q1; MOM Q3; OPT Q7 |
| O12 | **Register wording**: D3 (FM_options), C16, C18 for week 5, yield curve decisions 5 and 14 (A34) | OPT §9; PO Q2; YC Q2, Q6 |
| O13 | **Risk-free rate for week 5**: 2.0% (average cash rate target over the sample) as designed, or a single dated rate (3.60% at the snapshot end) | PO Q1 |
| O14 | **Real RBA curve**: the only current short-end series are bank bill rates, so the teaching curve mixes bank and government paper and has a step between 6 months and 2 years. Keep and explain (recommended), or use government bonds only with an illustrative short end | YC Q7 |
| O15 | **Are the week 2 and week 4 lectures still presented live?** Week 2 no longer has a deck; week 4's notebook 3 still exports as slides | ER Q13; MOM §4.3 |
| O16 | **Changes needed in FM_intro** (outside the five repositories): replace `assets/commentary.txt` (unknown provenance); source for `stock_market.jpg`; one sentence in notebook 6 on the two unstated Black-Scholes assumptions; the axis label "Index (first day = 100)"; add the standard devcontainer | ER Q7; OPT Q8; A9; A17 |
| O17 | **Smaller owner calls**: CODEOWNERS for FM_portfolio_optimisation; whether MOM NB2 exercise 4 (52-week-high rule) is too close to the assessed indicators; a verified list of market makers if that table is wanted; whether `archive/Monte & Black Scholes.xlsx` is used in a lecture; the `sami/advanced_2026` draft; a CI job | PO Q6; MOM Q12, Q8; OPT §7 item 6; ER Q4; YC Q16 |

### 4.2 Can be settled by a default

| # | Question | Default |
|---|---|---|
| D1 | Tag name | `v1.0.0` (A1) |
| D2 | Which curve week 6 uses | A copy of week 3's `zero_curve_2026-12-16.csv` (A2) |
| D3 | Devcontainer image | `mcr.microsoft.com/devcontainers/python:3.13` (A9) |
| D4 | Requirements | Common core block with the bounds in A10; week extras below it |
| D5 | What earlier weeks teach (YC Q12, MOM Q11, PO Q7, OPT Q9) | Resolved by A3 to A6, A12, A22: week 2 `assert`, `raise`, `resample`, `rolling` (first look), adjusted prices; week 3 classes, `zip`, `enumerate`, `brentq`, `pytest`; week 4 `shift`, `ewm`, `fig, ax`, `axis=1` (first use), Sharpe ratio, short selling, beta; week 5 `axis=`, broadcasting, `@`, `minimize` |
| D6 | SciPy in week 2 (ER Q10) | No: grid search with a forward pointer |
| D7 | The `ReportPDF` class a week early (ER Q11) | Keep as a labelled recipe; week 3 refers back (A4) |
| D8 | Fictional company name clash (ER Q8) | Builder searches the ASX list and ASIC register; rename if needed |
| D9 | Snapshot ageing (ER Q9, PO Q11) | Refresh all snapshots together once a year and recompute the number tables |
| D10 | Maintainer-only `xlsxwriter` (ER Q14) | Not in `requirements.txt`; named in `tools/` |
| D11 | Links to FM_intro guides (ER Q6) | Link to `main`; the owner merges `content-review` first |
| D12 | `Bond` default `frequency=4`; yield and price both given (YC Q3, Q4) | Keep; every notebook passes `frequency` |
| D13 | Interpolated bootstrap inputs (YC Q8) | Labelled in the CSV, the data README and NB6 |
| D14 | IPython magics in YC NB7 (YC Q15) | Keep, one sentence each, writing only to `output/` |
| D15 | Two bridging notebooks; `chained_windows` (MOM Q1, Q2) | Keep both |
| D16 | Size of `ndx_prices.csv` (MOM Q5) | Plain CSV |
| D17 | Drift between trial and canonical values (MOM Q6) | Prose quotes canonical values only |
| D18 | `Lab/` and `Assessment/` capitalisation (MOM Q7) | Keep |
| D19 | Gold dominating the optimum; mixed out-of-sample evidence (PO Q3, Q4) | Keep; present both splits |
| D20 | Unaudited Yahoo adjusted prices (PO Q5) | Caveat in the data README; quote as "on Yahoo's adjusted prices" |
| D21 | Random stream stability (PO Q8, OPT Q11) | No simulated value in an `assert` beyond a standard-error tolerance; prose says "about" |
| D22 | `ipywidgets` output (PO Q9) | Optional cell after the static chart |
| D23 | Security names in week 5 (PO Q12) | Builder confirms on ASX or issuer pages; omit unconfirmed detail |
| D24 | `black_scholes_put` returns a tuple (OPT Q5) | Keep; said in NB3 s1 |
| D25 | The Git requirement line can fail offline (OPT Q6) | Keep one file with the comment; the fallback in `discounting.py` covers it |
| D26 | Facts awaiting a source (ER §9 table, YC Q9 and Q10, MOM NB3 list, PO NB4 table, OPT Q4) | The hedged wording each blueprint gives, plus the changes in A35; nothing unconfirmed is printed as fact |
| D27 | Renamed notebook files (OPT Q12, MOM §2.5 item 10) | Accept; the mapping goes in the pull request description |
| D28 | First-pass week 3 notebooks superseded (YC Q17) | Rewrite on top of commit `1c65943` |
