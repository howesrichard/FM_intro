# Blueprint: FM_momentum (week 4), "Backtesting done properly"

Design document for the rewrite of `/home/user/FM_momentum`. Written 23 December 2026 against `main` at `af57604` (identical to the checked-out branch) and the repository's `CONTENT_REVIEW.md`. Nothing in any repository was edited to produce this document.

Builders: read sections 2, 3, 5 and 8 before anything else. Every shared name, file, column, parameter and constant is fixed in those sections. Where this document gives a result as a number, the label says where it came from:

- **(review)**: a figure established in `CONTENT_REVIEW.md`.
- **(trial)**: computed by the designer on 23 December 2026 from a fresh Yahoo download or from the Ken French Data Library files, using the conventions in section 3. Trial values show what the lesson looks like and let a builder check an implementation. They are not to be typed into notebooks.
- **(canonical)**: the value in `data/check_values.json`, produced in build stage 0 from the committed snapshot. Notebook prose quotes canonical values only.

Contents: 1 Week summary. 2 File plan and data. 3 Shared module API. 4 Per-notebook specification. 5 Notation and glossary. 6 Finding coverage. 7 Assessment and lab material, with the "Owner to confirm" box. 8 Build order. 9 Open questions and risks. Appendix A trial values. Appendix B the constituents list.

---

## 1. Week summary

The week teaches how to test a trading rule on historical prices without fooling yourself, using momentum as the case study. It opens with two bridging notebooks: the time-series pandas the week needs (`shift`, `rolling`, `ewm`, n-day and log returns, date arithmetic, alignment, `fig, ax` plotting), then a complete single-stock signal backtest of a channel breakout rule on CBA, in which leaving out one `.shift(1)` turns a total return of about +119% into about +3,988% (trial). A stand-alone reading notebook then says what momentum is, separates cross-sectional momentum from trend following and from contrarian oscillators, and shows the evidence from the Ken French momentum factor since 1927. The two existing Nasdaq-100 notebooks are rebuilt so that their flaws become the lesson: students build the original backtest, see it "beat the benchmark", and then take it apart with its own numbers (today's index members applied to the past, a "Short" line that is the losers held long, a loop that trims 12 rows instead of 12 months, 2,400 overlapping outcomes that contain about ten independent ones). The last two notebooks add transaction costs and the standard performance measures, regress strategy returns on the market to separate alpha from beta, and end with the 2009 momentum crash. The dip-buying lab is kept as a contrarian contrast. The assessment brief is left as it is apart from typos, a reading pointer and the AI paragraph; its contradictions go to the owner (section 7).

**Student time**: seven notebooks, 9.5 hours (1.5, 1.5, 1.0, 1.5, 1.5, 1.25, 1.25), plus the lab at 1.5 hours: 11 hours before the assessment.

**At the end of the week a student can**:

- compute returns, moving and exponentially weighted averages and rolling extremes on a date-indexed price series, and say exactly which past rows each value uses;
- turn a rule into a 0/1 signal, lag it into a position, and state the execution assumption in words;
- produce an equity curve, a trade count, a price chart with buy and sell markers, and a comparison with buy and hold;
- find look-ahead bias and survivorship bias in a backtest and show their size;
- rank a universe of stocks on past return, form winner and loser portfolios, and compute a long/short result correctly;
- report CAGR, volatility, Sharpe ratio and maximum drawdown, net of a stated cost, and say how many independent observations the result rests on;
- regress strategy returns on market returns and read alpha, beta and their standard errors;
- explain what happened to momentum in 2009 and why.

**What earlier weeks are assumed to have taught** (one-line pointers only; from C1): FM_intro notebooks 6, 8 and 9 (functions and modules, DataFrames, `loc`/`iloc`, `pct_change`, `plt` charts, `default_rng`, yfinance with a CSV fallback); week 2 (date indexes, resampling, basic rolling windows, adjusted prices); week 3 (classes, `assert`, `pytest`, `scipy.optimize.brentq`). `shift`, `ewm`, `cumprod`, `DateOffset`, alignment, `fig, ax`, `nlargest` and everything about backtesting are taught here. FM_intro does not teach `assert` or `fig, ax` (checked by search of the reviewed notebooks), so notebook 1 gives each a short first-use explanation and points to week 3 for `assert`.

---

## 2. File plan

### 2.1 Files after the rewrite

| Path | Status | One line |
|---|---|---|
| `README.md` | rewritten | Week 4 landing page to the FM_intro pattern (section 2.5) |
| `LICENSE` | kept | Unchanged |
| `CONTENT_REVIEW.md` | kept | The review; a status table is added when findings are closed |
| `requirements.txt` | rewritten | Section 2.4 |
| `.gitignore` | rewritten | Section 2.4 |
| `.devcontainer/devcontainer.json` | new | Installs `requirements.txt` (section 2.4) |
| `1_time_series_pandas.ipynb` | new | Bridging notebook, part 1: the pandas this week needs |
| `2_signal_backtest.ipynb` | new | Bridging notebook, part 2: a complete single-stock signal backtest (channel breakout on CBA) |
| `3_momentum_evidence.ipynb` | rewritten from `lecture.ipynb` (`git mv`) | Stand-alone reading notebook with a reference list; still exports as slides |
| `4_cross_sectional_momentum.ipynb` | rewritten from `single_window.ipynb` (`git mv`) | One formation and holding window on the Nasdaq-100 snapshot; survivorship bias |
| `5_repeated_windows.ipynb` | rewritten from `rolling_window.ipynb` (`git mv`) | The repeat-from-every-date design, corrected; overlap; honest inference |
| `6_costs_and_performance.ipynb` | new | CAGR, volatility, Sharpe ratio, maximum drawdown, costs, break-even cost; the week's "Using AI well" section |
| `7_alpha_beta_and_the_2009_crash.ipynb` | new | Regression of strategy returns on the market; the 2009 momentum crash |
| `backtest_tools.py` | new | The week's one shared module (section 3) |
| `tests/test_backtest_tools.py` | new | `pytest` checks of the module against known values (section 3.6) |
| `tests/test_snapshot.py` | new | Checks the data files and `data/check_values.json` agree with the module |
| `tools/build_data.py` | new | Produces every file in `data/` (section 2.2). Not run by students |
| `tools/make_check_values.py` | new | Writes `data/check_values.json` from the snapshot (section 2.3) |
| `data/README.md` | new | Source, download date, call and shape of every data file |
| `data/asx_prices.csv` | new | Six ASX series, adjusted close, 2010 to 2025 |
| `data/amd_prices.csv` | new, derived from `Lab/AMD.csv` | Date and close only, clean dates, four decimals |
| `data/ndx_constituents.csv` | new | The 101 Nasdaq-100 tickers of December 2025 (Appendix B) |
| `data/ndx_prices.csv` | new | Adjusted close for the 96 of those tickers with any data, 1 July 2010 to 29 June 2021 |
| `data/ndx_benchmarks.csv` | new | `QQQ`, `QQEW`, `^NDX` over the same dates |
| `data/ff_momentum_monthly.csv` | new | Ken French monthly market, risk-free, momentum factor and loser and winner deciles, 1927 on |
| `data/check_values.json` | new | Canonical numbers quoted in notebook prose and checked by tests |
| `Lab/Simple_Strategy.ipynb` | rewritten in place | Dip-buying lab, fixed and framed as a contrarian contrast (section 7.3) |
| `Lab/Simple_Strategy_solutions.ipynb` | new, in its own commit | Worked solutions and check values; included or withheld in one step (section 7.3) |
| `Assessment/assignment.ipynb` | minimal edits | Typos, kernel metadata, a reading pointer and the AI paragraph only (section 7.1) |
| `Lab/AMD.csv` | deleted | Replaced by `data/amd_prices.csv` (1.09 MB down to about 0.2 MB) |
| `hedge_funds.png` | deleted | Replaced by a markdown table in notebook 3 (E17) |
| `Driehaus.png` | deleted | 141 by 176 pixels, no source or attribution (X3); the text stays |
| `output/` | gitignored | Anything a notebook writes |

Folder names `Lab/` and `Assessment/` and the file names inside them are kept. A rename that changes only letter case is unsafe on Windows and macOS checkouts, and course-site links may point at these paths. See open question Q7.

No `.py` file exists on `main` today (checked), so no importable name can be broken (C2). The functions defined inside the old `rolling_window.ipynb` cell are replaced as follows; the README lists this mapping under "What changed".

| Old (notebook cell) | New (`backtest_tools.py`) |
|---|---|
| `get_signal_data` | `window_dates`, `formation_returns` |
| `get_top_bottom_tickers` | `pick_winners_losers` (returns winners first) |
| `get_long_short_portfolios`, `run_portfolio_performance` | `buy_and_hold_values`, `momentum_window` |
| `plot_signal_period`, `plot_portfolio_performance` | drawn in notebook 4 with `fig, ax` |

The lab's function names (`trading_algorithm_1`, `profit_and_loss`, `return_on_investment`, `profit_taking_strategy`, `stop_loss_threshold`) are all kept, because a copy of this lab may exist in `FM_labs`. New names are added beside them.

### 2.2 Data files and how each is produced

All produced by `tools/build_data.py`, run once by the stage 0 builder in the repository root with network access. Every CSV: first column `Date` as `YYYY-MM-DD`, one column per series, `float_format="%.4f"`, Unix newlines, sorted ascending, no duplicate dates. Missing values are left empty (never filled) and counted in `data/README.md`.

**`data/asx_prices.csv`** (about 0.25 MB; trial shape 4,045 rows by 6 columns, 4 January 2010 to 31 December 2025)

```python
tickers = ["BHP.AX", "CBA.AX", "CSL.AX", "WES.AX", "WOW.AX", "STW.AX"]
asx = yf.download(tickers, start="2010-01-01", end="2026-01-01",
                  auto_adjust=True, progress=False)["Close"][tickers]
```

Adjusted close (dividends and splits). `STW.AX` is the SPDR S&P/ASX 200 ETF and is the market series for the ASX regressions: it is investable and, being adjusted, a total return series, unlike the `^AXJO` price index. In the trial `STW.AX` had one missing day and the five stocks none.

**`data/amd_prices.csv`** (about 0.2 MB; 11,554 rows, 17 March 1980 to 16 January 2026). No download: derived from the committed `Lab/AMD.csv`.

```python
raw = pd.read_csv("Lab/AMD.csv")
amd = pd.DataFrame({"Date": raw["Date"].str[:10], "AMD": raw["Close"].round(4)})
```

The file is yfinance `history()` output: split-adjusted, with no dividends in the file (review, "Verified correct"). Columns `Date`, `AMD`.

**`data/ndx_constituents.csv`** (101 rows; column `ticker`). The list in Appendix B, which is the list printed in the committed output of `single_window.ipynb` cell 10 (the Wikipedia components table as it stood in December 2025). `build_data.py` holds the list as a literal; it does not scrape.

**`data/ndx_prices.csv`** (about 2.0 MB; trial shape 2,768 rows by 96 columns, 1 July 2010 to 29 June 2021)

```python
ndx = yf.download(constituents, start="2010-07-01", end="2021-06-30",
                  auto_adjust=True, progress=False)["Close"]
ndx = ndx.dropna(axis=1, how="all").sort_index(axis=1)
```

Expected (trial): five tickers return no data (`ARM`, `CEG`, `GEHC`, listed after June 2021; `EA` and `WBD`, for which Yahoo returned nothing on 23 December 2026), leaving 96 columns, of which 78 are complete and 18 start late (first dates in Appendix A). The script asserts that no column has a gap after its first price, that all prices are positive, and prints the three counts. If Yahoo returns a different set on the build day, the builder does not substitute tickers: record what happened in `data/README.md` and carry on; the canonical values absorb the change. A cached copy of the 23 December 2026 download may still exist at `/tmp/claude-0/s/423323922360/scratchpad/work/FM_momentum_fin/px.pkl` (adjusted) and `bench.pkl`, and of the ASX download at `/tmp/claude-0/s/423323922360/scratchpad/work/mom_bp/asx.pkl`; using them makes the canonical values equal the trial values.

The file is plain CSV on purpose (students can open it; `pd.read_csv` as taught in week 1). Git stores it compressed at about 0.8 MB. If the owner wants a smaller working tree, `ndx_prices.csv.gz` (0.83 MB) reads with the same call; see Q5.

**`data/ndx_benchmarks.csv`** (about 0.13 MB; 2,768 rows; columns `QQQ`, `QQEW`, `^NDX`)

```python
bench = yf.download(["QQQ", "QQEW", "^NDX"], start="2010-07-01", end="2021-06-30",
                    auto_adjust=True, progress=False)["Close"][["QQQ", "QQEW", "^NDX"]]
```

`QQQ` is the capitalisation-weighted Nasdaq-100 ETF and `QQEW` the equal-weighted one, both adjusted, both holding the index's true membership through time. `^NDX` is the price index (no dividends) that the original notebook used.

**`data/ff_momentum_monthly.csv`** (about 55 KB; trial 1,198 rows, January 1927 to October 2026). Source: Kenneth R. French Data Library, three zip files under `https://mba.tuck.dartmouth.edu/pages/faculty/ken.french/ftp/`:

| Zip | Block read | Columns taken |
|---|---|---|
| `F-F_Research_Data_Factors_CSV.zip` | monthly block (rows with a six-digit `YYYYMM` key, before "Annual Factors") | `Mkt-RF` as `mkt_rf`, `RF` as `rf` |
| `F-F_Momentum_Factor_CSV.zip` | monthly block | `Mom` as `mom` |
| `10_Portfolios_Prior_12_2_CSV.zip` | first block, "Value Weight Returns -- Monthly" | `Lo PRIOR` as `losers`, `Hi PRIOR` as `winners` |

Inner join on month, drop rows containing the missing codes (-99.99, -999), divide by 100 so every value is a decimal monthly return, `Date` is the month-end date. `data/README.md` quotes the file header ("created using the 202610 CRSP database" in the trial), the definition of `Mom` from the header (six value-weight portfolios; prior return measured from month -12 to month -2; NYSE breakpoints at the 30th and 70th percentiles) and the copyright line "Copyright Eugene F. Fama and Kenneth R. French". Redistribution: see Q4.

### 2.3 `data/check_values.json`

Written by `tools/make_check_values.py`, which imports `backtest_tools` and the snapshot and writes the numbers the notebooks quote. Fixed keys (floats rounded to 6 decimals; builders of notebooks read these, never retype trial values):

```
meta:            built, yfinance_version, pandas_version
asx:             rows, first_date, last_date, missing (dict by ticker)
cba_breakout:    total_return, buy_hold_total_return, trades, entries, exits, time_in_market,
                 total_return_no_lag, total_return_lag2, total_return_cost10,
                 cagr, buy_hold_cagr, volatility, buy_hold_volatility,
                 sharpe, buy_hold_sharpe, max_drawdown, buy_hold_max_drawdown,
                 break_even_cost_bps, never_true_without_shift, january_2020_rows
ndx:             rows, columns, complete_columns, no_data (list), late_starters (dict ticker: first date)
single_window:   dates (dict), n_universe_full, n_universe_window, winners, losers,
                 formation_returns (dict), long_end, losers_end, universe_end,
                 qqq_end, qqew_end, ndx_end, long_short_profit,
                 winners_skip1, losers_skip1, nvda_adjusted_price, nvda_final_weight
survivorship:    ew_universe_cagr, qqew_cagr, qqq_cagr, ndx_cagr
original_loop:   start_dates, exact_zeros, truncated_holding, truncated_formation, mean_dollars, std_dollars
repeated:        n_windows, first_end, last_end, mean_winners, mean_losers, mean_universe,
                 mean_long_short, median_long_short, std_long_short, share_positive,
                 naive_t, lag1_autocorrelation, mean_qqew_12m, mean_qqq_12m
non_overlapping: list of four dicts {first_end, n, mean, std, t}
chained:         first_end, n_windows, cagr (dict by column), volatility, sharpe, max_drawdown
regression:      cba_on_stw, breakout_on_stw, breakout_on_cba, window_winners_on_qqq,
                 chained_winners_on_qqq, chained_losers_on_qqq, chained_universe_on_qqq,
                 chained_long_short_on_qqq, levered_market   (each: alpha_annual, alpha_t, beta, beta_se, r_squared, n_obs)
factors:         rows, first_month, last_month, mom_mean (dict by sub-period), mom_t (dict by sub-period),
                 worst_months (list), mom_beta_full, mom_alpha_full, mom_max_drawdown_since_2000
crash_2009:      table (Sep 2008 to Dec 2009, by month and column), cum_mar_may (dict by column),
                 cum_jul08_feb09 (dict by column), mom_beta_2009, mom_beta_2009_se
```

Lab check values are deliberately not in this file (they live only in the optional solutions notebook).

### 2.4 Environment files

`requirements.txt` (one package per line, comment line with the versions last tested, final newline):

```
ipykernel
pandas>=2.2
numpy>=2.0
scipy
matplotlib
yfinance>=0.2.51
requests
lxml
pytest
nbconvert
```

`textblob` goes (unused, E28). `scipy` is new (regression and `brentq`). `requests` and `lxml` are needed only by the optional Wikipedia demonstration. `nbconvert` is for exporting notebook 3 as slides. If the coordinator issues one course-wide requirements file, use that instead, provided it contains all ten.

`.devcontainer/devcontainer.json`: use the course-wide file if one is issued; otherwise

```json
{
  "name": "FM_momentum",
  "image": "mcr.microsoft.com/devcontainers/python:3.12",
  "postCreateCommand": "pip install -r requirements.txt",
  "customizations": {"vscode": {"extensions": ["ms-python.python", "ms-toolsai.jupyter"]}}
}
```

`.gitignore`: `output/`, `.env`, `.venv/`, `__pycache__/`, `.ipynb_checkpoints/`, `.pytest_cache/`, `*.slides.html`, `.DS_Store`.

No notebook contains a `pip install` cell. No notebook, module or data file uses NewsAPI or any API key. The key in the repository's history (E27) is never to be looked up, copied or printed; builders do not check out `db_additions` or copy from the old `Tutorial/` folder.

### 2.5 README outline

1. Title and one paragraph (the week summary, shorter).
2. Where this fits: "Week 4 of 6. Before this: FM_yield_curve (classes, `assert`, `pytest`, `brentq`). After this: FM_portfolio_optimisation."
3. Before you start: FM_intro notebooks 6, 8, 9; week 2 on dates, rolling windows and adjusted prices; week 3 on `assert` and `brentq`.
4. Getting started: open in a Codespace (the devcontainer installs everything); if a library is missing, `pip install -r requirements.txt` in the terminal.
5. Contents with times (the seven notebooks, the lab, the assessment), in order, with one line each.
6. Data: every notebook runs offline from `data/`; live downloads are optional cells switched on with `USE_LIVE_DATA = True`; results from live data will differ from the committed outputs.
7. AI use in this week: the standard paragraph (section 7.4).
8. Getting help (week 1 pattern, plus: "a backtest result that looks too good: look for a missing `.shift(1)`").
9. Glossary additions (section 5.3).
10. What changed from the 2025 and early 2026 versions: file renames, the function mapping in 2.1, how to export notebook 3 as slides (`jupyter nbconvert 3_momentum_evidence.ipynb --to slides`).
11. Licence.

---

## 3. Shared module API: `backtest_tools.py`

One module, imported in every notebook as `import backtest_tools as bt`. Functions only; no classes (the week does not teach them; notebook 2 exercise 5 has students wrap one function in a class as week 3 practice). Docstrings in the style of FM_intro's `finance_tools.py` (Parameters, Returns, one example). No type hints in the code, because FM_intro does not teach them; the hints below are for builders. Double quotes. Simple returns throughout unless a name says "log". Every function that takes dates accepts a string or a `pd.Timestamp`.

Constants:

```python
TRADING_DAYS = 252
DATA_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "data")
```

### 3.1 Data (taught: notebook 1 section 1; notebook 3 section 3; notebook 4 section 1)

| Signature | Behaviour |
|---|---|
| `load_prices(name, tickers=None, start=None, end=None) -> pd.DataFrame` | Reads `data/<name>.csv` with `index_col="Date", parse_dates=True`. `name` is one of `"asx_prices"`, `"amd_prices"`, `"ndx_prices"`, `"ndx_benchmarks"`; anything else raises `ValueError` listing the four. `tickers` (list of str) selects columns in that order; an unknown ticker raises `KeyError` naming it. `start`, `end` slice by label, both ends included. Always returns a DataFrame (select a Series with `["CBA.AX"]`). Raises `ValueError` if the slice is empty. |
| `load_constituents() -> list` | The 101 tickers in `data/ndx_constituents.csv`, in file order. |
| `load_factors() -> pd.DataFrame` | `data/ff_momentum_monthly.csv`: month-end `DatetimeIndex` named `Date`; columns `mkt_rf`, `rf`, `mom`, `losers`, `winners`; decimal monthly returns. |
| `download_prices(tickers, start, end) -> pd.DataFrame` | Live alternative: `yf.download(tickers, start=start, end=end, auto_adjust=True, progress=False)["Close"]`, a str ticker wrapped in a list, all-empty columns dropped. `yfinance` is imported inside the function so the module imports offline. Raises `RuntimeError("Yahoo returned no data ...")` if the result is empty. `end` is not included (yfinance behaviour, taught in FM_intro notebook 9). |

### 3.2 Returns and equity (taught: notebook 1 sections 3 and 9)

| Signature | Behaviour |
|---|---|
| `simple_returns(prices)` | `prices.pct_change()`; Series in, Series out; DataFrame in, DataFrame out; first row `NaN`. |
| `log_returns(prices)` | `np.log(prices / prices.shift(1))`; first row `NaN`. |
| `equity_curve(returns, start_value=1.0)` | `start_value * (1 + returns.fillna(0)).cumprod()`: the value through time of `start_value` invested. |
| `total_return(returns) -> float` | `(1 + returns.fillna(0)).prod() - 1`, a decimal. For a DataFrame, a Series by column. |

### 3.3 Signal backtest (taught: notebook 2)

| Signature | Behaviour |
|---|---|
| `breakout_signal(prices, entry_window=20, exit_window=10) -> pd.Series` | `prices` is a Series of closes with no `NaN`. `upper = prices.rolling(entry_window).max().shift(1)`; `lower = prices.rolling(exit_window).min().shift(1)`. Signal is 1.0 from the first day the close is above `upper` until the first later day the close is below `lower`, then 0.0 until the next entry; 0.0 before the first entry. Implemented as: a Series of `NaN`, set to 1.0 where `prices > upper`, 0.0 where `prices < lower`, then `.ffill().fillna(0.0)`. Returns a float Series named `"signal"` on the same index. Raises `ValueError` if `prices` is not a Series, contains `NaN`, or a window is below 1. |
| `signal_to_position(signal, lag=1) -> pd.Series` | `signal.shift(lag).fillna(0.0)`, named `"position"`. `lag` is a whole number of trading days. `lag=1`: trade at the close of the signal day. `lag=2`: trade at the next day's close. `lag < 1` raises `ValueError("lag must be at least 1: a position cannot use a signal from the same day's close or later")`. |
| `count_trades(position) -> int` | Number of position changes: `int(position.diff().abs().fillna(abs(position.iloc[0])).sum())`. For a 0/1 position, entries plus exits. A final open position is not counted as a sale. |
| `backtest_signal(prices, signal, lag=1, cost_bps=0.0) -> pd.DataFrame` | Columns, in order: `price`; `asset_return` (simple, first row 0.0); `signal`; `position` (from `signal_to_position`); `trade` (absolute change in position, first row 0.0); `cost` (`trade * cost_bps / 10_000`); `strategy_return` (`position * asset_return - cost`); `equity` (`equity_curve(strategy_return)`); `buy_hold_equity` (`price / price.iloc[0]`). Cash earns nothing. The cost of a trade is charged on the first day the new position is held. `cost_bps` is the cost of trading, in basis points of the value traded (10 means 0.10%). Raises `ValueError` if the two indexes differ, `prices` has `NaN`, or `cost_bps < 0`. |
| `plot_trades(result, ax=None, start=None, end=None)` | `result` is the DataFrame from `backtest_signal`. Draws `price` as a line, a green `"^"` on each day whose close was traded to enter (`result["position"].shift(-1).diff() > 0`, that is, the day before the new position starts) and a red `"v"` for exits, optionally between `start` and `end`. Creates `fig, ax = plt.subplots(figsize=(9, 4))` if `ax` is `None`. Returns `ax`. |

### 3.4 Performance (taught: notebook 6)

All take simple periodic returns (Series, or DataFrame with one strategy per column where sensible). `periods_per_year` is 252 for daily, 12 for monthly. `NaN` is ignored.

| Signature | Behaviour |
|---|---|
| `cagr(returns, periods_per_year=252) -> float` | `(1 + total_return) ** (periods_per_year / n) - 1` with `n` the number of non-missing returns. `ValueError` if `n == 0`. Returns -1.0 if the equity reaches zero or below. |
| `annualised_volatility(returns, periods_per_year=252) -> float` | `returns.std() * np.sqrt(periods_per_year)` (sample standard deviation). |
| `sharpe_ratio(returns, risk_free_rate=0.0, periods_per_year=252) -> float` | `(returns.mean() * periods_per_year - risk_free_rate) / annualised_volatility(...)`. `risk_free_rate` is a decimal per year. Returns `nan` when the volatility is zero. |
| `drawdown(returns) -> pd.Series` | `equity / peak - 1` where `equity = equity_curve(returns)` and `peak` is the running maximum of equity and of the starting value 1.0. Values are zero or negative. |
| `max_drawdown(returns) -> float` | `drawdown(returns).min()`: a negative decimal, or 0.0. |
| `performance_summary(returns, risk_free_rate=0.0, periods_per_year=252) -> pd.DataFrame` | One row per strategy (a Series becomes one row labelled with its name, or `"strategy"`), columns `total_return`, `cagr`, `volatility`, `sharpe`, `max_drawdown`. |
| `break_even_cost_bps(prices, signal, lag=1, upper_bps=500.0) -> float` | The `cost_bps` at which the net total return of `backtest_signal` is zero, found with `scipy.optimize.brentq` on `[0, upper_bps]`. `ValueError` if the gross total return is not positive or the root is not inside the bracket. |

Stated conventions: the Sharpe ratio uses the arithmetic mean return times `periods_per_year` in the numerator (CAGR is reported beside it, not inside it). The week uses `risk_free_rate=0.0` as a stated simplification for daily data; notebook 7 uses the French `rf` and `mkt_rf` columns where excess returns matter. A long/short return is self-financing, so nothing is subtracted from it.

### 3.5 Cross-sectional momentum (taught: notebooks 4 and 5) and regression (notebook 7)

Window conventions, fixed for the whole week. Given a requested `formation_end` date and the price index:

- `formation_end` = the last trading day on or before the requested date. The portfolios are formed at this day's close.
- `formation_start` = the last trading day on or before `formation_end - pd.DateOffset(months=formation_months)`.
- `signal_end` = the last trading day on or before `formation_end - pd.DateOffset(months=skip_months)`; equal to `formation_end` when `skip_months=0`.
- `holding_end` = the last trading day on or before `formation_end + pd.DateOffset(months=holding_months)`.
- Formation return of a ticker = `price[signal_end] / price[formation_start] - 1`.
- A window is **complete** only if `formation_end - DateOffset(months=formation_months) >= index[0]` and `formation_end + DateOffset(months=holding_months) <= index[-1]`. Incomplete windows are an error, never silently shortened.
- The **universe** of a window is every column with no missing price from `formation_start` to `formation_end`. (In the snapshot a ticker's only gap is before its first price, so nothing drops out later; `build_data.py` asserts this.)
- Each leg is an equal-dollar buy and hold from the `formation_end` close to the `holding_end` close. A leg's return is its end value over its start value, minus 1.
- `long_short_return = long_return - losers_return - 4 * cost_bps / 10_000`: the profit on one dollar long the winners and one dollar short the losers, per dollar of one leg, after paying `cost_bps` to open and to close each leg. Borrow fees are not modelled (stated; exercise in notebook 4).

| Signature | Behaviour |
|---|---|
| `trading_day_on_or_before(index, date) -> pd.Timestamp` | Last value of `index` not after `date`. `ValueError` if there is none. |
| `window_dates(index, formation_end, formation_months, holding_months, skip_months=0) -> dict` | Keys `formation_start`, `signal_end`, `formation_end`, `holding_end`, as above. Raises `ValueError("incomplete window: ...")` naming the missing end. |
| `eligible_tickers(prices, start, end) -> list` | Columns of `prices` with no `NaN` in `prices.loc[start:end]`. |
| `formation_returns(prices, formation_start, signal_end) -> pd.Series` | `prices.loc[signal_end] / prices.loc[formation_start] - 1`, tickers with a missing value dropped, sorted descending. |
| `pick_winners_losers(formation_ret, n) -> tuple` | `(winners, losers)`: two lists of `n` tickers, `nlargest` then `nsmallest`. `ValueError` if `2 * n > len(formation_ret)`. |
| `buy_and_hold_values(prices, tickers, start, end, capital=1.0) -> pd.DataFrame` | Value through time of `capital` split equally across `tickers` at the `start` close and held to `end`: one column per ticker plus `"total"`. First-row total equals `capital`. `ValueError` on a missing price inside the window. |
| `momentum_window(prices, formation_end, formation_months=12, holding_months=12, n=5, skip_months=0, cost_bps=0.0) -> dict` | Keys: `dates` (dict), `universe` (list), `formation_returns` (Series), `winners`, `losers` (lists), `long_values`, `losers_values`, `universe_values` (Series of total value from 1.0, daily over the holding window), `long_return`, `losers_return`, `universe_return`, `long_short_return` (floats). |
| `repeated_windows(prices, formation_months=6, holding_months=12, n=10, skip_months=0, cost_bps=0.0, formation_ends=None) -> pd.DataFrame` | One row per formation end (index named `formation_end`); columns `holding_end`, `n_universe`, `long_return`, `losers_return`, `universe_return`, `long_short_return`. `formation_ends=None` means every trading day whose window is complete. An explicit list containing an incomplete window raises `ValueError`. |
| `chained_windows(prices, first_formation_end, formation_months=6, holding_months=12, n=10, skip_months=0) -> tuple` | `(daily_returns, windows)`. Runs `momentum_window` from `first_formation_end`, then again from each `holding_end`, until the next window would be incomplete. `daily_returns`: daily simple returns of the legs' total values joined end to end, columns `winners`, `losers`, `universe`, `long_short` with `long_short = winners - losers` (the return of a book reset each day to one dollar long and one dollar short). `windows`: the same columns as `repeated_windows`. This is the strategy rebalanced once every `holding_months`. |
| `alpha_beta(strategy_returns, market_returns, periods_per_year=252) -> pd.Series` | Inner-joins the two Series on dates, drops `NaN`, runs `scipy.stats.linregress(market, strategy)`. Index: `alpha` (per period), `alpha_annual` (`alpha * periods_per_year`), `alpha_se`, `alpha_t`, `beta`, `beta_se`, `beta_t`, `r_squared`, `n_obs`. `ValueError` if fewer than 3 common observations or the market returns have zero variance. |

**Why `scipy.stats.linregress` and not statsmodels.** One regressor is all the week needs. `linregress` returns the slope, intercept, both standard errors and the correlation as named fields, which students can check against `cov / var` in one line. SciPy is already a course dependency and carries the course's numerical-solving thread, so no new library or formula syntax is introduced. statsmodels is named once in notebook 7 as the tool to move to for several factors or for standard errors that allow for overlapping data; the week avoids needing those by using non-overlapping windows and monthly factor data for inference.

### 3.6 Tests (`tests/`, run with `pytest` from the repository root; week 3 taught `pytest`)

`test_backtest_tools.py`, on small hand-made Series (no data files needed):

- `equity_curve` of returns `[0.1, -0.5, 1.0]` ends at 1.1.
- `breakout_signal` on a 12-value series with `entry_window=3, exit_window=2` equals a hand-written list (given in the notebook 2 specification).
- `signal_to_position(signal, lag=0)` raises `ValueError`; with `lag=1` the first value is 0.0 and value `i` equals signal `i-1`.
- An always-long signal reproduces buy and hold from the second day; an always-cash signal has total return 0.
- `count_trades` of `[0, 1, 1, 0, 1]` is 3.
- `max_drawdown` of the returns behind equity `[100, 120, 90, 108, 60, 75]` is -0.5; of all-positive returns, 0.0.
- `cagr` of a doubling over 504 daily returns is `2 ** 0.5 - 1`.
- `sharpe_ratio` of constant returns is `nan`.
- `alpha_beta(1.5 * m + 0.001, m)` gives beta 1.5 and alpha 0.001 for any non-constant `m`.
- `window_dates` raises on a window that runs past the last date; `pick_winners_losers` raises when `2 * n` exceeds the universe.
- `momentum_window` on a four-ticker toy frame returns the hand-computed winners, losers and `long_short_return`.

`test_snapshot.py`: each data file loads, has the shape recorded in `check_values.json`, has a sorted unique index, and a handful of canonical values (CBA breakout total return and trade count, the single-window winners and losers, the number of repeated windows) are reproduced by the module to 1e-6.

---

## 4. Per-notebook specification

### 4.0 Conventions for all seven notebooks

- Template: `# N. Title`; a motivation paragraph; "By the end of this notebook you will be able to" (3 to 5 bullets); time estimate; "Before you start" with pointers; numbered sections in small steps with a short **What happened** note after each result; the "Predict the output" prompts listed below; "Your turn" with five exercises, each followed by an empty code cell and a collapsed `<details><summary>Solution</summary>` block whose code the builder has run; "Recap"; "Next".
- First code cell, identical everywhere:

```python
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

import backtest_tools as bt
```

- Constants are defined once near the top in capitals and reused by name. Shared values: `TICKER = "CBA.AX"`, `ENTRY_WINDOW = 20`, `EXIT_WINDOW = 10`, `COST_BPS = 10`, `RISK_FREE_RATE = 0.0`, `CAPITAL = 1_000_000`, `FORMATION_END = "2016-06-30"`, `FORMATION_MONTHS = 6`, `HOLDING_MONTHS = 12`, `N_POSITIONS = 10`, `FIRST_FORMATION_END = "2011-01-31"`.
- Variable names: `prices` (a DataFrame of closes), `close` (one Series), `returns`, `signal`, `position`, `result` (output of `backtest_signal`), `prices_full` (the 78 complete columns), `benchmarks`, `factors`. Snake case, no type suffixes.
- Charts: `fig, ax = plt.subplots(figsize=(9, 4))` (two-panel charts `(9, 6)`), default dpi, title, axis labels with units, legend. Strategy lines in the default colour cycle; winners `"tab:green"`, losers `"tab:red"`, other tickers `"lightgrey"`, benchmarks dashed black or grey. Returns are plotted in per cent or as growth of 1. No `figsize=(20, 10)`.
- Size: each committed notebook under 400 KB. No cell prints a whole table of more than 12 rows or a list of all tickers; use `.head()`, `.tail()` and counts.
- Every notebook runs offline from `data/` from a fresh kernel. Live cells sit under `USE_LIVE_DATA = False` and print "Live download skipped" when off; committed outputs are from the snapshot.
- Deliberately wrong code is introduced by a sentence that says so ("This cell is wrong on purpose") and the wrong result is never the last word in a section.
- Numbers in prose come from `data/check_values.json`, quoted to sensible precision with the phrase "in the committed data".
- No pandas `inplace=True` anywhere (E29); results are assigned.
- Each notebook contains the `assert` checks listed for it. The first use in notebook 1 is preceded by one sentence: "`assert` stops the notebook with an error if the condition is false; you met it in week 3."
- Thread map: numerical solving with `scipy.optimize` appears in notebook 6 section 7 and in the lab's supplied money-weighted return; model checking by `assert` appears in every notebook and by `pytest` in `tests/`; the one "Using AI well" section is notebook 6 section 8.
- Australian spelling; no em dashes; no promotional copy; no YouTube links.

### 4.1 `1_time_series_pandas.ipynb` (1.5 hours)

**Objectives**: slice a price table by date and move a date by months with `pd.DateOffset`; compute simple, n-day and log returns and say when each is used; use `shift`, `rolling` and `ewm` and state which rows each output value depends on; align two series that have different calendars and explain the `NaN`; draw charts with `fig, ax`, with two panels, a log axis and markers; build an equity curve with `cumprod`.

**Before you start**: FM_intro notebook 8 (DataFrames, `loc` and `iloc`, `pct_change`, `plt` charts) and notebook 9 (yfinance and the CSV fallback); week 2 (date indexes, a first rolling window, adjusted prices).

**Data**: `data/asx_prices.csv` (main series `CBA.AX`; exercises on `BHP.AX`), `data/amd_prices.csv` for the alignment section.

| # | Section | Worked example |
|---|---|---|
| 1 | Loading a price table | `pd.read_csv("data/asx_prices.csv", index_col="Date", parse_dates=True)`, `head()`, `info()`, then the same through `bt.load_prices("asx_prices")`. One paragraph on adjusted prices: the file holds closes adjusted for dividends and splits, so returns computed from it are total returns, but an adjusted price in 2010 is not the price that traded that day (pointer to week 2). Optional live cell with `bt.download_prices` and a `try`/`except` fallback, off by default. `close = prices["CBA.AX"]`. |
| 2 | Dates: slicing and arithmetic | `prices.loc["2020"]`, `prices.loc["2020-02":"2020-03"]`, `prices.loc["2020-02-20":"2020-03-23"]` (both ends included; pointer to notebook 8). A date with no trading: `close.loc["2020-01-26"]` raises `KeyError` (labelled deliberate; 26 January 2020 was a Sunday), fixed with `bt.trading_day_on_or_before(close.index, "2020-01-26")`. `pd.Timestamp("2020-03-23") - pd.DateOffset(months=6)`; `DateOffset(months=1)` compared with `DateOffset(days=30)`. Rows are not days: `close.index[0:-12]` drops the last 12 rows, about two and a half weeks, not 12 months. |
| 3 | Returns three ways | `close.pct_change()` (recap); the 21-day return `close.pct_change(periods=21)` and its equal `close / close.shift(21) - 1`; log returns `np.log(close / close.shift(1))`. Simple returns compound (`(1 + r).prod() - 1`), log returns add (`np.exp(log_r.sum()) - 1`); both reproduce `close.iloc[-1] / close.iloc[0] - 1`. Rule for the week: simple returns, because a portfolio's simple return is the weighted average of its holdings' simple returns; log returns appear again in week 6. |
| 4 | `shift`: moving values in time | Six illustrative prices `tiny = pd.Series([100, 102, 101, 105, 104, 108.0], index=pd.bdate_range("2026-03-02", periods=6))`, labelled illustrative. `tiny.shift(1)` puts yesterday's value on today's row; `tiny.shift(-1)` puts tomorrow's value on today's row, which is looking into the future. This one method is the difference between an honest backtest and a wrong one (notebook 2). |
| 5 | `rolling`: a moving window | `tiny.rolling(3).mean()` checked by hand (`NaN, NaN, 101.0, 102.667, 103.333, 105.667`); the window ends on, and includes, the current row; the first `n - 1` rows are `NaN`. On CBA: the 50-day average drawn over the 2020 price (one average only); `close.rolling(20).max()` and `.min()`; rolling volatility `returns.rolling(21).std() * np.sqrt(252)` (annualisation from notebook 8). |
| 6 | `ewm`: exponentially weighted averages | Definition: `y[t] = alpha * x[t] + (1 - alpha) * y[t-1]`, `alpha = 2 / (span + 1)`, started at the first value. `tiny.ewm(span=3, adjust=False).mean()` equals `[100, 101, 101, 103, 103.5, 105.75]`, verified with a five-line loop. `adjust=True` (the pandas default) gives different early values (`101.3333` in the second row); this course uses `adjust=False` so the code matches the formula, and says so wherever an EMA appears. On CBA in 2020: a 20-day simple average and a 20-day exponential average on one chart; the exponential one turns sooner because recent days carry more weight. |
| 7 | Alignment | pandas lines values up by label, not by position. (a) `pd.concat([cba_returns, amd_returns], axis=1)`: `NaN` on days when one market was closed; `dropna()` keeps common days. One sentence: the US close on a date comes after the ASX close on the same date, so "same day" is not the same moment (exercise 5). (b) A DataFrame row times a Series: `prices.iloc[-1] * shares` with `shares = pd.Series({"CSL.AX": 10, "BHP.AX": 100, "CBA.AX": 50})` in a different order from the columns; tickers missing from `shares` give `NaN`. |
| 8 | Plotting with `fig, ax` | `fig, ax = plt.subplots(figsize=(9, 4))`, `ax.plot`, `ax.set_title`, `ax.set_xlabel`, `ax.set_ylabel`, `ax.legend`, `ax.axhline`, `series.plot(ax=ax)`. Why: `fig` is the page, `ax` one chart on it; the `plt.` calls from week 1 act on "the current chart", which stops being enough with two charts. Two panels: `fig, (ax_top, ax_bottom) = plt.subplots(2, 1, figsize=(9, 6), sharex=True)` with price above and rolling volatility below. `ax.set_yscale("log")`: on a log axis equal percentage moves are equal distances. Markers: `ax.scatter(dates, values, marker="^")` on the days CBA closed at a 252-day high in 2019. |
| 9 | From returns to an equity curve | `(1 + returns.fillna(0)).cumprod()` is the growth of 1; it equals `close / close.iloc[0]`. `bt.equity_curve`, `bt.simple_returns`, `bt.total_return` introduced as the saved versions of what was just written; "open `backtest_tools.py` and compare". |

**Predict the output** (3): (1) section 2: "How many rows does `close.loc["2020-01-01":"2020-01-31"]` return: 31, 23 or fewer?" (canonical `cba_breakout.january_2020_rows`; 21 in the trial: weekends and two public holidays). (2) section 4: "What is in the first row of `tiny.shift(1)`, and in the last row of `tiny.shift(-1)`?" (3) section 6: "On 23 March 2020, after a month of falling prices, which is lower: the 20-day simple average or the 20-day exponential average?" (the exponential one in the trial: about 55.0 against 56.9, with the close near 43.1)

**Your turn** (all on `BHP.AX`):

1. Slice the Australian financial year 1 July 2020 to 30 June 2021, count the rows and compute the total return over it. Tests date slicing and first-and-last-row arithmetic.
2. Compute the 63-day return two ways (`pct_change(periods=63)` and `shift`) and `assert` they agree with `np.allclose(..., equal_nan=True)`. Tests `shift` and n-day returns.
3. Draw a two-panel chart: price on a log axis above, 21-day and 126-day annualised rolling volatility below. Tests `rolling` and `fig, ax`.
4. Write a loop that computes a 10-day exponential average from the definition and confirm it matches `ewm(span=10, adjust=False).mean()`; then show how far `adjust=True` is from it in rows 1 to 5 and in the last row. Tests understanding of `ewm`.
5. (Harder) Join BHP and AMD daily returns. Compute the correlation of same-date returns, then of BHP today with AMD on the previous date (`shift(1)`). Say which comparison respects the order in which the two markets close. Tests alignment and `shift` together.

**Sanity checks (`assert`)**: the index is sorted and unique and `close` has no `NaN`; `pct_change(21)` equals the `shift` form; compounding simple returns and summing log returns both reproduce the price ratio; the hand values of `tiny.rolling(3).mean()` and of the span-3 exponential average; `equity_curve` equals `close / close.iloc[0]`.

**Recap and next**: next is notebook 2, where these tools become a backtest.

### 4.2 `2_signal_backtest.ipynb` (1.5 hours)

**The rule taught, and why it is not an assessed rule.** A channel breakout (a Donchian channel rule), long or cash, on `CBA.AX`, 4 January 2010 to 31 December 2025: go long at the close of the first day the close is above the highest close of the previous 20 trading days; go to cash at the close of the first day the close is below the lowest close of the previous 10 trading days; otherwise keep yesterday's state. The assessed rules are a rate-of-change threshold (`P[t] / P[t-n] - 1` against a threshold), a moving-average crossover (two averages compared) and MACD (the difference of two exponential averages against its own exponential average). The breakout rule uses rolling maxima and minima, has two different thresholds for entering and leaving, and carries a state between them; none of the three assessed rules can be obtained from it by changing a parameter, and it uses no average at all. Notebook 1 teaches `pct_change(periods=n)`, `rolling().mean()` and `ewm().mean()` as tools, each on its own, with no signal built from them. No notebook in the week computes a rate-of-change signal, compares two moving averages or computes MACD, in the text, in an exercise or in a solution. Exercise 4 below is a second non-assessed rule.

**Objectives**: turn a rule stated in words into a 0/1 signal; explain the difference between a signal and a position and apply a one-day lag; show what look-ahead bias does to a result; compute strategy returns, an equity curve and a buy-and-hold comparison; count trades and mark them on a price chart; state the execution assumption in one sentence.

**Before you start**: notebook 1 (all of it).

| # | Section | Worked example |
|---|---|---|
| 1 | The rule in words and in a picture | CBA close for 2020 with the previous-20-day high and previous-10-day low drawn as two lines. Terms: long, cash, entry, exit. |
| 2 | Conditions | `upper = close.rolling(ENTRY_WINDOW).max().shift(1)`, `lower = close.rolling(EXIT_WINDOW).min().shift(1)`. The `.shift(1)` makes it "the previous 20 days". `entry = close > upper`, `exit = close < lower`: boolean Series. |
| 3 | From conditions to a signal | `signal = pd.Series(np.nan, index=close.index)`; `signal[entry] = 1.0`; `signal[exit] = 0.0`; `signal = signal.ffill().fillna(0.0)`. A table of ten rows around the first entry of 2020. Events and states: an entry or exit is an event on one day; the signal is a state that holds on every day in between; a rule worded "when X crosses above Y" and a rule worded "while X is above Y" describe the same long or cash state. |
| 4 | From signal to position: who knew what, when | A six-row illustrative table (price, return, signal, position, strategy return). The signal on day t uses the close of day t. **Convention used in this course unless told otherwise**: you trade at that same close, so the position is held from the close of day t and first earns the return from the close of t to the close of t+1. In code `position = signal.shift(1).fillna(0.0)`. The alternative, trading one day later at the next close, is `signal.shift(2)` (exercise 3). Say plainly that "trade at the close you used to compute the signal" is itself an assumption (a market-on-close order). |
| 5 | Strategy returns and the equity curve | `strategy_return = position * asset_return`; cash earns nothing (assumption); `equity = (1 + strategy_return).cumprod()`; chart against buy and hold on a log axis; share of days in the market `position.mean()`. Trial: strategy +119% against buy and hold +543%, in the market 48% of days. |
| 6 | The same backtest without the lag | "This cell is wrong on purpose": `cheat_return = signal * asset_return`. Trial: +3,988%. Why: an entry day is by construction a day on which the price jumped to a new high, and the unlagged position collects that day's return, which nobody following the rule could have earned. The rule of thumb: when a backtest looks too good, look for the missing `.shift(1)`. |
| 7 | Counting trades | `trade = position.diff().abs()`; a **trade** is one change of position (a buy or a sell), a **round trip** is a buy and its later sell. Trial: 193 trades (97 entries, 96 exits). |
| 8 | Price chart with buy and sell markers | Entries and exits marked on the day whose close was traded, for 2020 only so the chart is legible; then `bt.plot_trades(result, start="2020-01-01", end="2020-12-31")`. |
| 9 | The same thing as functions | `signal = bt.breakout_signal(close, ENTRY_WINDOW, EXIT_WINDOW)`; `result = bt.backtest_signal(close, signal)`; `bt.count_trades(result["position"])`; `bt.total_return(result["strategy_return"])`. `assert` that the function output equals the step-by-step columns. `bt.signal_to_position(signal, lag=0)` raises `ValueError` (shown, labelled deliberate). |
| 10 | What this result is and is not | One stock, one period, one pair of windows, no costs, no risk measure. The strategy made less than holding the share, with fewer days in the market. Whether that is good or bad needs notebooks 5 to 7. |

**Predict the output** (2): (1) section 2: "Without `.shift(1)`, how many days satisfy `close > close.rolling(20).max()`?" (zero: a value cannot exceed a maximum that includes it). (2) section 6: "By how much will the total return change when the lag is removed: slightly, double, or far more?"

**Your turn**:

1. Run the 20/10 breakout on `BHP.AX`: total return, trades, share of days in the market, buy and hold. Tests using the functions end to end. (Trial: -6.5% against +214%, 197 trades.)
2. On CBA try windows 55/20 and 100/50; put the three results in one small DataFrame. Then answer in a sentence: why is "choose the best of the three" not a fair way to report a backtest? Tests parameters and introduces data snooping. (Trial: +14.7% and 100 trades; +110% and 40 trades.)
3. Re-run 20/10 with `lag=2` (trade at the next day's close). Report the change and explain it. Tests the execution convention. (Trial: +51%.)
4. Write `high_proximity_signal(prices, window=252, tolerance=0.05)`: 1.0 on days when the close is within 5% of its highest close of the last 252 trading days, else 0.0. Backtest it on CBA with `bt.backtest_signal` and draw the markers for one year. Tests building a 0/1 signal from a single condition with `.astype(float)`, without the forward fill.
5. (Harder, uses week 3) Write a class `BreakoutStrategy` with `__init__(self, entry_window, exit_window)` and a method `signal(self, prices)` that returns the same Series as `bt.breakout_signal`; run two instances through `bt.backtest_signal`. Tests carrying a rule's parameters in an object.

**Sanity checks (`assert`)**: `(close > close.rolling(20).max()).sum() == 0`; the signal contains only 0.0 and 1.0; `position.iloc[0] == 0`; strategy return is zero on every day the position is zero; an always-long signal reproduces buy and hold after the first day; the unlagged total return is larger than the lagged one; entries minus exits is 0 or 1; step-by-step and function results agree. The 12-value hand example used in `tests/`: prices `[10, 11, 12, 11, 13, 12, 11, 10, 11, 12, 14, 13]` with `entry_window=3, exit_window=2` gives signal `[0, 0, 0, 0, 1, 1, 0, 0, 0, 1, 1, 1]` (checked by the designer in code: entries at positions 4 and 9, exit at position 6).

**Recap and next**: next is notebook 3, which says what kind of rule this was and what the evidence is.

### 4.3 `3_momentum_evidence.ipynb` (1 hour; reading with four short code cells)

Replaces `lecture.ipynb`. It must make sense to a student reading alone and still export as a deck: every section starts with one short bullet cell with slide metadata `"slide"`, and the prose cells that follow carry `"notes"` (code and chart cells `"subslide"`). No `<style>` blocks; plain markdown tables. The notebook has a `python3` kernelspec.

**Objectives**: tell cross-sectional momentum, trend following and contrarian rules apart and say which this week's notebooks, lab and assessment each use; describe the formation period, holding period and skip month; read the long-run evidence from the momentum factor and say how it has changed; explain short selling and what a long/short result is; list the ways a backtest can mislead.

**Before you start**: notebooks 1 and 2.

| # | Section | Content |
|---|---|---|
| 1 | Where systematic strategies live (10 minutes) | Hedge funds: "lightly regulated private pooled funds that may use leverage, short selling and derivatives"; the fund is often domiciled offshore while the manager sits elsewhere; "two and twenty" is the traditional headline and industry averages have been below it (review: about 1.35% and 16%, sources in the review; cite with the date of the source). A small markdown table of strategy styles with one named example each, built only from rows the review confirmed: AQR Capital Management (founded 1998; Cliff Asness among the founders); PDT Partners (began inside Morgan Stanley in 1993 under Peter Muller, independent from 2012 to 2013); SAC Capital (pleaded guilty to insider-trading charges in November 2013 and stopped managing outside money; successor Point72 from 2014). No net-worth figures. Market makers: one factual paragraph on what a market maker does. No slogans and, by default, no table of firms (Q8). |
| 2 | What momentum is: three ideas often run together | **Cross-sectional momentum**: rank many stocks against each other on past return; buy the winners, short the losers, whether or not they rose in absolute terms. **Time-series momentum, or trend following**: one asset at a time; long if its own past return or trend is positive (Moskowitz, Ooi and Pedersen 2012). **Contrarian or mean-reversion rules**: buy weakness, sell strength. A map: notebook 2's breakout is trend following on one share; notebooks 4 and 5 are cross-sectional; the lab is contrarian; the assessment's three rules are trend-following indicators on one share. |
| 3 | The evidence | Jegadeesh and Titman (1993): rank on the past J months, hold K months, winners minus losers; their abstract reports significant positive returns over 3 to 12 month holding periods, part of which dissipates over the following two years. The skip month: at horizons of a week to a month individual shares tend to reverse (Jegadeesh 1990; Lehmann 1990), so the standard signal leaves out the most recent month; the French library's factor uses months -12 to -2. Carhart (1997) added momentum to the Fama-French factors. Code: `factors = bt.load_factors()`; a log-axis chart of the growth of 1 in `mom`; a table of mean monthly return and t-statistic by period. Trial: full sample 0.61% a month, t 4.5 (1,198 months); 1927 to 1989 0.71%, t 4.2; 1990 on 0.44%, t 2.0; 2000 on 0.18%, t 0.6. What the factor is (from the file header) and is not: a long/short paper portfolio, no costs, not a fund. |
| 4 | Why might it exist? | Behavioural: under-reaction to news is one of the leading explanations; delayed over-reaction and the disposition effect are others. Risk-based: the premium may be payment for bearing crash risk (notebook 7). Momentum profits are evidence against the weak form of the efficient markets hypothesis unless they are compensation for risk. Papers behind each explanation are in the "to be confirmed" part of the reference list and are not cited inline until confirmed. |
| 5 | Short selling in five lines and one example | Borrow 100 shares at $50 and sell them: $5,000 in. Price falls to $40: buy back for $4,000, profit $1,000 before borrow fees. Price rises to $65: loss $1,500. The loss is unlimited; the lender wants margin and a fee. A dollar-neutral long/short book: $1 long the winners, $1 short the losers; profit = winners' return minus losers' return. If the losers go up, the short side loses. (Illustrative prices, labelled.) |
| 6 | Indicators: trend-following or contrarian? | One table, with the two swapped descriptions corrected: rate of change, moving-average comparison, MACD (trend-following); RSI and the stochastic oscillator (most often used as overbought and oversold signals, the opposite trade). Formulas for the stochastic: `%K = 100 * (C - L_n) / (H_n - L_n)`, `%D` = 3-period simple average of `%K`. The rate-of-change, simple average, exponential average and MACD formulas are stated once here in the same notation as the assessment brief, with no code. |
| 7 | How a backtest misleads | Seven items, each with the notebook that demonstrates it: look-ahead bias (2), survivorship bias (4), the wrong benchmark (4), one lucky window (5), overlapping observations counted as independent (5), ignoring costs (6), choosing parameters on the data you report (2 exercise 2, 6 exercise 5), a result that is only market exposure (7), and rare crashes that an average hides (7). |
| 8 | A practitioner's version | Richard Driehaus, who founded Driehaus Capital Management in 1982 and died in March 2021, is often called the father of momentum investing; his "buy high and sell higher" was as much about earnings growth as price. One short cell, no image. The academic lineage is older than any one investor. |
| 9 | References | Two lists (below). |

**Reference list, part 1: confirmed in the review (source URLs are in `CONTENT_REVIEW.md`, "Literature and factual claims")**

- Carhart, M. (1997), "On Persistence in Mutual Fund Performance", *Journal of Finance* 52(1), 57-82.
- Daniel, K. and Moskowitz, T. (2016), "Momentum crashes", *Journal of Financial Economics* 122(2), 221-247.
- Jegadeesh, N. (1990), "Evidence of Predictable Behavior of Security Returns", *Journal of Finance* 45(3), 881-898.
- Jegadeesh, N. and Titman, S. (1993), "Returns to Buying Winners and Selling Losers: Implications for Stock Market Efficiency", *Journal of Finance* 48(1), 65-91.
- Lehmann, B. (1990), "Fads, Martingales, and Market Efficiency", *Quarterly Journal of Economics* 105(1), 1-28.
- Moskowitz, T., Ooi, Y. H. and Pedersen, L. H. (2012), "Time series momentum", *Journal of Financial Economics* 104(2), 228-250.
- Kenneth R. French Data Library, momentum factor and portfolios formed on prior (2-12) returns (the data behind every factor chart and table in notebooks 3 and 7).

**Reference list, part 2: to be confirmed before publication (not cited in the text until then)**

- Cowles and Jones (1937); Levy (1967): earlier relative-strength studies.
- Barberis, Shleifer and Vishny (1998); Hong and Stein (1999); Daniel, Hirshleifer and Subrahmanyam (1998); Grinblatt and Han (2005): behavioural explanations.
- Fama and French (1993), the three-factor paper (citation details).
- Details of Jegadeesh and Titman (1993) not confirmed against the paper: J and K each of 3, 6, 9 and 12 months; decile portfolios; "about 1% a month for the 6/6 strategy, 1965 to 1989" (confirmed from a secondary source only). The notebook describes the design in general terms and does not quote these figures until they are confirmed.
- That Carhart's factor is an eleven-month return lagged one month.
- Long-Term Capital Management and Citadel descriptions, if the owner wants those rows in the section 1 table.

**Predict the output** (2): (1) before the chart: "One dollar in the momentum factor in 1927: was the worst single month a loss of about 10%, 25% or 50%?" (2) before the sub-period table: "Is the average return since 2000 higher, lower or about the same as before 1990?"

**Your turn**:

1. Five one-sentence strategy descriptions to classify as cross-sectional momentum, trend following or contrarian (including "buy 100 shares every day the price falls", which is the lab). Tests section 2.
2. Short-sale arithmetic: short 200 shares at $30, cover at $36, borrow fee 2% a year for six months; profit or loss. Tests section 5.
3. Mean monthly `mom` return and its t-statistic for July 2010 to June 2021, the period of the Nasdaq-100 data in notebooks 4 and 5. What does that lead you to expect there? (Trial: 0.19% a month, t 0.6.) Tests the evidence table and sets up the next two notebooks.
4. The eight worst months of `mom` with `nsmallest`. In which two episodes do they cluster? (Trial: 1932 and 2009.) Sets up notebook 7.
5. Build `wml = factors["winners"] - factors["losers"]` and compare its mean and volatility with `mom`. Using the file header quoted in `data/README.md`, explain why the two differ. Tests reading a data definition.

**Sanity checks**: `factors` has no missing values; consecutive rows are one month apart; the growth-of-1 series is always positive; `len(factors)` equals canonical `factors.rows`.

### 4.4 `4_cross_sectional_momentum.ipynb` (1.5 hours)

The original `single_window.ipynb`, rebuilt in the order: build it, look at its flattering result, then test the test. Parameters: formation 12 months ending 30 June 2016, five winners and five losers, $1,000,000 a side, hold 24 months to 29 June 2018 (as the original, except that the formation return now runs from the 30 June 2015 close, a true 12 months; see Appendix A for the one-name effect).

**Objectives**: rank a universe on past return and form equal-dollar winner and loser portfolios; compute a long/short result correctly; explain survivorship bias and measure it against an index fund with true historical membership; choose a like-for-like benchmark; list the assumptions behind a single-window result.

**Before you start**: notebooks 1 to 3 (date offsets, alignment, short selling, the map of momentum types).

| # | Section | Worked example |
|---|---|---|
| 1 | The data | `tickers = bt.load_constituents()` (101, "the Nasdaq-100 as listed on Wikipedia in December 2025"); `prices = bt.load_prices("ndx_prices")` (96 columns in the trial); which five have no column; `prices.isna().sum()` sorted, top rows only; `prices_full = prices.dropna(axis=1)` (78), described as "the filter the original version of this notebook used; we come back to it in section 6". Adjusted prices: the NVDA adjusted close on 30 June 2016 is about 1.15 while the share traded near 47 that day (review), so share counts below are bookkeeping, not real parcels. |
| 2 | Optional: where the list came from | Under `USE_LIVE_DATA = False`. Fetch `https://en.wikipedia.org/wiki/List_of_NASDAQ-100_companies` with `requests.get(url, headers={"User-Agent": ...}, timeout=30)` and `pd.read_html(io.StringIO(response.text))`; print the shape and columns of each table in a loop; choose the table by content, `next(t for t in tables if "Ticker" in t.columns)`; on any exception fall back to the committed list. Then `sorted(set(live) - set(tickers))` and the reverse: the index has changed since December 2025. One paragraph on why choosing a table by position broke this notebook twice. |
| 3 | One formation window | `dates = bt.window_dates(prices_full.index, FORMATION_END, 12, 24)`; formation return by hand from two rows; `nlargest(5)`, `nsmallest(5)`. Trial winners: NVDA +137%, AMD +114%, AMZN +65%, IDXX +45%, XEL +44%. Trial losers: INSM -60%, ALNY -54%, STX -45%, WDC -37%, REGN -32%. Chart: every ticker rebased to 1 over the formation window on a log axis, winners green and labelled, losers red and labelled, the rest grey. |
| 4 | Two portfolios | $200,000 in each name at the 30 June 2016 close: `shares = CAPITAL / 5 / prices_full.loc[dates["formation_end"], winners]`; `values = prices_full.loc[start:end, winners] * shares` (DataFrame times Series, aligned on tickers: notebook 1 section 7); `.sum(axis=1)`. `assert` the opening value is 1,000,000 for each. |
| 5 | The chart the original notebook drew | Lines for the winners' value, the losers' value and `^NDX` rebased, with the original legend `["Long", "Short", "Benchmark"]`, introduced with "This legend is wrong on purpose; it is the legend this notebook used to carry". Then the correction: the "Short" line is the losers **held long**. Short profit and loss = `CAPITAL - losers_value`; long/short profit = `long_value - losers_value`. A corrected two-panel chart: values with honest labels ("Past winners, held long", "Past losers, held long", benchmark) above; profit and loss of the long leg, the short leg and the total below. Trial: winners end at 2.76m, losers at 1.90m, so the short leg loses about 0.90m and the long/short profit of about +0.86m comes entirely from the long leg. |
| 6 | Was that a valid test? | (a) **Survivorship.** The universe is the index membership of December 2025, applied to 2015. Knowing in 2016 which companies would be in the index nine years later is information from the future. The dates of the signal are clean (`assert` no formation price is later than the formation end); the universe is not. Evidence: an equal-dollar holding of all 78 over the holding window ends at 1.78 against 1.46 for `QQEW` and 1.63 for `QQQ` (trial); over the full eleven years the survivors compound at about 28.5% a year against 18.6% for `QQEW` and 22.5% for `QQQ` (review). The bias is worst on the short side: the five "losers" had fallen 32% to 60% and are still in the index in 2025, so they are by construction the ones that recovered. (b) **The benchmark.** `^NDX` is a price index and capitalisation-weighted; the portfolios are total return and equal-weighted. Like for like is the equal-weight universe; the investable index is `QQQ`. (c) **The "cleaning" step.** Dropping every ticker with any gap between 2010 and 2021 removes shares that were tradable throughout this window; requiring data only from the formation start gives 85 names (trial), and the rule is `bt.eligible_tickers`. The real missing data is not in the file at all: companies that left the index or were delisted. And it keeps moving: two tickers in the December 2025 list returned no data from Yahoo when the snapshot was built. (d) **One window, several choices.** A 24-month hold is longer than the horizon at which momentum is documented; no skip month; five names, with weights that drift (NVDA's share of the long portfolio at the end, canonical `single_window.nvda_final_weight`); no costs or borrow fees. |
| 7 | The same thing as one function | `window = bt.momentum_window(prices_full, FORMATION_END, formation_months=12, holding_months=24, n=5)`; `assert` it reproduces sections 3 to 5; then the same call on `prices` (the 85-name universe). |
| 8 | What did we find? | Both the winners and the losers "beat the benchmark". The honest reading: this design cannot tell whether momentum works, because the universe was chosen with hindsight and there is one observation. Notebook 5 deals with the second problem; nothing we can do with this data fixes the first, so every later result carries that warning. |

**Predict the output** (2): (1) before section 5's correction: "The line labelled Short rises from $1.0m to about $1.9m. Did the short side make or lose money, and roughly how much?" (2) section 6: "Seventy-eight survivors held in equal dollars against the equal-weight index fund over the same two years: which did better?"

**Your turn**:

1. `n=10` for the same window: winners, losers, long/short return. Tests `momentum_window`.
2. `skip_months=1`: which names change, and what does the result become? Why skip the latest month? (Trial: GOOG and TTWO replace IDXX and XEL; MU replaces REGN.) Tests the skip month.
3. A different window: formation end 29 June 2018, 12 months formation, 12 months holding, `n=5`. Tests moving the window and reading the sign of the result.
4. Net result for the original window with `cost_bps=10` and a borrow fee of 1% a year on the short side (both illustrative assumptions, stated as such). Tests costs and short-side arithmetic.
5. (Harder) Measure the survivorship effect over the whole sample: CAGR of an equal-dollar daily-rebalanced portfolio of `prices_full` (`prices_full.pct_change().mean(axis=1)`) against `QQEW` and `QQQ` from `bt.load_prices("ndx_benchmarks")`. Explain the direction of the gap. Tests the central idea.

**Sanity checks**: opening values equal `CAPITAL`; winners and losers share no ticker; formation prices contain no date after `formation_end`; `long_short_return == long_return - losers_return` at zero cost; the function and the step-by-step results agree; `len(bt.eligible_tickers(...)) >= prices_full.shape[1]`.

### 4.5 `5_repeated_windows.ipynb` (1.5 hours)

The original `rolling_window.ipynb`: formation 6 months, holding 12 months, ten names a side, universe `prices_full`. Decision 6 is followed: the repeat-from-every-date design stays, corrected, and true periodic rebalancing with overlapping cohorts is the stretch exercise. One addition is needed for notebooks 6 and 7: non-overlapping windows joined end to end, which is the same experiment rebalanced once a year and gives a daily return series.

**Objectives**: repeat a window experiment over every valid date and say what "valid" means; find a truncation bug from its fingerprints in the output; explain why overlapping outcomes are not independent and estimate how many independent observations there are; compute a mean with an honest standard error; join non-overlapping windows into one equity curve.

**Before you start**: notebook 4; notebook 1 section 2 (rows are not months).

| # | Section | Worked example |
|---|---|---|
| 1 | One window is one draw | Recall notebook 4's single result. Plan: the same experiment from many dates. What this is **not**: a strategy rebalanced through time. Each run is a separate one-year experiment; no money carries from one to the next. |
| 2 | The loop as it was first written | "This loop has a bug; it is the loop this notebook used to contain." A compact faithful version in one function `original_loop(prices_full)`: start dates `prices_full.index[0:-12]`; signal window `prices_full[start : start + pd.DateOffset(months=6) - pd.DateOffset(days=1)]`; top and bottom ten on last row over first row; holding window sliced the same way for 12 months from the signal end; outcome = dollar profit on $1m long and $1m short. Histogram of the 2,756 outcomes, as the original drew it. Runtime target under 60 seconds; print progress every 500 dates. |
| 3 | Fingerprints | A spike at exactly zero. `(outcomes == 0).sum()` (review: 113). Look at the last start date: its "six-month" signal window is 13 trading days and its holding window is one row. `index[0:-12]` removed 12 rows, not the 18 months a full window needs, and slicing by label silently returns whatever rows exist. Counts of truncated holding and formation windows (review: about 360 and 111). |
| 4 | Doing it correctly | A window is valid only if all six formation months and all twelve holding months are inside the data: `bt.window_dates` raises otherwise. `results = bt.repeated_windows(prices_full)`; number of rows (trial 2,388, formation ends 3 January 2011 to 29 June 2020). `assert` every holding end is in the index and no result is exactly zero. |
| 5 | The results, in per cent | Mean one-year return: winners, losers, universe, long/short; median, share positive; histogram of `long_short_return` in per cent with labelled axes. Trial: winners +37.0%, losers +38.2%, universe +28.1%, long/short mean -1.2%, median -2.6%, standard deviation 35%, positive in 46% of windows. Review, for context: `QQEW` +17.3% and `QQQ` +21.4% over comparable windows. **What did we find?** Both extremes beat the universe and everything beats the index funds: survivorship again. The losers' leg is inflated most, which pushes the long/short result down. The honest summary is "this design cannot say", not "momentum fails on the Nasdaq-100". |
| 6 | 2,388 results are not 2,388 observations | Plot `long_short_return` against formation end: a slow wave, not a cloud. Two formation dates one day apart share 251 of about 252 holding days; `results["long_short_return"].autocorr(lag=1)` is close to 1. The naive standard error `std / sqrt(2388)` gives a t-statistic near -1.7 (trial), and it is wrong, because the formula assumes independent draws. With about ten years of holding periods there are about ten independent one-year outcomes. |
| 7 | Non-overlapping windows | Take formation ends twelve months apart: `results.loc[ends]` for four different starting months (the end of January, April, July and October 2011, then every twelve months). For each: n, mean, standard deviation, `t = mean / (std / sqrt(n))`. Trial: +17% (n 10, t 1.4), -6% (t -0.5), -17% (n 9, t -1.4), +8% (t 0.8). The sign depends on the month you happen to start in. With ten observations and a standard deviation of about 35%, the standard error of the mean is about 11 percentage points: the data cannot tell -1% from +10%. Compare notebook 3: 1,198 non-overlapping months gave t 4.5. More history helps; more overlapping windows do not. (Named only: there are standard-error corrections for overlapping data, in statsmodels; we avoid needing them.) |
| 8 | One continuous equity curve | `daily, windows = bt.chained_windows(prices_full, FIRST_FORMATION_END)`: ten windows end to end (trial: formation ends 31 January 2011 to 24 January 2020, last holding end 22 January 2021). Equity curves of `winners`, `losers`, `universe` on a log axis, and of `long_short`. `assert` that compounding the daily winners' returns inside the first window reproduces that window's `long_return`. This is the strategy rebalanced once a year; notebook 6 measures it and notebook 7 regresses it. |
| 9 | Conclusion | Three sentences: the corrected experiment shows no reliable long/short profit in this sample; the sample has about ten independent observations and a biased universe; the right response is to say so. |

**Predict the output** (2): (1) section 2: "Of the 2,756 results, how many do you expect to be exactly 0.00?" (2) section 7: "Four starting months, same data, same rule. Will the four averages have the same sign?"

**Your turn**:

1. `bt.repeated_windows(prices)` (the window-by-window universe, 78 to 96 names). Does the mean long/short return change? Tests the universe rule.
2. `n=5` and `n=20`: mean and standard deviation of `long_short_return`. Why does the standard deviation fall as `n` rises? Tests diversification within a leg.
3. `skip_months=1`. Tests the skip month on many windows.
4. Keep only formation ends that are the last trading day of a month (about 113). Compare the mean with section 5. What did the other 2,275 windows add? Tests the overlap idea.
5. (Stretch; decision 6) A monthly-rebalanced version with overlapping cohorts: at each month end form a new winners-minus-losers cohort held for twelve months; the strategy's return in a month is the average of the monthly returns of the twelve cohorts alive in it. Build the monthly return series from month-end prices, then report its mean, t-statistic and equity curve. The collapsed solution is complete and executed, about 30 lines, using `resample("ME").last()` (week 2) and `bt.formation_returns`. Tests everything in the notebook.

**Sanity checks**: as in sections 4 and 8, plus `results["long_short_return"]` equals `long_return - losers_return`; the last valid formation end plus twelve months is not after the last date; `daily.index` is sorted and unique.

### 4.6 `6_costs_and_performance.ipynb` (1.25 hours)

**Objectives**: compute and interpret CAGR, annualised volatility, Sharpe ratio and maximum drawdown; compare a strategy with its benchmark on return and risk together; apply a transaction cost and find the break-even cost with `brentq`; specify a small function to an AI assistant and check what comes back.

**Before you start**: notebook 2 (`bt.backtest_signal`), notebook 5 section 8 (`bt.chained_windows`), FM_intro notebook 8 (annualising volatility), week 3 (`brentq`).

**Running examples**: `result` = the CBA 20/10 breakout from notebook 2 (strategy and buy and hold); `daily` = the chained Nasdaq-100 series from notebook 5 (recomputed here in one call, not read from a file).

| # | Section | Worked example |
|---|---|---|
| 1 | Total return is not enough | +119% over sixteen years and +543% over sixteen years (trial) say nothing about time or risk. |
| 2 | CAGR | `(1 + total) ** (252 / n_days) - 1`. Hand check: doubling over 504 trading days is 41.42% a year. Trial: breakout 5.0%, buy and hold 12.3%. |
| 3 | Volatility | `returns.std() * np.sqrt(252)`, as in FM_intro notebook 8. Trial: 11.8% and 20.2%. |
| 4 | Sharpe ratio | `(mean daily return * 252 - risk_free_rate) / volatility`, with `RISK_FREE_RATE = 0.0` stated as a simplification for this week (week 5 uses a sourced rate). Trial: 0.47 and 0.68. A long/short return needs no risk-free rate subtracted. The Sharpe ratio is a ratio of two estimates and says nothing about crashes (notebook 7). |
| 5 | Drawdown | Illustrative equity `[100, 120, 90, 108, 60, 75]`: running peak, drawdown each day, maximum drawdown -50%. `equity / equity.cummax() - 1`. Two-panel chart for CBA: equity curves above, drawdowns below (`sharex=True`). Trial: -19% and -39%. |
| 6 | One table | `bt.performance_summary(...)` for breakout and buy and hold; then for the four columns of `daily`. Trial for the chained series: CAGR of winners 38%, losers 26%, universe 27%; long/short Sharpe 0.47 and maximum drawdown -46%. Reading the table: the breakout rule gave up more than half the return for about half the risk; the survivor universe compounds at 27% a year, which no real investor earned. |
| 7 | Costs, and the break-even cost | A cost of `COST_BPS = 10` basis points of the value traded, stated as an assumption for illustration, not a market statistic: `bt.backtest_signal(close, signal, cost_bps=COST_BPS)`. Trial: +119% becomes +81% with 193 trades. For the once-a-year cross-sectional strategy the same cost is about 0.4% a year (four trades of a leg), small beside the noise; costs bite on rules that trade often. Break-even: `brentq(net_total_return, 0, 500)` where `net_total_return(cost_bps)` re-runs the backtest; then `bt.break_even_cost_bps(close, signal)`. Trial: about 41 basis points. Pointer: week 3 used `brentq` to find a yield from a price; the pattern is the same (a function of one unknown that changes sign). |
| 8 | Using AI well: specify, check, repair | The week's one AI section, in the fixed format. **Task**: a function `max_drawdown(returns)`. **How to specify it**: say what goes in (a pandas Series of daily simple returns, as decimals, possibly with a leading `NaN`), what comes out (one float, negative or zero, for example -0.25 for a 25% fall), the definition (largest fall of the growth-of-1 curve below its running peak, the peak including the starting value), and the edge cases (all returns positive gives 0.0). Write the test before you ask. **Known value**: the returns behind equity `[100, 120, 90, 108, 60, 75]` must give -0.5; `[0.01, 0.02, 0.01]` must give 0.0. **When it fails**: the usual wrong answers are +0.5 (sign), -0.40 (measured from the starting value, not the peak), about -0.44 (measured from the most recent high of 108, not the running peak of 120), or an error on the `NaN`; give the assistant the failing test and its output, ask it to explain the change before accepting it, re-run both tests, and do not keep code you cannot explain line by line. A closing line points to the AI paragraph in the README. The cell shows the two tests as `assert` statements run against `bt.max_drawdown`. |

**Predict the output** (2): (1) section 5: "Equity goes 100, 120, 90, 108, 60, 75. Is the maximum drawdown -25%, -40% or -50%?" (2) section 6: "Which has the higher Sharpe ratio: holding CBA, or the breakout rule that is in the market half the time?"

**Your turn**:

1. Monthly data: CAGR, volatility and Sharpe ratio of `factors["mom"]` with `periods_per_year=12`. Tests the annualisation argument.
2. `performance_summary` for the BHP breakout and BHP buy and hold. Tests the functions on a new series.
3. Net total return of the CBA breakout for costs of 0, 5, 10, 25 and 50 basis points, as a line chart. Tests the cost model.
4. The longest time under water: the largest number of consecutive trading days with drawdown below zero, for CBA buy and hold. Tests `cummax` and a run-length count with a loop.
5. (Harder) In-sample and out-of-sample: among entry windows 20, 55, 100 and exit windows 10, 20, 50, find the pair with the highest Sharpe ratio on 2010 to 2017; report that pair's Sharpe ratio on 2018 to 2025 beside buy and hold. What does the difference tell you about results chosen on the data they are reported on? Tests data snooping, which the assessment invites.

**Sanity checks**: CAGR of the doubling example; the -50% drawdown; `max_drawdown <= 0`; `performance_summary` total return equals `equity.iloc[-1] - 1`; net return at `cost_bps=0` equals gross; the net total return at the break-even cost is within 1e-6 of zero; net return falls as cost rises.

### 4.7 `7_alpha_beta_and_the_2009_crash.ipynb` (1.25 hours)

**Objectives**: regress a strategy's returns on the market's and read alpha, beta, their standard errors and R-squared; recognise a result that is market exposure and not skill; see how a biased universe produces a "significant" alpha; describe the 2009 momentum crash with numbers computed from the factor data and explain it with beta.

**Before you start**: notebooks 3 (the factor data, short selling), 5 and 6.

| # | Section | Worked example |
|---|---|---|
| 1 | The question | "Did the strategy do anything that holding the market would not have?" `strategy return = alpha + beta * market return + noise`. Beta is exposure you could have bought with an index fund; alpha is what is left. |
| 2 | Beta by hand, then with SciPy | CBA daily returns on `STW.AX` daily returns (inner join, `dropna`): scatter with `ax.scatter` and the fitted line; `beta = cov / var`; then `scipy.stats.linregress(market, stock)`: `slope`, `intercept`, `stderr`, `intercept_stderr`, `rvalue`. `assert` the two betas agree. A box, "Why `linregress`": the justification in section 3.5, in three sentences. Trial: beta 1.03 (standard error 0.014), R-squared 0.56. |
| 3 | Reading the output | Alpha per day times 252 for an annual figure; an estimate is known only to about plus or minus two standard errors; `t = estimate / standard error`. `bt.alpha_beta(stock, market)` returns the whole set. Trial for CBA: annual alpha 5.6%, t 1.7: not distinguishable from zero even with 4,042 days. |
| 4 | What a result driven by beta looks like | (a) A constructed case with a known answer: `levered = 1.5 * market` "beats" a rising market every year; regression gives beta 1.5 and alpha 0 exactly (`assert`). (b) Notebook 4's winners over their two-year holding window against `QQQ`: they ended at 2.76 against 1.63, yet beta is about 1.36 and the annual alpha of about 20% has a t-statistic near 1.4 (trial): a large number that two years of daily data cannot separate from zero. (c) The breakout rule against CBA itself: beta about 0.34, alpha about 1% a year with t 0.4 (trial): the rule is a part-time holding of the share and nothing more. |
| 5 | An alpha that is really a bias | `bt.alpha_beta` for each column of the chained series against `QQQ`. Trial: universe beta 0.94, alpha 6.4% a year, t 3.4; winners beta 1.10, alpha 13%, t 2.8; losers beta 0.93, alpha 7%, t 1.5; long/short beta 0.17, alpha 6%, t 1.0. The equal-weight portfolio of every survivor has a "statistically significant" alpha. Nobody selected anything; the alpha is the survivorship bias of notebook 4, now with a t-statistic attached. A regression cannot detect a biased sample. Subtracting the universe's alpha from the winners' leaves little. |
| 6 | The 2009 momentum crash | Episode (C18). `factors.loc["2008-09":"2009-12", ["mkt_rf", "losers", "winners", "mom"]]` in per cent. The story in the data (trial; the notebook quotes canonical values): from July 2008 to February 2009 the market fell about 41%, the loser decile about 70% and the winner decile about 51%, and the momentum factor was roughly flat to up. From March to May 2009 the market rose about 26%; the loser decile rose about 159% and the winner decile about 7%; the factor lost about 49% in three months, 34% of it in April. Why: after a long fall, the past losers are the shares that fell most, which are the ones most sensitive to the market, and the past winners are the ones that fell least. A book long the second and short the first has a strongly negative beta at exactly the moment the market turns. Evidence: `bt.alpha_beta(factors["mom"], factors["mkt_rf"], periods_per_year=12)` over the full sample (trial: beta -0.30, standard error 0.02) and over the twelve months of 2009 (trial: beta about -1.1, standard error 0.4); a chart of the 36-month rolling beta. The same thing happened in July and August 1932 (trial: factor -46% and -53%). The factor's drawdown that began in 2009 (trial: -58% at September 2009) had not been recovered by the end of the file. Daniel and Moskowitz (2016) document that momentum crashes follow market declines, when volatility is high, and are partly forecastable; this section's numbers are computed from the French library data, not taken from their paper. |
| 7 | What the crash teaches | A positive average and a positive alpha (trial: 0.82% a month over the full sample) coexist with losing half the book in a quarter. Averages, Sharpe ratios and one full-sample beta hide this; a drawdown chart and a rolling beta show it. Short positions lose without limit when what you are short rebounds (notebook 3 section 5). |
| 8 | Before you believe a backtest | The week as a ten-line checklist: when was each number known; who chose the universe and when; what is the benchmark and is it like for like; how many independent observations; what does it cost to trade; how were the parameters chosen; what is the return for the risk; how much is beta; what happened in the worst month; would the conclusion survive a different start date. Pointers to the lab and the assessment. |

**Facts used in section 6 and their status**

| Fact | Status |
|---|---|
| Monthly returns of the market, the loser and winner deciles and the momentum factor, 2008 to 2009 and 1932; cumulative returns over the stated months; betas; the drawdown | Computed from `data/ff_momentum_monthly.csv` (Ken French Data Library; trial values from the files downloaded 23 December 2026, header "202610 CRSP database"). The notebook quotes canonical values and names the source. Confirmed by computation, not by citation. |
| Citation, and that crashes follow market declines when volatility is high and are partly forecastable | Confirmed in the review from the paper's abstract |
| Any figure from Daniel and Moskowitz's own tables (their decile returns for March to May 2009, their 1932 figures, "strongly negatively skewed") | To be confirmed against the paper; not used |
| The date and level of the US market low in March 2009 | To be confirmed against a source; not used (the section works in months) |
| That the explanation in the text (losers have high beta after a fall) is the paper's explanation | To be confirmed against the paper before the sentence "as Daniel and Moskowitz show" is used; until then the text says "the regression below shows" |

**Predict the output** (2): (1) section 4: "A fund holds 1.5 times the market. In a year the market rises 20%, what are its alpha and beta?" (2) section 6: "March to May 2009: the market rises about a quarter. Does a book that is long past winners and short past losers make or lose money?"

**Your turn**:

1. Alpha and beta of `BHP.AX` against `STW.AX`. Is the alpha distinguishable from zero? Tests `alpha_beta` and reading a standard error. (Trial: beta 1.17, alpha t 0.3.)
2. The CBA breakout rule against `STW.AX`. Compare its beta with the share of days it is in the market. Tests interpretation. (Trial: beta 0.32, in the market 48% of days.)
3. Fill a four-row table (winners, losers, universe, long/short against `QQQ`) and say in two sentences which alphas you would be prepared to report to a client, and why not the others. Tests section 5.
4. The 36-month rolling beta of `mom` on `mkt_rf` (a loop over month ends with `bt.alpha_beta`, or `rolling().cov()` over `rolling().var()`); list the five most negative dates. Tests rolling estimation.
5. (Harder) Estimate the `mom` alpha separately for 1927 to 1989 and 1990 onward. Is the difference larger than two standard errors of either estimate? What would you tell someone who says "momentum stopped working"? Tests inference across sub-periods. (Trial: 0.91% a month, standard error 0.16; 0.65%, standard error 0.22.)

**Sanity checks**: slope equals `cov / var`; the levered example returns beta 1.5 and alpha 0 to 1e-12; `n_obs` equals the length of the inner join; residuals average zero; the March to May 2009 cumulative factor return is negative.

**Recap and next**: next is the lab, then the assessment; week 5 uses the same return and risk measures on portfolios of several assets.

---

## 5. Notation and glossary

### 5.1 Symbols

| Symbol | Meaning | In code |
|---|---|---|
| `P_t` | Adjusted closing price on trading day t | `close`, `prices` |
| `r_t` | Simple return, `P_t / P_{t-1} - 1`, a decimal | `returns`, `asset_return` |
| `n` | A look-back length in trading days (also the number of names per leg, where the text says so) | `window`, `n` |
| `s_t` | Signal: what the rule says at the close of day t; 1 long, 0 cash | `signal` |
| `h_t` | Position held over the return `r_t`; `h_t = s_{t-1}` under the default convention | `position` |
| `J`, `K` | Formation and holding periods in months | `formation_months`, `holding_months` |
| `c` | Cost of trading as a fraction of value traded; quoted in basis points | `cost_bps` |
| `alpha`, `beta` | Intercept and slope of strategy returns on market returns | `alpha`, `beta` |
| `sigma` | Volatility, annualised unless stated | `volatility` |
| `r_f` | Risk-free rate, decimal per year | `risk_free_rate` |

Consistent with week 1: returns are decimals; "annualised" means times 252 for a mean and times `sqrt(252)` for a standard deviation of daily data; sample standard deviation (`ddof=1`); a price series divided by its first value is "rebased" (to 1 this week, since everything is growth of one dollar; week 1 rebased to 100), never an "index", which here means a market index.

### 5.2 Fixed variable and column names

See section 4.0 for notebook variables and section 3 for the columns of `backtest_signal`, `repeated_windows`, `chained_windows`, `alpha_beta` and `load_factors`. Tickers are written as Yahoo writes them (`CBA.AX`, `^NDX`).

### 5.3 Glossary additions (README, verbatim)

| Term | Meaning in this course |
|---|---|
| **backtest** | A simulation of how a mechanical trading rule would have performed on historical prices. |
| **signal** | What the rule says at a point in time, computed only from data up to that time. This week: 1 for long, 0 for cash. |
| **position** | What you hold. The signal moved forward by the time it takes to trade: at least one period. |
| **look-ahead bias** | Using information in a backtest that was not available when the decision would have been made. |
| **survivorship bias** | Testing on a list of assets chosen because they survived or prospered, such as today's index members applied to the past. |
| **long / short / cash** | Long: you own the asset. Short: you have sold borrowed shares and profit if the price falls. Cash: neither. |
| **long/short return** | Profit on one dollar long and one dollar short, per dollar of one side: the long leg's return minus the short leg's. |
| **cross-sectional momentum** | Ranking many assets against each other on past return and buying the top while shorting the bottom. |
| **trend following (time-series momentum)** | Trading one asset on the direction of its own past price. |
| **contrarian** | Buying after falls and selling after rises: the opposite of momentum. |
| **formation period, holding period, skip month** | The months used to rank; the months the portfolio is held; a month left out between them. |
| **equity curve** | The value through time of one dollar following the strategy. |
| **trade, round trip** | A trade is one change of position. A round trip is an entry and its exit. |
| **basis point** | One hundredth of one per cent: 10 basis points is 0.10%. |
| **CAGR** | Compound annual growth rate: the constant yearly return that gives the same end value. |
| **Sharpe ratio** | Annualised mean return above the risk-free rate, divided by annualised volatility. |
| **drawdown, maximum drawdown** | The fall of the equity curve below its previous peak; the largest such fall. |
| **alpha, beta** | From a regression of strategy returns on market returns: beta is market exposure, alpha the average return not explained by it. |
| **standard error, t-statistic** | The uncertainty of an estimate; the estimate divided by its standard error. |
| **benchmark** | What the strategy is compared with. It should be something you could have held and built the same way (total return, same weighting). |
| **adjusted price** | A past price rescaled for later dividends and splits so that returns are right; it is not the price that traded on the day. |

---

## 6. Finding coverage

Every ID in `CONTENT_REVIEW.md`. "NB" is a notebook in this blueprint; "§" a section of this document.

### Errors

| ID | Resolved by |
|---|---|
| E1 | Committed constituents and price snapshot are the default (§2.2); the scrape is an optional cell that selects the table by column name and falls back (NB4 section 2). |
| E2 | Lab: the two option cells become one run cell driven by `EXTENSION`, with correct keyword names (§7.3). |
| E3 | Same single run cell; one set of result names (§7.3). |
| E4 | `data/amd_prices.csv` has plain `YYYY-MM-DD` dates; the lab's date filter works and a check counts the rows (§2.2, §7.3). |
| E5 | NB4 section 5: the original legend is shown as deliberately wrong, then corrected; short and long/short profit computed and plotted. Short selling taught first in NB3 section 5. |
| E6 | NB4 section 6(a): survivorship named, measured against `QQEW` and `QQQ`; the "no look-ahead bias" sentence replaced by "dates clean, universe not"; fixed snapshot removes run-date dependence. |
| E7 | NB5 section 5 ("this design cannot say") and NB7 section 5 (the survivor universe's alpha). |
| E8 | NB5 sections 2 to 4: the original loop reproduced as a labelled bug, diagnosed from its zeros, replaced by `repeated_windows`, which refuses incomplete windows; NB1 section 2 teaches rows versus months. |
| E9 | NB5 section 1 and the rewritten text throughout: independent repeated experiments, not rebalancing; counts corrected; real rebalancing is `chained_windows` (annual) and exercise 5 (monthly). |
| E10 | NB5 sections 5 to 7: per cent returns, labelled histogram, overlap, non-overlapping windows with t-statistics, interpretation. |
| E11 | NB4 section 6(b): equal-weight universe and `QQQ` as benchmarks; `^NDX` kept only to show why it is wrong. |
| E12 | NB4 section 6(d) lists the assumptions; formation return now a true 12 months; skip month and costs in exercises 2 and 4; NB4 section 8 points to NB5. |
| E13 | NB4 section 6(c) and `eligible_tickers`; NB5 exercise 1. |
| E14 | Lab: return on peak capital and a money-weighted return added beside the old ROI; buy and hold row; discussion prompt reworded (§7.3). |
| E15 | Lab text describes the real file (`Date`, `AMD` close, split-adjusted, no dividends); the doubled fallback is gone (§7.3). |
| E16 | NB3 section 6: descriptions under the right names, with the %K and %D formulas. |
| E17 | Image deleted; NB3 section 1 markdown table from confirmed facts only; no net-worth row. |
| E18 | NB3 section 2 and the map of which notebook uses which idea; NB3 section 6 marks indicators as trend-following or contrarian. |
| E19 | NB3 section 4: "one of the leading explanations", risk-based alternative, qualified EMH sentence. |
| E20 | NB3 section 8: "often called", with the academic lineage noted. |
| E21 | NB3 section 1: corrected definition, domicile and fee wording. |
| E22 | Teaching side: NB2 section 4 states both conventions exactly and exercise 3 runs the other one. Brief: not changed; Owner box item A (§7.2). |
| E23 | Not changed in the brief (decision 7); Owner box item B with wording for each option. |
| E24 | Not changed in the brief (decision 7); Owner box item C. Teaching notebooks use decimals throughout. |
| E25 | Teaching side: NB3 sections 2 and 3 separate the kinds of momentum and say what the evidence covers. Brief wording: Owner box item F. |
| E26 | Not changed (decision 8); Owner box item D. |
| E27 | Not addressed in files: revocation is the key owner's action (C11); no branch or history change (C10). The rewrite uses no NewsAPI and no key; builders are told not to touch the old tutorial files (§2.4). |
| E28 | `requirements.txt` rewritten; no pip cells; one install instruction in the README (§2.4, §2.5). |
| E29 | No `inplace=True` anywhere (§4.0). |
| E30 | Both notebooks rewritten; text and code written together, dates quoted from `window_dates`. |

### Gaps

| ID | Resolved by |
|---|---|
| G1 | NB1 (tools) and NB2 (complete signal backtest on a non-assessed rule). |
| G2 | NB1 sections 2, 3, 7, 8 (`DateOffset`, date slicing, alignment, rebasing); `nlargest` at first use in NB4 section 3; `read_html` and the User-Agent in the optional NB4 section 2; `.squeeze()` no longer used. |
| G3 | NB3 section 5; applied in NB4 section 5. |
| G4 | NB3 section 7, each item tied to a notebook; NB7 section 8 checklist. |
| G5 | NB6 (measures, costs, `performance_summary`); cost and borrow assumptions stated in §3.5 and NB4. |
| G6 | NB1 section 1 paragraph; NB4 section 1 NVDA example; `auto_adjust=True` explicit in `download_prices` and `build_data.py`. The side-by-side adjusted versus unadjusted comparison is left to week 2, which owns adjusted prices. |
| G7 | Not changed (decision 8); Owner box item E. NB2 exercise 5 gives class practice on a non-assessed rule now that week 3 teaches classes. |
| G8 | NB3 sections 2, 3, 6 and the reference list. |
| G9 | NB3 section 7; NB7 sections 6 and 7; NB6 on costs. |
| G10 | §2.2 snapshot files as the default; live cells optional. |
| G11 | README (§2.5) and devcontainer (§2.4). |
| G12 | Lab: a worked five-row loop-with-state example on a different task, a hand-worked five-price example of the baseline, a self-check on it; period check values in the optional solutions notebook (§7.3). |
| G13 | "What did we find?" cells: NB4 section 8, NB5 sections 5 and 9, NB6 section 6, NB7 section 7. |
| G14 | Teaching side: NB2 (buy and hold, trade definition), NB6 (risk measures). Deliverables in the brief: Owner box item G. |
| G15 | Teaching side: NB2 exercise 2, NB6 exercise 5, NB3 section 7. Requirement in the brief: Owner box item G. |

### Sequencing and structure

| ID | Resolved by |
|---|---|
| S1 | Numbered notebooks, README contents table, "Before you start" and "Next" in each. |
| S2 | Lab kept and framed as a contrarian contrast with a closing question on a momentum version (§7.3); classified in NB3 section 2 and exercise 1. |
| S3 | NB3: industry context cut to one ten-minute section; momentum material ordered definition, evidence, explanations, short selling, indicators, pitfalls. |
| S4 | NB4 section order: data, window, rank, portfolios, chart, validity, function, conclusion; one idea per cell. |
| S5 | Loading and the five functions move to `backtest_tools.py`; each is first written step by step in NB4, then imported. |
| S6 | Not changed (decision 8); Owner box item H. |

### Pedagogy

| ID | Resolved by |
|---|---|
| P1 | Template in §4.0: objectives, times, recap and next in all seven notebooks; the lab gets objectives and a time. |
| P2 | Predict prompts and five exercises with executed collapsed solutions in each notebook (§4.1 to §4.7). |
| P3 | NB4 section 2 prints shape and columns per table and selects by column name. |
| P4 | Naming rules in §4.0; winners returned first; no dead initialisations. |
| P5 | Lab rules tightened point by point (§7.3). |
| P6 | Lab stubs raise `NotImplementedError` with a message; the cell is labelled as failing until completed. |
| P7 | Teaching side covers trade counting and buy and hold. Brief: Owner box item H; the AI sentence is added (§7.4). |
| P8 | Slogans removed; no firm table by default (Q8). |
| P9 | Chart rules in §4.0; per cent returns; labelled histogram in NB5. |
| P10 | ASX data in NB1, NB2, NB6, NB7; ASX tickers offered in the lab; Nasdaq-100 kept for NB4 and NB5 with the reason stated (decision 9). |
| P11 | NB5 section 1 states what repeating the experiment gives: a distribution over start dates. |
| P12 | EMA definition and `adjust=False` in NB1 section 6. The brief's one-line definition and the "slower to react" sentence: Owner box item F. |

### Polish

| ID | Resolved by |
|---|---|
| X1 | NB3 rewritten; one Driehaus cell. |
| X2 | NB3: no image, slide metadata on every cell, no `<style>` blocks. |
| X3 | `Driehaus.png` deleted. |
| X4, X5 | NB4 and NB5 rewritten; imports limited to those used. |
| X6 | Outputs committed from a fresh-kernel run; size limit and no pip output (§4.0). |
| X7 | Kernelspec `python3` on every notebook including the assessment; no pip cells. |
| X8 | Lab title, text, quotes and outputs redone (§7.3). |
| X9 | Assessment typos and lost LaTeX delimiters fixed (§7.1). The `---` rules around headings are left (cosmetic, inside the brief). |
| X10 | `.gitignore` and `requirements.txt` rewritten; README explains the slide export. |
| X11 | `Lab/AMD.csv` replaced by the 0.2 MB `data/amd_prices.csv`. Folder and file capitalisation: not addressed (case-only renames are unsafe and may break links); Q7. |
| X12 | Australian spelling throughout. |

---

## 7. Assessment and lab material

### 7.1 `Assessment/assignment.ipynb`: what changes

Only these edits. Nothing about dates, weights, team size, deliverables or marking criteria changes.

1. Typos and formatting that carry no decision (X9): "( n )" to `$n$` (twice); "docmented"; "commits that this"; "considering committing"; "amd report"; the unfinished comment "# Define the function which will develop" becomes "# Define your backtest function here".
2. Kernelspec metadata added (X7).
3. One new markdown cell after the Background, "Before you start": "The techniques this assignment needs are taught in `1_time_series_pandas.ipynb` (returns, moving and exponentially weighted averages, `shift`), `2_signal_backtest.ipynb` (signal, position, equity curve, counting trades, buy and sell markers, on a different rule) and `6_costs_and_performance.ipynb`. The teaching notebooks do not implement the three indicators assessed here."
4. One new markdown cell, "AI use", with the standard paragraph (§7.4). The existing "Code ownership" criterion already says AI is permitted; the new cell adds the disclosure rule of decision C5 and is flagged in the box (item K).

Everything else is left word for word, including the sentences the review found contradictory. They are listed for the owner below. The box goes in the pull request description and in the status section of `CONTENT_REVIEW.md`, not in a student-facing file.

### 7.2 Owner to confirm

> **Owner to confirm (assessment brief).** Nothing below has been changed. For each item the current text, the options and proposed wording are given.
>
> **A. Execution convention (E22; cells 3 and 9).** Current: "Trade at **next day close** (i.e., use yesterday's signal as today's position)" and "The backtest uses `position = signal.shift(1)`". With close-to-close returns the code means trading at the signal day's close, not the next day's.
> - Option A1, signal-day close (matches the brief's own code and the default in notebook 2): "The signal for a day is computed from prices up to and including that day's close. Assume you trade at that same close. The position is held from then and first earns the return from that close to the next day's close. In code: `position = signal.shift(1)`."
> - Option A2, next-day close: "The signal for a day is computed from prices up to and including that day's close. You trade at the next day's close. In code: `position = signal.shift(2)`." Cell 9 then needs `shift(2)`.
> - Either way add: "A rule worded 'crosses above' and a rule worded 'is above' give the same long or cash position: you are long on every day the condition holds."
>
> **B. Part B: functions and scoring that are not in the notebook (E23; cells 22 and 25).** Current: "Use the provided functions ... `signal_ma_crossover(...)` ... `signal_macd(...)`" and "we use -2 to +2 for ROC buckets, and -1/+1 for MA and MACD signals as given above". No functions are provided and no scheme is given above.
> - Option B1, design left to the team (fits the criterion "Sub-scores are standardised and justified"): replace the first with "Reuse the signal and backtest functions you wrote for Part A." and the guidance with "Put the three sub-scores on one scale of your choice (for example each between -1 and +1) and explain the choice."
> - Option B2, scheme prescribed: state it in full on one scale, for example "ROC sub-score: +1 if ROC is above your Part A threshold, -1 if it is below minus that threshold, otherwise 0. MA sub-score: +1 if the fast average is above the slow one, otherwise -1. MACD sub-score: +1 if MACD is above its signal line, otherwise -1." If -2 to +2 buckets for ROC are wanted, the bucket boundaries must be given and the other two rescaled, or ROC carries twice the weight.
> - In both: reconcile the rule "Long if `Score >= x`" with "x = 0 would mean any positive composite signal". Either "Long if `Score > x`" or "with x = 0 you are long whenever the score is zero or positive".
> - Also decide whether students may import the course's `backtest_tools.py` (item I).
>
> **C. ROC units (E24; cells 1 and 11).** The formula multiplies by 100; the example threshold is `roc_threshold=0.03`, "more than 3%".
> - Option C1, decimals: remove "× 100" from the formula; "an ROC of +0.05 (5%) over 10 days". Notebooks 1 to 7 use decimals.
> - Option C2, per cent: keep the formula; "`roc_threshold=3` means go long if price has risen more than 3%".
>
> **D. Presentation date (E26; cell 0).** "the afternoon of 15 Feb 2026" has passed and was a Sunday. Option D1: "Presentation date and time: see the course site." Option D2: the new date.
>
> **E. The object-oriented criterion (G7; cell 2).** "Thoughtful implementation of object oriented methodology / structure where appropriate". Classes are now taught in week 3, before this assessment.
> - Option E1, keep and point: add "(classes were taught in week 3, FM_yield_curve)".
> - Option E2, soften: "Sensible use of functions, and of classes where they make the code clearer."
> - Option E3, remove.
>
> **F. Background claims (E25, P12; cells 1 and 20).** The opening paragraph cites the continuation of past performance, which is evidence about ranking many shares over 3 to 12 months, as background for daily single-share indicator rules; the write-up prompt asks "Why might this work (behavioural explanation)?". Proposed additions if wanted: after the first paragraph, "That evidence is for portfolios of many shares ranked on 3 to 12 month returns. For rules that trade one share on daily indicators the evidence is much weaker, and at horizons of days to weeks individual shares tend to reverse."; prompt "Why might this work, and why might it not?"; after the MACD section, "An exponential moving average with span n gives the newest price weight 2/(n+1); in pandas use `ewm(span=n, adjust=False)`."; and "slower to react than ROC" qualified with "for typical window lengths".
>
> **G. Deliverables (G14, G15).** Currently total return, number of trades, equity curve, price chart. Options to add: buy-and-hold total return over the same dates; annualised return, volatility, Sharpe ratio (risk-free rate stated) and maximum drawdown; "a trade is one change of position"; results net of a stated cost per trade; parameters chosen on the first part of the sample and reported on the rest, or at least a statement of how they were chosen. Each of these is now taught (notebooks 2 and 6).
>
> **H. Structure and administration (S6, P7).** Not stated: team size; marks or weights; whether Part B is needed for a pass; presentation length; a common ticker and period for Part A (the brief "recommends" one). Assessors' GitHub usernames are in cell 0. May teams use an ASX ticker (the committed `data/asx_prices.csv` has five)?
>
> **I. The new teaching module.** `backtest_tools.py` contains a general `backtest_signal(prices, signal)`, `count_trades` and `plot_trades`. If teams may import it, Part A Step 2 ("Backtest framework") is done for them and Part A reduces to one indicator function. Option I1: "You may import `backtest_tools.py`; say so in your README." Option I2: "Write your own backtest function; do not import `backtest_tools.py`." Recommended: I2 for Part A, since criterion 3 marks the backtest logic.
>
> **J. Is `Lab/Simple_Strategy.ipynb` assessed, and is it the current lab or has `FM_labs` superseded it?** Decides whether the solutions notebook is published (§7.3).
>
> **K. AI wording.** The added "AI use" cell asks teams to state how AI was used (decision C5). Confirm the wording in §7.4.
>
> **L. The committed key (E27, C11).** Revocation at the provider is still outstanding and is the key owner's action.

### 7.3 `Lab/Simple_Strategy.ipynb`: rewrite specification (1.5 hours)

Title: "Lab: buying the dip (a contrarian strategy and its accounting)". Kept as a lab on trade-by-trade accounting with a loop that carries state. It is framed up front: "This rule buys after falls. It is the opposite of the momentum rules in notebooks 2 to 5, and it is here for the contrast and because it makes you track shares and cash trade by trade."

Structure (objectives and time at the top; "Before you start": notebook 1 and FM_intro notebooks 3 and 8):

- **Step 0, setup.** Imports only (no pip cell). One configuration cell: `TICKER = "AMD"`; a comment lists the alternatives `"BHP.AX"`, `"CBA.AX"`, `"CSL.AX"`, `"WES.AX"`, `"WOW.AX"`. Load: if `TICKER == "AMD"` read `../data/amd_prices.csv`, else `../data/asx_prices.csv`, with `index_col="Date", parse_dates=True`; build `amd_df` (name kept) with columns `date` and `close` from the chosen column, `dropna`, `reset_index(drop=True)`. Text describes the real files: closes adjusted for splits (and, for the ASX file, dividends); AMD paid no dividends in the file. One line on reading the type hints in the function stubs ("`df: pd.DataFrame` says what the function expects; Python does not enforce it").
- **Step 1, look at the data.** Plot with `fig, ax`; title built from `TICKER`.
- **Step 2, the pattern you need.** A worked example of a row loop that carries state, on a different task: for five illustrative prices, count the current run of consecutive down days into a new column (`for i in range(len(df))`, a running variable, results collected in a list and assigned once).
- **Step 3, the baseline rule, stated exactly.**
  1. You see each day's close and trade at that close (a market-on-close assumption; compare the one-day lag in notebook 2).
  2. First day: buy `share_size` shares.
  3. Every later day except the last: if the close is below the previous day's close, buy `share_size` shares.
  4. Last day: do not buy; sell everything.
  5. Output columns: `trade_type` (`"buy"`, `"sell"` or `""`), `shares_traded`, `costs_proceeds` (negative for a buy, positive for a sale), `accumulated_shares` (shares held after the day's trade).
  A hand-worked example: closes `[10.0, 9.0, 9.5, 9.0, 10.0]` (illustrative): buys on days 0, 1 and 3, 300 shares for 2,800; sale of 300 at 10.0 for 3,000; profit 200. A supplied cell `check_baseline(trading_algorithm_1)` runs the student's function on those five prices and asserts the four columns. This check is published whether or not the lab is assessed, since its answer is the worked example.
  Stub: `def trading_algorithm_1(df: pd.DataFrame, share_size: int = 100) -> pd.DataFrame:` with `raise NotImplementedError("Write trading_algorithm_1 first")`; the cell after it is labelled "fails until you have written the function".
- **Step 4, choose a period.** `amd_df_filtered = amd_df[(amd_df["date"] >= "2020-01-01") & (amd_df["date"] <= "2021-12-31")].reset_index(drop=True)` shown as the default, which students may change; `print(len(amd_df_filtered))`.
- **Step 5, measures.** `profit_and_loss` and `return_on_investment` kept exactly (names and definitions), described as "profit over the total of all purchases". Then why that number misleads: it ignores how long the money was invested and counts recycled cash twice. Added beside them, supplied complete: `peak_capital(results)` (the largest cumulative net cash outlay), `return_on_peak_capital(results)`, `money_weighted_return(results)` (the annual rate at which the dated cash flows have zero present value, actual days over 365, solved with `scipy.optimize.brentq`, with a pointer to week 3's yield-from-price), and `buy_and_hold_return(df)` total and annualised.
- **Step 6, one extension.** `EXTENSION = "profit_taking"` or `"stop_loss"`; one run cell calls the chosen function and stores `results_2`, `pl_2`, `roi_2`. Signatures kept: `profit_taking_strategy(df, profit_take_percentage, share_size=100)`, `stop_loss_threshold(df, loss_threshold_percentage, share_size=100)`; both stubs raise `NotImplementedError`. Rules stated exactly: the average purchase price is the cost of the shares currently held divided by their number, and a partial sale leaves it unchanged (average-cost method); each day at most one action; the sale test comes first (profit-taking: close at or above average price times `1 + threshold`; stop-loss: close at or below average price times `1 - threshold`); a sale is of `accumulated_shares // 2` shares; if there is no sale and it is not the last day, the baseline buy test applies; the sale rule may fire again on later days while its condition holds; the last day sells everything.
- **Step 7, compare.** A table with rows baseline, extension and buy and hold, and columns total profit, ROI on gross purchases, return on peak capital, money-weighted return a year.
- **Discussion** (answers typed in a markdown cell at the end of the notebook): (1) Which measure would you show a client, and why do the measures rank the strategies differently? (2) This rule is contrarian. Describe, without coding it, the momentum version of the same accounting exercise and when you would expect each to do better. (3) You have one period that you chose. What would you need to do before claiming one variant is better (notebook 5)?
- AI paragraph (§7.4) at the top.

**Solutions, included or withheld in one step.** `Lab/Simple_Strategy_solutions.ipynb` holds complete executed implementations of the three functions, the comparison table and check values for the default period, AMD 2 January 2020 to 31 December 2021. Trial values: 505 rows; 249 buys; total purchases 2,062,636.00; profit 1,520,474.00; ROI on gross purchases 73.72%; money-weighted return about 81.7% a year; buy and hold +193.1%, about 71.3% a year. The lab notebook never refers to the solutions file. The builder delivers it as the final, separate commit, containing only that file and one added line in the README's lab row. Publishing the solutions is merging that commit; withholding them is leaving it out. Default until the owner answers item J: withheld.

### 7.4 The AI paragraph (README, lab, assessment)

Use the course-wide paragraph if the coordinator issues one. Otherwise:

> **AI use in this week.** From week 2 you may use AI assistants, including for this week's lab and assessment. Two conditions apply. You must understand every line you submit and be able to explain it when asked. And you must say how you used AI: add a short "AI use" note to your submission naming the tools and what you used them for. Notebook 6 has a short section on specifying a task to an assistant and checking what it gives you.

---

## 8. Build order and parallelism

**Stage 0 (one builder; everything else depends on it).**

1. `tools/build_data.py` and the six data files; `data/README.md`.
2. `backtest_tools.py` to the API in section 3; `tests/test_backtest_tools.py`.
3. `tools/make_check_values.py` and `data/check_values.json`; `tests/test_snapshot.py`. Compare canonical values with Appendix A: counts should match exactly if the Yahoo ticker set is unchanged; returns should be within a few per cent. A large difference means a convention in section 3.5 was implemented differently and must be resolved before stage 1.
4. `requirements.txt`, `.gitignore`, `.devcontainer/devcontainer.json`, the `git mv` renames and the deletions in 2.1.

**Stage 1 (parallel; one builder each; no builder edits the module, the data or another notebook).** Notebooks 1 to 7 and the lab. Each depends only on stage 0: notebooks never read files written by other notebooks, and notebooks 6 and 7 recompute the breakout and chained series with one module call each. A builder who finds the module wrong or missing something reports it to the coordinator and does not patch it locally.

| Unit | Needs from stage 0 |
|---|---|
| Notebook 1 | `asx_prices`, `amd_prices`; `load_prices`, `download_prices`, returns and equity functions |
| Notebook 2 | `asx_prices`; section 3.3; `cba_breakout` canonical values |
| Notebook 3 | `ff_momentum_monthly`; `load_factors`; `factors` canonical values |
| Notebook 4 | `ndx_*`; section 3.5 window functions; `single_window`, `survivorship` |
| Notebook 5 | `ndx_prices`; `repeated_windows`, `chained_windows`; `original_loop`, `repeated`, `non_overlapping`, `chained` |
| Notebook 6 | `asx_prices`, `ndx_prices`; section 3.4; `cba_breakout`, `chained` |
| Notebook 7 | all data; `alpha_beta`; `regression`, `crash_2009` |
| Lab and its solutions notebook | `amd_prices`, `asx_prices` only (the lab does not import the module) |

**Stage 2 (one builder).** README; the assessment edits of §7.1; run all eight notebooks from a fresh kernel in a clean environment built from `requirements.txt`, offline; `pytest`; check each notebook is under 400 KB, has a kernelspec, has no `inplace=True`, no em dash and no key-like string; check "Next" links form the chain 1 to 7, lab, assessment; write the pull request description with the Owner box of §7.2.

---

## 9. Open questions and risks

| # | Question or risk | Recommended default |
|---|---|---|
| Q1 | The brief asked for "a bridging notebook" ending in the signal backtest. It is two notebooks here (1 and 2), because one would run to three hours. | Keep two. |
| Q2 | Decision 6 keeps the repeat-from-every-date design and makes true rebalancing a stretch exercise. Performance measures and a regression need a return series through time, which that design does not give. | As designed: non-overlapping windows joined end to end (`chained_windows`, annual rebalancing) in the main path, monthly overlapping cohorts as the stretch exercise. |
| Q3 | Student time is 9.5 hours plus a 1.5 hour lab, before the assessment. | If the week must be shorter, cut in this order: notebook 6 section 7's `brentq` part and exercise 5; notebook 5 exercise 5; notebook 3 section 1. Do not cut notebooks 1 and 2: the assessment rests on them. |
| Q4 | Ken French data: the files are free to download and carry a Fama and French copyright line; redistribution terms were not checked. | Commit the small derived CSV with attribution and source. If the owner prefers not to redistribute, `build_data.py` fetches it in the devcontainer's `postCreateCommand` and notebooks 3 and 7 need the network once. Yahoo-sourced CSVs follow the week 1 precedent (C8). |
| Q5 | `data/ndx_prices.csv` is about 2.0 MB as plain CSV (about 0.8 MB inside Git). | Plain CSV. Alternative: `.csv.gz`, same read call, 0.83 MB. |
| Q6 | Yahoo's adjusted prices drift and tickers disappear, so canonical values will differ a little from the trial values and from the review's. With the corrected 12-month formation window the fifth loser is REGN, not VRTX, and the losers end at about 1.90, not the review's 2.10. | Accept; prose quotes canonical values only. The one-day sensitivity is mentioned in notebook 4 section 6(d) as an example of how fragile five names are. |
| Q7 | `Lab/`, `Assessment/`, `Simple_Strategy.ipynb` keep their capitalised names (X11 not addressed). | Keep, unless the coordinator sets a course-wide layout and confirms nothing links to the old paths. |
| Q8 | The lecture's table of market-making firms "in Australia" could not be verified (which firms still operate here). | Omit the table; describe the business. Restore it only with an owner-confirmed list and one factual line per firm. |
| Q9 | Whether the lab is assessed (item J) and whether teams may import `backtest_tools.py` (item I). | Solutions withheld; recommend "write your own backtest" for Part A. |
| Q10 | The AI paragraph and the devcontainer and requirements files should be identical across the six repositories; this blueprint cannot see the others. | Use the coordinator's course-wide versions if issued; otherwise the text in §7.4 and §2.4. |
| Q11 | Week 2's coverage of rolling windows, resampling and adjusted prices is taken from the brief's one-line summary, not from its blueprint. | Notebook 1 recaps each in a sentence before extending it, so it does not depend on the detail. Exercise 5 of notebook 5 uses `resample("ME")`; if week 2 does not teach it, add two lines of explanation there. |
| Q12 | Notebook 2 exercise 4 (a 52-week-high proximity rule) and the breakout rule are judged different from the assessed indicators; the owner may see it differently. | Keep. If not, drop exercise 4 and replace with "exit after a fixed 30 days in the trade". |
| Q13 | The STW.AX series is the ASX market proxy; it has one missing day in the trial and starts in Yahoo's data in 2008. | Keep; regressions use an inner join. |
| R1 | The original loop in notebook 5 section 2 takes about 30 seconds. | Acceptable; print progress. |
| R2 | A builder "helpfully" implements a moving-average or rate-of-change signal as an example. | Forbidden in §4.2; stage 2 searches the notebooks for `signal` built from `rolling(...).mean()`, `ewm(` or `pct_change(` comparisons. |
| R3 | The key in history (E27). | No builder searches for, prints or copies it; no NewsAPI code anywhere. |

---

## Appendix A: trial values (designer's run, 23 December 2026)

For checking implementations. Not for notebook prose.

**ASX file** (`yf.download`, `auto_adjust=True`): 4,045 rows, 4 January 2010 to 31 December 2025; missing values: `STW.AX` 1, others 0; `close.loc["2020-01"]` has 21 rows.

**CBA breakout 20/10, lag 1, no cost**: total return 1.1918; buy and hold 5.434; 193 trades (97 entries, 96 exits); in the market 48.3% of days; CAGR 5.01% against 12.30%; volatility 11.8% against 20.2%; Sharpe 0.474 against 0.675; maximum drawdown -19.2% against -39.0%. No lag: 39.88. Lag 2: 0.509. Cost 10 basis points: 0.807. Break-even cost 40.6 basis points. Other windows on CBA: 55/20 total 0.147, 100 trades; 100/50 total 1.098, 40 trades. BHP 20/10: -0.065 against 2.138, 197 trades.

**Regressions, ASX, daily, 4,042 common days**: CBA on STW beta 1.025 (se 0.014), annual alpha 5.6% (t 1.66), R-squared 0.56. Breakout on STW: beta 0.322, alpha 3.1% (t 1.13). Breakout on CBA: beta 0.340 (se 0.007), alpha 0.95% (t 0.40), R-squared 0.34. BHP on STW: beta 1.169, alpha t 0.27.

**Nasdaq snapshot**: 2,768 rows, 1 July 2010 to 29 June 2021; 101 tickers requested; no data for ARM, CEG, EA, GEHC, WBD; 96 columns; 78 complete. Late starters and first dates: ABNB 2020-12-10, APP 2021-04-15, CRWD 2019-06-12, DASH 2020-12-09, DDOG 2019-09-19, FANG 2012-10-12, FER 2012-08-13, KHC 2015-07-06, META 2012-05-18, NXPI 2010-08-06, PANW 2012-07-20, PDD 2018-07-26, PLTR 2020-09-30, PYPL 2015-07-06, SHOP 2015-05-20, TEAM 2015-12-09, WDAY 2012-10-12, ZS 2018-03-16. Lowest adjusted price in the file about 0.20 (NVDA), so four decimals are needed.

**Single window** (formation end 30 June 2016, 12 months, hold 24 months, n 5): formation start 30 June 2015, holding end 29 June 2018. Winners NVDA 1.371, AMD 1.142, AMZN 0.649, IDXX 0.448, XEL 0.441. Losers INSM -0.596, ALNY -0.537, STX -0.446, WDC -0.374, REGN -0.315. End values per 1: winners 2.762, losers 1.898, universe of 78: 1.778, universe by the window rule (85 names): 1.793; QQQ 1.626, QQEW 1.460, ^NDX 1.594. With `skip_months=1`: winners NVDA, AMD, AMZN, GOOG, TTWO (3.021); losers INSM, STX, ALNY, WDC, MU (2.463). The review's figures (window starting 1 July 2015): same winners, losers with VRTX in place of REGN, losers' end value 2.096.

**Window regressions against QQQ** (504 days): winners beta 1.364 (se 0.064), annual alpha 20.1% (t 1.43); losers beta 1.139, alpha 13.1% (t 0.68); universe beta 0.962, alpha 5.5% (t 1.54); QQEW on QQQ beta 0.879, alpha -2.4%.

**Survivorship, July 2010 to June 2021** (review): equal-weight survivors 28.5% a year; QQEW 18.6%; QQQ 22.5%; ^NDX 21.4%.

**Original loop** (review): 2,756 start dates; 113 exact zeros; about 360 truncated holding windows (364 strict); 111 truncated formation windows; stored mean and standard deviation of dollar profit -8,842 and 323,405.

**Repeated windows** (6 months, 12 months, n 10, 78 names, section 3.5 conventions): 2,388 windows, formation ends 3 January 2011 to 29 June 2020. Means: winners 0.3695, losers 0.3817, universe 0.2812, long/short -0.0122; median long/short -0.026; standard deviation 0.351; share positive 45.8%; naive t -1.70. Month-end formation ends: 113, mean -0.011.

**Non-overlapping, twelve months apart**, first formation end at the end of January, April, July, October 2011: n 10, mean 0.173, sd 0.396, t 1.38; n 10, -0.055, 0.365, -0.48; n 9, -0.165, 0.356, -1.39; n 9, 0.076, 0.306, 0.75.

**Chained from 31 January 2011** (ten windows, last holding end 22 January 2021): window results (winners, losers, universe) by formation end: 2011: -0.083, 0.115, 0.126; 2012: 0.289, 0.149, 0.190; 2013: 1.229, 0.317, 0.477; 2014: 0.262, 0.178, 0.221; 2015: 0.042, -0.047, 0.021; 2016: 0.808, 0.360, 0.407; 2017: 0.408, 0.545, 0.426; 2018: -0.090, 0.194, 0.044; 2019: 0.442, 0.530, 0.395; 2020: 1.150, 0.410, 0.488. CAGR: winners 38.0%, losers 26.3%, universe 26.9%. Long/short Sharpe 0.47, maximum drawdown -46.2%. Against QQQ: winners beta 1.101 (se 0.015), alpha 13.1% (t 2.75); losers beta 0.929, alpha 6.9% (t 1.50); universe beta 0.937 (se 0.006), alpha 6.4% (t 3.36); long/short beta 0.171 (se 0.020), alpha 6.1% (t 0.96).

**French factors** (files headed "202610 CRSP database"): 1,198 months, January 1927 to October 2026. `mom` mean per month and t: full 0.610%, 4.49; 1927 to 1989 0.711%, 4.15; 1990 on 0.438%, 1.96; 2000 on 0.180%, 0.63; July 2010 to June 2021 0.189%, 0.62. Annualised volatility 16.3%. `mom` on `mkt_rf`, full sample: alpha 0.817% a month (se 0.129), beta -0.300 (se 0.024), R-squared 0.115; 1927 to 1989 alpha 0.913% (se 0.160); 1990 on alpha 0.646% (se 0.218). Worst `mom` months: August 1932 -52.6%, July 1932 -45.6%, April 2009 -34.4%, September 1939 -31.5%, January 2001 -25.4%. Skewness of `mom` -3.0.

**2009** (per cent, columns `mkt_rf`, `losers`, `winners`, `mom`): March 9.01, 44.66, 5.47, -11.80; April 10.17, 45.06, -0.12, -34.36; May 5.21, 23.21, 1.77, -12.54. Cumulative March to May: `mom` -49.4%, losers +158.5%, winners +7.2%, market including the risk-free rate +26.4%. Cumulative July 2008 to February 2009: market -41.0%, losers -70.0%, winners -51.1%, `mom` +2.5%. `mom` beta in the twelve months of 2009: -1.08 (se 0.42). `mom` drawdown since 2000: -57.8% at September 2009 from a peak at November 2008, not recovered by October 2026.

**Lab, AMD, 2 January 2020 to 31 December 2021** (closes rounded to four decimals): 505 rows, first close 49.10, last 143.90; 249 buys under the stated rules (the last day is a down day and is not bought); purchases 2,062,636.00; profit 1,520,474.00; ROI on purchases 73.72%; money-weighted return 81.7% a year; buy and hold +193.1% (71.3% a year). These agree with the review's reference run (249 buys, 73.7%, 193%).

## Appendix B: `data/ndx_constituents.csv` (101 tickers, December 2025 list, alphabetical)

AAPL, ABNB, ADBE, ADI, ADP, ADSK, AEP, ALNY, AMAT, AMD, AMGN, AMZN, APP, ARM, ASML, AVGO, AXON, BKNG, BKR, CCEP, CDNS, CEG, CHTR, CMCSA, COST, CPRT, CRWD, CSCO, CSGP, CSX, CTAS, CTSH, DASH, DDOG, DXCM, EA, EXC, FANG, FAST, FER, FTNT, GEHC, GILD, GOOG, GOOGL, HON, IDXX, INSM, INTC, INTU, ISRG, KDP, KHC, KLAC, LIN, LRCX, MAR, MCHP, MDLZ, MELI, META, MNST, MPWR, MRVL, MSFT, MSTR, MU, NFLX, NVDA, NXPI, ODFL, ORLY, PANW, PAYX, PCAR, PDD, PEP, PLTR, PYPL, QCOM, REGN, ROP, ROST, SBUX, SHOP, SNPS, STX, TEAM, TMUS, TRI, TSLA, TTWO, TXN, VRSK, VRTX, WBD, WDAY, WDC, WMT, XEL, ZS

Source: the list printed in the committed output of `single_window.ipynb` cell 10 on `main` at `af57604`, as re-read by the review's download script. `build_data.py` must confirm the count is 101 against that stored output before writing the file.
