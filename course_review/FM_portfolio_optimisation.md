# Blueprint: FM_portfolio_optimisation (week 5)

Design document for the rebuild of `/home/user/FM_portfolio_optimisation`. Nothing in any repository was edited to produce it. Builders write the files listed here; the blueprint fixes every shared name, file, dataset and number so that notebooks built in parallel fit together.

**Amended 23 December 2026 after the cross-week check** (`blueprints/CROSS_CHECK.md`). The amendments are worked into the sections they touch; section 10 lists each one, where it landed, and the ones that needed no change. Where this document and `CROSS_CHECK.md` differ, this document is the specification for week 5.

**Work folder that goes with this blueprint** (builders copy from it; do not regenerate):

| Path | What it is |
|---|---|
| `/tmp/claude-0/s/423323922360/scratchpad/work/po_blueprint/reference/portfolio_tools.py` | Reference implementation of the shared module, written before the cross-week check. Copy to the repository root, then apply the six changes in section 3.5 (two renames, the `risk_free_rate` argument name, `DATA_DIR`, no filling in the loaders, `RuntimeError` from the download). No other change. |
| `/tmp/claude-0/s/423323922360/scratchpad/work/po_blueprint/reference/tests/test_portfolio_tools.py` | 12 pytest tests, all passing against the reference module as staged. Copy to `tests/`, then apply the test changes in section 3.5. All 12 must pass against the amended module. |
| `/tmp/claude-0/s/423323922360/scratchpad/work/po_blueprint/reference/pytest.ini` | Copy to the repository root. |
| `/tmp/claude-0/s/423323922360/scratchpad/work/po_blueprint/data/asx_prices.csv` | The price snapshot. Copy to `data/asx_prices.csv` byte for byte. 265,091 bytes, SHA-256 `210459e908155d1a77f14d67c6ae5995866f9bf907fee536aa3fa8c0cad02786`. |
| `/tmp/claude-0/s/423323922360/scratchpad/work/po_blueprint/scripts/` | The scripts that produced every number in this document (`make_snapshot.py`, `compute_numbers.py`, `compute_nb4.py`, `extra.py`, `exercises.py`). For checking, not for the repository. They call the staged reference module with its old names (`sharpe_ratio`, `rf`). |
| `/tmp/claude-0/s/423323922360/scratchpad/work/po_blueprint/rba/` | The RBA pages the risk-free rate and the cash-rate facts were read from (fetched 23 December 2026). |

**How the numbers were produced.** Prices were downloaded with yfinance 1.9.0 on 23 December 2026 (the download worked). Every figure marked "computed" below was calculated from the snapshot with the reference module under Python 3.13.18, numpy 2.5.5, pandas 3.1.2, scipy 1.18.1. Optimiser results are stable to the decimals shown (checked against 30 random starting points and against closed forms). Simulation results depend on NumPy's random stream: builders quote what their own run prints and report any difference from the figures here; they do not hard-code simulated values in `assert` statements (an `assert` on a simulated quantity is allowed only as an inequality or within a standard-error tolerance). The CAGR column of the notebook 1 inputs table and the 3.60% figures in notebook 3 exercise 2 were recomputed from the snapshot with the staged reference module when the amendments were applied.

**Rule for prose numbers.** A number written in markdown must come from the executed output of the cell above it. The figures in this blueprint are the expected values. If a builder's output differs by more than rounding, stop and report it; do not adjust the prose to hide it.

---

## 1. Week summary

Week 5 teaches mean-variance portfolio construction as a modelling exercise on real Australian data. The student starts from ten years of adjusted prices for ten large ASX shares, a bond ETF and a gold ETF; turns them into annualised expected returns and a covariance matrix; works the two-asset case by hand; then finds the minimum-variance and maximum-Sharpe portfolios and the efficient frontier with `scipy.optimize.minimize`, using random (Dirichlet) portfolios only as a picture of the feasible set. The last notebook shows what goes wrong: the inputs are noisy estimates, the "optimal" weights change completely between sub-periods, and the diversification that the covariance matrix promises can disappear, as it did in 2021 to 2022 when the bond fund stopped cushioning the shares.

Four notebooks replace the single `Lecture Material.ipynb`. Core student time is about **7 hours** (15 minutes of setup, then 1.5 + 1.25 + 2.5 + 1.5 hours = 6.75 hours of notebooks). The only optional material is notebook 3 section 13 (closed forms, about 15 minutes, an estimate), the slider cell in notebook 2 section 5 and part (c) of notebook 3 exercise 2; with it the week is about 7.25 hours. Nothing else is marked optional: the cross-week check found week 5 already below the 8-hour target and proposed no further optional marking. Notebook 3 is long, so it is presented as two sittings (sections 1 to 7, then 8 to 13) without changing the total.

At the end of the week a student can:

- estimate annualised expected returns, volatilities, covariances and correlations from a price file, and say which conventions were used;
- use NumPy shapes, `axis=`, broadcasting and `@` to compute `w'mu` and `w'Sigma w` for one portfolio or thousands;
- explain correctly when combining two assets lowers risk below both, and compute the two-asset minimum-variance weight;
- tell the feasible set from the efficient frontier, and compute the frontier, the minimum-variance portfolio and the maximum-Sharpe portfolio with constraints (weights sum to one, long-only, weight caps);
- draw the capital market line from one stated risk-free rate and state two-fund separation;
- demonstrate estimation error with a split sample and perturbed inputs, and compare an optimised portfolio with capped and equal-weight alternatives out of sample.

Binding decisions applied: C1 (week 5, after FM_momentum, before FM_options), C2, C3, C5, C6, C7, C8, C12, C15, C18 (with the framing in Q2), and repository decisions 1 to 8.

---

## 2. File plan

### 2.1 Files after the rewrite

| Path | Status | One line |
|---|---|---|
| `README.md` | Rewritten | Week 5 landing page in the course-wide section order (section 2.4). |
| `1_from_prices_to_inputs.ipynb` | New | Prices to returns, annualisation, covariance and correlation, matrix NumPy. Core 1.5 h. |
| `2_two_assets_by_hand.ipynb` | New | Two-asset return and risk, the effect of correlation, the minimum-variance weight. Core 1.25 h (one optional slider cell). |
| `3_many_assets_and_the_efficient_frontier.ipynb` | New | Feasible set by simulation, optimiser, frontier, capital market line, constraints, the "Using AI well" section, optional closed forms. Core 2.5 h; 2.75 h with the optional section 13. Two sittings: sections 1 to 7, then 8 to 13. |
| `4_what_goes_wrong.ipynb` | New | Estimation error, remedies, the 2021 to 2022 episode, week recap. Core 1.5 h. |
| `portfolio_tools.py` | New | Shared module (section 3). Copied from the reference implementation, then amended as section 3.5 lists. |
| `data/asx_prices.csv` | New | Price snapshot (section 2.2). Copied from the work folder. |
| `data/README.md` | New | Written to the course-wide template: source, retrieval date, shape, columns, price basis, missing values, caveats (section 2.3). |
| `tools/build_data.py` | New | The script that shows how the snapshot was made (section 2.2). The same path as in the other weeks; `tools/` is for maintainers, and the README says so. Documentation; running it again gives slightly different adjusted prices. Not run by any notebook or test. |
| `tests/test_portfolio_tools.py` | New | 12 tests. Copied from the reference folder, then amended as section 3.5 lists. |
| `tests/test_reference_values.py` | New (added by the foundation build, section 10.5) | 18 tests that pin the snapshot's reference values quoted in this blueprint (inputs table, equal weights, long-only, capped and unbounded optima, closed forms, frontier ends, ten shares only) and the module's error behaviour. No test depends on random numbers. `python3 -m pytest` therefore reports 30 passed. |
| `pytest.ini` | New | `pythonpath = .` and `testpaths = tests`, so that the tests find the module. The one command given everywhere (README, notebook 3, test file docstring) is `python3 -m pytest`, as in every other week. |
| `requirements.txt` | Rewritten | Section 2.5. |
| `.devcontainer/devcontainer.json` | New | Section 2.5. |
| `.gitignore` | Rewritten | The course-wide core list, one entry per line and nothing else: `output/`, `*.html`, `*.pdf`, `__pycache__/`, `*.pyc`, `.ipynb_checkpoints/`, `.venv/`, `.env`, `.pytest_cache/`, `.DS_Store`. |
| `LICENSE` | Kept | Unchanged. |
| `CONTENT_REVIEW.md` | Kept | The implementer adds a status table mapping each finding to the fix (section 6 can be pasted). |
| `Lecture Material.ipynb` | **Deleted** | Deleted from the working tree by the foundation builder (plain file removal; the coordinator commits). Git history keeps it (C10: no history is rewritten). Everything useful in it is carried into notebooks 2 and 3. The "Lab 11" pointer goes with it. |
| `output/` | Not committed | Gitignored. No notebook needs to write files; exercise solutions that save a chart use `output/`. |

No file name contains a space or a capital letter. Nothing is restored as a file from the `2025` branch; its content is reused as follows:

| `2025` content | Where it goes |
|---|---|
| `Tutorial/Tutorial.ipynb` and its answers (yfinance download, `pct_change`, `mean()*252`, `cov()*252`, `std()*sqrt(252)`) | Notebook 1, on ASX data with a committed snapshot. |
| Tutorial answers: `scipy.optimize.minimize` for maximum Sharpe and minimum volatility | Notebook 3 sections 5 and 6, as plain functions with named constraint functions (no `lambda`, no classes). |
| Tutorial answers bug: asset names passed in hand-typed order while `yf.download` returns columns alphabetically, so weights were printed against the wrong tickers | Repaired by design: `download_asx_prices` reorders columns to the requested order, and every label comes from `mu.index`. Notebook 1 section 2 shows the trap explicitly. |
| `Lecture Material.ipynb` government-bond section (TLT typed in with "estimated" correlations) | Notebook 3 section 11, "Adding diversifiers", with the bond ETF and gold ETF estimated from data. |
| `Archive/Portfolio Analysis.ipynb`: closed-form tangency, convergence plot | Notebook 3 sections 7 (convergence) and 13 (closed forms, optional). |
| `2-asset-correlation.html` (Plotly slider) | Notebook 2 section 5, as an optional `ipywidgets.interact` cell with the static chart as the default. The HTML file is not restored. |
| `Archive/Modern Portfolio Theory.xlsx` | Not restored. |

### 2.2 The data file, exactly

`data/asx_prices.csv`

- **Content**: daily adjusted closing prices in AUD (Yahoo Finance "Close" with `auto_adjust=True`, which adjusts for dividends, distributions and splits), rounded to 4 decimals.
- **Rows**: 2,531 trading days, **31 December 2015 to 31 December 2025** inclusive. The first row is the base, so returns cover the ten calendar years 2016 to 2025 (2,530 daily returns).
- **Columns** (13): `Date` (ISO `YYYY-MM-DD`), then in this order: `BHP, CBA, CSL, MQG, RIO, TCL, TLS, WDS, WES, WOW, VAF, GOLD`. Column names are ASX codes without the `.AX` suffix. Week 4 has a file with the same name, `data/asx_prices.csv`, whose columns are Yahoo tickers (`BHP.AX`); the short codes are kept here and notebook 1 section 2 says so in one sentence. The two files agree on every overlapping date for the shares they share (the cross-week check compared the week 2, 5 and 6 snapshots; week 4 tests its file against this one).
- **Missing values**: exactly two, both on 2025-10-24 (`VAF` and `GOLD`: Yahoo has no row for the ETFs that day). They are left in the file on purpose and the loaders never fill them (the course-wide loader contract: `load_prices` in weeks 2, 4 and 5 returns the file as it is). Notebook 1 finds them and forward-fills in a visible step, and the standard opening cell of the later notebooks does the same with `pt.load_prices().ffill()`.
- **Size**: 265,091 bytes. SHA-256 above.
- **First row**: `2015-12-31, BHP 7.9228, CBA 53.1392, CSL 89.8871, ..., WOW 14.3885, VAF 36.8933, GOLD 13.878`. **Last row**: `2025-12-31, BHP 43.6888, CBA 155.8199, CSL 168.2650, ..., WOW 28.6473, VAF 44.3253, GOLD 59.63`.

| Column | Yahoo ticker | Security (names confirmed by the foundation builder, see below) | Role |
|---|---|---|---|
| BHP | BHP.AX | BHP Group Limited | share; Materials |
| CBA | CBA.AX | Commonwealth Bank of Australia | share; Banks |
| CSL | CSL.AX | CSL Limited | share; Pharmaceuticals, Biotechnology & Life Sciences |
| MQG | MQG.AX | Macquarie Group Limited | share; Financial Services |
| RIO | RIO.AX | Rio Tinto Limited | share; Materials |
| TCL | TCL.AX | Transurban Group | share; Transportation |
| TLS | TLS.AX | Telstra Group Limited | share; Telecommunication Services |
| WDS | WDS.AX | Woodside Energy Group Ltd | share; Energy |
| WES | WES.AX | Wesfarmers Limited | share; Consumer Discretionary Distribution & Retail |
| WOW | WOW.AX | Woolworths Group Limited | share; Consumer Staples Distribution & Retail |
| VAF | VAF.AX | Vanguard Australian Fixed Interest Index ETF | Australian bond ETF |
| GOLD | GOLD.AX | Global X Physical Gold Structured | gold ETF; priced in AUD, not currency hedged |

**Names confirmed (Q12), 24 December 2026 Sydney time.** Company names and the industry group after each (the GICS industry group) are as printed in the ASX's `ASXListedCompanies.csv`; the two fund names are the display names on the ASX pages for VAF and GOLD; "not currency hedged" and "tracks the gold spot price in Australian dollars" are from the issuer's fund page (Global X ETFs Australia). **Not confirmed and therefore not to be written**: the former name of the gold fund ("ETFS Physical Gold"), the index VAF follows, any fee, and the broader GICS sector names of the earlier draft ("financials", "health care", "industrials", "communication services", "consumer staples"). Notebook 1's ticker table copies this table (or `data/README.md`, which is identical). In prose, short names such as "BHP", "Rio Tinto", "the bond ETF (VAF)" and "the gold ETF (GOLD)" are fine; "two iron-ore miners" for BHP and RIO in nb1 s7 is the earlier draft's wording and is not confirmed by these sources: say "two large miners" (both are in the ASX's Materials group).

All twelve have a complete Yahoo history over the range (checked: 3,052 to 3,055 rows each from December 2014 to December 2026).

How it was produced (this is `tools/build_data.py`; builders copy the CSV and do not rerun it):

```python
"""How data/asx_prices.csv was made (run once on 23 December 2026 with yfinance 1.9.0).

Running this again will NOT reproduce the committed file exactly: Yahoo revises adjusted
prices every time a dividend is paid. The notebooks use the committed file.
"""
import os

import yfinance as yf

TICKERS = ["BHP", "CBA", "CSL", "MQG", "RIO", "TCL", "TLS", "WDS", "WES", "WOW", "VAF", "GOLD"]
yahoo_tickers = [ticker + ".AX" for ticker in TICKERS]

REPO_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUTPUT_PATH = os.path.join(REPO_ROOT, "data", "asx_prices.csv")

raw = yf.download(yahoo_tickers, start="2015-12-31", end="2026-01-01", auto_adjust=True, progress=False)
prices = raw["Close"][yahoo_tickers]      # yfinance returns columns alphabetically; put them in our order
prices.columns = TICKERS
prices.index.name = "Date"
prices.round(4).to_csv(OUTPUT_PATH)       # missing values are left empty, never filled
```

The docstring's first line names the file by its new path. The builder does not execute this script (it would overwrite the snapshot with different numbers); it is checked by reading and by `python3 -m py_compile` only.

(The committed file was cut from a slightly wider download, December 2014 to December 2026, with the same settings; values inside the range are the same.)

### 2.3 `data/README.md` content

The course-wide template, one block per file (this week has one file), with these labels in this order and the fixed "Price basis" and "Missing values" wording:

```text
### asx_prices.csv
What it is:        Daily adjusted closing prices for ten large ASX shares, one Australian bond ETF
                   and one gold ETF. The only data file of the week.
Source:            Yahoo Finance, through the yfinance library (version 1.9.0),
                   yf.download(..., auto_adjust=True), column "Close".
Retrieved:         23 December 2026.
How it was made:   python3 tools/build_data.py (the exact call is in that file). The committed file
                   was cut from a slightly wider download made the same day with the same settings.
Shape:             2,531 rows by 13 columns (Date and 12 prices); 2015-12-31 to 2025-12-31.
Columns and units: Date (YYYY-MM-DD); BHP, CBA, CSL, MQG, RIO, TCL, TLS, WDS, WES, WOW, VAF, GOLD:
                   Australian dollars per share or unit, 4 decimals. Column names are ASX codes
                   (Yahoo tickers without ".AX").
Price basis:       adjusted close (dividends and splits; not the price that traded on the day)
Missing values:    2, both on 2025-10-24 (VAF and GOLD); left empty in the file, never filled.
                   The notebooks forward-fill them in a visible step.
Caveats:           see below.
```

Below the block:

- The table of tickers from section 2.2 (code, Yahoo ticker, security, role), with only the names the builder has confirmed (Q12).
- One sentence on "adjusted close" with a pointer to FM_equity_research (week 2, notebook 1), where adjusted and unadjusted prices are taught.
- **Caveats**, four items:
  1. Yahoo's adjusted prices are an approximation of total return. They have not been checked against official accumulation indices. Large corporate actions (for example the 2022 distribution of Woodside shares to BHP holders) are handled by Yahoo's adjustment, not by us. Figures that depend on them are quoted in the notebooks as "on Yahoo's adjusted prices".
  2. The ten shares were chosen in 2026 because they are large today. That is selection with hindsight (survivorship bias, FM_momentum week 4). Their average historical return overstates what an investor choosing in 2015 could have expected.
  3. For teaching only. Not investment advice.
  4. Terms of use: the data come from Yahoo Finance. Whether this snapshot may be redistributed in a public repository is for the course owner to confirm.
- **The risk-free rate**: "The week uses one risk-free rate, 2.0% a year: the average of the RBA cash rate target over January 2016 to December 2025 (1.97%, rounded). Source: Reserve Bank of Australia, statistical table F1.1 (Interest Rates and Yields: Money Market), monthly averages, as published 1 December 2026." The rate is a constant in `portfolio_tools.py`, not a data file.
- The closing paragraph common to all weeks: the notebooks run from this file; the live download is optional (`USE_LIVE_DATA = True` in notebook 1) and gives different numbers; rerunning `tools/build_data.py` changes the numbers quoted in the notebooks. All equity snapshots in the course (weeks 2, 4, 5 and 6) were retrieved on the same day and are refreshed together, about once a year, with every quoted number recomputed.

### 2.4 README outline

The section order is the one fixed for all five weeks. Headings in this order, with these titles:

1. **Title and paragraph**: "FM_portfolio_optimisation: building portfolios from data" and one paragraph on what the week covers.
2. **Where this fits**: week 5 of 6. Before this: FM_momentum (week 4). After this: FM_options (week 6).
3. **Before you start**: what the week relies on, by week.
   - FM_intro (week 1) notebooks 6, 8 and 9: functions and modules, pandas and NumPy basics, yfinance with a CSV fallback.
   - FM_equity_research (week 2): `assert`, adjusted prices, `resample`, annualising volatility.
   - FM_yield_curve (week 3): `pytest`, `scipy.optimize.brentq`, why bond prices fall when yields rise.
   - FM_momentum (week 4): `shift` and `rolling`, `fig, ax`, `axis=1` on DataFrames, look-ahead and survivorship bias, short selling, beta, drawdown, and the Sharpe ratio (defined in week 4 notebook 6).
   - Classes are not used this week.
4. **Getting started in a Codespace**: open in a Codespace (the devcontainer installs the requirements); open `1_from_prices_to_inputs.ipynb`; choose the Python 3 kernel; run the tests with `python3 -m pytest`.
5. **Contents**: one table with two time columns, "Core" and "With optional":

   | Notebook | What it covers | Core | With optional |
   |---|---|---|---|
   | `1_from_prices_to_inputs.ipynb` | (one line) | 1.5 h | 1.5 h |
   | `2_two_assets_by_hand.ipynb` | (one line) | 1.25 h | 1.25 h |
   | `3_many_assets_and_the_efficient_frontier.ipynb` | (one line) | 2.5 h | 2.75 h |
   | `4_what_goes_wrong.ipynb` | (one line) | 1.5 h | 1.5 h |
   | Total | | 6.75 h | 7 h |

   Below the table: allow 15 minutes for setup; what is optional (notebook 3 section 13, the slider cell in notebook 2, part (c) of notebook 3 exercise 2); notebook 3 is best done in two sittings, sections 1 to 7 and then 8 to 13. Then the other files: `portfolio_tools.py`, `data/`, `tests/`, and `tools/` ("for maintainers: the script that built the data snapshot; you do not need to run it").
6. **Data**: two sentences on the snapshot, the risk-free rate (2.0%, the average RBA cash rate target over the sample) and a link to `data/README.md`.
7. **Using AI assistants**: the course-wide paragraph, word for word, with the notebook number 3:

   > **Using AI assistants.** In week 1 you were asked not to use AI coding assistants. From week 2 onward you may use them, for example GitHub Copilot or a chat assistant, on two conditions. You must understand your code and be able to explain any line of it when asked. And anything you submit must say how you used AI: which tool, for what, and how you checked the result. Never paste API keys, passwords or other people's personal information into an assistant. Notebook 3 has a short section, "Using AI well", on how to specify a task, check the answer against a value you already know, and what to do when the answer is wrong.

8. **Getting help**: `ModuleNotFoundError` (install requirements, restart kernel); "my numbers differ" (did you switch on the live download? the committed snapshot is the reference); optimiser `RuntimeError`.
9. **Glossary additions**: the notation table (section 5.1) followed by the glossary table (section 5.3).
10. **Licence**.

No dates, staff names, course codes or lab numbers. No "what changed" or "notes for the course owner" section: that material belongs in the pull request description.

### 2.5 Environment

`requirements.txt`: the course-wide core block first, with the same bounds in every week, then this week's extras under a comment line.

```
# Install with:  pip install -r requirements.txt
# Last tested with Python 3.13, numpy 2.5, pandas 3.1, scipy 1.18, matplotlib 3.11, yfinance 1.9

# Core (the same in every week of the course)
ipykernel
numpy>=2.0
pandas>=2.2
matplotlib>=3.8
scipy>=1.11
pytest>=8
yfinance>=1.0

# Extras for week 5
seaborn>=0.13
ipywidgets>=8.0
```

`seaborn` is used once (the correlation heat map in notebook 1). `ipywidgets` is used once (the optional slider in notebook 2). Both are installed in week 1, so they add nothing new for a student. `yfinance` is imported only inside `download_asx_prices`. The "Last tested" comment line is rewritten by the final builder from the versions actually installed in the build environment.

`.devcontainer/devcontainer.json`: the course-wide file; only `name` differs between weeks.

```json
{
  "name": "FM_portfolio_optimisation",
  "image": "mcr.microsoft.com/devcontainers/python:3.13",
  "postCreateCommand": "pip install -r requirements.txt",
  "customizations": {
    "vscode": { "extensions": ["ms-python.python", "ms-toolsai.jupyter"] }
  }
}
```

Python 3.13 is the version every number in this blueprint was computed on.

---

## 3. Shared module API: `portfolio_tools.py`

Functions only (decision 4). The reference implementation, with the changes in section 3.5, is authoritative; this table is the contract of the amended module. No type hints anywhere in the module, the tests or the notebooks: the course does not teach them. Conventions: all returns, volatilities and rates are decimals per year unless the name says daily; `weights` are fractions summing to 1; `mu` and `cov` may be pandas objects or NumPy arrays; outputs are NumPy arrays or floats unless stated.

**Existing public names (C2).** `main` has no `.py` file, so nothing importable exists to preserve. The notebook-level function `two_asset_portfolio(r1, r2, sigma1, sigma2, rho, weights=None)` keeps its name, argument order and return order; its default grid changes from 100 to 101 points (fixes E13a). `plot_efficient_frontier_2_assets`, `get_weights`, `ThreeAssetOptimisation` and `MultiAssetOptimisation` existed only inside the deleted notebook, could never be imported, and are not carried over (decision 4, S2).

### 3.1 Constants

| Name | Value | Meaning |
|---|---|---|
| `TRADING_DAYS` | `252` | Annualisation convention. |
| `ASX_TICKERS` | the 12 codes in file order | Whole universe. |
| `SHARE_TICKERS` | the first 10 codes | The ten shares. |
| `SNAPSHOT_START`, `SNAPSHOT_END` | `"2015-12-31"`, `"2025-12-31"` | First and last date in the snapshot. |
| `RISK_FREE_RATE` | `0.02` | The one risk-free rate for the week (section 2.3). Every notebook sets `rf = pt.RISK_FREE_RATE` and never types another number, except in the predict prompt and the exercise that deliberately change it (notebook 3 section 9 and exercise 2). |
| `DATA_DIR` | `os.path.join(os.path.dirname(os.path.abspath(__file__)), "data")` | The data folder, found from the module's own location, so the loader works whatever the working directory is. The same pattern as weeks 2 and 4. |

### 3.2 Functions

| Function | Signature | Returns | Bad input | Taught in |
|---|---|---|---|---|
| `load_prices` | `load_prices(path=None)`; with `path=None` it reads `os.path.join(DATA_DIR, "asx_prices.csv")` | DataFrame of adjusted closes, `DatetimeIndex` named `Date`, 12 float columns. **Missing values are returned as they are in the file, never filled** (the course-wide loader contract; the docstring's first line says so). Shape `(2531, 12)` with 2 missing values for the snapshot. | `FileNotFoundError` from pandas if the path is wrong. | 1 |
| `download_asx_prices` | `download_asx_prices(codes, start, end)`; `codes` are ASX codes without suffix (`"BHP"`, not `"BHP.AX"`; the function adds `.AX`); `end` is exclusive | Same layout as `load_prices`, columns in the order requested, not filled. Named differently from week 4's `download_prices`, which takes Yahoo tickers, so that nobody passes `"BHP.AX"` here and requests `BHP.AX.AX`. | `RuntimeError` if Yahoo returns no rows (the same exception type as week 4's downloader). Other yfinance errors propagate. | 1 (shown, not the default) |
| `simple_returns` | `simple_returns(prices)` | DataFrame `prices.pct_change().dropna()`. The first line of the docstring says the first row is dropped (week 4's function of the same name keeps it as `NaN`). | none | 1 |
| `log_returns` | `log_returns(prices)` | DataFrame `ln(P_t / P_(t-1))`, first row dropped, and the docstring's first line says so (as for `simple_returns`). | none | 1 |
| `estimate_inputs` | `estimate_inputs(returns, periods_per_year=TRADING_DAYS)`; `returns` are periodic simple returns | Tuple `(mu, cov)`: `mu` Series = mean x periods; `cov` DataFrame = sample covariance (`ddof=1`) x periods. | none | 1 |
| `cov_from_vols_and_corr` | `cov_from_vols_and_corr(vols, corr)` | `n x n` array `vol_i vol_j corr_ij`. | `ValueError` if `corr` is not `n x n`. | 1 |
| `two_asset_portfolio` | `two_asset_portfolio(r1, r2, sigma1, sigma2, rho, weights=None)`; `weights` = weights in asset 1, default `np.linspace(0, 1, 101)` | Tuple `(weights, returns, volatilities)` of equal-length arrays. | none (weights outside 0 to 1 are allowed and mean short positions) | 2 |
| `two_asset_min_variance_weight` | `two_asset_min_variance_weight(sigma1, sigma2, rho)` | float: weight in asset 1, short sales allowed (can be negative or above 1). | `ValueError` if the denominator is zero (`rho = 1` and equal volatilities). | 2 |
| `portfolio_return` | `portfolio_return(weights, mu)`; `weights` 1-D `(n,)` or 2-D `(m, n)` | float, or array `(m,)`. | NumPy shape error if lengths differ. | 3 |
| `portfolio_volatility` | `portfolio_volatility(weights, cov)`; 1-D or 2-D weights | float, or array `(m,)`. | as above | 3 |
| `portfolio_sharpe_ratio` | `portfolio_sharpe_ratio(weights, mu, cov, risk_free_rate)`; **`risk_free_rate` has no default** | float or array. Named to sit with `portfolio_return`, `portfolio_volatility` and `portfolio_stats`, and so that it cannot be confused with week 4's `sharpe_ratio(returns, risk_free_rate=0.0, periods_per_year=252)`, which works on a series of realised returns. | as above | 3 (recalled in 2) |
| `portfolio_stats` | `portfolio_stats(weights, mu, cov, risk_free_rate)` | Tuple `(expected return, volatility, Sharpe ratio)`, floats or arrays. | as above | 3 |
| `sample_weights` | `sample_weights(n_assets, n_portfolios, rng, alpha=1.0)`; `rng` is a `np.random.default_rng(seed)` Generator, always passed in | Array `(n_portfolios, n_assets)`, rows non-negative and summing to 1 (Dirichlet with concentration `alpha`). | `ValueError` if `alpha <= 0`. | 3 |
| `min_variance_weights` | `min_variance_weights(cov, min_weight=0.0, max_weight=1.0)` | Array `(n,)` in the column order of `cov`. Defaults are long-only with no cap; `max_weight=0.25` is a 25% cap; `min_weight=None, max_weight=None` removes the bounds (short selling). | `ValueError` if the bounds cannot sum to 1 (for example `max_weight * n < 1`); `RuntimeError` if SLSQP does not converge. | 3 |
| `max_sharpe_weights` | `max_sharpe_weights(mu, cov, risk_free_rate, min_weight=0.0, max_weight=1.0)` | Array `(n,)`. | as above | 3 |
| `target_return_weights` | `target_return_weights(mu, cov, target_return, min_weight=0.0, max_weight=1.0)` | Array `(n,)`: minimum variance among portfolios with `w'mu = target_return`. | as above; `RuntimeError` if the target is unreachable. | 3 |
| `efficient_frontier` | `efficient_frontier(mu, cov, n_points=40, min_weight=0.0, max_weight=1.0)` | DataFrame with `n_points` rows, columns `"return"`, `"volatility"`, then one weight column per asset (names from `mu.index`). Runs from the minimum-variance portfolio up to the highest return the bounds allow. | as above | 3 |
| `closed_form_min_variance` | `closed_form_min_variance(cov)` | Array `(n,)`: `inv(cov) 1 / (1' inv(cov) 1)`, no bounds. | `LinAlgError` if `cov` is singular. | 3, optional section |
| `closed_form_tangency` | `closed_form_tangency(mu, cov, risk_free_rate)` | Array `(n,)`: `inv(cov)(mu - risk_free_rate)` scaled to sum to 1, no bounds. | `ValueError` if the scaling sum is not positive (the minimum-variance return is not above the risk-free rate, so no tangency portfolio exists). | 3, optional section |

The argument is called `risk_free_rate` in every function, the same name as in week 4. The notebook variable stays `rf` and is passed by position (`pt.portfolio_stats(w, mu, cov, rf)`), so notebook code reads as before.

Implementation points that builders must not change:

- The optimiser is `scipy.optimize.minimize(..., method="SLSQP", options={"ftol": 1e-12, "maxiter": 1000})` started from equal weights. The tight tolerance matters: with the default the long-only minimum-variance weights are wrong in the second decimal of a per cent (CBA 1.49% instead of 1.25%).
- Constraint functions are small named functions (`_weights_sum_to_one`), not `lambda`, because FM_intro does not teach `lambda`.
- Three helpers start with an underscore (`_weight_bounds`, `_weights_sum_to_one`, `_solve`). Notebook 3 says in one sentence that a leading underscore marks a helper not meant to be called from outside the module.
- `portfolio_volatility` for 2-D weights uses `np.sqrt(np.sum((weights @ cov) * weights, axis=1))`. Notebook 3 shows the readable loop first and this form second (P4).
- No plotting functions in the module. Charts are drawn in the notebooks with the `plt.` interface taught in FM_intro notebook 8; a figure with two panels uses `fig, axes = plt.subplots(...)`, taught in week 4 (section 4, common rules).

### 3.3 Standard opening cell (notebooks 2, 3 and 4; notebook 1 builds up to it)

```python
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

import portfolio_tools as pt

prices = pt.load_prices().ffill()   # two missing prices on 2025-10-24 (notebook 1 section 3)
returns = pt.simple_returns(prices)
mu, cov = pt.estimate_inputs(returns)
vols = pd.Series(np.sqrt(np.diag(cov)), index=mu.index)
corr = returns.corr()
tickers = list(mu.index)
rf = pt.RISK_FREE_RATE
```

Each notebook recomputes the inputs from the snapshot, so the notebooks do not depend on each other's output files and can be built and run independently. The `.ffill()` is in the cell, in view, because the loader never fills. Leaving it out changes the numbers: `pct_change` and `dropna` would then treat the gap differently, so every notebook uses this cell exactly.

### 3.4 How "taught and then imported" works

In the notebook that teaches a function, the function is written in a code cell with the same name and the same body as the module (a shorter docstring is fine), used, and then compared with the module version in an `assert` (for example `assert np.isclose(portfolio_volatility(w_equal, cov), pt.portfolio_volatility(w_equal, cov))`). A markdown cell then says: "The finished version lives in `portfolio_tools.py`. Open it and compare. From the next notebook on we import it." Later notebooks only import. For the three optimiser functions, notebook 3 builds the raw `minimize` call step by step in cells and then shows that `pt.min_variance_weights` and `pt.max_sharpe_weights` give the same answers; it does not re-type the helper structure.

### 3.5 Changes to the staged reference files (foundation builder)

The reference module and tests in the work folder were written before the cross-week check. After copying them, make exactly these changes and no others. None of them changes a computed number.

`portfolio_tools.py`:

1. **Rename `sharpe_ratio` to `portfolio_sharpe_ratio`.** Nothing else in the module calls it.
2. **Rename the argument `rf` to `risk_free_rate`** in `portfolio_sharpe_ratio`, `portfolio_stats`, `max_sharpe_weights` (including the inner `negative_sharpe` function) and `closed_form_tangency`, and in their docstrings, the module docstring and the `ValueError` message ("Minimum-variance return is not above the risk-free rate: no tangency portfolio exists.").
3. **Add `import os` and the constant `DATA_DIR`** (section 3.1), and change `load_prices(path="data/asx_prices.csv")` to `load_prices(path=None)` with `if path is None: path = os.path.join(DATA_DIR, "asx_prices.csv")`.
4. **Remove both `.ffill()` calls**: `load_prices` returns `pd.read_csv(path, index_col="Date", parse_dates=True)` and the download function returns `prices` unfilled. Docstring of `load_prices`, first lines: "Read the committed price snapshot. Missing values are NOT filled: call `.ffill()` on the result."
5. **Rename `download_prices(tickers, start, end)` to `download_asx_prices(codes, start, end)`** and raise `RuntimeError` in place of `ValueError` when Yahoo returns nothing. Docstring: codes are ASX codes without the `.AX` suffix.
6. **Docstrings**: `simple_returns` and `log_returns` keep "first row dropped" as the first line; the module docstring loses the "REFERENCE IMPLEMENTATION ... Builders:" paragraph, which is not for students.

`tests/test_portfolio_tools.py`:

1. Module docstring: "Run from the repository root with:  python3 -m pytest".
2. `test_snapshot_loads_clean`: call `pt.load_prices()` with no argument (this exercises `DATA_DIR`); assert the shape `(2531, 12)`, the column order, that the raw table has exactly 2 missing values, and that `prices.ffill()` has none.
3. No test calls `sharpe_ratio` or passes `rf=` by keyword in the staged file (checked), so the renames need no further test change. The module-level constant `RF = 0.02` in the test file can stay.

Still 12 tests in this file (the foundation build added a second file, `tests/test_reference_values.py`, with 18 more: 30 in all). The download function is not tested (no network in the build). After the changes run `python3 -m pytest` from the repository root, and once more from another working directory with `python3 -m pytest /path/to/repo` or by `cd tests` first, to confirm the loader no longer depends on the working directory.

---

## 4. Per-notebook specification

Common rules for all four notebooks:

- Template: one H1 title `# N. Title`; one paragraph of motivation; "By the end of this notebook you will be able to" (3 to 5 bullets); "Before you start" with pointers; numbered H2 sections in small steps, each code cell followed by a short "What happened" where the output needs reading; 2 or 3 "Predict the output" prompts; "Your turn" with five exercises, each followed by an empty code cell and a collapsed `<details><summary>Solution</summary>` block whose code has been executed by the builder (expected answers are given below); "Recap"; "Next".
- Optional material carries the word in its heading, in the form "(optional)", and is listed in the README. This week that is notebook 3 section 13, the slider cell in notebook 2 section 5 and part (c) of notebook 3 exercise 2. Exercises marked "(harder)" are core.
- Runs top to bottom from a fresh kernel with no network. Outputs committed. Execution counts start at 1. The live download appears only in notebook 1 section 2, behind `USE_LIVE_DATA = False`.
- Deliberate errors. A cell that raises on purpose is preceded by a markdown cell containing the sentence "**The next cell raises an error on purpose.**", starts with a comment line `# Deliberate error: <what and why>`, and carries the cell tag `raises-exception` so the notebook still executes without `--allow-errors`. This week there is exactly one such cell (notebook 1 section 6). Every other error that is shown (notebook 3 section 13, notebook 3 exercises 2 and 3) is caught with `try`/`except` from week 1 and its message printed. A cell that runs but is wrong on purpose would be introduced with "This cell is wrong on purpose"; this week has none.
- Double quotes; `snake_case`; Australian spelling; no em dashes; one H1; no empty cells.
- Figures: `plt.figure(figsize=(9, 6))` or smaller; scatter clouds with `s=4, alpha=0.4`; axes in per cent (multiply by 100) labelled "Volatility (% a year)" and "Expected return (% a year)"; no hard-coded axis limits; legends placed with `loc="best"` or below the axes, never over a data marker (E13c). A single chart uses the `plt.` interface from week 1. A figure with two panels side by side (notebook 4 sections 2 and 3) uses `fig, axes = plt.subplots(1, 2, ...)`, which week 4 notebook 1 section 8 taught; give it a one-line reminder at first use and do not re-teach it.
- Size: every notebook under 1 MB, and no cell prints more than 12 table rows (the twelve-asset tables fit exactly; show `head()` of longer tables such as the 40-row frontier and the 200-trial results).
- Chart titles: a cloud or a two-asset curve is a "feasible set" or "opportunity set". The words "efficient frontier" are used only for the curve computed by the optimiser (E2).
- "Optimal" is never used for the best of a random sample. Say "the best of the 20,000 sampled portfolios" (E6). Optimiser results are described as "the maximum-Sharpe portfolio **for these inputs**".
- Labels come from `mu.index` (or `tickers`), never from a separately typed list. Weights are shown as `pd.Series(weights, index=tickers).round(4)` rather than with `zip` or `enumerate` loops (G10). Week 3 taught `zip` and `enumerate`, so they are allowed where they read better, but the labelled Series stays the default.
- The risk-free rate is `rf = pt.RISK_FREE_RATE` everywhere (decision 7).
- Random numbers: `rng = np.random.default_rng(42)` created once in the cell that needs it and passed to `pt.sample_weights` or used as `rng.normal(...)`. No legacy `np.random.*` calls (C7).
- No VaR anywhere. "Drawdown" appears once, in notebook 4 section 7, as a recall of week 4 (which measured drawdown and maximum drawdown) and a pointer to the later risk module.
- No type hints in any code cell.
- Pointers to earlier weeks use these attributions and no others: `assert`, adjusted prices, `resample` and the reason for the square root of time are week 2; `pytest` and `brentq` are week 3; `shift`, `rolling` (first seen in week 2), `fig, ax`, `axis=1` on DataFrames, simple against log returns, the Sharpe ratio, short selling, beta, drawdown and look-ahead and survivorship bias are week 4. `axis=` on NumPy arrays, broadcasting, `@` and `scipy.optimize.minimize` are taught this week.

### 4.1 `1_from_prices_to_inputs.ipynb` (core 1.5 hours; no optional material)

**Objectives**

- Load a multi-asset price file, check it, and fill gaps.
- Compute simple and log returns and say why portfolio work uses simple returns (they add across assets).
- Annualise a mean (x 252) and a volatility (x sqrt 252), and state how uncertain a ten-year average return is.
- Build and read a covariance matrix and a correlation matrix.
- Use NumPy shapes, `axis=`, broadcasting and `@` on a returns matrix.

**Before you start**: FM_intro notebook 8 (`read_csv`, `pct_change`, `std`, `ddof`, `corr`, `np.dot`, 2-D arrays, `default_rng`), notebook 9 section 5 (yfinance and the CSV fallback), notebook 6 section 11 (your own module); FM_equity_research, week 2 (`assert`, adjusted prices, annualised volatility); FM_momentum, week 4 (simple and log returns, `shift`, `axis=1` on a DataFrame, CAGR).

**Sections**

1. **The question for the week.** "You hold CBA shares. Should you add BHP? How much? Would a bond fund or gold help?" A four-line map of the week (inputs, two assets, many assets, what goes wrong). The notation table from section 5.1. No formula sheet (S1).
2. **The data.** `pd.read_csv("data/asx_prices.csv", index_col="Date", parse_dates=True)`; `shape` is `(2531, 12)`; `head()`; the ticker table as markdown; what "adjusted close" means in one sentence with the week 2 pointer; AUD. One sentence on the column names: "Week 4's file used Yahoo tickers such as `BHP.AX`; this one uses the ASX codes on their own." Then the live route, shown but off by default:
   ```python
   USE_LIVE_DATA = False   # the notebook's numbers assume the committed snapshot
   if USE_LIVE_DATA:
       prices_raw = pt.download_asx_prices(pt.ASX_TICKERS, pt.SNAPSHOT_START, "2026-01-01")
   ```
   Markdown: yfinance returns columns in alphabetical order whatever order you ask for, so `download_asx_prices` reorders them, and from here on every label is taken from the table itself. One clause: the function takes ASX codes and adds `.AX` itself, unlike week 4's `download_prices`, which took Yahoo tickers. (This is the repair of the 2025 tutorial bug; say only that mixing a hand-typed list of names with a downloaded table is a classic way to attach numbers to the wrong asset.) One sentence on hindsight selection with the week 4 pointer.
3. **Check and clean.** `prices_raw.isna().sum()` shows `VAF 1`, `GOLD 1`; locate the date (2025-10-24); `prices = prices_raw.ffill()` (FM_intro notebook 8); `assert prices.isna().sum().sum() == 0`. Say that the filling is done here, in view, and that `pt.load_prices()` does not fill for you (it returns the file as it is, like the loaders in weeks 2 and 4). Rebased chart of all twelve (first day = 100, the FM_intro technique; y-axis label "Rebased price (first day = 100)", never "index"). What happened: growth over ten years ranges from 1.20 (VAF) to 6.32 (RIO) times.
4. **Simple and log returns.** `returns = prices.pct_change().dropna()` gives shape `(2530, 12)`, first date 2016-01-04. One sentence: "Week 4 kept the empty first row so that returns lined up with prices; here we drop it, because every calculation this week needs complete rows." `log_returns = np.log(prices / prices.shift(1)).dropna()` (`shift` from week 4, one-line reminder). First two BHP values: simple `-0.003357, -0.012360`; log `-0.003363, -0.012437`.
   - Fact 1, across time: **a recall, not a second lesson.** Week 4 notebook 1 section 3 showed that simple returns compound and log returns add. One check cell and one sentence only: `np.exp(log_returns["BHP"].sum())` equals `prices["BHP"].iloc[-1] / prices["BHP"].iloc[0]` = 5.5143, `assert np.isclose(...)`. No new demonstration.
   - Fact 2, across assets, taught in full here: a portfolio's simple return is the weighted sum of its assets' simple returns; that is not true of log returns. **Predict the output 1** (before the cell): a portfolio is half BHP and half CBA at the start of a day. Is its simple return that day the average of the two simple returns? Is its log return the average of the two log returns? (Yes, exactly; no, only approximately.) Show with one day and a 50/50 mix of BHP and CBA: compute the portfolio value change directly from prices and compare with both weighted sums.
   - Decision: the rest of the week uses simple returns, because portfolios add across assets.
5. **Annualising.** `mu = returns.mean() * 252`; `vols = returns.std() * np.sqrt(252)`. The square root in one sentence, as a recall with the pointer: variance adds over days if daily returns are uncorrelated, so volatility grows with the square root of time (week 2 notebook 1 section 5). Display the table below. Where BHP's 27.94% is first read out, name the sample: adjusted prices, simple returns, 2016 to 2025 (week 2 found a different figure for BHP on unadjusted prices over a different period; both are right for their sample).
   **Arithmetic mean against compound growth** (this notebook owns the idea for the course; week 6 points back here). **Predict the output 2**: a share falls 10% and then rises 10%. The average of the two returns is zero. Is the share back where it started? (No: it is down 1%. The compound return per period is about -0.5%, half the variance of the two returns, 0.1 squared over 2.) Then three "annual returns" for BHP side by side: arithmetic mean of simple returns 20.92%; mean log return 17.01%; CAGR 18.54%, computed with week 4's convention, `growth ** (252 / number_of_returns) - 1` = 5.5143 ** (252 / 2530) - 1. Check in a cell that the CAGR equals `np.exp(mean log return) - 1` (`assert np.isclose`). They differ because volatility drags compound growth below the arithmetic mean by roughly `sigma^2 / 2` (20.92% - 27.94%^2 / 2 = 17.02%, against 17.01%). State the convention: this week `mu` is the arithmetic mean of daily simple returns times 252, used as an **estimate** of the expected one-year return. Note that the sample has 2,530 returns over ten calendar years (253 a year); 252 is the convention, here and in week 4.
   **How good is the estimate?** Standard error of the annualised mean is `vol / sqrt(years)` with `years = 2530 / 252 = 10.04`. For BHP: 27.94% / 3.17 = 8.82%. A rough 95% range for BHP's "true" expected return is 20.9% plus or minus 17.6%. State plainly that this uncertainty is the main subject of notebook 4.
6. **NumPy for matrices.** `returns_array = returns.values`.
   - Shapes: `returns_array.shape` is `(2530, 12)`: rows are days, columns are assets.
   - `axis=`: `returns_array.mean(axis=0)` has shape `(12,)` (one number per asset, collapsing the rows); `axis=1` gives `(2530,)` (one number per day). One sentence: "You used `axis=1` on DataFrames in week 4 to work across the columns; this is the same idea on a NumPy array, where `axis=0` runs down the rows and `axis=1` across the columns." **Predict the output 3**: what is the shape of `returns_array.mean(axis=1)`, and what does each number mean? (The equal-weight portfolio's return each day.)
   - Broadcasting: `demeaned = returns_array - returns_array.mean(axis=0)` works because `(2530, 12) - (12,)` lines up on the last dimension. A deliberate error in the course-wide form (markdown sentence "**The next cell raises an error on purpose.**", first line `# Deliberate error: the shapes (2530, 12) and (2530,) do not line up`, cell tag `raises-exception`): subtracting `returns_array.mean(axis=1)` raises `ValueError: operands could not be broadcast together with shapes (2530,12) (2530,)`; fix in the next cell with `[:, None]`, which turns `(2530,)` into `(2530, 1)`.
   - `@`: matrix multiplication. Shape rule `(a, b) @ (b, c) -> (a, c)`; a 1-D array of length `b` works on either side. `w_equal = np.ones(12) / 12`; `returns_array @ w_equal` has shape `(2530,)`: the daily returns of the equal-weight portfolio. `.T` swaps rows and columns. FM_intro used `np.dot` for two vectors; `@` is the same operation and the usual notation.
   - Covariance by hand: `demeaned.T @ demeaned / (len(demeaned) - 1)` has shape `(12, 12)`; `assert np.allclose(that, returns.cov())`.
7. **Covariance and correlation.** `cov = returns.cov() * 252`. Read it: symmetric; diagonal is variances, so `np.sqrt(np.diag(cov))` equals `vols` (assert); off-diagonal BHP/CBA covariance 0.02158 = 0.3576 x 0.2794 x 0.2160. Correlation = covariance divided by both volatilities; `corr = returns.corr()`. Going back: `np.outer(vols, vols) * corr` rebuilds `cov` (assert `np.allclose`); `np.outer` explained in one line. Heat map: `sns.heatmap(corr, annot=True, fmt=".2f", cmap="RdBu_r", vmin=-1, vmax=1)` with one sentence saying seaborn is a charting library built on Matplotlib. Reading the map: highest pair BHP and RIO 0.84 (two large miners, both in the ASX's Materials group); lowest MQG and GOLD -0.28; average correlation among the ten shares 0.33; VAF against the shares between -0.08 and 0.19; GOLD negative against every share (-0.03 to -0.28).
8. **A first portfolio.** Equal weights. From the daily series: mean x 252 = 12.34%, volatility 12.24%. The average of the twelve individual volatilities is 21.15%. The portfolio is much less volatile than its average member: that gap is diversification, and it comes from the correlations being below 1. Then the matrix forms: `w_equal @ mu` = 12.34% and `np.sqrt(w_equal @ cov @ w_equal)` = 12.24%; `assert np.isclose` against the series values (they agree to machine precision). This is the week's first model check.
9. **Into the module.** Write `estimate_inputs(returns, periods_per_year=252)`; compare with `pt.estimate_inputs`; point to `portfolio_tools.py`; show the standard opening cell that later notebooks use (section 3.3, including the `.ffill()`), and `assert` that it reproduces this notebook's `mu` and `cov`.

**Inputs table (computed; display in section 5, per cent a year)**

| | mu | vol | mean log return | 10-year growth | CAGR | standard error of mu |
|---|---|---|---|---|---|---|
| BHP | 20.92 | 27.94 | 17.01 | 5.514 | 18.54 | 8.82 |
| CBA | 13.05 | 21.60 | 10.72 | 2.932 | 11.31 | 6.82 |
| CSL | 9.31 | 24.63 | 6.25 | 1.872 | 6.44 | 7.77 |
| MQG | 16.30 | 25.51 | 13.01 | 3.692 | 13.89 | 8.05 |
| RIO | 21.89 | 26.53 | 18.37 | 6.323 | 20.17 | 8.37 |
| TCL | 9.38 | 20.22 | 7.33 | 2.087 | 7.60 | 6.38 |
| TLS | 5.50 | 18.91 | 3.71 | 1.451 | 3.78 | 5.97 |
| WDS | 8.15 | 29.22 | 3.85 | 1.472 | 3.93 | 9.22 |
| WES | 17.24 | 20.47 | 15.14 | 4.572 | 16.34 | 6.46 |
| WOW | 8.75 | 19.41 | 6.86 | 1.991 | 7.10 | 6.13 |
| VAF | 1.92 | 4.21 | 1.83 | 1.201 | 1.84 | 1.33 |
| GOLD | 15.67 | 15.15 | 14.52 | 4.297 | 15.63 | 4.78 |

CAGR is `growth ** (252 / 2530) - 1`, week 4's convention (252 periods a year), recomputed from the snapshot for this amended blueprint. It equals `exp(mean log return) - 1` exactly.

**Correlation matrix (computed, 2 decimals)**

```
       BHP   CBA   CSL   MQG   RIO   TCL   TLS   WDS   WES   WOW   VAF  GOLD
BHP   1.00  0.36  0.19  0.39  0.84  0.19  0.17  0.53  0.27  0.24 -0.08 -0.16
CBA   0.36  1.00  0.35  0.58  0.28  0.40  0.31  0.40  0.53  0.40  0.00 -0.21
CSL   0.19  0.35  1.00  0.35  0.16  0.35  0.26  0.22  0.40  0.35  0.07 -0.07
MQG   0.39  0.58  0.35  1.00  0.33  0.41  0.26  0.42  0.49  0.29  0.02 -0.28
RIO   0.84  0.28  0.16  0.33  1.00  0.15  0.15  0.45  0.22  0.18 -0.08 -0.14
TCL   0.19  0.40  0.35  0.41  0.15  1.00  0.28  0.26  0.41  0.30  0.19 -0.05
TLS   0.17  0.31  0.26  0.26  0.15  0.28  1.00  0.21  0.38  0.32  0.05 -0.03
WDS   0.53  0.40  0.22  0.42  0.45  0.26  0.21  1.00  0.27  0.20 -0.08 -0.16
WES   0.27  0.53  0.40  0.49  0.22  0.41  0.38  0.27  1.00  0.50  0.10 -0.14
WOW   0.24  0.40  0.35  0.29  0.18  0.30  0.32  0.20  0.50  1.00  0.03 -0.07
VAF  -0.08  0.00  0.07  0.02 -0.08  0.19  0.05 -0.08  0.10  0.03  1.00  0.24
GOLD -0.16 -0.21 -0.07 -0.28 -0.14 -0.05 -0.03 -0.16 -0.14 -0.07  0.24  1.00
```

**Your turn**

| # | Task | Tests | Expected answer (computed) |
|---|---|---|---|
| 1 | Annualised mean and volatility of CBA and VAF using only 2021 to 2025 (`returns.loc["2021":]`). | date slicing, annualising | CBA 19.04%, 19.69%; VAF -0.40%, 4.86% |
| 2 | With two nested `for` loops over the tickers, find the pair with the highest correlation and the pair with the lowest. | reading a matrix, loops | BHP/RIO 0.844; MQG/GOLD -0.282 |
| 3 | For GOLD: show that the summed log returns reproduce the ten-year growth, compute the CAGR with week 4's convention, and show that the gap between the two annualised means is close to `vol**2 / 2`. | log against simple, the volatility drag | growth 4.297; CAGR 15.63%; 15.67% against 14.52%; gap 1.15%; `vol**2 / 2` = 1.15% |
| 4 | Standardise the returns (subtract each column's mean, divide by each column's `std(ddof=1)`) using broadcasting, then show `z.T @ z / (n - 1)` equals `returns.corr()`. | `axis=`, broadcasting, `@` | `np.allclose` is `True` |
| 5 (harder) | A "60/40" portfolio: 6% in each of the ten shares, 40% in VAF, nothing in GOLD. Compute its annualised return and volatility two ways (daily series, and `w @ mu` with `np.sqrt(w @ cov @ w)`), and `assert` they agree and that the weights sum to 1. | building a weight vector, model check | 8.60%, 9.14% |

**Sanity-check asserts**: no missing prices after filling; `exp(sum of log returns)` equals the price ratio; CAGR equals `exp(mean log return) - 1`; the standard opening cell reproduces `mu` and `cov`; hand-built covariance equals `returns.cov()`; `sqrt(diag(cov))` equals `vols`; `outer(vols, vols) * corr` equals `cov`; series statistics equal matrix statistics; weights sum to 1.

**Threads**: checking a model (the asserts above). No optimiser yet. No AI section.

**Recap and next**: inputs are estimates with wide error bars; next, two assets by hand.

### 4.2 `2_two_assets_by_hand.ipynb` (core 1.25 hours; one optional cell)

**Objectives**

- Compute the expected return and volatility of a two-asset portfolio from the formula and from a 2 x 2 covariance matrix.
- State correctly what correlation does to portfolio risk, including the condition for risk to fall below both assets.
- Compute the minimum-variance weight in closed form and check it in code.
- Tell the opportunity set from its efficient part.

**Before you start**: notebook 1; FM_intro notebook 6 (functions); FM_momentum, week 4, notebook 6 (the Sharpe ratio).

**Illustrative assets used in sections 1 to 5** (kept from the old notebook because the arithmetic is clean; label them illustrative): asset A expected return 10%, volatility 20%; asset B 6%, 10%; correlation 0.2 unless stated.

**Sections**

1. **Two assets, one formula.** Portfolio return `w_A r_A + w_B r_B`; variance `w_A^2 s_A^2 + w_B^2 s_B^2 + 2 w_A w_B s_A s_B rho`, with `w_A + w_B = 1`. Introduce each formula here, at first use. Volatility is the square root of variance; this week "risk" means volatility (P8b). Worked by hand for 50/50: return 8.00%, variance 0.01 + 0.0025 + 0.002 = 0.0145, volatility 12.04%. Compare with the weighted average volatility, 15%.
2. **The function.** Write `two_asset_portfolio`. Table for weights in A of 0, 0.25, 0.5, 0.75, 1: returns 6.00, 7.00, 8.00, 9.00, 10.00%; volatilities 10.00, 9.81, 12.04, 15.69, 20.00%. What happened: at 25% in A the portfolio is less risky than B on its own.
3. **The opportunity set.** `plt.scatter(vol, ret, c=weights)` with a colour bar "Weight in asset A" (`plt.scatter` and `plt.colorbar` explained in one line each; FM_intro taught `plt.plot`). Title: "Two-asset opportunity set (rho = 0.2)", built from `rho` only (E13b). Mark the minimum-variance point. Draw the part above it as a solid line labelled "efficient" and the part below as a dashed line labelled "dominated": for every dominated portfolio there is another with the same risk and a higher return. Annotate weights 0%, 25%, 50%, 75%, 100% using `index = int(round(w * 100))` on the 101-point grid, labelled "weight in A" (E13a).
4. **The minimum-variance weight.** Three lines of calculus (substitute `w_B = 1 - w_A`, differentiate the variance, set to zero): `w_A* = (s_B^2 - rho s_A s_B) / (s_A^2 + s_B^2 - 2 rho s_A s_B)`. Here 0.006 / 0.042 = 1/7 = 14.29%, volatility 9.56%, return 6.57%. Write `two_asset_min_variance_weight`. Check against code: a fine grid (`np.linspace(0, 1, 10001)`) and `np.argmin`; `assert abs(grid_weight - 1 / 7) < 1e-4`.
5. **What correlation does.** One chart, seven curves, for rho in `[-1, -0.5, 0, 0.2, 0.5, 0.8, 1]`, both end points included (P9). Table (computed):

   | rho | minimum volatility with weights between 0 and 1 | at weight in A | closed-form weight |
   |---|---|---|---|
   | -1 | 0.00% | 33.33% (return 7.33%) | 1/3 |
   | -0.5 | 6.55% | 28.57% | 0.2857 |
   | 0 | 8.94% | 20.00% | 0.2 |
   | 0.2 | 9.56% | 14.29% | 0.1429 |
   | 0.5 | 10.00% | 0% | 0 |
   | 0.8 | 10.00% | 0% | -0.3333 |
   | 1 | 10.00% | 0% | -1 |

   The statements, in this wording or close to it:
   - "For any correlation below 1 and positive weights, portfolio volatility is below the **weighted average** of the two volatilities. Expected return is exactly the weighted average. That is the diversification benefit." (E3, P10)
   - "Volatility falls below that of the **less risky asset** only when `rho < s_low / s_high`. Here that is 0.5. At rho = 0.8 no long-only mix is less risky than B alone." One-line reason: the slope of variance at `w_A = 0` is `2 s_B (rho s_A - s_B)`, negative only when `rho < s_B / s_A`. Above the threshold the closed-form weight is negative: the minimum needs a short position in A.
   - "At rho = -1 the mix `w_A = s_B / (s_A + s_B)` = 1/3 has no risk at all and returns 7.33%. At rho = +1 the long-only set is a straight line; a riskless mix exists only with short selling (`w_A = -1`, `w_B = 2`, return 2%)." One sentence: a riskless portfolio that earned something other than the risk-free rate would be an arbitrage, which is why perfect correlation is a textbook limit and not something you find in data.
   - **Predict the output 1** (before the chart): will the rho = 0.8 curve dip to the left of asset B? **Predict the output 2**: at rho = -1, what weight in A removes all risk?
   - One optional cell, placed after the static chart under the bold line "**Try it (optional): a slider for the correlation**": `from ipywidgets import interact` with a slider for rho from -1 to 1 redrawing the curve. The static chart above is the reference (P7). The slider only works in a live kernel; nothing later depends on it.
6. **Back to the opening question: CBA and BHP.** Take `mu`, `vols`, `corr` from the standard opening cell. CBA 13.05%, 21.60%; BHP 20.92%, 27.94%; correlation 0.358. Threshold `21.60 / 27.94` = 0.773, so adding BHP can lower risk below CBA alone. Minimum-variance weight in BHP 30.74%: volatility 19.73%, expected return 15.47%. At 50/50: 16.99%, 20.49%. So on these estimates CBA alone is dominated: up to about 31% BHP both lowers risk and raises expected return. Model check: the daily series `0.5 * returns["BHP"] + 0.5 * returns["CBA"]` has annualised volatility 20.49%; `assert np.isclose`. Then three contrasts in one small table (computed):

   | Pair | rho | threshold | minimum-variance mix | minimum volatility | less risky asset alone |
   |---|---|---|---|---|---|
   | BHP / RIO | 0.844 | 0.950 | 33.49% BHP | 26.03% | RIO 26.53% |
   | CBA / GOLD | -0.215 | 0.701 | 35.83% CBA | 11.05% | GOLD 15.15% |
   | CBA / VAF | 0.001 | 0.195 | 3.63% CBA | 4.13% | VAF 4.21% |

   Interpretation: two miners barely diversify each other; gold and a bank diversify a great deal; a little equity in a bond fund lowers risk slightly, and a lot raises it.
7. **From sums to matrices.** Build the 2 x 2 covariance matrix by hand, `[[0.04, 0.004], [0.004, 0.01]]`, and with `pt.cov_from_vols_and_corr`. For `w = np.array([w_A, 1 - w_A])`, `w @ cov_ab @ w` expands to exactly the three-term formula (write the expansion out). `assert np.allclose` over the whole 101-point grid. This is the bridge to notebook 3: the matrix form is the same formula for any number of assets.
8. **The Sharpe ratio again, now with a risk-free rate.** A recall, not a first definition: week 4 notebook 6 defined the Sharpe ratio and used it to judge a backtest. The formula is the same here (arithmetic mean return, 252 days a year, sample standard deviation). Two things differ, and the notebook states both. First, week 4 measured a **realised** ratio, from the returns a strategy actually earned; this week the ratio is computed from **expected** returns estimated from data, to choose a portfolio before the fact. Second, week 4 set the risk-free rate to zero as a simplification; this week it is 2.0%. Define the risk-free rate: 2.0% a year, source and period as in `data/README.md`, the one rate for the week; `rf` is a simple annual rate (one clause; week 6 uses a continuously compounded `r`). Sharpe ratio = (expected return - risk-free rate) / volatility: the slope of the straight line from the risk-free point to the portfolio. Compute it along the A/B curve; the highest value on the grid is at 33% in A (exactly 1/3: return 7.33%, volatility 10.33%, Sharpe 0.516). Mark it on the chart with the line from (0, 2%). One sentence: notebook 3 finds this point for twelve assets with an optimiser.

**Your turn**

| # | Task | Tests | Expected answer (computed) |
|---|---|---|---|
| 1 | By hand (calculator or Python as a calculator), a 30/70 mix of A and B at rho = 0.2: return and volatility. Check with the function. | the formula | 7.20%, 10.09% |
| 2 | WES and WOW from the data: threshold, minimum-variance weight in WES, minimum volatility and its expected return. | applying the closed form to estimates | rho 0.498, threshold 0.948, 44.71% WES, 17.23%, 12.55% |
| 3 | Write `falls_below_both(sigma1, sigma2, rho)` returning `True` when `rho < min/max`. Loop over all 66 pairs of the twelve assets. How many are `True`? Which pair is closest to its threshold? | the diversification condition | all 66; TCL/VAF (0.188 against 0.208) |
| 4 | For A and B at rho = -1, find the riskless mix and its return. The risk-free rate is 2%. In one or two sentences, what would traders do, and what would that do to prices? | limiting case, arbitrage reasoning | 1/3 in A, 7.33%; borrow at 2% and buy the mix until prices move and the gap closes |
| 5 (harder) | For BHP and CBA, compute the Sharpe ratio along the 101-point grid with `rf = pt.RISK_FREE_RATE`. Which weight in BHP is highest? Is it the minimum-variance weight? | Sharpe ratio, minimum variance is not maximum Sharpe | 59% BHP on the grid (exact 58.63%): return 17.66%, volatility 21.28%, Sharpe 0.736; minimum variance is 30.74% |

**Sanity-check asserts**: closed-form weight equals the grid minimum; matrix form equals the scalar formula on the grid; formula volatility equals the realised series volatility for 50/50 BHP and CBA; riskless mix at rho = -1 has volatility below 1e-12.

**Threads**: checking a model. The optimiser arrives in notebook 3.

### 4.3 `3_many_assets_and_the_efficient_frontier.ipynb` (core 2.5 hours; 2.75 hours with the optional section 13)

**Objectives**

- Compute return, volatility and Sharpe ratio for one portfolio or thousands in matrix form.
- Picture the feasible set with random long-only portfolios, and say why the best of a sample is not an optimum.
- Use `scipy.optimize.minimize` with constraints and bounds to find the minimum-variance and maximum-Sharpe portfolios and to trace the efficient frontier.
- Draw the capital market line and state two-fund separation.
- Show how constraints (long-only, weight caps, short selling) change the answer.

**Before you start**: notebooks 1 and 2; FM_yield_curve, week 3 (`scipy.optimize.brentq` solved one equation in one unknown, and week 4 used it again for a break-even trading cost; `minimize` searches over many unknowns at once; `pytest`); FM_equity_research, week 2 (`assert`). One line after the pointers: "This is the longest notebook of the week. A good place to stop for the day is the end of section 7."

**Sections**

1. **N assets in matrix form.** `mu_p = w'mu`, `sigma_p^2 = w'Sigma w`; the double sum from notebook 2 is the same thing. Constraints stated up front: weights sum to 1 (fully invested); every weight between 0 and 1 (long-only, no short selling) unless a section says otherwise (G6). Write `portfolio_return`, `portfolio_volatility`, `portfolio_sharpe_ratio`, `portfolio_stats` for one weight vector (the risk-free argument is spelled out as `risk_free_rate`, as in week 4's `sharpe_ratio`; one sentence says the two functions differ: week 4's takes a series of realised returns, this one takes weights and estimated inputs); check with equal weights: 12.34%, 12.24%, Sharpe (12.34 - 2.00) / 12.24 = 0.845. Then many portfolios at once: a `(m, 12)` array of weights; `weights @ mu` has shape `(m,)`; for volatility show the readable loop `[np.sqrt(w @ cov @ w) for w in weights]` first, then the one-line row-wise form, and `assert np.allclose` between them (P4).
2. **What the theory assumes** (short list, G9): one period; investors care only about the mean and variance of that period's return (exactly right only if returns are normal, or more generally elliptical, or utility is quadratic); the inputs `mu` and `Sigma` are known; no transaction costs or taxes; any fraction of an asset can be held; later, lending and borrowing at the risk-free rate. Say which of these notebook 4 attacks (known inputs).
3. **Three assets: from curves to a region.** CBA, BHP, GOLD. Draw the three pairwise curves with `pt.two_asset_portfolio`. Then random three-asset portfolios: `rng = np.random.default_rng(42)`; `rng.dirichlet(np.ones(3), size=5)` printed (rows non-negative, each summing to 1); explain the Dirichlet distribution in three sentences (the standard way to draw random weights that sum to 1; `alpha = 1` spreads them evenly over all long-only mixes; `alpha < 1` favours concentrated portfolios; `alpha > 1` favours near-equal ones). Write `sample_weights`. 5,000 portfolios fill the region enclosed by the three curves. Statement (E1): "With three or more assets the **feasible set** is a region. The **efficient frontier** is still a curve: the upper-left edge of that region, from the minimum-variance portfolio upward." Aside in one paragraph: dividing independent uniform random numbers by their sum looks simpler but bunches portfolios near equal weights, so we do not use it (G11). The three-asset optimiser answers appear later as a check: maximum Sharpe CBA 19.56%, BHP 19.70%, GOLD 60.75% (Sharpe 1.313; best of the 5,000 samples about 1.313); minimum variance 27.62 / 11.81 / 60.57% at 10.57%.
4. **Twelve assets: the feasible set by simulation.** 20,000 portfolios, seed 42, first with `alpha = 1.0`, then with `alpha = 0.3`; scatter coloured by Sharpe ratio, individual assets marked and labelled, title "Feasible set: 20,000 random long-only portfolios". Expected (computed; builders quote their own output): `alpha = 1`: volatilities 5.50% to 21.53%, returns 5.76% to 19.36%, largest single weight in any portfolio 0.78, best Sharpe 1.367. `alpha = 0.3`: volatilities 4.10% to 28.12%, returns 2.29% to 21.67%, best Sharpe 1.448. Interpretation (replaces the old cell 18 note, P5): how much of the region you see depends on the sampler; with twelve assets and `alpha = 1`, random portfolios almost never get near a single asset or the edge. **Predict the output 1**: with twelve assets and `alpha = 1`, will any of 20,000 portfolios hold more than 90% in one asset? (No; the largest is about 78%.) Print the best-of-sample weights with the heading "Best of 20,000 random portfolios (an approximation)" and note they differ visibly between the two samplers while the Sharpe ratios are close.
5. **An optimiser instead of luck: minimum variance.** `from scipy.optimize import minimize`. Build the call in steps: the objective `portfolio_variance(weights)`; the constraint as a dictionary `{"type": "eq", "fun": weights_sum_to_one}` where `weights_sum_to_one(weights)` returns `np.sum(weights) - 1` (an equality constraint is a function that must equal zero); `bounds = [(0, 1)] * 12`; the starting point (equal weights); `method="SLSQP"` (one sentence: a standard method for smooth problems with constraints; the name is not examinable); `options={"ftol": 1e-12, "maxiter": 1000}` (one sentence: a tight tolerance so the weights are reproducible). Read `result.success`, `result.message`, `result.x`, `result.fun`. Result (computed): VAF 89.27%, GOLD 2.57%, RIO 2.22%, WOW 1.69%, TLS 1.58%, WDS 1.42%, CBA 1.25%, the rest 0; return 3.11%, volatility 4.00%, Sharpe 0.278 (0.2785 to four decimals; an earlier draft of this blueprint said 0.279, a rounding slip corrected by the foundation build). Checks: `assert np.isclose(weights.sum(), 1)`; `assert (weights >= -1e-9).all()`; on the illustrative A/B pair the optimiser returns 1/7 (`assert` against `pt.two_asset_min_variance_weight`). Interpretation: the minimum-variance portfolio is nearly all bond fund, with a few per cent of other assets because they are almost uncorrelated with it. Show `pt.min_variance_weights(cov)` gives the same weights.
6. **Maximum Sharpe.** Minimise the negative Sharpe ratio (optimisers minimise; to maximise, minimise the negative). Result (computed): GOLD 53.11%, WES 17.64%, RIO 16.55%, MQG 9.84%, CBA 2.86%, seven assets at 0; return 16.96%, volatility 10.06%, Sharpe 1.488. Checks: sum to 1; within bounds; `assert` the optimiser's Sharpe is at least the best simulated Sharpe. Interpretation cell (P3), in prose: the optimiser buys what had a high return per unit of risk and a low correlation with the rest (gold: Sharpe 0.90 alone and negative correlation with every share); it holds RIO and not BHP because the two are 0.84 correlated and RIO's sample mean is one point higher; it gives nothing to seven assets. What a portfolio manager would ask: is 53% gold a forecast or a description of 2024 and 2025 (gold returned 38.2% and 54.3% in those years)? Notebook 4 takes that up. State once, clearly: this is the maximum-Sharpe portfolio **for these inputs, in sample**.
7. **How close does simulation get?** Convergence plot (G12): `running_best = np.maximum.accumulate(sharpes)` (one line: the best value seen so far) against the number of portfolios drawn, x-axis on a log scale (`plt.xscale("log")`, one line), one line per `alpha`, and a horizontal line at the optimiser's 1.488. Expected values at 10, 100, 1,000, 10,000 and 20,000 draws: `alpha = 1`: 0.92, 1.19, 1.31, 1.36, 1.37; `alpha = 0.3`: 1.30, 1.32, 1.39, 1.45, 1.45. Message: simulation is a picture, not a method; it approaches the answer slowly, never reaches it, and gets worse as assets are added. Then the point that leads to notebook 4: sampled portfolios with nearly the same Sharpe ratio have quite different weights, so the top of the hill is flat. The section ends with a one-line marker: "End of the first sitting. Sections 8 to 13 use the variables made above, so when you come back, run every cell above section 8 first."
8. **The efficient frontier.** For a target return, minimise variance subject to two equality constraints (sum to 1; `w @ mu` equals the target). Write the loop over 40 targets from the minimum-variance return (3.11%) to the highest single-asset mean (21.89%, RIO), then show `pt.efficient_frontier(mu, cov)` returns the same thing as a DataFrame. Plot the curve over the `alpha = 0.3` cloud, with the minimum-variance and maximum-Sharpe portfolios marked. Curve ends (computed): (4.00%, 3.11%) and (26.53%, 21.89%); volatility rises along the curve (`assert`). One sentence (P8c): "maximise return for a given risk" and "minimise risk for a given return" trace the same curve on this efficient branch. A stacked-area or simple line chart of the weight columns along the frontier is the builder's choice (it is core content if included, not marked optional) and worth including if it fits the size budget: it shows the portfolio moving from bonds through gold to the highest-return shares.
9. **A risk-free asset: the capital market line.** The risk-free asset sits at (0, 2.0%). Any risky portfolio combined with it gives a straight line, a **capital allocation line**, with slope equal to that portfolio's Sharpe ratio. The steepest line touches the frontier at the maximum-Sharpe (tangency) portfolio. With a risk-free asset the efficient choices are the points on that line; the risky frontier lies on or below it (E9c). Computed: `E = 2.0% + 1.488 x volatility`, touching at (10.06%, 16.96%). Two points on it: half in cash, (5.03%, 9.48%); 150% in the tangency portfolio funded by borrowing 50% at the risk-free rate, (15.09%, 24.45%), which needs the borrowing assumption from section 2. Naming (E9a, E9b): the line is called the **capital market line** when the tangency portfolio is the market portfolio, which is a CAPM equilibrium result (week 4 met beta); the tangency portfolio of twelve hand-picked assets is not the market portfolio. **Two-fund separation** in one paragraph (G8): with a risk-free asset every mean-variance investor holds the same risky portfolio and chooses only how much of it to mix with cash; without a risk-free asset the best portfolio depends on the investor's tolerance for risk, which is why both "there is no single best portfolio" and "everyone holds the tangency portfolio" can be true. **Predict the output 2**: if the risk-free rate rose from 2% to 4.85%, would the maximum Sharpe ratio rise or fall, and would the tangency portfolio move up or down the frontier? (Falls to 1.206; the portfolio moves slightly up the frontier, from 16.96% return at 10.06% volatility to 17.15% at 10.20%. Exercise 2 checks it.)
10. **Constraints change the answer.** Three versions side by side in one table (computed):

    | | Long-only | Long-only, 25% cap (`max_weight=0.25`) | No bounds (`min_weight=None, max_weight=None`) |
    |---|---|---|---|
    | Weights | GOLD 53.11, WES 17.64, RIO 16.55, MQG 9.84, CBA 2.86 | GOLD 25.00, VAF 25.00, WES 20.77, RIO 18.27, MQG 6.10, CBA 3.74, TCL 1.04, WOW 0.07 | GOLD 143.54, WES 56.72, RIO 42.10, MQG 31.45, CBA 14.07, BHP 6.31, TCL 1.39, CSL -4.10, WOW -8.39, TLS -17.01, WDS -20.37, VAF -145.71 |
    | Return | 16.96% | 13.57% | 43.40% |
    | Volatility | 10.06% | 8.80% | 26.40% |
    | Sharpe | 1.488 | 1.315 | 1.568 |

    Interpretation: a cap costs some in-sample Sharpe and forces the optimiser to spread out. Removing the bounds raises the in-sample Sharpe a little and produces a portfolio nobody would hold: borrow 146% of the fund's value in bonds to buy gold. The optimiser is doing exactly what it was asked; it treats small differences in estimated means as certain. One sentence recalling short selling from week 4. Lead-in to notebook 4.
11. **Adding diversifiers** (the restored bond section). Subset the inputs with `mu[subset]` and `cov.loc[subset, subset]`. Table (computed):

    | Universe | Maximum Sharpe | its weights | Minimum-variance volatility |
    |---|---|---|---|
    | Ten shares | 0.959 (19.06%, 17.79%) | WES 51.38, RIO 41.55, MQG 6.36, TCL 0.71 | 13.32% |
    | Ten shares + VAF | 0.959 | unchanged, VAF 0 | 4.02% (VAF 92.19%) |
    | Ten shares + VAF + GOLD | 1.488 | as section 6 | 4.00% |

    Interpretation: over this decade the bond fund earned about the cash rate (1.92% against 2.0%), so it adds nothing to the maximum-Sharpe portfolio, but it transforms the low-risk end of the frontier. Gold did the opposite. Both conclusions rest on ten years of sample means; hold that thought.
12. **Using AI well** (the one AI section of the week; heading exactly `## 12. Using AI well`; about 15 minutes; the course-wide format: four parts with these bold labels in this order, then the closing line).
    - **The task.** One function from this week, with its full signature: `max_sharpe_weights(mu, cov, risk_free_rate, min_weight=0.0, max_weight=1.0)`.
    - **How to specify it.** What goes in, with types and units (`mu` annual decimals as a pandas Series, `cov` the annualised covariance DataFrame in the same asset order, `risk_free_rate` an annual decimal, the two bounds applied to every weight); what comes out (a NumPy array in the same order, summing to 1); the method in one line (minimise the negative Sharpe ratio with `scipy.optimize.minimize`, SLSQP, starting from equal weights); the edge cases (bounds that cannot sum to 1 raise `ValueError`; a failed optimisation raises `RuntimeError` and never returns a silent guess); what not to do (no new libraries, no changes to existing functions). Shown as one weak prompt ("write code to optimise a portfolio") beside one specified prompt of about six lines.
    - **A known value to check against.** Written as `assert` lines in a code cell **before** the assistant is asked (week 3 showed the same idea as a `pytest` test; say so in one clause). The illustrative pair from notebook 2 with a risk-free rate of 0.02 must return weights `[1/3, 2/3]` and a Sharpe ratio of 0.5164; on the twelve assets the long-only Sharpe ratio must be 1.488; and no random portfolio from section 4 may beat the optimiser (an inequality, so it does not depend on the random stream). The cell runs these asserts against `pt.max_sharpe_weights`, so its output is real.
    - **When it fails.** Do not paste the error back and hope. Shrink to the smallest case that fails (two assets, where the answer is known); compare intermediate numbers with the notebook (portfolio return, volatility, Sharpe ratio for equal weights: 12.34%, 12.24%, 0.845); name this week's usual faults (a Sharpe ratio with no risk-free rate, variance in place of volatility, weights that do not sum to 1, a default tolerance that leaves weights slightly off, asset labels typed separately from the data); give the assistant the failing check and its output; keep nothing you cannot explain line by line.
    - Closing line, word for word: "Say in your submission how you used the assistant: see the AI policy in the README."
13. **Going further (optional): closed forms.** Heading exactly `## 13. Going further (optional): closed forms`; first line says the section is optional, takes about 15 minutes, and that nothing in notebook 4 depends on it. With no bounds, only the budget constraint: minimum variance `w = inv(Sigma) 1 / (1' inv(Sigma) 1)`; tangency `w` proportional to `inv(Sigma)(mu - rf 1)`. `np.linalg.solve(cov, b)` computes `inv(cov) @ b` without forming the inverse. Checks (computed): all twelve assets, minimum variance closed form equals the unbounded optimiser (VAF 90.49%, volatility 3.97%, return 2.94%); tangency closed form equals the unbounded column of the section 10 table (Sharpe 1.568). Ten shares only: closed-form tangency WES 67.02, RIO 51.95, MQG 13.29, BHP 8.20, CBA 7.44, TCL 6.39, CSL -3.81, WOW -7.46, TLS -15.97, WDS -27.04 (Sharpe 1.018). The frontier constants `A = 1'inv(Sigma)1 = 634.73`, `B = 1'inv(Sigma)mu = 18.635`, `C = mu'inv(Sigma)mu = 2.9510`; the maximum Sharpe ratio squared is `C - 2 B rf + A rf^2`, giving 1.568. One caution: the tangency formula only makes sense when the minimum-variance portfolio returns more than the risk-free rate (`B / A` = 2.94% here against 2.0%); with `rf = 0.036` it does not, and `pt.closed_form_tangency` raises a `ValueError` on purpose (shown inside `try`/`except`, printing the message; not a raising cell). One sentence naming the utility formulation (maximise `w'mu - (lambda / 2) w'Sigma w`) as the other standard way to pick a point on the frontier.

**Your turn**

| # | Task | Tests | Expected answer (computed) |
|---|---|---|---|
| 1 | Use `pt.portfolio_stats` on the 60/40 portfolio from notebook 1 exercise 5. Where does it sit relative to the frontier at the same volatility? | module functions, reading the frontier | 8.60%, 9.14%, Sharpe 0.722; the frontier offers 15.46% at that volatility (`np.interp(0.0914, frontier["volatility"], frontier["return"])`, explained in one line), so the 60/40 mix sits well inside the feasible set |
| 2 | **What breaks if the risk-free rate is 3.60%?** The week uses 2.0%, the average cash rate target over the sample. The target on 31 December 2025, the last day of the data, was 3.60%. (a) Recompute the long-only maximum-Sharpe portfolio with `rf = 0.036` and with `rf = 0.0485` (the target on 9 December 2026). What changes most: the weights or the Sharpe ratio? (b) With `rf = 0.036`, compute the Sharpe ratio of VAF on its own and of the minimum-variance portfolio. What has happened to the low-risk end of the frontier, and why is it a problem to judge ten years of returns against a rate from the end of the period? (c) (optional, uses section 13) Call `pt.closed_form_tangency(mu, cov, 0.036)` inside `try`/`except` and explain the message. | sensitivity to the risk-free rate; why the rate must come from the same period as the returns | (a) 3.60%: Sharpe 1.329, GOLD 52.9, WES 18.2, RIO 17.4, MQG 9.9, CBA 1.6. 4.85%: Sharpe 1.206, GOLD 52.6, WES 18.8, RIO 18.2, MQG 10.0, CBA 0.4. The long-only weights barely move; the Sharpe ratio falls. (b) VAF: -0.40 (it is -0.02 at 2.0%); minimum-variance portfolio: -0.12 (0.28 at 2.0%). The bond fund and every portfolio near the low-risk end now have an expected return below the risk-free rate, because the sample average return of bonds (1.92%) comes from years when cash paid far less than 3.60%: the rate and the returns describe different regimes. (c) `ValueError`: the unbounded minimum-variance portfolio returns 2.94%, below 3.60%, so no tangency portfolio exists and the capital market line construction of section 9 fails without bounds. Do not quote weights from the unbounded optimiser at 3.60%: it runs away to positions of thousands of per cent |
| 3 | Maximum Sharpe with a 20% cap. Then try `max_weight=0.05` (inside `try`/`except`, printing the message) and explain the error. | bounds, infeasible constraints | GOLD, VAF, RIO, WES 20.00 each, MQG 6.90, CBA 5.15, TCL 4.03, WOW 2.92, BHP 1.00; 13.98%, 9.82%, Sharpe 1.221. `ValueError`: twelve weights of at most 5% cannot sum to 1 |
| 4 | Trace the frontier of the ten shares only and plot it with the twelve-asset frontier. | subsetting inputs, reading two frontiers | share-only frontier starts at (13.32%, 10.35%) and ends at (26.53%, 21.89%); it lies to the right of the twelve-asset frontier everywhere except the shared top end |
| 5 (harder) | An investor wants the highest expected return with volatility no more than 8%. Solve it with an inequality constraint `{"type": "ineq", "fun": ...}` (the function must be non-negative). Check the answer lies on the efficient frontier. | a new constraint type, model check | 13.52% at 8.00%: GOLD 40.83, VAF 22.54, WES 12.88, RIO 12.75, MQG 7.48, CBA 3.53; `pt.target_return_weights(mu, cov, 0.1352...)` gives the same volatility |

**Sanity-check asserts**: weights sum to 1 and respect bounds after every optimisation; loop and vectorised volatilities agree; optimiser equals the two-asset closed form; optimiser Sharpe is at least the best sampled Sharpe; frontier volatility is non-decreasing; (optional section) closed forms equal the unbounded optimiser. Mention once that `tests/test_portfolio_tools.py` holds these checks as `pytest` tests and that `python3 -m pytest` in the terminal runs them (week 3 thread).

**Threads**: numerical solving with `scipy.optimize` (sections 5 to 10; `minimize` is taught here and nowhere else in the course); checking a model (asserts, closed forms, pytest); using AI well (section 12).

### 4.4 `4_what_goes_wrong.ipynb` (core 1.5 hours; no optional material)

**Objectives**

- Show that expected-return estimates are unstable across sub-periods while volatilities and correlations are much more stable.
- Measure the gap between in-sample and out-of-sample performance of an optimised portfolio.
- Show how sensitive the weights are to small changes in the inputs.
- Apply two simple remedies (weight caps, an equal-weight benchmark) and name two more.
- Describe what happened to the bond-share relationship in 2021 to 2022 and why a covariance matrix estimated before it did not warn of it.

**Before you start**: notebooks 1 to 3; FM_momentum, week 4 (look-ahead bias, `rolling`, drawdown, `fig, ax`; notebook 6 exercise 5 met the idea of in-sample against out-of-sample, and this notebook defines both terms itself); FM_equity_research, week 2 (`resample`); FM_yield_curve, week 3 (duration: bond prices fall when yields rise).

Opening paragraph wording to use (E10): "Mean-variance optimisation is foundational and widely used. It is also notoriously sensitive to its inputs." Never "robust".

**Sections**

1. **The inputs are estimates.** Recall the standard errors from notebook 1 (table of `mu` plus or minus one standard error). The differences in mean between most pairs of shares are smaller than the standard errors, yet the optimiser treats them as exact.
2. **Split the sample.** `first = returns.loc[:"2020"]` (1,266 days), `second = returns.loc["2021":]` (1,264 days); `pt.estimate_inputs` on each. Table (computed, per cent):

   | | mu 2016-20 | mu 2021-25 | vol 2016-20 | vol 2021-25 |
   |---|---|---|---|---|
   | BHP | 27.56 | 14.27 | 30.17 | 25.52 |
   | CBA | 7.08 | 19.04 | 23.35 | 19.69 |
   | CSL | 24.40 | -5.81 | 26.18 | 22.95 |
   | MQG | 18.74 | 13.86 | 27.72 | 23.09 |
   | RIO | 28.31 | 15.46 | 27.27 | 25.78 |
   | TCL | 12.32 | 6.45 | 23.08 | 16.88 |
   | TLS | -4.18 | 15.20 | 22.40 | 14.58 |
   | WDS | 4.47 | 11.83 | 30.00 | 28.42 |
   | WES | 19.21 | 15.27 | 21.32 | 19.59 |
   | WOW | 15.17 | 2.33 | 20.11 | 18.68 |
   | VAF | 4.23 | -0.40 | 3.43 | 4.86 |
   | GOLD | 11.25 | 20.10 | 15.47 | 14.81 |

   Three numbers that summarise it (`np.corrcoef`): the correlation between the two columns of means is **-0.10**; between the two columns of volatilities **0.94**; between the 66 pairwise correlations in the two halves **0.77**. Scatter plots of first half against second half for means and for volatilities, as two panels side by side (`fig, axes = plt.subplots(1, 2, figsize=(11, 4.5))`, with the one-line reminder of week 4), make the point visually. Message: risk is fairly persistent; average return is not. The first half told you nothing about which assets would do well in the second.
3. **Two halves, two "optimal" portfolios.** Maximum Sharpe on each half (computed): 2016-20: VAF 61.13, GOLD 15.12, RIO 10.40, CSL 5.28, WES 4.02, MQG 2.74, WOW 1.31 (in-sample Sharpe 1.648). 2021-25: GOLD 46.15, TLS 21.85, CBA 17.27, RIO 7.84, WES 5.28, MQG 0.82, WDS 0.80 (in-sample Sharpe 1.788). The sum of absolute weight differences is 1.44: 72% of the portfolio would have to be traded to move from one to the other. A side-by-side bar chart.
4. **Out of sample.** Define the two terms here, in full, before using them (week 4 met the idea only in an exercise): a result is **in-sample** when it is measured on the same data that were used to choose the portfolio, and **out-of-sample** when it is measured on data that played no part in the choice. Only the second says anything about what an investor could have earned. **Predict the output 1**: you built the 2016-20 maximum-Sharpe portfolio on 31 December 2020 and held those weights through 2021-25. Did it beat simply holding all twelve assets in equal weights? Then compute with `pt.portfolio_stats(w_first, mu_second, cov_second, rf)` (computed):

   | Portfolio (weights fixed from 2016-20 data) | 2021-25 return | volatility | Sharpe |
   |---|---|---|---|
   | Maximum Sharpe, long-only | 5.12% | 5.64% | 0.553 |
   | Maximum Sharpe, 25% cap | 9.58% | 8.31% | 0.912 |
   | Equal weight (needs no estimates) | 10.63% | 10.18% | 0.848 |
   | For reference, the 2021-25 maximum-Sharpe portfolio, which needed hindsight | 18.11% | 9.01% | 1.788 |

   Model check: the same out-of-sample figures from the daily series `second.values @ w_first` (`assert np.isclose`). Interpretation: the in-sample Sharpe ratio promised 1.65 and the portfolio delivered 0.55, less than equal weights, because it had put 61% into bonds just before their worst period. Link to week 4: the full-sample "optimum" in notebook 3 is an in-sample result with look-ahead; nobody could have held it. **State the limits of this evidence honestly**: this is one split of one decade. Exercise 1 uses a different split and the optimised portfolio wins. The lesson is not "optimisation always loses"; it is that the result depends almost entirely on whether the sample means happen to persist, and you cannot tell in advance.
5. **Perturb the inputs.** Back to the full-sample inputs.
   - One at a time (computed): lower GOLD's expected return by 2 percentage points (less than half its standard error): GOLD weight 53.11% to 50.58%, Sharpe 1.488 to 1.385. Lower RIO's by 2 points: RIO 16.55% to 10.68% and BHP 0% to 4.69% (two highly correlated assets are near substitutes, so a small change flips the optimiser between them). **Predict the output 2** before the RIO cell: which asset gains most of the weight RIO loses?
   - Many at once: `rng = np.random.default_rng(42)`; 200 trials; in each, `mu_trial = mu.values + rng.normal(0, standard_errors)` and re-optimise (long-only, and with a 25% cap). Expected ranges of the long-only weights across the 200 trials (computed; builders quote their own output): GOLD 18% to 65%, WES 0% to 50%, RIO 0% to 46%, TCL 0% to 50%, VAF 0% to 41%, BHP 0% to 38%, CBA 0% to 37%. A box plot (`plt.boxplot`, one line of explanation) of the twelve weights. Then evaluate each perturbed-input portfolio with the unperturbed inputs: median Sharpe 1.34, minimum 0.90, against 1.488 at the optimum and 0.845 for equal weights. Message: very different portfolios have similar Sharpe ratios under any one set of inputs, so the "optimal" weights are not well determined by the data.
6. **Simple remedies.**
   - **Weight caps.** With a 25% cap the perturbed weights cannot exceed 25%, GOLD sits at the cap in almost every trial, and the out-of-sample table in section 4 improved. A cap is a way of saying "I do not believe my estimates that much".
   - **An equal-weight benchmark.** It uses no estimates at all, so it has no estimation error. Always report it beside an optimised portfolio. If the literature is cited, use only: DeMiguel, Garlappi and Uppal (2009), "Optimal Versus Naive Diversification: How Inefficient is the 1/N Portfolio Strategy?", Review of Financial Studies 22(5). **Not confirmed in this blueprint.** The builder of notebook 4 opens the journal's or a publisher's page for the paper, checks authors, title, journal, volume and year, and cites the URL; if that cannot be done, the citation is omitted and the argument kept. In either case the notebook states no finding of the paper beyond its title's question, and nothing unconfirmed is printed as fact.
   - **Use the stable input.** The minimum-variance portfolio needs only the covariance matrix. Its weights barely move between the halves (sum of absolute differences 0.22, against 1.44 for maximum Sharpe; 2016-20: VAF 92.84%; 2021-25: VAF 84.59%).
   - **Named only** (decision 6): shrinkage estimators (pull noisy estimates towards a simple structured target) and the Black-Litterman model (start from market-capitalisation weights and tilt towards your views). One sentence each, no code.
7. **Episode: when bonds stopped cushioning shares (2021 to 2022).** Uses the week's own data first, external facts second. Define `shares = returns[pt.SHARE_TICKERS].mean(axis=1)` (an equal-weight basket of the ten shares, rebalanced daily) and `bonds = returns["VAF"]`.
   - **The cushion working: February to March 2020** (20 February to 23 March 2020, computed): share basket -31.2%, VAF -0.5%, GOLD +10.3%.
   - **By year** (computed): compound return of the basket, VAF and GOLD, and the correlation of daily share and bond returns.

     | Year | Share basket | VAF | GOLD | daily correlation, shares and bonds |
     |---|---|---|---|---|
     | 2016 | 13.0% | 2.2% | 9.7% | -0.27 |
     | 2017 | 16.6% | 3.3% | 3.3% | -0.13 |
     | 2018 | 8.6% | 4.6% | 8.4% | -0.22 |
     | 2019 | 32.4% | 7.0% | 19.7% | -0.05 |
     | 2020 | 5.6% | 4.3% | 12.7% | -0.16 |
     | 2021 | 19.1% | -3.0% | 1.6% | 0.14 |
     | 2022 | 9.6% | -9.7% | 6.5% | 0.29 |
     | 2023 | 13.0% | 4.8% | 12.3% | 0.22 |
     | 2024 | 4.3% | 2.7% | 38.2% | 0.28 |
     | 2025 | 7.6% | 3.3% | 54.3% | 0.07 |

     The correlation was negative in every year of the first half and positive in every year of the second.
   - **Rolling correlation chart**: `shares.rolling(252).corr(bonds)` (week 4's `rolling`), with a line at zero. Lowest -0.36 (17 March 2020), highest 0.48 (20 June 2024).
   - **The bond fall**: VAF's adjusted price fell 15.6% from its high on 5 November 2020 (45.95) to its low on 15 June 2022 (38.80), and at 31 December 2025 (44.33) had still not regained the high. Compute with `idxmax` and `idxmin`. One sentence: "A peak-to-trough fall like this is a drawdown. Week 4 measured drawdown and maximum drawdown; the risk module later in the course returns to it." No further drawdown analysis, no VaR.
   - **Falling together**: months in which both the share basket and VAF fell (monthly returns by `resample("ME")`, taught in week 2): 5 of 60 in 2016-20, 17 of 60 in 2021-25, 6 of 12 in 2022 (January, April, May, June, September, December). In the June quarter of 2022: shares -7.2%, VAF -4.3%, a 60/40 mix -5.9%.
   - **Honest caveat, to be stated in the notebook**: our share basket rose 9.6% over calendar 2022, because three of its ten members are resource companies that gained from commodity prices (BHP +38.5%, RIO +28.0%, WDS +78.6% on Yahoo's adjusted prices). The episode was sharper elsewhere; see the external facts.
   - **External facts** (state with source; do not add others; a row marked "Not confirmed" or "To be confirmed" is left out of the notebook unless the builder confirms it against the named kind of source and cites it):

     | Fact | Status | Source |
     |---|---|---|
     | RBA cash rate target was 0.10% from 4 November 2020; first increase 4 May 2022 (to 0.35%); eight increases in 2022 took it to 3.10% on 7 December 2022 | Confirmed 23 December 2026 | Reserve Bank of Australia, "Cash Rate Target" page (copy in the work folder `rba/cash-rate.html`) |
     | S&P 500 total return for calendar 2022: -18.1% | Confirmed by web search 23 December 2026 | S&P Global Market Intelligence, "S&P 500 logs its worst annual performance since 2008" |
     | Bloomberg US Aggregate Bond Index return for 2022: -13.0%; previous worst calendar year 1994 at -2.9% | Confirmed by web search 23 December 2026 | Callan, 2022 capital markets review (builder to record the exact page title and URL when writing) |
     | S&P/ASX 200 total return for calendar 2022: about -1.1% | Confirmed by web search 23 December 2026 | Macquarie investment strategy update, 10 January 2023; Market Index |
     | An Australian broad bond index return for 2022 | **Not confirmed.** Sources found disagree on index and figure (about -10%). Use the week's own figure for VAF (-9.7%, described as "the bond ETF in our data") and do not quote an index figure | none |
     | Cause: inflation rose sharply in 2021-22 and central banks raised rates quickly, which lowers bond prices (duration, week 3) and at the same time the value placed on shares' future profits | Standard explanation; state it as the common account, without figures for inflation | To be confirmed against an RBA Statement on Monetary Policy from 2022 if a citation is wanted |

   - **The lesson, tied to the model**: a covariance matrix is an average over a regime. Estimated on 2016-20 it said bonds were a hedge for shares (correlation below zero); the 2016-20 maximum-Sharpe portfolio was 61% bonds for that reason. When the source of risk changed from growth scares to inflation and interest rates, both assets responded in the same direction. Diversification is a property of the regime that produced the data, not of the asset labels.
8. **What a careful analyst does.** Five bullets: state where every input came from and how uncertain it is; report equal weight and capped results beside the optimum; test out of sample; treat expected returns as views to be argued for (for a bond fund, the current yield is a more sensible starting point than a past average return), with the sample mean as only one piece of evidence; remember the assumptions list in notebook 3 (one period, mean and variance only, no costs).
9. **Recap of the week** (replaces the old conclusion; describes only what the four notebooks did; E8) and **Next**: FM_options (week 6) reuses `default_rng` sampling for Monte Carlo and `scipy.optimize` for implied volatility, and points back to notebook 1 section 5 for the gap between the arithmetic mean and compound growth; the risk module later in the course returns to drawdown and tail risk (no repository is named for it).

**Your turn**

| # | Task | Tests | Expected answer (computed) |
|---|---|---|---|
| 1 | Repeat section 4 with a different split: estimate on 2016-22, test on 2023-25. Does the optimised portfolio beat equal weights this time? What does that tell you about the section 4 result? | out-of-sample testing, honesty about one sample | Estimated portfolio: GOLD 46.72, RIO 13.35, CSL 12.54, MQG 11.25, BHP 9.28, WES 4.60, WOW 2.25; in-sample Sharpe 1.256. Out of sample 17.79%, 9.92%, Sharpe 1.592; equal weight 9.88%, 9.02%, 0.874. Yes, it wins, because gold kept rising. The outcome depends on the split |
| 2 | Compare the minimum-variance weights estimated on each half, and hold the 2016-20 minimum-variance portfolio through 2021-25. | stable against unstable inputs | weights nearly unchanged (VAF 92.84% against 84.59%); out of sample 0.47%, 4.76%, Sharpe -0.32: stable weights, but low risk was not low loss when bonds fell |
| 3 | Cap sweep: for caps of 1.0, 0.5, 0.25, 0.15, 0.10 and 1/12, estimate on 2016-20 and report in-sample and 2021-25 Sharpe ratios. | constraints as a remedy; reading a non-monotonic result | in-sample 1.648, 1.634, 1.522, 1.327, 1.092, 0.860; out of sample 0.553, 0.784, 0.912, 0.694, 0.774, 0.848. In-sample falls steadily; out-of-sample is best at 25% here but does not improve steadily, so do not read a rule into one sample |
| 4 | Was gold a better diversifier than bonds? Yearly daily correlation between the share basket and GOLD, and a rolling 252-day chart. | applying the episode method to another asset | negative in every year: -0.48, -0.23, -0.21, -0.21, -0.24, -0.07, -0.16, -0.27, -0.01, -0.10 |
| 5 (harder) | A walk-forward test, 2019 to 2025: at the start of each year estimate inputs from the previous three calendar years, compute (a) maximum Sharpe, (b) maximum Sharpe with a 25% cap, (c) equal weight, hold for the year, and join the daily returns. Report annualised return, volatility and Sharpe for each. | combining week 4 backtesting with this week's optimiser; no look-ahead | (a) 12.17%, 8.65%, 1.176; (b) 12.49%, 9.73%, 1.079; (c) 12.67%, 12.97%, 0.823. Yearly returns for (a): 17.6, 8.4, 0.4, -1.1, 13.8, 17.8, 35.1%; for (c): 29.3, 7.0, 15.7, 7.9, 12.4, 6.8, 10.8%. Similar total growth (about 2.3 times), lower volatility for the optimised portfolios, very different paths |

**Sanity-check asserts**: weights sum to 1 in every trial of the perturbation loop; out-of-sample statistics from the matrix form equal those from the daily series; the two halves together contain all 2,530 rows; `assert` that equal weights sum to 1.

**Threads**: checking a model (above); numerical solving reused inside loops; the AI section is not repeated.

---

## 5. Notation and glossary

### 5.1 Notation table (shown in notebook 1 section 1, repeated in the README)

| Symbol | Meaning | Variable name |
|---|---|---|
| `P_t` | adjusted closing price on day t (AUD) | `prices` (DataFrame) |
| `r_t` | daily simple return `P_t / P_(t-1) - 1` | `returns` (DataFrame of daily simple returns; never used for expected returns) |
| `mu` | vector of estimated expected returns, per year | `mu` (Series) |
| `sigma_i` | volatility of asset i, per year | `vols` (Series) |
| `rho_ij` | correlation between assets i and j | `corr` (DataFrame) |
| `Sigma` | covariance matrix, per year; `Sigma_ij = rho_ij sigma_i sigma_j` | `cov` (DataFrame) |
| `w` | vector of portfolio weights, summing to 1 | `weights`; named portfolios `w_equal`, `w_min_var`, `w_max_sharpe`, `w_capped`, `w_first`, `w_second` |
| `mu_p = w'mu` | portfolio expected return | `portfolio_return` |
| `sigma_p = sqrt(w'Sigma w)` | portfolio volatility | `portfolio_volatility` |
| `r_f` | risk-free rate, per year (2.0%) | `rf` in notebooks; the function argument is `risk_free_rate` |
| `S = (mu_p - r_f) / sigma_p` | Sharpe ratio | `sharpe`; function `portfolio_sharpe_ratio` |
| | number of assets, number of sampled portfolios | `n_assets`, `n_portfolios` |
| | random number generator | `rng` |
| | list of asset names in data order | `tickers` |

Markdown uses `E(R_p)` only once, when first defining expected return, and then `mu_p`; chart axes say "Expected return (% a year)" (P6). FM_options uses `r` for a continuously compounded rate; this week's `rf` is a simple annual rate, and notebook 2 section 8 says so in one clause. "CAGR" means week 4's definition, `(1 + total return) ** (252 / number of returns) - 1`.

### 5.2 Wording rules

- "Feasible set" (many assets) and "opportunity set" (two assets) for everything attainable; "efficient frontier" only for the upper-left boundary from the minimum-variance portfolio upward.
- "Maximum-Sharpe portfolio" or "tangency portfolio"; never "most efficient portfolio" (P8a).
- "Minimum-variance portfolio" (it also has minimum volatility).
- "Capital allocation line" for any line from the risk-free asset through a risky portfolio; "capital market line" with the CAPM caveat.
- "Estimated expected return" or "sample mean" when the number came from data.
- "Volatility" for the annualised standard deviation of returns; "risk" means volatility this week.
- "Shares" for the ten companies; "assets" for all twelve.

### 5.3 Glossary additions (README)

| Term | Meaning in this course |
|---|---|
| **expected return** | The mean of the distribution of next period's return. Unknown; this week it is estimated by the historical mean return times 252. |
| **covariance matrix** | Table of covariances between every pair of assets; variances on the diagonal. |
| **weights** | Fractions of portfolio value in each asset, summing to 1. A negative weight is a short position. |
| **long-only** | Every weight is zero or positive. |
| **feasible set** | Every risk and return combination that some allowed portfolio achieves. |
| **efficient frontier** | The feasible portfolios with the highest expected return for their volatility. |
| **minimum-variance portfolio** | The feasible portfolio with the lowest volatility. |
| **risk-free rate** | The return on an asset with no risk over the period. This week: 2.0% a year (average RBA cash rate target, 2016 to 2025). |
| **Sharpe ratio** | (expected return - risk-free rate) / volatility, all annual. The same formula as week 4, applied to expected returns and with a risk-free rate of 2.0% in place of zero. |
| **tangency (maximum-Sharpe) portfolio** | The risky portfolio with the highest Sharpe ratio. |
| **capital market line** | The line from the risk-free asset through the tangency portfolio, when that portfolio is the market portfolio. |
| **estimation error** | The difference between an input estimated from data and its true value. |
| **in-sample / out-of-sample** | Measured on the data used to choose the portfolio / on data not used. |
| **ETF** | Exchange-traded fund: a fund whose units trade on the exchange like a share. |

---

## 6. Finding coverage

Every ID in `CONTENT_REVIEW.md`. "nb" = notebook; "s" = section.

| ID | Resolution |
|---|---|
| E1 | The "surface" sentences are deleted with the old notebook. nb3 s3 states that the feasible set is a region and the frontier is its upper-left edge, still a curve. Wording rule 5.2. |
| E2 | Charts are titled "opportunity set" or "feasible set"; nb2 s3 marks the minimum-variance point and separates efficient from dominated; the frontier is computed and drawn in nb3 s8; no function is called `plot_efficient_frontier`. |
| E3 | nb2 s5: correct statements, the `rho < s_low / s_high` condition with its one-line derivation, the table of minima, and exercise 3 on all 66 pairs. |
| E4 | One risk-free rate, `pt.RISK_FREE_RATE`; `portfolio_sharpe_ratio` has no default for `risk_free_rate`; the three-asset class is gone. nb3 exercise 2 shows what breaks at 3.60%. |
| E5 | The pairs-only sampler is removed. Pairwise curves are drawn as curves (nb3 s3) and never reported as an optimum; optima come from the optimiser (nb3 s5, s6). |
| E6 | `np.random.default_rng(42)` passed explicitly everywhere; sampled results are labelled "best of N random portfolios"; the optimiser answer is shown beside them (nb3 s4 to s7); the instability of weights leads into nb4 s5. |
| E7 | The "Lab 11" pointer is deleted with the old notebook. The bond section is restored as nb3 s11 using VAF estimated from data. |
| E8 | The conclusion is rewritten as the week recap in nb4 s9 and describes only what the notebooks do. Changing correlations are demonstrated with data in nb4 s7. |
| E9 | nb3 s9: CAL defined first, CML with the CAPM condition, "the line replaces the frontier as the efficient set", tangency portfolio of twelve assets is not the market portfolio. |
| E10 | "Robust" is not used; nb4 opening paragraph wording fixed in 4.4. |
| E11 | Typed-in sector inputs are deleted. All inputs are estimated in nb1 from a documented snapshot with stated period, frequency and conventions; the risk-free rate has a source and period, the same period as the returns, and nb3 exercise 2(b) shows why that matters. |
| E12 | `requirements.txt` in 2.5: the course-wide core block with lower bounds, then the two extras this week imports (`seaborn`, `ipywidgets`). Everything imported is listed. |
| E13 | (a) 101-point grid and `int(round(w * 100))`, labels say "weight in A"; (b) titles built from `rho`; (c) no hard-coded axis limits, legend rules in section 4. |
| G1 | nb1 in full: simple and log returns (the across-time fact as a recall of week 4, the across-assets fact taught here), sample statistics with `ddof=1`, annualisation, arithmetic mean against CAGR, adjusted prices, sample period, standard error of the mean. |
| G2 | nb3 s5 and s6: `scipy.optimize.minimize` built step by step; module functions. |
| G3 | Matrix form: nb1 s6 to s8, nb2 s7, nb3 s1. Two-asset closed form: nb2 s4. N-asset closed forms: nb3 s13, optional (decision 8). |
| G4 | nb3 s9: the line is computed and drawn, with a half-cash point and a levered point; the Australian risk-free rate is sourced. |
| G5 | nb3 s8: frontier traced by target return; `pt.efficient_frontier`. |
| G6 | Constraints stated in nb3 s1; long-only, capped and unbounded solutions side by side in nb3 s10; cap exercises. |
| G7 | nb4 s1 to s6: split sample, out-of-sample comparison, perturbation, remedies; shrinkage and Black-Litterman named only (decision 6). |
| G8 | Two-fund separation paragraph in nb3 s9; the utility formulation is named in one sentence in nb3 s13. No risk-aversion parameter in the main text (decision 8). |
| G9 | Assumptions list in nb3 s2, referred back to in nb4 s8. |
| G10 | Functions only; no classes. Weights printed as labelled Series, so `zip` and `enumerate` (week 3) are not needed; no type hints; `[:, None]`, `@`, `np.outer`, `argmin` and `np.maximum.accumulate` are each explained where first used. The leading-underscore convention gets one sentence. |
| G11 | One sampler (Dirichlet), explained in nb3 s3 with the role of `alpha`; `alpha` is a function argument; normalised uniforms are mentioned in one paragraph as what not to do. |
| G12 | Convergence plot in nb3 s7. |
| G13 | ASX shares and ETFs, AUD, RBA cash rate. |
| S1 | nb1 opens with a question; each formula appears where it is first computed (nb2 s1, nb2 s8, nb3 s1). |
| S2 | One module of small functions; both classes and the dead function are gone. |
| S3 | Self-contained numbered week in this repository (file plan). The review's five-notebook sketch is merged into four in the order set by the coordinator: inputs, two assets, many assets, what goes wrong. No separate `lab.ipynb`; practice is the "Your turn" sections (decision 2). |
| S4 | nb3 s3: three pairwise curves, then the cloud that fills the region; no new class, one idea. |
| S5 | Resolved with E7. |
| P1 | Template in section 4: objectives, "Before you start", times in the README (Core and With optional columns), "Recap" and "Next". |
| P2 | Two or three predict prompts and five exercises with executed collapsed solutions per notebook; expected answers given. The instructor-only comment is gone. |
| P3 | Interpretation paragraphs are specified after every result (nb3 s5, s6, s10, s11; nb4 s3, s4, s7). |
| P4 | No redundant calls; readable loop then vectorised form; `alpha` is an argument; figures at most (9, 6). |
| P5 | Replaced by the interpretation in nb3 s4 (what the sampler shows) and nb1 s7 (average share correlation 0.33). |
| P6 | Notation table 5.1; `returns` always means the daily series, `mu` the estimates. |
| P7 | Optional `ipywidgets.interact` slider in nb2 s5 with the static chart as the reference. |
| P8 | Wording rules 5.2; risk = volatility stated in nb2 s1; equivalence of the two problems stated in nb3 s8. |
| P9 | rho = -1 and +1 are plotted; riskless weights stated; predict prompt on the rho = -1 weight; exercise 4. |
| P10 | Correct takeaway wording in nb2 s5 and in the recaps. |
| X1, X2, X3 | The text is deleted with the old notebook; no replacement contains the typos. |
| X4 | README outline 2.4, in the course-wide section order with the standard AI paragraph. |
| X5 | Numbered snake_case file names; `Lecture Material.ipynb` deleted. |
| X6 | Double quotes throughout (common rules). |
| X7 | One H1 per notebook, H2 sections, no empty cells, no sentence used as a heading. |
| X8 | Restart and run all before committing; execution counts from 1. |
| X9 | `.gitignore` rewritten to the course-wide core list. **CODEOWNERS: not addressed** here, because who should own this repository is for the course owner (section 9, Q6). |
| X10 | Moot: the US sector table is gone. "Share", "asset" and "sector" used as in 5.2. |
| X11 | Moot: the code is rewritten; no placeholder-free f-strings, no shadowed loop variables, loop-invariant code outside loops. |

Repository decisions: 1 (file plan), 2 (exercises here with collapsed solutions), 3 (ASX snapshot plus VAF and GOLD), 4 (functions; week 5), 5 (Dirichlet for the picture, scipy for the answer, convergence plot), 6 (nb4 s5 and s6), 7 (one rate, 2.0%; Q1 is settled), 8 (main text against optional section).

---

## 7. Assessment material

There is no assessment material in this repository on any branch (the 2025 tutorial was unassessed practice), and none is created. Exercises are practice with published solutions (C6).

> **Owner to confirm**
> 1. Whether week 5 carries any assessed work. If it does, it should live in a task sheet without published solutions; the natural task is "choose your own eight to twelve ASX tickers, estimate inputs, build capped maximum-Sharpe and equal-weight portfolios on the first part of the sample, and report out-of-sample results with a one-page commentary". Not written here.
> 2. Whether `FM_labs` still contains a portfolio lab ("Lab 11") that refers to names in the old notebook (`MultiAssetOptimisation`, `sector_corr`, TLT). Those names never existed in an importable module, so nothing can break at import, but a lab that tells students to "use the class from the lecture" would now point at something that is gone. `FM_labs` is out of scope (C2); the owner should check.
> 3. The AI paragraph (C5). The README uses the course-wide text from the cross-week check word for word (section 2.4 item 7); the owner approves that text once for all weeks. This week has no submission, so no disclosure form is needed here.
> 4. Redistribution of the Yahoo price snapshot in a public repository (`data/README.md` caveat 4).
> 5. The wording of C18 for week 5 in `COURSE_DECISIONS.md` (Q2): this blueprint teaches "the 2021 to 2022 breakdown of the bond-share hedge", because "2022 bond and equity falls" is not true of Australian data.

---

## 8. Build order and parallelism

Rules for every builder: edit files in the working tree only and never commit, stage, stash or reset (the coordinator commits); use the one shared build environment at `/tmp/claude-0/s/423323922360/scratchpad/work/build/FM_portfolio_optimisation/venv` and do not install into it (report a missing package); execute a notebook from the repository root with `<venv>/bin/jupyter nbconvert --to notebook --execute --inplace --ExecutePreprocessor.record_timing=False --ExecutePreprocessor.timeout=900 <notebook>` and without `--allow-errors` (the one deliberate error cell carries the `raises-exception` tag); kernelspec is the plain `python3` kernel ("Python 3") with no local paths; afterwards remove `__pycache__`, `.pytest_cache`, `.ipynb_checkpoints` and anything written outside `data/` and `output/`.

1. **First, one builder (the foundation step)**: create the build environment (`python3 -m venv`, then the repository's new `requirements.txt` plus `jupyter`, `nbconvert`, `ipykernel`, `pytest`). Copy `portfolio_tools.py`, `tests/`, `pytest.ini` and `data/asx_prices.csv` from the work folder; verify the SHA-256 of the CSV; apply the changes in section 3.5 to the module and the tests; write `data/README.md`, `tools/build_data.py`, `requirements.txt`, `.devcontainer/devcontainer.json`, `.gitignore`; delete `Lecture Material.ipynb` from the working tree; run `python3 -m pytest` (30 pass: 12 in `test_portfolio_tools.py`, 18 in `test_reference_values.py`). No notebook may start until this is done, because every notebook imports the module and reads the snapshot.
2. **Then four notebooks in parallel**, one builder each, in this order if they are built one after another: `1_from_prices_to_inputs.ipynb`, `2_two_assets_by_hand.ipynb`, `3_many_assets_and_the_efficient_frontier.ipynb`, `4_what_goes_wrong.ipynb`. None of them needs the week 3 curve package. They share only the module, the snapshot, the standard opening cell (3.3) and the names in 5.1. Cross-references between notebooks use the section titles fixed in section 4 of this blueprint. No notebook writes a file another reads.
   - Notebook 1 teaches functions that already exist in the module; its builder must not change the module. If a builder believes the module is wrong, they report it and do not patch locally.
   - Notebook 3 is the largest; give it the most time.
   - Every collapsed solution is executed separately by its builder and its output compared with the expected answer here.
3. **Then one builder**: README (needs the final section titles and times), the status table in `CONTENT_REVIEW.md`, and an end-to-end check: `jupyter nbconvert --to notebook --execute` on all four with the network disabled, `python3 -m pytest`, a read-through for the wording rules in 5.2 (search for "efficient frontier", "optimal", "robust", "surface", "Lab 11", and for the old names `pt.sharpe_ratio`, `def sharpe_ratio`, `download_prices`, `download_snapshot`), a search for em dashes and type hints, file sizes (under 1 MB), no cell printing more than 12 table rows, and that every prose number matches its output.
4. **Independent finance check** after the build: the annualisation conventions (the review could not check them before price data existed), the external facts table in nb4 s7, and every statement in nb2 s5 and nb3 s9.

---

## 9. Open questions and risks

Status after the cross-week check: Q1 is settled by the coordinator (2.0%, with the exercise at 3.60%); Q7 is settled (section 4 common rules list who teaches what); Q6 is settled for requirements, devcontainer and AI paragraph, and CODEOWNERS stays with the owner; Q3 to Q5, Q8, Q9, Q11 and Q12 keep their defaults, which the cross-week check adopted (its D19 to D23 and D9); Q2 and Q10 are kept as designed and Q2 goes to the owner as a register wording change.

| # | Question or risk | Recommended default (used in this blueprint) |
|---|---|---|
| Q1 | **Which risk-free rate.** The decision says one stated rate with source and date. Three candidates were computed: 2.0% (average RBA cash rate target over the sample, 1.97% rounded), 3.60% (target on 31 December 2025, the snapshot end), 4.85% (target on 9 December 2026). | **2.0%. Settled by the coordinator: 2.0% as designed, with an exercise showing what breaks at 3.60% (nb3 exercise 2).** It comes from the same period as the return estimates (the review's recommendation, and its criticism in E11 of mixing regimes). With 3.60% the bond ETF and the minimum-variance portfolio have negative Sharpe ratios and the unconstrained tangency portfolio does not exist, which would need explaining in the main text. The other two rates are used in nb3 exercise 2 and the section 9 predict prompt. The cross-week check lists the choice as an owner question (its O13); if the owner later prefers a single dated rate, change `RISK_FREE_RATE` and rerun; every Sharpe figure in this document then changes (the 3.6% set is in `scripts/compute_numbers.py` output: maximum Sharpe 1.329). |
| Q2 | **The 2022 episode on Australian data.** C18 describes "2022 bond and equity falls". In the snapshot the bond ETF fell 9.7% in 2022 but the ten-share basket rose 9.6%, and the S&P/ASX 200 total return was about -1.1%. Both asset classes clearly fell together in the US (confirmed figures), and in our data in six months of 2022 and in the June quarter. | Frame the episode as "bonds stopped cushioning shares, 2021 to 2022": lead with the sign change in the correlation and the count of joint down months from our data, state the caveat about the resource-heavy basket, and give the US calendar-year figures as the external illustration. Do not write that Australian shares and bonds both fell over calendar 2022. **This departs from the wording of C18** ("2022 bond and equity falls"), which is not true of Australian data; the cross-week check judged the departure better and proposes that the register read "the 2021 to 2022 breakdown of the bond-share hedge". Changing the register is the owner's call (section 7 item 5). |
| Q3 | **Gold dominates the answer.** The full-sample maximum-Sharpe portfolio is 53% gold because of 2024 and 2025. Some may see this as distracting. | Keep it. It is the most vivid in-sample artefact in the data and notebook 4 depends on it. Do not extend or shorten the sample to make the result look more conventional. |
| Q4 | **Out-of-sample evidence is mixed.** On the half-and-half split the optimised portfolio loses badly to equal weights; on a 7-year/3-year split and in the walk-forward exercise it does as well or better. | Present both and say so (nb4 s4 and exercises 1, 3, 5). Builders must not write that optimisation "always" underperforms or that caps "always" help. |
| Q5 | **Yahoo adjusted prices are unaudited.** Large figures such as WDS +78.6% and BHP +38.5% in 2022 depend on Yahoo's dividend and spin-off adjustments and were not checked against official total-return data. | State the caveat in `data/README.md` and once in nb1. Quote such figures as "on Yahoo's adjusted prices". |
| Q6 | **CODEOWNERS** (X9) and whether the course-wide `requirements.txt`, devcontainer image and AI paragraph replace the ones here. | Leave CODEOWNERS out until the owner names one (the weeks differ on where the file sits; harmless). **Settled for the rest**: section 2.5 now holds the course-wide core block and devcontainer, and section 2.4 the course-wide AI paragraph. |
| Q7 | **What earlier weeks teach.** Settled by the cross-week check: week 2 teaches `assert`, `raise`, `resample`, `rolling` (first look), adjusted prices and the reason for the square root of time; week 3 classes, `zip`, `enumerate`, `brentq`, `pytest`; week 4 `shift`, `fig, ax`, `axis=1` (first use), simple against log returns, CAGR, the Sharpe ratio (notebook 6), drawdown, short selling, beta. In-sample against out-of-sample appears in week 4 only in an exercise. | Pointers follow that list (section 4 common rules). Each use still carries a one-line reminder; the Sharpe ratio is recalled, with its formula, in nb2 s8; nb4 s4 defines in-sample and out-of-sample itself. |
| Q8 | **Random stream stability.** Simulated figures (nb3 s4, s7; nb4 s5) depend on NumPy's `Generator.dirichlet` and `Generator.normal` streams, which NumPy does not promise to keep identical across versions. | No simulated value in an `assert` or in exercise answers that students must match exactly; prose says "about". The final check in build step 3 reruns on the Codespaces image and updates prose from output. |
| Q9 | **ipywidgets in committed output.** The optional slider renders only in a live kernel; on GitHub the output shows as plain text or nothing. | Keep it optional and clearly labelled, placed after the static chart; clear that one cell's output before committing if it renders badly. If the coordinator drops ipywidgets course-wide, delete the cell; nothing else depends on it. |
| Q10 | **Notebook 3 length** (2.5 hours, 13 sections). | Keep it as one notebook so the cloud, the optimiser and the frontier stay on the same charts. If it must be split, the clean break is after section 7 (`3_feasible_set_and_optimiser`, `4_frontier_and_capital_market_line`), renumbering "what goes wrong" to 5. **As amended**: one file, presented as two sittings with a marker at the end of section 7 and a line in the README; the total time is unchanged. |
| Q11 | **Snapshot age.** The data ends 31 December 2025; by the time the course runs it will be a year or more old. | Acceptable: a fixed snapshot is what makes the numbers reproducible. The live-download switch in nb1 lets a lecturer show current data. Refreshing the snapshot means rerunning all four notebooks and rewriting every number in prose. Course-wide default: all equity snapshots (weeks 2, 4, 5, 6) are refreshed together, about once a year, never one week alone, because week 4 tests its ASX file against this one. |
| Q12 | **Security names** in the ticker table (for example the current issuer name of the gold ETF and the index VAF follows) were written from general knowledge, not checked against issuer pages. | Builder of `data/README.md` confirms each name on the ASX or issuer website and omits any detail (index names, fees) that is not confirmed. |

---

## 10. Cross-week amendments: what was applied and where

From `blueprints/CROSS_CHECK.md` (amendments A1 to A41, workload Part 2, standard texts Part 3, defaults in Part 4.2). Order of authority used when sources disagreed: the coordinator's notes for this repository (risk-free rate 2.0% with a 3.60% exercise; `Lecture Material.ipynb` deleted; no VaR), then `COURSE_DECISIONS.md`, then the cross-week check.

### 10.1 Applied

| Amendment | What changed here | Where |
|---|---|---|
| A3 | `assert` is attributed to week 2; `pytest` and `brentq` to week 3 | 2.4 item 3; section 4 common rules; nb1, nb3 "Before you start" |
| A5 | Chart interface rule: `plt.` for one chart, `fig, axes` (week 4) for panels | 3.2; section 4 common rules; nb4 s2 |
| A6 | nb1 s6 says `axis=1` was first used on DataFrames in week 4 and keeps the full NumPy treatment | nb1 s6 |
| A7 | `sharpe_ratio` renamed `portfolio_sharpe_ratio`; argument `rf` renamed `risk_free_rate` in four functions; `download_prices` renamed `download_asx_prices(codes, start, end)` raising `RuntimeError`; loaders never fill (the `ffill` moves to nb1 s3 and the standard opening cell); `DATA_DIR` pattern; docstrings and one sentence in nb1 s4 on the dropped first row. `TRADING_DAYS` and `USE_LIVE_DATA` already agreed | 3.1, 3.2, 3.3, 3.5; nb1 s2 to s4; nb3 s1 and s12; 5.1; E4 |
| A9 (default D3) | Course-wide devcontainer, Python 3.13 | 2.5 |
| A10 (default D4) | Course-wide core block (`pytest>=8`, `yfinance>=1.0`), extras `seaborn`, `ipywidgets` kept | 2.5; E12 |
| A11, Part 3.1, Part 3.2 | Standard AI paragraph word for word with notebook number 3; section heading "Using AI well" with the four fixed labels and the closing line | 2.4 item 7; nb3 s12 |
| A12 | Week 4 is stated to have defined the Sharpe ratio; nb2 s8 retitled as a recall with the two differences (realised and zero rate against expected and 2.0%) | 2.4; nb2 s8; 5.3; Q7 |
| A13 | "Compound rate" becomes CAGR on week 4's 252-day convention; column recomputed (BHP 18.54%, was 18.62%) | nb1 s5, inputs table, exercise 3; 5.1 |
| A14 | nb1 s4 keeps only the across-assets fact in full and recalls the across-time fact from week 4; nb1 s5 owns arithmetic mean against compound growth and `sigma^2 / 2`; the "down 10%, up 10%" prompt moves to s5; nb4 "Next" notes that week 6 points back | nb1 s4, s5; nb4 s9 |
| A15 | The square-root-of-time reason becomes a one-sentence recall pointing to week 2 notebook 1 section 5 | nb1 s5 |
| A16 | Short ASX codes kept, with the sentence contrasting week 4's Yahoo tickers; data README states the price basis in the fixed words; BHP's 27.94% names its sample | 2.2; 2.3; nb1 s2, s5 |
| A22 | nb4 s4 defines in-sample and out-of-sample itself; the pointer names week 4 notebook 6 exercise 5 | nb4 "Before you start", s4 |
| A23 | No change required; the nb3 pointer now also mentions week 4's use of `brentq` | nb3 "Before you start" |
| A24 | "No type hints" rule added; `zip` and `enumerate` allowed but not needed | section 3 intro; section 4 common rules; G10 |
| A25 | One test command, `python3 -m pytest`; `pytest.ini` was already as required | 2.1; 2.4; 3.5; nb3; section 8 |
| A26 | `data/download_snapshot.py` becomes `tools/build_data.py`; README says `tools/` is for maintainers | 2.1; 2.2; 2.4 item 5 |
| A27 | `.gitignore` is the course-wide core list (adds `.DS_Store`) | 2.1 |
| A28 | README in the course-wide section order; "Where this fits" and nb4 "Next" were already correct | 2.4 |
| A29, Part 3.3 | `data/README.md` follows the template; missing values never filled; common closing paragraph | 2.3 |
| A34 | The C18 departure is recorded for the owner; the drawdown sentence now says week 4 measured it and the risk module returns to it | section 1; nb4 s7; section 7 item 5; Q2 |
| A35 (default D26) | DeMiguel, Garlappi and Uppal: builder confirms against the source and cites it, or omits; unconfirmed rows of the facts table are left out | nb4 s6, s7 |
| A39 | Under 1 MB and no cell prints more than 12 table rows | section 4 common rules; section 8 |
| A40 | The one raising cell uses the course-wide pair (sentence before, `# Deliberate error:` comment) and the `raises-exception` tag; other errors are caught and printed | section 4 common rules; nb1 s6; nb3 s13, exercises 2 and 3 |
| Part 2 (workload) | Nothing new marked optional. Existing optional items carry "(optional)" in their heading; README contents table has "Core" and "With optional" columns; nb3 presented as two sittings | section 1; 2.1; 2.4 item 5; nb2 s5; nb3 s7, s13 |
| Defaults D5, D9 | Who teaches what (Q7); snapshots refreshed together once a year (Q11, 2.3) | section 4 common rules; section 9 |
| Defaults D19 to D23 | Already this blueprint's defaults (gold kept, both splits shown, Yahoo caveat, no simulated value in an `assert`, optional slider after the static chart, security names confirmed by the builder) | Q3, Q4, Q5, Q8, Q9, Q12 |

### 10.2 Checked, no change needed for week 5

A8 (week 4 tests its snapshot against this week's file; this file is the reference and is not rebuilt), A17 (this week rebases to 100 with week 1's technique and never calls the result an index: the builder labels the axis "Rebased price (first day = 100)"), A18 (`rf` is a simple annual rate, already stated), A20 (`np.random.default_rng(42)` passed explicitly, already so), A30 (collapsed executed solutions, no assessed work), A31 (numbering from 1, `data/`, `output/`, `<topic>_tools.py`), A38 (no CODEOWNERS; owner's call), A41 ("shares" for the companies, already a wording rule).

### 10.3 Do not concern week 5

A1, A2, A4, A19, A21, A32, A33, A36, A37, and defaults D1, D2, D6, D7, D8, D10 (weeks 2, 3, 4 or 6 only).

### 10.4 Conflicts and choices recorded

1. **Risk-free rate.** The cross-week check leaves 2.0% against a single dated rate (3.60%) to the owner (its O13). The coordinator's note for this repository settles it: 2.0% as designed, with an exercise showing what breaks at 3.60%. nb3 exercise 2 was rewritten to do that; its part (b) figures were computed from the snapshot for this amendment.
2. **C18 wording.** `COURSE_DECISIONS.md` says "2022 bond and equity falls". The blueprint keeps its "2021 to 2022, bonds stopped cushioning shares" framing because the register's wording is not true of Australian data in the snapshot (share basket up 9.6% in 2022). A34 agrees and proposes a register change. The register itself is not edited; the owner decides (section 7 item 5).
3. **A7, loader filling.** A7 offers two options. The "never fill" option is taken, so `load_prices` behaves as in weeks 2 and 4. Consequence: the staged reference module and one test need the edits in section 3.5, and the standard opening cell gains `.ffill()`. No computed number changes.
4. **A7, argument name.** A7 names only the Sharpe function. `risk_free_rate` is used in all four functions that take the rate, so the module is consistent with itself.
5. **A13.** The first option is taken (week 4's convention, column recomputed), not the option of keeping calendar years with a sentence.
6. **A14 and the time for notebook 1.** The check estimates about 10 minutes saved in notebook 1. The stated time stays 1.5 hours, the figure in the check's own workload table; it is an estimate either way.
7. **Contents table columns.** A28 says "core and optional in separate columns"; the coordinator's rule for builders says "Core" and "With optional". The coordinator's wording is used. The 15 minutes for nb3 section 13 is this blueprint's estimate.
8. **A16 (c).** The recommended option is taken: short codes kept, one sentence added. The alternative (renaming columns to `.AX`) would change the file's SHA-256 and every label.

### 10.5 Foundation build notes (23 December 2026)

What the foundation builder did that this document did not already say. Notebook builders read this.

1. **The module API is as specified in section 3**; no signature, name, unit or error behaviour differs. Beyond the six changes in section 3.5, docstrings were filled out (arguments, units, return value and errors for every public function, and a one-line docstring on each of the three underscore helpers), and the module docstring gained a sentence on the leading underscore. No behaviour or number changes.
2. **A second test file**, `tests/test_reference_values.py` (18 tests), pins the reference values of sections 4.1 to 4.3 that do not depend on random numbers, and the error behaviour in section 3.2. `python3 -m pytest` reports **30 passed** (12 + 18). Notebook 3's sentence about the tests can say "the tests in `tests/`".
3. **One number corrected**: the long-only minimum-variance Sharpe ratio is 0.278 to three decimals (0.27848), not 0.279 (nb3 s5). Return 3.11% and volatility 4.00% are unchanged. Every other reference value tested reproduced exactly.
4. **Measured error behaviour worth knowing**: `pt.target_return_weights(mu, cov, 0.50)` (an unreachable long-only target) raises `RuntimeError`; `pt.load_prices("data/no_such_file.csv")` raises `FileNotFoundError`; `pt.max_sharpe_weights(mu, cov, rf, max_weight=0.05)` raises `ValueError` with the message "max_weight is too small: the weights could not sum to 1."; `pt.closed_form_tangency(mu, cov, 0.036)` raises `ValueError` with the message "Minimum-variance return is not above the risk-free rate: no tangency portfolio exists."
5. **Build environment versions** (the shared venv): Python 3.13.18, numpy 2.5.5, pandas 3.1.2, scipy 1.18.1, matplotlib 3.11.2, seaborn 0.13.2, ipywidgets 8.1.9, yfinance 1.9.0, pytest 9.2.0, nbconvert 7.18.0.
6. **Old notebook**: `Lecture Material.ipynb` is deleted from the working tree; a copy for reference is at `/tmp/claude-0/s/423323922360/scratchpad/work/build/FM_portfolio_optimisation/old/Lecture Material.ipynb`.
7. **README**: written in full by the foundation builder from sections 2.4, 5.1 and 5.3. The contents table total in the "With optional" column is 7 h (6.75 h + 0.25 h); with the 15 minutes of setup the week is about 7 h core and 7.25 h with the optional material, as section 1 says. The final builder checks the notebook one-liners against the finished notebooks.
8. **Security names (Q12)**: see `data/README.md` for which names were confirmed and against what.
