# Blueprint: FM_equity_research (week 2, "data and valuation")

Design document only. No repository was edited. Written 23 December 2026 against `main` at `e3b5438`
(the review commit `ddf6ebb` adds only `CONTENT_REVIEW.md`).

Binding inputs: `COURSE_DECISIONS.md` (C1 to C18, and D1 to D16 for this repo), this repo's
`CONTENT_REVIEW.md` (71 findings), `CROSS_COURSE_REVIEW.md`, the reviewed FM_intro.

**Staged files.** To fix every shared number, the data files and their generator were built and
checked during design and are staged (outside every repository) at

`/tmp/claude-0/s/423323922360/scratchpad/blueprints/FM_equity_research_staged/`

- `tools/make_data.py`: the generator (maintainers only).
- `data/`: all 16 data files listed in section 2.3, as produced by that script on 23 December 2026.

The first builder copies both folders into the repo unchanged. Every number in this blueprint was
computed from those files (pandas 3.1.2, numpy 2.5.5, yfinance 1.9.0, fpdf2 2.9.0, openpyxl 3.1.5,
Python 3.13). If the scratchpad has been cleared, rerun the script; the fictional-company files are
reproducible exactly only if `prices_close.csv` is unchanged, and a fresh Yahoo download changes the
real-market numbers, so section 3.6 ("Shared numbers") must then be recomputed before any notebook
is written.

---

## 1. Week summary

Week 2 is the course's bridge from "I can load a table and plot it" (FM_intro notebooks 8 and 9) to
working with real financial data and turning it into a valuation and a document. Students work with
ten years of daily prices for two ASX companies and the S&P/ASX 200 (date indexes, adjusted and
unadjusted closes, returns, rebasing, resampling, a first rolling window), read financial statements
and compute ratios correctly (currency consistency for a company that reports in US dollars,
trailing twelve-month dividend yield, trailing and forward P/E), build a small discounted cash flow
valuation in Python for a clearly fictional company with a WACC-by-growth sensitivity table, move
data between pandas and Excel in both directions (the Python DCF reproduces a real-structure
workbook), obtain a table from the web politely with a committed fallback, and finally assemble
charts and tables into a PDF report. The PDF is the output of the work, not its subject: the fpdf2
basics stay in FM_intro, and this repo adds one short guide for header and footer, DataFrame tables
and two-column layout. The assessed team task is still the equity research report, rewritten as a
clear brief with nothing changed in dates, weights, team size or marking criteria.

**Student time:** about 8 hours 45 minutes of self-study (six notebooks: 100 + 100 + 110 + 90 + 45 +
80 minutes), plus 20 minutes to read the task sheet. The assessed task is extra.

**At the end the student can:**
- select, align, resample and roll a date-indexed price table, and say which close to use for what;
- compute EPS, P/E (trailing and forward), trailing dividend yield, ROA, ROE, market capitalisation
  and enterprise value in one consistent currency, with every figure labelled and dated;
- build and sanity-check a five-year FCFF DCF with a terminal value, an enterprise-to-equity bridge,
  a per-share value, a sensitivity table and a 12-month price target;
- read labelled blocks from an Excel workbook, explain cached values, and write results to Excel;
- fetch one table from a permitted web source with an identifying user agent and a cached fallback;
- produce a two-page PDF report with header, disclaimer footer, tables and a chart from Python;
- check each of the above with `assert` against a known value, and specify and check a task given to
  an AI assistant.

---

## 2. File plan

### 2.1 After the rewrite

| Path | Status | What it is |
|---|---|---|
| `README.md` | rewritten | FM_intro pattern: section 7.1 gives the contents |
| `LICENSE` | renamed from `LICENSE.txt` (`git mv`) | unchanged MIT text; name matches the other repos |
| `requirements.txt` | rewritten | section 2.4 |
| `.gitignore` | rewritten | section 2.4 |
| `.devcontainer/devcontainer.json` | new | section 2.4 |
| `.github/CODEOWNERS` | kept | unchanged |
| `CONTENT_REVIEW.md` | kept | implementers add a status table at the top later |
| `1_prices_and_returns.ipynb` | new | date-indexed prices, adjusted closes, returns, rebasing against `^AXJO`, resampling, rolling window; introduces `assert` |
| `2_statements_and_ratios.ipynb` | new | statement snapshots, `Ticker.info` fields, ratios with correct definitions and currency |
| `3_dcf_valuation.ipynb` | new | DCF in Python on the fictional company, sensitivity table, price target; holds the week's "Using AI well" section |
| `4_excel_csv_and_web_tables.ipynb` | new | `read_excel`, cached values, Python reproduces the workbook, writing Excel, dated CSV, polite web table |
| `5_fpdf2_layout_guide.ipynb` | new | the one new fpdf2 guide (D1): header and footer, table from a DataFrame, two-column layout |
| `6_building_the_report.ipynb` | new | what a research report contains; assembling the fictional company's report |
| `task_sheet.ipynb` | rewritten and renamed from `2025_task_sheet.ipynb` (`git mv`) | the assessed brief (section 7) |
| `market_data.py` | new | loaders with snapshot default and optional live call; `rebase`; `fetch_table` |
| `ratios.py` | new | ratio functions (keeps the four lecture names) |
| `dcf.py` | new | DCF functions |
| `report_tools.py` | new | PDF and chart helpers, `DISCLAIMER` |
| `data/` | new | 16 data files plus `data/README.md` (section 2.3) |
| `tools/make_data.py` | new | builds `data/`; maintainers only |
| `tools/check_expected_values.py` | new | asserts every number in section 3.6 using the four modules; run by each builder before and after writing a notebook |
| `output/` | not committed | every generated chart, PDF and workbook goes here |

### 2.2 Deleted or moved

| Path | Action | Reason |
|---|---|---|
| `lecture.ipynb` | deleted; replaced by notebooks 1 to 6 | D11, S2, S4, S6. Salvage: the buy-side and sell-side paragraphs (cells 1 to 3), corrected per P13, go to notebook 6 section 1. Nothing else is reused. |
| `example_files/API_examples.ipynb` | deleted | D10, S3, E1. It contains a committed API key. No builder may copy, quote or print any part of that key anywhere, including commit messages. History keeps the file (C10); revocation is the key owner's action (C11). |
| `example_files/DCF_test.xlsx` | deleted; replaced by `data/kurrajong_dcf.xlsx` | D8, E12 to E14 |
| `example_files/commentary.txt` | deleted; replaced by `data/kurrajong_commentary.txt` | D12, P14 |
| `example_files/spx_options_combined.csv` | moved to FM_options (`data/spx_options_2025-01-29.csv` is the name this blueprint proposes; the FM_options blueprint decides) | D10, C16. Delete here in the same change that adds it there. The data notes in CONTENT_REVIEW G14 (quote date 29 January 2025, duplicate AM/PM series keys, zero-time rows, IV in decimals, use mid not last) go with it. |
| `fpdf_instructions/1_mechanics.ipynb`, `2_quick_guide.ipynb`, `stock_market.jpg` | deleted | D1, S1. README and notebook 5 link to FM_intro's `1_fpdf_quick_guide.ipynb` and `2_fpdf_mechanics.ipynb`. |
| `images/API Diagram.jpg`, `images/Requests.jpg` | deleted | S4, X4: the API introduction is FM_intro notebook 9; this week links to it |
| `example_files/`, `fpdf_instructions/`, `images/` | folders disappear | S7 |

Nothing in the current repo is a `.py` module, so no importable name exists that FM_labs could depend
on (C2). The four function names defined in lecture cells are kept anyway (section 3.2).

Branches: `2025` and `jason2026` are identical to `main`; `sami/advanced_2026` adds one file
(`2026_advanced_task_sheet.ipynb`, a draft trading-systems brief). None is touched (C10, D3).

### 2.3 Data files (`data/`)

All produced by `python3 tools/make_data.py` run from the repo root (maintainers need `xlsxwriter` in
addition to `requirements.txt`). `--fictional-only` rebuilds the Kurrajong files without touching the
network. Real-market files are a snapshot retrieved on 23 December 2026.

| File | Produced by | Shape and columns |
|---|---|---|
| `prices_close.csv` | `yf.download(["BHP.AX","CBA.AX","^AXJO"], start="2016-12-01", end="2026-12-23", auto_adjust=False, progress=False)["Close"]`, rounded to 4 dp | 2,546 rows. Columns `Date` (ISO date, first 2016-12-01, last 2026-12-22), `BHP.AX`, `CBA.AX`, `^AXJO`. `^AXJO` is empty on 2017-09-04, 2019-10-03 and 2026-12-22 (kept on purpose for the alignment lesson). |
| `prices_adj_close.csv` | same call, `["Adj Close"]` | same shape and columns |
| `audusd.csv` | `yf.download("AUDUSD=X", same dates, auto_adjust=False, multi_level_index=False)["Close"]`, 5 dp | columns `Date`, `AUDUSD` (US dollars per one Australian dollar); last row 2026-12-22, 0.64937 |
| `dividends.csv` | `yf.Ticker(t).dividends` for `BHP.AX` and `CBA.AX`, time zone removed, from 2016-12-01 | long format: `Date`, `ticker`, `dividend` (AUD per share, as Yahoo reports it); 41 rows |
| `BHP_AX_income.csv`, `BHP_AX_balance.csv`, `BHP_AX_cashflow.csv` | `yf.Ticker("BHP.AX").financials`, `.balance_sheet`, `.cashflow`, written as returned | first column `item` (line-item label), then one column per financial year end, newest first: `2026-06-30`, `2025-06-30`, `2024-06-30`, `2023-06-30`, `2022-06-30` (the oldest is mostly empty, as Yahoo returns it). 53, 89 and 56 rows. Values in US dollars (BHP's reporting currency). |
| `CBA_AX_income.csv`, `CBA_AX_balance.csv`, `CBA_AX_cashflow.csv` | same for `CBA.AX` | same layout; 42, 48 and 49 rows; Australian dollars. `Total Revenue` and `EBIT` are empty for a bank. |
| `company_info.json` | selected keys of `yf.Ticker(t).info` | `{"retrieved": "2026-12-23", "source": ..., "BHP.AX": {...}, "CBA.AX": {...}}`. Keys kept per ticker: `longName, sector, industry, currency, financialCurrency, sharesOutstanding, marketCap, currentPrice, trailingEps, forwardEps, trailingPE, forwardPE, dividendRate, dividendYield, trailingAnnualDividendRate, trailingAnnualDividendYield, lastDividendValue, beta, fiftyTwoWeekLow, fiftyTwoWeekHigh, bookValue, enterpriseValue, targetMeanPrice, recommendationMean, recommendationKey, numberOfAnalystOpinions` |
| `asx200_constituents.csv` | one `requests.get` of `https://en.wikipedia.org/wiki/S%26P/ASX_200` with an identifying `User-Agent`, then `pd.read_html(io.StringIO(html), match="Company")`, first table whose columns include `Code` and `Company` | 200 rows; columns `Code, Company, Sector, Market Capitalisation (A$), Headquarters` |
| `kurrajong_dcf.xlsx` | `xlsxwriter`, real formulas with cached values written beside them | sheets `Inputs`, `DCF`, `Valuation`, `Sensitivity`; layout in section 3.5 |
| `kurrajong_company.json` | constants in the script | keys `note, name, code, sector, currency, financial_currency, fiscal_year_end, as_at, share_price, shares_outstanding_m, revenue_fy2026_m, ebit_fy2026_m, net_income_fy2026_m, net_income_fy2027_forecast_m, total_assets_fy2025_m, total_assets_fy2026_m, equity_fy2026_m, net_debt_fy2026_m, dividends` (list of `{date, dividend}`), `expected_dps_next_12m` |
| `kurrajong_prices.csv` | simulated: daily return = 1.1 x the `^AXJO` return + `rng.normal(0.0001, 0.011)` with `np.random.default_rng(2027)`, over the index's trading days 2023-07-03 to 2026-06-30, scaled so the last close is exactly 3.300, 3 dp | 759 rows; columns `Date`, `KJL` |
| `kurrajong_price_targets.csv` | six dated targets = close on that date x a fixed factor, rating from the illustrative scale | columns `date, target_price, rating`; rows: 2023-08-25 2.12 Buy; 2024-02-23 2.10 Hold; 2024-08-23 2.94 Buy; 2025-02-21 2.44 Hold; 2025-08-22 3.20 Buy; 2026-02-20 3.87 Buy |
| `kurrajong_commentary.txt` | hand-written; text in section 3.7 | plain ASCII |
| `README.md` | hand-written | for each file: source, retrieval date, call used, units and currency, and these notes: Yahoo data is unofficial and for educational use; statements are in the reporting currency; the Wikipedia table is CC BY-SA and is not an authoritative constituent list; every Kurrajong file is fictional; rerunning `make_data.py` changes the real-market files and the numbers quoted in the notebooks |

Checked during design: every cached value in `kurrajong_dcf.xlsx` equals a LibreOffice headless
recalculation of the same formulas to 1e-11 (`soffice --headless --convert-to xlsx`). The data
builder repeats that check, or opens the file in Excel and compares `Valuation!B12` with 3.6283.

Total size of `data/`: about 320 KB.

### 2.4 Environment files

`requirements.txt`:

```text
# FM_equity_research (week 2). Install with:  pip install -r requirements.txt
# Last tested: Python 3.13, pandas 3.1.2, numpy 2.5.5, matplotlib 3.11.2, yfinance 1.9.0,
# fpdf2 2.9.0, openpyxl 3.1.5, lxml 6.2.1, requests 2.34.2
ipykernel
pandas>=2.2
numpy>=2.0
matplotlib>=3.8
requests
yfinance>=1.0
fpdf2>=2.8
lxml
openpyxl>=3.1
```

`fpdf2`, never `fpdf`. No `ipywidgets`, `textblob`, `matplotlib-inline` or `scipy` (not imported this
week). If the coordinator adopts one course-wide requirements file (CROSS_COURSE_REVIEW 6.5), use
that instead, provided it contains `openpyxl` and not `fpdf`.

`.gitignore`: FM_intro's file with the two FM_intro-specific lines removed:

```text
# Generated by the notebooks
output/
*.pdf
*.html

# Python and Jupyter housekeeping
__pycache__/
*.pyc
.ipynb_checkpoints/
.venv/
.env
```

`.devcontainer/devcontainer.json`:

```json
{
  "name": "FM_equity_research",
  "image": "mcr.microsoft.com/devcontainers/python:3.13",
  "postCreateCommand": "pip install -r requirements.txt",
  "customizations": {
    "vscode": { "extensions": ["ms-python.python", "ms-toolsai.jupyter"] }
  }
}
```

The image tag is this blueprint's choice (the version tested); the coordinator should make it the
same in all six repos.

---

## 3. Shared module API

Conventions for all four modules: double quotes; `snake_case`; a module docstring that says which
notebook teaches it; every function has a docstring with units; no printing except the one-line
fallback message in the loaders; no `input()`; no network access unless `live=True`. Modules find the
data folder with

```python
DATA_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "data")
```

(explained in one sentence in notebook 1: "this finds the folder the module file lives in, so the
loaders work whatever your working directory is").

Rates, yields, margins and returns are decimals everywhere (0.09, not 9). Money for the fictional
company is A$ million unless the name says per share.

### 3.1 `market_data.py` (taught in notebooks 1, 2 and 4)

Module constants: `SNAPSHOT_TICKERS = ["BHP.AX", "CBA.AX", "^AXJO"]`, `SNAPSHOT_RETRIEVED = "2026-12-23"`,
`ASX200_URL = "https://en.wikipedia.org/wiki/S%26P/ASX_200"`,
`USER_AGENT = "FM-equity-research-teaching/1.0 (university course notebook)"`.

| Function | Returns | Behaviour |
|---|---|---|
| `load_prices(tickers=None, start=None, end=None, adjusted=False, live=False)` | `pd.DataFrame`, `DatetimeIndex` named `Date`, one float column per ticker, in the order asked | `tickers` is a list of Yahoo tickers (default `SNAPSHOT_TICKERS`). `adjusted=False` gives Yahoo's `Close` (adjusted for splits, not dividends); `True` gives `Adj Close` (also adjusted for dividends). `start` and `end` are ISO date strings, both inclusive, default the whole snapshot. `live=False` reads `prices_close.csv` or `prices_adj_close.csv`; a ticker that is not in the snapshot raises `KeyError("XYZ.AX is not in the snapshot; call load_prices(..., live=True)")`. `live=True` calls `yf.download(tickers, start=start, end=end plus one day, auto_adjust=False, progress=False)` and picks `Close` or `Adj Close`; if the call raises or returns no rows it prints `Live download failed (...); using the snapshot retrieved 2026-12-23.` and returns the snapshot rows, or raises `RuntimeError` if the snapshot cannot supply the tickers. Missing values are returned as they are (never filled). |
| `load_dividends(ticker, live=False)` | `pd.Series` named `dividend`, index `DatetimeIndex` named `Date` without time zone, values in the trading currency per share | Snapshot: `dividends.csv` filtered by ticker (`KeyError` as above if absent). Live: `yf.Ticker(ticker).dividends` with `index.tz_localize(None).normalize()`; same fallback rule. |
| `load_fx(live=False)` | `pd.Series` named `AUDUSD`, daily, US dollars per A$1 | Snapshot `audusd.csv`; live `AUDUSD=X` closes; same fallback rule. |
| `load_statement(ticker, statement, live=False)` | `pd.DataFrame`: index `item` (line-item labels), columns `DatetimeIndex` of financial year ends, newest first; values in the company's reporting currency | `statement` is `"income"`, `"balance"` or `"cashflow"`; anything else raises `ValueError`. Snapshot: `<ticker with . replaced by _>_<statement>.csv`. Live: `.financials`, `.balance_sheet`, `.cashflow`; same fallback rule. |
| `load_company_info(ticker, live=False)` | `dict` | Snapshot: that ticker's entry in `company_info.json`. Live: `yf.Ticker(ticker).info`; same fallback rule. Callers use `.get()`. |
| `load_fictional_company()` | `dict` | `kurrajong_company.json` |
| `load_fictional_prices()` | `pd.Series` named `KJL`, `DatetimeIndex` | `kurrajong_prices.csv` |
| `load_price_targets(path=None)` | `pd.DataFrame`, index `date` (`DatetimeIndex`), columns `target_price` (float), `rating` (str) | default path `data/kurrajong_price_targets.csv`; raises `ValueError` if either column is missing |
| `fetch_table(url, match, required_columns, cache_path, live=False, user_agent=USER_AGENT)` | `pd.DataFrame` | `live=False`: `pd.read_csv(cache_path)`. `live=True`: one `requests.get(url, headers={"User-Agent": user_agent}, timeout=30)`, `raise_for_status()`, `pd.read_html(io.StringIO(response.text), match=match)`, first table whose columns contain every name in `required_columns`. On `requests.RequestException`, or `ValueError` (no table matched), prints the fallback message and returns the cache. Never selects a table by position. Never writes the cache (the notebook shows `to_csv` to `output/` as the student's own cache). |
| `load_asx200_constituents(live=False)` | `pd.DataFrame` with columns `Code, Company, Sector, Market Capitalisation (A$), Headquarters` | `fetch_table(ASX200_URL, "Company", ["Code", "Company"], data/asx200_constituents.csv, live)` |
| `rebase(prices, base=100.0)` | same type as `prices` | `prices / prices.iloc[0] * base`. Raises `ValueError("first row has a missing value; align the series first, for example with dropna()")` if the first row contains a missing value. |

The live branch catches `Exception` for yfinance calls only, with the reason FM_intro notebook 9
section 5.4 gives (yfinance raises its own error types, and the handler does something useful).

### 3.2 `ratios.py` (taught in notebook 2)

Pure functions, no pandas needed except in `calculate_trailing_dividends`. The first four names are
the ones the old lecture defined in cells (`calculate_dividend_yield` existed until commit `d58cb43`);
they are kept with the same positional order. Parameter names changed for clarity (`earnings` to
`eps`, `total_assets` to `average_total_assets`, `dividend` to `annual_dividend`), so only positional
calls are backward compatible.

| Function | Returns | Behaviour on bad input |
|---|---|---|
| `calculate_eps(net_income, shares_outstanding)` | float, currency per share, in the currency of `net_income` | `ValueError` if `shares_outstanding <= 0` |
| `calculate_pe_ratio(price, eps)` | float, or `None` when the ratio is not meaningful | `None` if `eps` is `None`, NaN or `<= 0`. `price` and `eps` must be in the same currency (docstring says so; the function cannot check). |
| `calculate_roa(net_income, average_total_assets)` | float (decimal) | `ValueError` if `average_total_assets <= 0` |
| `calculate_dividend_yield(annual_dividend, price)` | float (decimal) | `annual_dividend` is twelve months of dividends per share, not one payment. `ValueError` if `price <= 0`. |
| `describe_pe(price, eps)` | str | `"n/a"` if either input is `None` or NaN (missing), `"n/m"` if `eps <= 0` (not meaningful), otherwise for example `"20.2x"` (one decimal) |
| `usd_to_aud(amount_usd, audusd)` | float | `amount_usd / audusd`, where `audusd` is US dollars per A$1. `ValueError` if `audusd <= 0`. |
| `calculate_trailing_dividends(dividends, as_at, months=12)` | float: sum of payments with `as_at - months < date <= as_at` | `dividends` is a Series with a `DatetimeIndex`; `as_at` a `pd.Timestamp` or ISO string. `ValueError` if the index has a time zone ("remove it with `.tz_localize(None)`"). Returns 0.0 when there are no payments in the window. Uses `pd.DateOffset(months=months)`. |
| `calculate_grossed_up_yield(dividend_yield, franking=1.0, company_tax_rate=0.30)` | float | `dividend_yield * (1 + franking * company_tax_rate / (1 - company_tax_rate))`. `ValueError` if `franking` is outside 0 to 1. |
| `calculate_roe(net_income, equity)` | float, or `None` if `equity <= 0` | |
| `calculate_market_cap(price, shares_outstanding)` | float, in the currency of `price` | |
| `calculate_enterprise_value(market_cap, net_debt)` | float | both in the same currency; `net_debt` may be negative (net cash) |
| `calculate_payout_ratio(dps, eps)` | float, or `None` if `eps <= 0` | not in the module as shipped: it is exercise 1 of notebook 2, and its solution is in the collapsed block only |

### 3.3 `dcf.py` (taught in notebook 3; reused in 4 and 6)

Cash flows are end-of-year amounts for years 1 to n after the valuation date.

| Function | Returns | Behaviour on bad input |
|---|---|---|
| `cost_of_equity(risk_free_rate, beta, equity_risk_premium)` | float | none |
| `wacc(cost_of_equity, pre_tax_cost_of_debt, tax_rate, weight_equity)` | float: `we * ke + (1 - we) * kd * (1 - tax)` | `ValueError` if `weight_equity` is outside 0 to 1 |
| `project_free_cash_flows(revenue, growth_rates, ebit_margin, tax_rate, da_pct, capex_pct, nwc_pct)` | `pd.DataFrame`, index `year` = 1..n, columns `revenue, ebit, tax, nopat, da, capex, change_in_nwc, fcff` | `revenue` is the last reported year's revenue; `growth_rates` a list of n decimals. `change_in_nwc = nwc_pct * (revenue_t - revenue_t-1)`; `fcff = nopat + da - capex - change_in_nwc`. `ValueError` if `growth_rates` is empty. |
| `present_value(cash_flows, rate)` | float: sum of `cf_t / (1 + rate) ** t`, t = 1..n | accepts a list, array or Series; `ValueError` if `rate <= -1` |
| `terminal_value(final_cash_flow, discount_rate, growth)` | float: `final_cash_flow * (1 + growth) / (discount_rate - growth)`, a value at the end of the final forecast year | `ValueError("terminal growth must be below the discount rate")` if `growth >= discount_rate` |
| `dcf_valuation(cash_flows, discount_rate, terminal_growth, net_debt, shares)` | `dict` with keys `pv_cash_flows`, `terminal_value`, `pv_terminal_value`, `enterprise_value`, `equity_value`, `value_per_share`, `terminal_share` (PV of terminal value / enterprise value) | propagates `terminal_value`'s error; `ValueError` if `shares <= 0`. With money in millions and shares in millions, `value_per_share` is in currency units. |
| `sensitivity_table(cash_flows, wacc_values, growth_values, net_debt, shares)` | `pd.DataFrame` of value per share: index = `wacc_values` (name `wacc`), columns = `growth_values` (name `terminal_growth`) | cells where growth >= WACC are NaN (no exception) |
| `target_price(value_per_share, cost_of_equity, expected_dps=0.0)` | float: `value_per_share * (1 + cost_of_equity) - expected_dps` | |
| `implied_total_return(target, price, expected_dps=0.0)` | float: `target / price - 1 + expected_dps / price` | `ValueError` if `price <= 0` |
| `rating_from_return(total_return, buy_above=0.15, sell_below=0.0)` | `"Buy"`, `"Hold"` or `"Sell"` | Buy if `total_return > buy_above`; Sell if `< sell_below`; otherwise Hold. The scale is illustrative and the docstring says every report must define its own. |

### 3.4 `report_tools.py` (taught in notebooks 5 and 6)

| Name | Signature and return | Behaviour |
|---|---|---|
| `DISCLAIMER` | str constant | exact text in section 7.4 |
| `clean_text(text)` | str | replaces curly quotes, en and em dashes, ellipsis and non-breaking space with plain equivalents, then `encode("latin-1", "replace").decode("latin-1")` so nothing can raise in the built-in fonts |
| `format_numbers(df, decimals=1, percent=False)` | DataFrame of str, same shape | `f"{x:,.{decimals}f}"`, or `f"{x:.{decimals}%}"` when `percent=True`; missing values become `""`; non-numeric cells pass through `str()` |
| `class ReportPDF(FPDF)` | `ReportPDF(header_text, footer_text)` | `header()` prints `header_text` in 9-point bold with a rule under it; `footer()` prints `footer_text` in 7-point with `multi_cell` starting 18 mm from the bottom and `Page n of {nb}` right-aligned 8 mm from the bottom. The constructor calls `set_auto_page_break(auto=True, margin=22)`. This is the only class of the week; notebook 5 explains it as a recipe and points to week 3. |
| `add_dataframe_table(pdf, df, index_label="", width=None, col_widths=None, font_size=9)` | `None` | draws `df` with `pdf.table()`: first column is the index (left aligned), other columns right aligned, bold shaded heading row. Starts at the current x position, so it works inside a column. Cells are written with `str()`; format first with `format_numbers`. |
| `save_price_chart(stock, index, targets=None, path="output/price_chart.png", stock_label="Share price", index_label="S&P/ASX 200, rebased to the first share price", currency="A$", title="")` | the path (str) | `stock`, `index`: Series of closes; they are inner-joined on date, and the index is rebased to the stock's first close so the y-axis stays in dollars. `targets`: optional Series of target prices indexed by date, drawn as diamond markers with no line. Uses the `plt.` interface only (week 1 does not teach `fig, ax`). Y label `f"Price ({currency})"`; calls `savefig(path, dpi=150)` then `plt.close()`. `ValueError` if the two series share no dates. |
| `build_report(content, output_path)` | the path (str) | `content` is a dict with exactly the keys listed below; a missing key raises `ValueError` naming every missing key; a missing chart file raises `FileNotFoundError`. Writes a two-page A4 PDF (layout in notebook 6, section 8). |

`content` keys: `company_name`, `code`, `as_at` (str, for example `"30 June 2026"`), `rating`,
`rating_definition`, `share_price`, `target_price`, `implied_total_return` (floats), `thesis` (list of
str), `commentary` (str), `risks` (list of str), `key_data` (one-column DataFrame of str),
`forecast`, `valuation`, `sensitivity`, `sector_table` (DataFrames of str), `chart_path`, `sources`
(list of str), `holdings_statement` (str).

### 3.5 Layout of `data/kurrajong_dcf.xlsx`

Every sheet: `A1` title "Kurrajong Logistics Limited (fictional company): discounted cash flow
valuation"; `A2` the note "Illustrative numbers for teaching. A$ million unless stated. Valuation
date 30 June 2026; cash flows fall on 30 June each year (end-of-year convention)."; row 3 blank; row 4
column headings; data from row 5. So every sheet is read with
`pd.read_excel(path, sheet_name=..., header=3, index_col=0)`.

- **`Inputs`** (columns `Input`, `Value`, `Note`), rows in order: `Revenue FY2026` 800; `EBIT margin`
  0.12; `Tax rate` 0.30; `D&A (% of revenue)` 0.04; `Capex (% of revenue)` 0.05;
  `NWC (% of change in revenue)` 0.10; `Risk-free rate` 0.04; `Equity beta` 1.1;
  `Equity risk premium` 0.06; `Cost of equity` (formula, 0.106); `Pre-tax cost of debt` 0.06;
  `Weight of equity` 0.75; `Weight of debt` (formula, 0.25); `WACC` (formula, 0.09);
  `Terminal growth` 0.025; `Net debt` 300; `Shares outstanding (millions)` 200;
  `Share price (A$)` 3.30.
- **`DCF`** (columns `Item`, `FY2026A`, `FY2027F` ... `FY2031F`), rows: `Revenue growth`, `Revenue`,
  `EBIT`, `Tax on EBIT`, `NOPAT`, `Depreciation and amortisation`, `Capital expenditure`,
  `Change in net working capital`, `Free cash flow to firm`, `Year (t)`, `Discount factor`,
  `PV of FCFF`. The `FY2026A` column is empty for rows that need a prior year.
- **`Valuation`** (columns `Item`, `Value`): `Sum of PV of FCFF`, `Terminal value at FY2031`,
  `PV of terminal value`, `Enterprise value`, `Net debt`, `Equity value`,
  `Shares outstanding (millions)`, `Value per share (A$)`, `Terminal value share of enterprise value`,
  `Share price (A$)`, `Value per share / share price - 1`.
- **`Sensitivity`**: heading cell `WACC \ terminal growth`; columns 0.015, 0.020, 0.025, 0.030,
  0.035; rows 0.080, 0.085, 0.090, 0.095, 0.100; each cell a formula that re-discounts the FCFF row.

### 3.6 Shared numbers (builders must reproduce these; `tools/check_expected_values.py` asserts them)

**Real data, snapshot of 23 December 2026.**

| Quantity | Value |
|---|---|
| `prices_close.csv` rows; rows after `dropna()` | 2,546; 2,543 (first 2016-12-01, last 2026-12-21) |
| Dates with `^AXJO` missing | 2017-09-04, 2019-10-03, 2026-12-22 |
| CBA.AX on 2016-12-01: `Close`, `Adj Close` | 79.53, 52.2917 |
| Last closes on 2026-12-22: BHP.AX, CBA.AX | 57.55, 158.74 |
| Price change, aligned sample (first to last row): BHP, CBA, `^AXJO` | +153.2%, +100.4%, +61.4% |
| Same using `Adj Close`: BHP, CBA, `^AXJO` | +396.2%, +204.8%, +61.4% |
| Rebased to 100, last row (`Close`): BHP, CBA, `^AXJO` | 253.2, 200.4, 161.4 |
| Annualised volatility of daily returns (std x sqrt(252)): BHP, CBA, `^AXJO` | 27.2%, 22.2%, 14.7% |
| Correlation of daily returns with `^AXJO`: BHP, CBA | 0.63, 0.73 |
| `resample("ME").last()` rows | 121 (2016-12-31 to 2026-12-31) |
| CBA best and worst month (month-end to month-end) | February 2026 +16.9%; March 2020 -24.4% |
| Calendar-year price returns of `^AXJO`, 2017 to 2025 | 7.0, -6.9, 18.4, -1.5, 13.0, -5.5, 7.8, 7.5, 6.8 (%) |
| CBA 200-day moving average: first valid date; last value | 2017-09-19; 166.01 |
| CBA 21-day rolling volatility, annualised: maximum; last | 110% on 2020-04-06; 26.4% |
| BHP: `currency`, `financialCurrency` | AUD, USD |
| BHP FY2026 (USD): net income; diluted EPS; total assets; equity; net debt | 9.833bn; 1.932; 121.387bn; 49.42bn; 4.29bn |
| BHP shares outstanding (`info`) | 5,082,953,802 |
| AUDUSD: FY2026 average (2025-07-01 to 2026-06-30); 30 June 2026; 22 December 2026 | 0.6787; 0.68824; 0.64937 |
| BHP P/E mixing currencies (wrong) | 57.55 / 1.932 = 29.79 |
| BHP diluted EPS in AUD at the FY average rate; P/E | 2.847; 20.2 |
| Yahoo's own figures for BHP: `trailingEps`, `trailingPE` (at 57.81), `forwardEps` | 2.85; 20.28; 3.58 |
| BHP forward P/E at 57.55 | 16.1 |
| CBA FY2026 (AUD): net income; diluted EPS; simple EPS (net income / shares) | 10.866bn; 6.49; 6.4995 |
| CBA P/E on diluted EPS; forward P/E (`forwardEps` 6.734) | 24.5; 23.6 |
| Trailing twelve-month dividends as at 2026-12-22: CBA; BHP | 2.35 + 2.70 = 5.05; 1.038469 + 1.379887 = 2.4184 |
| Trailing dividend yield: CBA; BHP | 3.18%; 4.20% |
| "Last payment / price" (the old lecture's method): CBA; BHP | 1.70%; 2.40% |
| ROA on average assets: BHP; CBA | 8.5%; 0.77% |
| ROE on year-end equity: BHP; CBA | 19.9%; 13.8% |
| BHP market capitalisation at 57.55 | A$292.5bn |
| Grossed-up yield of a fully franked 4% yield at a 30% company tax rate | 5.714% |

**Fictional company: Kurrajong Logistics Limited, code KJL, A$ million, year end 30 June.**

| Quantity | Value |
|---|---|
| Revenue FY2026A, FY2027F to FY2031F | 800.0; 864.0, 924.48, 979.949, 1,028.946, 1,070.104 |
| EBIT FY2027F to FY2031F | 103.680, 110.938, 117.594, 123.474, 128.412 |
| NOPAT | 72.576, 77.656, 82.316, 86.431, 89.889 |
| D&A | 34.560, 36.979, 39.198, 41.158, 42.804 |
| Capex | 43.200, 46.224, 48.997, 51.447, 53.505 |
| Change in NWC | 6.400, 6.048, 5.547, 4.900, 4.116 |
| FCFF | 57.536, 62.364, 66.969, 71.242, 75.072 |
| Cost of equity; after-tax cost of debt; WACC | 10.6%; 4.2%; 9.0% |
| Discount factors | 0.917431, 0.841680, 0.772183, 0.708425, 0.649931 |
| PV of FCFF by year; sum | 52.785, 52.490, 51.713, 50.470, 48.792; 256.249 |
| Terminal value at FY2031; its PV; share of enterprise value | 1,183.826; 769.406; 75.0% |
| Enterprise value; equity value; value per share | 1,025.655; 725.655; A$3.6283 |
| Share price; value / price - 1 | A$3.30; +9.9% |
| Sensitivity, row WACC 8.0% (g = 1.5, 2.0, 2.5, 3.0, 3.5%) | 3.81, 4.16, 4.58, 5.08, 5.69 |
| row 8.5% | 3.42, 3.72, 4.06, 4.47, 4.97 |
| row 9.0% | 3.08, 3.34, 3.63, 3.97, 4.37 |
| row 9.5% | 2.79, 3.01, 3.26, 3.54, 3.88 |
| row 10.0% | 2.53, 2.72, 2.93, 3.18, 3.46 |
| Terminal growth implied by the A$3.30 price at WACC 9.0% | 1.93% |
| Terminal value if g = 3.5% | 1,412.72 (+19% on the base case) |
| Net income FY2026A; FY2027F (EBIT less 18.0 interest, taxed at 30%) | 54.6; 59.976 |
| EPS FY2026A; FY2027F | A$0.273; A$0.2999 |
| Trailing P/E; forward P/E | 12.1x; 11.0x |
| Dividends in the last twelve months; trailing yield | 0.08 + 0.07 = 0.15; 4.55% |
| Expected dividends per share, next twelve months | 0.16 |
| ROA (average assets 1,200); ROE (equity 620) | 4.55%; 8.81% |
| Market capitalisation; enterprise value on market value; EV / EBIT FY2026 | 660; 960; 10.0x |
| 12-month target: 3.6283 x 1.106 - 0.16 | A$3.85 |
| Implied price return; expected dividend yield; total | 16.7%; 4.8%; 21.5% |
| Rating on the illustrative scale (Buy above 15%, Sell below 0%) | Buy |
| `kurrajong_prices.csv`: first close (2023-07-03); last (2026-06-30); price change | 1.792; 3.300; +84.2% |
| `^AXJO` over the same dates; index rebased to the stock's first close, last value | +21.2%; 2.171 |
| Kurrajong 52-week closing range to 30 June 2026 | 2.559 to 3.413 |

### 3.7 Text of `data/kurrajong_commentary.txt`

```text
Kurrajong Logistics Limited (fictional company). Commentary as at 30 June 2026.
Illustrative text written for teaching. Not about any real company.

Investment view: Buy, with a 12-month price target of A$3.85.

Thesis. Customer contracts covering about two thirds of FY2026 revenue were renewed during the year, which supports our forecast of 8% revenue growth in FY2027, slowing to 4% by FY2031. We assume the EBIT margin holds at 12%, with savings from warehouse automation offset by higher wages. Capital expenditure of 5% of revenue funds two new distribution centres without new equity.

Valuation. Our discounted cash flow model values the shares at A$3.63 today, using a 9.0% WACC and 2.5% terminal growth. Terminal value is 75% of enterprise value, so the result is sensitive to both inputs: the sensitivity table spans A$2.53 to A$5.69 per share.

Key risks. Loss of a major customer, fuel and wage costs rising faster than contract prices, and higher interest rates lifting the discount rate.
```

Each paragraph is one line (no hard breaks mid-sentence), plain ASCII.

---

## 4. Per-notebook specification

Common to all six: title `# N. Title`; one motivating paragraph; "By the end of this notebook you
will be able to"; "Before you start" with pointers; one imports cell at the top that also runs
`os.makedirs("output", exist_ok=True)` and sets `LIVE = False`; numbered sections in small steps with
"What happened" notes; "Predict the output" prompts as specified; "Your turn" with five exercises,
each followed by an empty code cell and a collapsed `<details><summary>Solution</summary>` block
whose code has been executed by the builder; "Recap" and "Next". Runs top to bottom from a fresh
kernel with no network; outputs committed; deliberate errors labelled "Deliberate error". Every live
call sits in a cell that begins `if LIVE:` and is preceded by a sentence saying it is optional and
may be rate-limited. No `input()`, no `try/except Exception` in notebook cells, no `fig, ax`
(week 1 teaches only the `plt.` interface), no `lambda`, no classes except the one recipe in
notebook 5. Worked examples use only BHP.AX, CBA.AX, `^AXJO`, `AUDUSD=X` and the fictional company.
Charts of the fictional company carry "fictional company, illustrative data" in the title or a note.

Things week 1 does not teach and this week therefore teaches at first use: `assert` (notebook 1),
`raise` (notebook 2), `json.load` (notebook 2), `pd.to_datetime` (notebook 2), `pd.DateOffset`
(notebook 2), `resample` and `rolling` (notebook 1), `.asof` (notebook 4 exercise hint),
`io.StringIO` (notebook 4), marker-only plotting (`linestyle=""`, notebook 4).

### 4.1 `1_prices_and_returns.ipynb` (100 minutes)

**Objectives.** Load and select from a date-indexed price table; explain `Close` and `Adj Close` and
what yfinance returns by default; compute returns and cumulative returns; align two series and
rebase them to 100 to chart a stock against the S&P/ASX 200; change frequency with `resample`; use a
rolling window; write a check with `assert`.

**Before you start.** FM_intro notebook 8 (DataFrames, `loc`, `pct_change`, rebasing, `savefig`),
notebook 9 section 5 (yfinance, two-level columns, the fallback pattern), notebook 6 section 11
(importing your own module).

| # | Section | Worked example |
|---|---|---|
| 1 | The data for this week | Why a snapshot (reproducible, runs offline, Yahoo rate limits). `prices = pd.read_csv("data/prices_close.csv", index_col="Date", parse_dates=True)`; shape (2546, 3); `head()`; the index is a `DatetimeIndex`. Name the three series; `^AXJO` is Yahoo's symbol for the S&P/ASX 200 and the caret marks an index. Point to `data/README.md`. |
| 2 | Selecting by date | `prices.loc["2024"]`, `prices.loc["2026-06"]` (21 rows), `prices.loc["2026-06-01":"2026-06-30", "CBA.AX"]`, `prices.index[-1]`, `prices["CBA.AX"].idxmax()` (2025-06-25, 191.40). Recall that label slices include both ends. **Predict 1:** how many rows does `prices.loc["2020-03-23":"2020-03-27"]` return? (5: Monday to Friday, no holiday.) |
| 3 | Missing values and alignment; `assert` | `prices.isna().sum()` shows 3 for `^AXJO`; display the three rows; the last one is today's partly formed row. `aligned = prices.dropna()` (2,543 rows). Say why this notebook drops rather than fills (a comparison should use days on which both traded; FM_intro's `ffill` suits a single series). Teach `assert condition, "message"` in three short cells: a passing check (`assert aligned.isna().sum().sum() == 0`), `assert len(aligned) == 2543`, and one labelled deliberate error (`assert len(aligned) == 2546, "expected every row to survive"`). State the rule for the course: every model gets at least one check against a value you already know. |
| 4 | Two kinds of closing price | Load `prices_adj_close.csv` as `adjusted`. CBA on 2016-12-01: 79.53 against 52.2917; equal on the last day. Explain: `Adj Close` rescales past prices so that percentage changes include dividends; `Close` is adjusted for share splits only. Ten-year change: CBA +100.4% (close) and +204.8% (adjusted); BHP +153.2% and +396.2%; the index +61.4% both ways because a price index pays no dividends. Then "what yfinance returns by default": a markdown code block and an `if LIVE:` cell showing that `yf.download("CBA.AX", ...)` with no other arguments returns a column called `Close` that holds the adjusted price (`auto_adjust=True`), and that `auto_adjust=False` returns both columns. Table "which series for which job": price chart with price targets, or comparison with a price index: `Close`, labelled "price return"; performance including dividends: `Adj Close`, labelled "total return", compared only with a total-return (accumulation) index. Caution box: data vendors also adjust `Close` for some capital events, so check anything that matters against the company's or the exchange's record. Finish with `from market_data import load_prices` (read the file first; one sentence on the `DATA_DIR` line) and `assert load_prices().equals(prices)`. |
| 5 | Returns | `returns = aligned.pct_change().dropna()`. Cumulative return two ways: `aligned.iloc[-1] / aligned.iloc[0] - 1` and `(1 + returns).prod() - 1`; `assert np.allclose(...)`. **Predict 2:** `(1 + pd.Series([-0.5, 0.5])).prod() - 1` (-0.25, not 0: returns compound, they do not add). Recap of annualised volatility with a pointer to FM_intro notebook 8: 27.2%, 22.2%, 14.7%; correlations with the index 0.63 and 0.73. |
| 6 | Rebasing and relative performance | `rebased = aligned / aligned.iloc[0] * 100`; line chart of the three series titled "Price return, rebased to 100 on 1 December 2016", y label "Rebased price (1 Dec 2016 = 100)", saved to `output/relative_performance.png`. Last values 253.2, 200.4, 161.4. Relative performance as a ratio: `rebased["CBA.AX"] / rebased["^AXJO"] * 100`, with the sentence "relative return is the ratio minus one, not the difference between the two lines". Then the unfair version: CBA `Adj Close` rebased ends at 304.8 against the price index at 161.4; say why this flatters every dividend payer. Then `from market_data import rebase` and `assert rebase(aligned).iloc[0].eq(100).all()`. |
| 7 | Changing frequency with `resample` | `monthly = aligned.resample("ME").last()` (121 rows; labels are calendar month ends even when the last trading day is earlier; `"ME"` and `"YE"` replace the older `"M"` and `"Y"`). `monthly_returns = monthly.pct_change().dropna()`; CBA's best and worst months. `aligned.resample("YE").last().pct_change()` as a table of calendar-year price returns in per cent. Check: `assert np.allclose((1 + monthly_returns).prod() - 1, monthly.iloc[-1] / monthly.iloc[0] - 1)`. |
| 8 | A first rolling window | `ma_200 = aligned["CBA.AX"].rolling(200).mean()`; the first 199 values are missing; first valid date 2017-09-19; chart of price and moving average; last value 166.01. Rolling 21-day volatility of CBA returns, annualised: peak 110% on 2020-04-06, last 26.4%. State that a rolling window at date t uses only rows up to t. One sentence: week 4 turns such windows into trading rules; here they only describe. **Predict 3:** the five values of `pd.Series([1, 2, 3, 4, 5]).rolling(3).mean()` (NaN, NaN, 2, 3, 4). |

**Your turn.**
1. BHP's close on the last trading day of FY2026 and the number of trading days in FY2026 (1 July 2025 to 30 June 2026). Tests date slicing.
2. BHP's five-year price return and total return to the last aligned date, and the difference between them. Tests `Close` against `Adj Close`.
3. Rebase CBA and `^AXJO` to 100 at the first trading day of FY2026, chart FY2026, label it as price return, save to `output/`. Tests alignment, rebasing, `savefig`.
4. Calendar-year returns of `^AXJO`; name the worst year (2018, -6.9%); assert that compounding the yearly returns reproduces the return from the end of 2016. Tests `resample` and `assert`.
5. (Harder) 50-day and 200-day moving averages of BHP; on what fraction of days where both exist was the 50-day above the 200-day? Tests `rolling`, boolean arithmetic, handling the missing start.

**Sanity checks (asserts).** No missing values after alignment; row count 2,543; loader equals the CSV; two cumulative-return methods agree; rebased first row is 100; compounded monthly returns equal the month-end price ratio.

**Threads.** Checking a model: `assert` is introduced here and used in every later notebook. Numerical solving: none. AI: none (the week's section is in notebook 3).

**Recap and next.** Next: notebook 2 uses the as-at price from this table to compute ratios.

### 4.2 `2_statements_and_ratios.ipynb` (100 minutes)

**Objectives.** Read a financial-statement table and find a line item; say what each `info` field
means; compute EPS, trailing and forward P/E, trailing dividend yield, ROA, ROE, market
capitalisation and enterprise value in one currency; handle a ratio that is not meaningful; move the
functions into a module with docstrings and input checks.

**Before you start.** Notebook 1; FM_intro notebook 6 (functions, docstrings, section 11 modules and
`importlib.reload`), notebook 5 (dictionaries, `.get()`), notebook 9 section 5.5 (`Ticker.info`).

| # | Section | Worked example |
|---|---|---|
| 1 | Where fundamentals come from | yfinance is an unofficial wrapper around Yahoo's website, not an API Yahoo supports; `.info` is the call most often refused; field meanings have changed between versions. So this notebook reads the snapshot retrieved on 23 December 2026 and shows each live call in an `if LIVE:` cell. Rule: check any figure that matters against the company's own results announcement. |
| 2 | Reading an income statement | `income = pd.read_csv("data/BHP_AX_income.csv", index_col="item")`; shape (53, 5); rows are line items, columns are financial year ends, newest first; `income.columns = pd.to_datetime(income.columns)`; `list(income.index)[:15]`; `income.loc["Net Income"]`; `.iloc[0]` is FY2026: 9,833,000,000. Note the mostly empty oldest column. Then `load_statement("BHP.AX", "balance")` and `load_statement("CBA.AX", "income")`: a bank has no `Total Revenue` value, so never assume a row exists. Australian financial years mostly end on 30 June. |
| 3 | Company information is a dictionary | `json.load` in three lines, then `info = load_company_info("BHP.AX")`. A table of the fields kept, with meaning and trap: `currency` AUD (trading), `financialCurrency` USD (reporting); `dividendYield` 4.2 is a percentage number while `trailingAnnualDividendYield` 0.0299 is a fraction; `lastDividendValue` is one payment; `trailingEps` is in the trading currency, unlike the statements; `targetMeanPrice` is the analysts' consensus, not your target; `recommendationMean` runs from 1 (strong buy) to 5 (strong sell). |
| 4 | EPS and P/E for a company that reports in AUD | Write `calculate_eps` and `calculate_pe_ratio` with docstrings. CBA: 10.866bn / 1,671,830,607 = 6.4995, against the statement's `Diluted EPS` 6.49 (weighted average diluted shares; use the statement row when it exists). Price is the last close in notebook 1's table, 158.74 on 22 December 2026; P/E 24.5, labelled "P/E, last financial year, diluted EPS". Check: `assert abs(simple_eps / 6.49 - 1) < 0.01`. |
| 5 | Currency: the BHP trap | Naive P/E 57.55 / 1.932 = 29.79: an AUD price over a USD EPS. **Predict 1:** AUDUSD is 0.68; is US$1.93 more or less than A$1.93? (More: about A$2.84.) `usd_to_aud`; which rate: income-statement items at the average rate over the financial year (0.6787 from `load_fx().loc["2025-07-01":"2026-06-30"].mean()`), balance-sheet items at the balance-date rate (0.68824). EPS A$2.847, P/E 20.2. Reconcile with an independent source: Yahoo's `trailingEps` 2.85 and `trailingPE` 20.28 (computed by Yahoo at 57.81). `assert 19 < pe < 22`; `assert np.isclose(usd_to_aud(0.68, 0.68), 1.0)`. Rule box: read `currency` and `financialCurrency` first; label every figure with its currency and date. Market capitalisation (price x shares, A$292.5bn) is in AUD while net debt (US$4.29bn) is not: convert before adding. BHP is one of several large ASX companies that report in US dollars (CSL and ResMed are others). |
| 6 | Trailing and forward P/E; "not meaningful" | Trailing: price over the last twelve months' EPS (here the last financial year, stated as an approximation). Forward: price over forecast EPS (analysts' consensus `forwardEps`): BHP 16.1, CBA 23.6. Always say which. Introduce `raise ValueError(...)` in one cell (how a function refuses bad input), used in `calculate_dividend_yield`. A P/E on zero or negative earnings is not meaningful: `calculate_pe_ratio` returns `None`, `describe_pe` gives `"n/m"`, and `"n/a"` when an input is missing. **Predict 2:** what does `calculate_pe_ratio(40.0, -2.0)` return? (`None`, not -20.) |
| 7 | Dividend yield over twelve months | `dividends = load_dividends("CBA.AX")`; `tail(4)`. Wrong: last payment over price, 2.70 / 158.74 = 1.70%. Right: `calculate_trailing_dividends(dividends, as_at)` with `pd.DateOffset(months=12)` explained in one line: 2.35 + 2.70 = 5.05, yield 3.18%. BHP: 2.4184, 4.20%. Note that the live `Ticker.dividends` index carries a time zone, which the loader removes. Franking in one paragraph and one function: a fully franked 4% yield grosses up to 5.71% at a 30% company tax rate; Yahoo does not report franking, so it comes from the company's dividend announcement. |
| 8 | ROA and ROE | ROA on average total assets: BHP 8.5% (both sides in USD, so no conversion is needed for a ratio inside one currency); CBA 0.77%, which shows why ROA says little for a bank; ROE on year-end equity: 19.9% and 13.8%. Name the definition used, because Yahoo's `returnOnAssets` uses another. |
| 9 | From cells to `ratios.py` | Open the module, compare with the cells, import it, recall `importlib.reload`. Build one labelled table for BHP and CBA (as-at date, price and currency, EPS and its currency, trailing and forward P/E via `describe_pe`, trailing yield, ROE) using `info.get(...)` so a missing field prints `"n/a"`. Contrast with the pattern to avoid: one `try` around everything followed by a print of variables that may be stale. |

**Your turn.**
1. Write `calculate_payout_ratio(dps, eps)` with a docstring and a guard; CBA 5.05 / 6.49 = 77.8%. Tests writing a ratio function.
2. CBA trailing and forward P/E, and both again if the price fell 10%; one sentence on what a forward P/E below the trailing P/E implies. Tests definitions.
3. BHP book value per share in AUD (equity US$49.42bn, shares from the balance sheet row `Ordinary Shares Number`, balance-date rate) and price to book. Tests choosing the rate for a balance-sheet item.
4. Trailing dividend yield of BHP and CBA as at 30 June 2025, using that day's close. Tests the date window and the `as_at` argument.
5. (Harder) BHP EV / EBIT in AUD: market capitalisation plus net debt converted at the balance-date rate, over EBIT (US$24.522bn) converted at the average rate; about 8.3x; state one simplification made. Tests consistent currency across three inputs.

**Sanity checks.** Simple EPS within 1% of the statement's diluted EPS; `usd_to_aud` identity; converted BHP P/E inside 19 to 22 and within 2% of Yahoo's after allowing for the price difference; CBA trailing dividends equal 5.05; grossed-up 4% equals 0.05714 to 4 dp; `calculate_pe_ratio(40.0, -2.0) is None`.

**Threads.** Checking a model: reconcile your own figure with an independent source and explain the gap. Others: none.

### 4.3 `3_dcf_valuation.ipynb` (110 minutes)

**Objectives.** Explain what a DCF values and name its inputs; forecast free cash flow to the firm;
build a WACC; discount, add a terminal value with growth below the discount rate, and bridge from
enterprise value to value per share; build and read a WACC-by-growth sensitivity table; turn a value
today into a 12-month price target and a rating; check each step against a known value; specify and
check the same task for an AI assistant.

**Before you start.** FM_intro notebook 6 section 4 (present value of a bond's coupons: the same
discounting idea), notebook 8 section 3 (NumPy arrays). Week 3 treats discounting properly; this
notebook uses annual end-of-year discounting only.

| # | Section | Worked example |
|---|---|---|
| 1 | What a DCF is, and what it is not | Value = present value of the cash the business is expected to produce. Enterprise value against equity value. Why a fictional company (Kurrajong Logistics Limited, code KJL): the aim is the structure, with numbers that are labelled illustrative. The standard to aim for is an internally consistent valuation with clearly stated assumptions, not an "accurate" one. One paragraph: this FCFF and WACC structure is not how banks, insurers, property trusts or miners are usually valued. |
| 2 | Inputs in one place | An `inputs` dictionary holding the typed inputs of section 3.5 under these keys ( `revenue`, `growth_rates`, `ebit_margin`, `tax_rate`, `da_pct`, `capex_pct`, `nwc_pct`, `risk_free_rate`, `beta`, `equity_risk_premium`, `pre_tax_cost_of_debt`, `weight_equity`, `terminal_growth`, `net_debt`, `shares`, `share_price`), each with a unit comment. State the valuation date (30 June 2026) and the timing convention (cash flows at each 30 June). |
| 3 | Forecasting free cash flow | Build the forecast as NumPy arrays one line at a time: revenue, EBIT, tax, NOPAT, D&A, capex, change in working capital, FCFF = NOPAT + D&A - capex - change in NWC; show as a DataFrame; first-year FCFF 57.536. Then `project_free_cash_flows`. |
| 4 | The discount rate | Cost of equity 0.04 + 1.1 x 0.06 = 10.6%; after-tax cost of debt 0.06 x 0.70 = 4.2%; WACC 0.75 x 10.6% + 0.25 x 4.2% = 9.0%. All inputs illustrative. `assert np.isclose(wacc(0.106, 0.06, 0.30, 0.75), 0.09)`. |
| 5 | Discounting the forecast | Discount factors `1 / (1 + wacc) ** t`; PVs; sum 256.249. Known value: `assert np.isclose(present_value([110], 0.10), 100)`. |
| 6 | Terminal value | Gordon growth: 75.072 x 1.025 / (0.09 - 0.025) = 1,183.83 at the end of FY2031; PV 769.41; 75% of enterprise value. Growth must be below the discount rate and should not exceed long-run growth of the economy: a labelled deliberate error cell calls `terminal_value(75.07, 0.09, 0.10)`. Known value: `assert np.isclose(terminal_value(100, 0.10, 0.0), 1000)` (a level perpetuity). **Predict 1:** if terminal growth rises from 2.5% to 3.5%, does the terminal value rise by about 1%, about 5% or about 20%? (19%.) |
| 7 | From enterprise value to value per share | 1,025.66 less net debt 300 = 725.66, over 200 million shares = A$3.63; price A$3.30. `dcf_valuation` returns the dictionary. Known value for the whole function: a level 100 for ever at 10% is worth 1,000: `assert np.isclose(dcf_valuation([100] * 5, 0.10, 0.0, 0, 1)["enterprise_value"], 1000)`. |
| 8 | Sensitivity table | Two nested `for` loops fill a DataFrame (WACC down, growth across); display rounded to 2 dp; then `sensitivity_table`. Asserts: base-case cell equals `value_per_share`; value falls as WACC rises (`(table.diff().dropna() < 0).all().all()`). Reading: A$2.53 to A$5.69, so a valuation is a range. **Predict 2:** which moves value per share more, WACC up half a point or growth down half a point? (WACC: 3.26 against 3.34.) Reverse question: what growth does the A$3.30 price imply at 9% WACC? Between the 1.5% and 2.0% columns; a loop over `np.linspace(0.01, 0.03, 201)` finds 1.93%. One sentence: week 3 introduces `scipy.optimize.brentq`, which solves this kind of equation in one call. |
| 9 | Using AI well | The week's section, fixed format (below). |
| 10 | From value today to a price target | A sell-side target is usually a price twelve months ahead. One common approach: value per share grown at the cost of equity less dividends expected over the year: 3.6283 x 1.106 - 0.16 = A$3.85. Implied price return 16.7%, plus expected dividend yield 4.8%, total 21.5%. Rating scales differ between firms and every report must define its own; this notebook uses Buy above 15%, Sell below 0%, Hold between. `target_price`, `implied_total_return`, `rating_from_return`. |
| 11 | The module | `import dcf` and reproduce sections 3 to 10 in about eight lines; `assert` the value per share to 1e-9. |

**"Using AI well" section (the only one this week).**
- *The task:* write `sensitivity_table(cash_flows, wacc_values, growth_values, net_debt, shares)`.
- *How to specify it:* give the assistant the inputs with units (cash flows in A$ million at the end
  of years 1 to n; rates as decimals; shares in millions), the output (a DataFrame, WACC as index,
  growth as columns, value per share in A$), the method in one line (present value of the cash flows
  plus a Gordon terminal value on the last one, discounted n years, less net debt, over shares), the
  edge case (growth at or above WACC gives NaN, not an error), and the names to use. Show a
  six-line example prompt as a quoted block.
- *A known value to check against:* the base-case cell (9.0%, 2.5%) must be 3.6283; the corners
  (8.0%, 1.5%) 3.8060 and (10.0%, 3.5%) 3.4583; and a level 100 for ever at 10% with no debt and one
  share must be 1,000. Write these as `assert` lines before running the assistant's code.
- *When it fails:* do not paste the error back and hope. Find the smallest input that fails; compare
  intermediate numbers (terminal value 1,183.83, its PV 769.41) with this notebook; ask the assistant
  to state the formula and timing it used (the usual faults are discounting the terminal value one
  year too many or too few, treating rates as percentages, and using mid-year timing unasked); fix or
  rewrite; record what happened in your AI disclosure.
- Close with the policy paragraph (section 7.3) in one sentence and a pointer to the README.

**Your turn.**
1. Rerun the valuation with an EBIT margin of 13%. Tests using the functions end to end.
2. Add a lease liability of A$60 million to the bridge; value per share becomes A$3.33. Tests the enterprise-to-equity bridge.
3. Mid-year convention: discount each cash flow at t - 0.5 and the terminal value at 4.5 years; enterprise value becomes 1,070.82, which is the base case times 1.09 ** 0.5. Assert that. Tests timing.
4. A one-way table of value per share for EBIT margins from 10% to 14% in steps of 1 point. Tests building a table alone.
5. (Harder) Show that the Gordon terminal value equals the present value at FY2031 of 200 further years of cash flows growing at 2.5%, to within 0.01%. Tests what the formula stands for.

**Sanity checks.** As listed in sections 4 to 8 and 11, plus `assert inputs["terminal_growth"] < wacc_value`.

**Threads.** Checking a model: known-value asserts at each step. Numerical solving: the reverse question, by grid, with the pointer to week 3 (no SciPy this week). AI: section 9.

### 4.4 `4_excel_csv_and_web_tables.ipynb` (90 minutes)

**Objectives.** Read labelled blocks from an Excel workbook; explain why pandas sees cached values
and not formulas; show that the Python DCF reproduces the workbook; write DataFrames to Excel; read a
dated CSV; obtain a table from a permitted web source politely, with a cached fallback.

**Before you start.** Notebook 3; FM_intro notebook 7 (files, `with`), notebook 9 sections 2 and 3
(`requests`, status codes, `try` and `except` by error type).

| # | Section | Worked example |
|---|---|---|
| 1 | Excel and pandas | Analysts' models live in Excel; pandas reads `.xlsx` through `openpyxl` (in `requirements.txt`). `pd.ExcelFile("data/kurrajong_dcf.xlsx").sheet_names` gives four sheets. |
| 2 | Reading by label | `inputs_sheet = pd.read_excel(path, sheet_name="Inputs", header=3, index_col=0)`; explain `header=3` (the fourth row holds the headings; rows 1 and 2 are a title and a units note) and `index_col=0`. `inputs_sheet.loc["WACC", "Value"]` is 0.09. The `DCF` sheet: `dcf_sheet.loc["Free cash flow to firm"]`, empty for `FY2026A`. The `Valuation` sheet: value per share 3.6283. Rule: select by label, never by counting rows; a model's layout changes. |
| 3 | Cached values, not formulas | `openpyxl.load_workbook(path)["Valuation"]["B6"].value` is the formula text; with `data_only=True` it is the cached 1,183.83. pandas always reads the cached value, the number Excel last calculated and saved. Trap 1: create a three-cell workbook with openpyxl (`A3 = "=A1+A2"`), save to `output/`, read with pandas: the formula cell comes back empty because nothing has calculated it. **Predict 1:** we load the Kurrajong workbook with openpyxl, type 0.10 into the WACC cell and save a copy to `output/`; what does pandas read for value per share in the copy? (Missing: openpyxl does not calculate, so the copy has no cached values until Excel opens and saves it.) Trap 2, in prose: volatile functions such as `RAND()` change the cached value at every recalculation. |
| 4 | Python reproduces the workbook | Build an `inputs` dictionary from the `Inputs` sheet by label; run `dcf.project_free_cash_flows` and `dcf.dcf_valuation`; compare line by line: `assert np.allclose(forecast["fcff"], dcf_sheet.loc["Free cash flow to firm"].iloc[1:].astype(float))`, value per share to 1e-9, and `dcf.sensitivity_table(...)` against the `Sensitivity` sheet. Say what this does and does not prove: Python recomputed the discount factors from the rate, so the agreement tests the arithmetic of both; multiplying Excel's cash flows by Excel's own discount factors would test nothing; and neither tests the assumptions. |
| 5 | Writing to Excel | `table.to_excel("output/kjl_sensitivity.xlsx", sheet_name="Sensitivity")`; several sheets with `with pd.ExcelWriter("output/kjl_valuation.xlsx") as writer:`; read back and `assert np.allclose`. Six optional lines of openpyxl to set a column width and a number format. What you wrote holds values, not formulas. |
| 6 | A CSV with dates: price targets | `targets = pd.read_csv("data/kurrajong_price_targets.csv", parse_dates=["date"], index_col="date")`; `dtypes`. What a price-target history is and that this one is invented and labelled illustrative. Plot `load_fictional_prices()` with the targets as diamonds (`plt.plot(targets.index, targets["target_price"], linestyle="", marker="D")`), currency on the axis, "fictional company, illustrative data" in the title; save to `output/`. Targets and prices must be on the same basis: dollars, unadjusted close. |
| 7 | A table from the web, politely | Rules as a short list: use an API or a file download when one exists; read the site's terms and `robots.txt`; send a `User-Agent` that says who you are; ask once and keep a copy; cite the source and the date in your report; pick the table by its content, never by its position on the page. Show (in an `if LIVE:` cell) that `pd.read_html(ASX200_URL)` is refused with HTTP 403 because pandas does not identify itself. Then the function, built in cells and afterwards imported as `market_data.fetch_table`: `requests.get(..., headers={"User-Agent": ...}, timeout=30)`, `raise_for_status()`, `pd.read_html(io.StringIO(response.text), match="Company")`, choose the table whose columns include `Code` and `Company`; `except requests.RequestException` falls back to the committed copy. Default path: `constituents = load_asx200_constituents()` (200 rows). Add `constituents["ticker"] = constituents["Code"] + ".AX"`; count companies by `Sector` with `groupby`. Caveats: Wikipedia is not the index provider and can be out of date; the market-capitalisation column is whatever the page showed on the retrieval date; the committed copy was retrieved on 23 December 2026 and Wikipedia text is licensed CC BY-SA, so a report that uses it names the source. |

**Your turn.**
1. Build a `{label: value}` dictionary from the `Inputs` sheet; recompute the cost of equity from its three inputs and assert it equals the sheet's 0.106. Tests reading by label.
2. From the `DCF` sheet compute EBIT / revenue for each forecast year and assert every value is 0.12. Tests row selection and alignment.
3. Write notebook 1's month-end prices and monthly returns to one workbook with two sheets in `output/`; read both back and assert the shapes. Tests `ExcelWriter`.
4. For each price target find Kurrajong's close on the target date (hint: `prices.asof(date)`), compute target / price - 1, and say which target implied the largest gain. Tests dated CSV against a price series.
5. (Harder) From the constituents table: total market capitalisation by sector, largest first, and BHP's share of the Materials total; add one sentence on why these figures are only indicative. Tests `groupby` on a web table and judgement about the source.

**Sanity checks.** Sheet names; WACC cell 0.09; Python against workbook (FCFF, value per share, sensitivity grid); Excel round trip; constituents table has 200 rows and the two required columns.

**Threads.** Checking a model: two independent implementations must agree, and what agreement does not show. Others: none.

### 4.5 `5_fpdf2_layout_guide.ipynb` (45 minutes)

The one new guide (D1). It starts by saying that the basics (creating a document, `cell`,
`multi_cell`, fonts, images, a cell-grid table, the cursor model) are in FM_intro's
`1_fpdf_quick_guide.ipynb` and `2_fpdf_mechanics.ipynb`, with links to
`https://github.com/howesrichard/FM_intro/tree/main/git_via_terminal/exercise_equity_research_with_git`,
and that those notebooks run in the FM_intro Codespace, not this one.

**Objectives.** Put a header and a footer with page numbers on every page; draw a table straight
from a DataFrame; lay out two columns; make any text safe for the built-in fonts.

| # | Section | Worked example |
|---|---|---|
| 1 | Ten-line recap | One cell that writes `output/guide_recap.pdf` using only week 1 calls in fpdf2 style (`Helvetica`, `text=`, `new_x=XPos.LMARGIN, new_y=YPos.NEXT`). Reminder: the package is `fpdf2`, imported as `fpdf`; never `pip install fpdf`. |
| 2 | Header and footer on every page | fpdf2 calls two functions named `header` and `footer` at the top and bottom of each page, and the way to supply them is the block `class ReportPDF(FPDF):`. Explain in three sentences: this defines "an FPDF with two extra functions"; inside them `self` is the PDF; week 3 teaches classes properly, and for now this is a recipe to copy. Show the class from section 3.4; `self.set_y(-18)` measures from the bottom; `{nb}` becomes the page count; the page-break margin (22 mm) must be larger than the footer. Demo: 60 short lines giving three pages; `assert pdf.page_no() == 3`. **Predict 1:** what happens if the page-break margin is set to 5 mm? (Body text runs over the footer.) |
| 3 | A table from a DataFrame | Numbers become strings first: `format_numbers(df, decimals=1)`. Then `with pdf.table(...) as table:` and one `row.cell(...)` per value, wrapped as `add_dataframe_table`. Examples: Kurrajong's forecast (rows Revenue, EBIT, NOPAT, Free cash flow to firm; columns FY2027F to FY2031F, read from the workbook) and the sensitivity table with percentages as headings. Alignment (labels left, numbers right), the shaded heading row, `col_widths`, and that a long table continues on the next page with its heading repeated. |
| 4 | Two columns | Record `y_top = pdf.get_y()`; left column `pdf.set_xy(pdf.l_margin, y_top)` then `multi_cell(col_width, 5, text=...)`; right column `pdf.set_xy(pdf.l_margin + col_width + gutter, y_top)` then a table with `width=col_width`; continue below both with `pdf.set_y(max(y_left, y_right) + 4)`. `col_width = (pdf.epw - gutter) / 2`, gutter 6 mm. A filled rating box with `set_fill_color` and `cell(..., fill=True)`. |
| 5 | Characters the built-in fonts cannot print | A labelled deliberate error: a sentence with curly quotes and a long dash raises `FPDFUnicodeEncodingException`. Fix with `clean_text`. Mention `add_font` with a TrueType file as the alternative, without using it. |
| 6 | `report_tools.py` | The finished versions; import and rebuild the section 4 page in a few lines. |

**Your turn.** (1) Add the date, right aligned, to the header. (2) Draw the `Valuation` sheet as a two-column table with right-aligned values to 1 dp. (3) A three-column strip of key figures (price, target, rating). (4) Take the footer text from a variable and confirm it appears on every page of a three-page file by opening it. (5) (Harder) Shade the base-case cell of the sensitivity table (`row.cell(text, style=FontFace(fill_color=...))`).

**Sanity checks.** Each output file exists and is not empty (`os.path.getsize(path) > 0`); page counts as stated.

**Threads.** Checking: file and page-count asserts. Others: none.

### 4.6 `6_building_the_report.ipynb` (80 minutes)

**Objectives.** List what an equity research report contains; assemble inputs from files into
tables, a chart and text; build a two-page PDF with one function call; check a report before it
leaves your hands; say what the assessed task asks beyond this example.

**Before you start.** Notebooks 1 to 5; FM_intro's team exercise (`EAR_generator` and
`build_report(ticker, commentary_text, chart_path)`), which this notebook extends.

| # | Section | Content |
|---|---|---|
| 1 | What a research report contains | Two short paragraphs on buy-side and sell-side analysts (salvaged from the old lecture, with the sentence about investment banking replaced by: research is kept separate from a firm's corporate advisory work by information barriers and conflict rules). Then an annotated list, each item tagged with the notebook that produces it: company, code, date and price as at; rating and its definition; 12-month target and implied return; thesis in a few bullets; key-data box; forecast table; valuation method and assumptions with sensitivity; price chart against the index with past targets; key risks; sources; disclaimer and holdings statement. |
| 2 | The disclaimer | Why a student report carries one and is never published; the `DISCLAIMER` text; a sentence that this is general information from the course, not legal advice. |
| 3 | Gathering the pieces | `load_fictional_company()`, `load_fictional_prices()`, `load_prices(["^AXJO"])` cut to the same dates, `load_price_targets()`, the four workbook sheets, the commentary file, `load_asx200_constituents()`. |
| 4 | Key data and ratios | With `ratios.py`: price A$3.30 (30 June 2026), market capitalisation A$660m, enterprise value A$960m, trailing P/E 12.1x, forward P/E 11.0x, trailing dividend yield 4.5%, ROE 8.8%, 52-week closing range A$2.56 to A$3.41. One-column DataFrame of strings. Asserts tie each figure back to section 3.6. |
| 5 | Valuation block | Read `Valuation` and `Sensitivity` from the workbook; `target_price` (A$3.85), `implied_total_return` (21.5%), `rating_from_return` (Buy). `assert np.isclose(valuation_sheet.loc["Value per share (A$)", "Value"], dcf_result["value_per_share"])`. |
| 6 | The chart | Build it in cells: inner-join the two series, rebase the index to the stock's first close (it ends at 2.17 against the stock's 3.30), plot both in dollars, add past targets as diamonds, title "Kurrajong Logistics (fictional): share price, S&P/ASX 200 rebased, and past price targets. Price return." Then the same through `save_price_chart(...)` to `output/kjl_price_chart.png`. **Predict 1:** if the index were rebased to 100 instead, what would the chart look like? (The share price would be a flat line near the bottom; that is why the index is rebased to the stock.) |
| 7 | Text | Read `data/kurrajong_commentary.txt`, `clean_text`, split into thesis, valuation and risks paragraphs. |
| 8 | Assembling | Build the `content` dictionary, then the PDF step by step, then `build_report(content, "output/KJL_report.pdf")`. Layout: header "Kurrajong Logistics Limited (KJL), fictional company. As at 30 June 2026."; page 1: title line; a strip with rating, price, target and implied total return; two columns (left: investment view and thesis; right: key-data table); the chart at full width; page 2: forecast table; valuation table and sensitivity table side by side; key risks; sector table (number of S&P/ASX 200 companies by sector) with its source line; sources; holdings statement. Footer on both pages: `DISCLAIMER` and page numbers. `assert pdf.page_no() == 2`. No number is typed into the layout code: every figure comes from a variable. |
| 9 | Before a report leaves your hands | A checklist run as asserts or by eye: figures in the tables equal the workbook's; every money figure has a currency; the as-at date is printed; the chart says price return and the targets are labelled illustrative; sources are listed; the disclaimer is on every page; the notebook runs from a fresh kernel. |
| 10 | How this maps to the assessed task | A table: left, what this notebook did for a fictional company with supplied files; right, what the team must produce itself for its allocated company (real prices and statements with the currency checked, its own Excel DCF, its own illustrative target history, its own commentary, its own module, its own layout). No code. Link to `task_sheet.ipynb`. |

**Your turn.** (1) Change the rating scale to Buy above 20% and Sell below -5%, update the definition text, rebuild. (2) Add a second chart to page 2: the ratio of the stock to the index, rebased to 100. (3) Add trailing dividends per share and payout ratio to the key-data table. (4) Make the holdings statement and the as-at date arguments of your own wrapper function and rebuild as at 31 December 2025 with every series cut at that date. (5) (Harder) Add a column of forecast growth rates (per cent, 1 dp) to the forecast table and keep the page count at two.

**Sanity checks.** Chart file exists; report file exists, is larger than 20 KB and has two pages; key figures equal section 3.6.

**Threads.** Checking: section 9. Others: none (the AI section is not repeated).

---

## 5. Notation and glossary

**Variable names used across the week** (builders must use these):

| Name | Meaning |
|---|---|
| `prices`, `adjusted` | `Close` and `Adj Close` tables from the snapshot |
| `aligned` | `prices.dropna()` |
| `returns`, `monthly`, `monthly_returns`, `rebased` | as in notebook 1 |
| `as_at` | the date a figure refers to (`pd.Timestamp`) |
| `income`, `balance`, `cashflow` | statement tables |
| `info` | company information dictionary |
| `audusd` | US dollars per A$1 (a float or a Series) |
| `inputs` | DCF inputs dictionary (keys in 4.3 section 2) |
| `forecast` | output of `project_free_cash_flows` |
| `wacc_value` | the number (so it does not shadow the function `wacc`) |
| `dcf_result` | output of `dcf_valuation` |
| `table` | the sensitivity DataFrame in notebook 3 (`sensitivity` in notebooks 4 to 6) |
| `LIVE` | `False` by default; guards every network cell |
| `path` | a file path string |

**Symbols** (markdown formulas): price `P`; return `r_t = P_t / P_(t-1) - 1`; free cash flow to the
firm `FCFF_t`; discount rate `WACC`; cost of equity `k_e`; pre-tax cost of debt `k_d`; tax rate `t`;
terminal growth `g`; terminal value `TV_n = FCFF_n (1 + g) / (WACC - g)`; enterprise value `EV`.
Week 1 uses `r` for a rate and `sigma` for volatility; both keep those meanings.

**Glossary additions for the README** (week 1 terms are not repeated):

| Term | Meaning in this course |
|---|---|
| **close** and **adjusted close** | The closing price, adjusted for share splits only; and the same series rescaled so that percentage changes include dividends. yfinance returns the adjusted series under the name `Close` unless you pass `auto_adjust=False`. |
| **price return**, **total return** | Change in price alone; change in price plus dividends. Never compare one with the other. |
| **price index**, **accumulation index** | An index of prices only (the S&P/ASX 200, `^AXJO` on Yahoo); an index that also counts dividends. |
| **rebased price** | A series divided by its first value and multiplied by 100 (or by another series' first value). Not called an "index". |
| **as-at date** | The date a figure refers to. Every figure in a report has one. |
| **trading currency**, **reporting currency** | The currency the shares are quoted in; the currency of the financial statements. They differ for some ASX companies. |
| **AUDUSD** | US dollars per one Australian dollar. |
| **EPS**, **P/E**, **trailing**, **forward** | Earnings per share; price over EPS; based on the last twelve months (or last financial year, stated); based on forecast earnings. |
| **n/m**, **n/a** | Not meaningful (for example a P/E on a loss); not available (an input is missing). |
| **trailing dividend yield** | Dividends per share paid in the last twelve months over the price. |
| **franking**, **grossed-up yield** | Tax already paid by the company that Australian shareholders can claim; the yield including that credit. |
| **market capitalisation**, **net debt**, **enterprise value** | Price times shares; debt less cash; market capitalisation plus net debt. |
| **ROA**, **ROE** | Net income over average total assets; over shareholders' equity. |
| **FCFF** | Free cash flow to the firm: NOPAT plus D&A less capital expenditure less the increase in net working capital. |
| **WACC** | Weighted average cost of capital, after tax. |
| **terminal value** | The value at the end of the forecast of all later cash flows. |
| **sensitivity table** | A grid showing the result for a range of two inputs. |
| **price target**, **rating** | The price the analyst expects in twelve months; Buy, Hold or Sell on a scale the report defines. |
| **cached value** | The last result Excel calculated and saved for a formula cell; what pandas reads. |
| **snapshot** | A dated copy of downloaded data, committed in `data/`. |
| **user agent** | The line a program sends to a website to say what it is. |

---

## 6. Finding coverage

"N1" to "N6" are the notebooks; "TS" the task sheet; "OTC" the Owner to confirm box.

| ID | Resolved by |
|---|---|
| E1 | `API_examples.ipynb` deleted (2.2); key never reproduced; revocation and history remain open with the owner (C11, D2); `.env` in `.gitignore`; no keyed API is used this week |
| E2 | `calculate_dividend_yield` defined in `ratios.py`, taught in N2 section 7 |
| E3 | `requirements.txt` (2.4): `fpdf2`, `openpyxl`, `ipykernel`; no `ipywidgets`, `textblob`; lower bounds and tested versions; no `pip install` cells |
| E4 | `fetch_table` with user agent, selection by column names, committed fallback (N4 section 7); Nasdaq example gone |
| E5 | No `input()` anywhere; parameters set in cells |
| E6 | NewsAPI example deleted |
| E7 | Loaders separate fetching from calculating; `.get()`; N2 section 9 names the pattern to avoid; as-at date stamped; last price from `dropna()`ed table |
| E8 | README rewritten (7.1) |
| E9 | N2 section 7; `calculate_trailing_dividends`; franking paragraph |
| E10 | N2 section 5; `usd_to_aud`; currency labels; market capitalisation against USD balance-sheet items |
| E11 | N1 section 4 and table "which series for which job"; chart labels "price return" |
| E12 | `DCF_test.xlsx` replaced by `kurrajong_dcf.xlsx` (no `RAND()`, units, company, valuation date); cached values taught in N4 section 3 |
| E13 | Workbook rows say "PV", valuation date and timing convention stated on every sheet, WACC in one input cell; mid-year timing is N3 exercise 3 |
| E14 | N4 section 4: Python recomputes discount factors from the rate, and the text says what agreement does and does not show |
| E15 | Guides deleted here; FM_intro's corrected guides are linked. N5 does not repeat the three wrong statements |
| E16 | Guide deleted here. Cross-repo check: confirm the sentence about "revenue per unit" is not in FM_intro's `1_fpdf_quick_guide.ipynb` (its example is now a portfolio table, so it appears to be gone) |
| E17 | Joke API removed with the API section |
| E18 | `.gitignore` (2.4); everything generated goes to `output/` |
| E19 | README no longer says "fork"; TS says create a new private repository; the phrase "forked repo" in the individual-marks rule is flagged in OTC |
| G1 | N6 section 8, `build_report` |
| G2 | N1 section 6 (rebasing, alignment, ratio); N6 section 6 and `save_price_chart` (index rebased to the stock's first close, targets in dollars) |
| G3 | N3 section 10 (target, horizon, implied return, rating scale); N4 section 6; `kurrajong_price_targets.csv`; TS defines the term (D15) |
| G4 | N3 whole notebook; workbook structure (3.5) |
| G5 | N4 sections 2 to 4; N5 section 3 (DataFrame to PDF table) |
| G6 | N4 section 7; TS permitted-sources rule (D9) |
| G7 | N2 sections 1 and 2; statement snapshots |
| G8 | N2 section 3 field table; `yfinance>=1.0` with tested version noted |
| G9 | Each of N1 to N3 and N5 ends by moving its functions to a module; N2 section 9 |
| G10 | No key is needed this week (said in README); `.env` ignored; pointer to FM_intro notebook 9 section 4 |
| G11 | N5 section 5, `clean_text` |
| G12 | N5 sections 2 and 4 |
| G13 | TS: workstreams, one module per workstream, thin driver notebook, pull requests, clear notebook outputs before committing, link to FM_intro's cheat sheet |
| G14 | SPX file moved to FM_options with its data notes; the CSV example is now the price-target history |
| G15 | N6 section 1; TS required-content list (D16) |
| G16 | N6 section 2; `DISCLAIMER`; TS footer rule and do-not-publish rule (D14) |
| G17 | In this week: trailing and forward multiples, market capitalisation, EV, net debt, ROE, payout ratio (exercise), franking, price and total return, rebasing, currencies, June year ends, target horizon and implied return, rating definitions, WACC, terminal value, sensitivity, risks section, disclaimer, as-at dating, source checking. Named but not taught: sector-specific valuation methods (N3 section 1), free float, gearing, half-year reporting. Not addressed: EV/EBITDA as a taught ratio (EV/EBIT is an exercise) |
| S1 | Guides deleted, FM_intro linked, one new guide (D1) |
| S2 | Six notebooks in the order of the work: data, ratios, valuation, files, layout, report |
| S3 | `API_examples.ipynb` deleted |
| S4 | API introduction removed; README and N2 point to FM_intro notebook 9 |
| S5 | TS opens with the link to the FM_intro exercise and a table of what differs (names, folders, six parts instead of three) |
| S6 | D11: self-study notebooks to the FM_intro standard; no slide metadata |
| S7 | Layout in 2.1; README reading order |
| P1 | TS rewritten (7.2) |
| P2 | TS: "internally consistent valuation with clearly stated assumptions"; DCF minimum stated; allocation question in OTC (D13) |
| P3 | Four small modules model the structure; TS gives a target layout with function names only |
| P4 | Template applied to all six notebooks |
| P5 | Loaders with fallback; `fetch_table` with timeout, status check and named exceptions |
| P6 | All real examples are ASX (`BHP.AX`, `CBA.AX`, `^AXJO`); the fictional company reports in AUD |
| P7 | No legacy fpdf calls; N5 uses fpdf2 style throughout |
| P8 | N2 sections 4 and 6; parameter renamed to `eps`; labels; `None`, "n/m", "n/a"; statement `Diluted EPS` row preferred |
| P9 | N2 section 8; `average_total_assets`; ROE; note on banks |
| P10 | AI paragraph in README and TS; disclosure file (C5, D7) |
| P11 | Not addressed in substance (D6 is open). TS keeps the 2025 submission text inside OTC and flags the three overlapping mechanisms |
| P12 | N6 section 1 (annotated anatomy) and the finished fictional report |
| P13 | N6 section 1 wording; regulatory guide numbers are cited only if confirmed (section 9, facts list) |
| P14 | New original commentary (3.7), dated, with view, thesis, valuation and risks. FM_intro's copy needs the same replacement (cross-repo action, section 9) |
| P15 | Sentiment example deleted |
| P16 | N4 section 7 caveats; table keeps `Code`; `.AX` appended |
| P17 | N2 section 1 |
| X1 | Lecture deleted; new notebooks executed from a fresh kernel |
| X2, X3 | New notebooks: one H1, numbered H2 sections, Australian spelling |
| X4 | Images deleted |
| X5 | Notebook deleted |
| X6, X7 | Guides deleted |
| X8 | Double quotes; kernel metadata `python3` on every notebook including the task sheet |
| X9 | `task_sheet.ipynb`; dates, link and tutor names left to the LMS (D4) |
| X10 | Both large files leave the repo |
| X11 | README rewritten in plain prose; history untouched (C10) |
| D1 | N5; links to FM_intro |
| D2 | Open (C11) |
| D3 | TS is the equity research report; `sami/advanced_2026` untouched; its "one pull request per milestone" structure is borrowed in TS |
| D4 | `task_sheet.ipynb`; LMS placeholders |
| D5 | README and TS do not say "fork"; template repository or Classroom is in OTC |
| D6 | Unchanged text in OTC; `output/` ignored |
| D7 | Section 7.3 |
| D8 | `kurrajong_dcf.xlsx` |
| D9 | N4 section 7; TS |
| D10 | Section 2.2; requirements |
| D11 | Six self-study notebooks |
| D12 | Commentary replaced. `stock_market.jpg` leaves this repo; its source remains unknown for FM_intro's copy (OTC and section 9) |
| D13 | TS wording; allocation rule unchanged and flagged |
| D14 | `DISCLAIMER`; wording flagged in OTC |
| D15 | N4 section 6; example file; TS requires the "illustrative" label |
| D16 | TS required-content list; weights unchanged |

---

## 7. README and assessment material

### 7.1 README contents (builder writes prose from this list)

1. Title "FM_equity_research: data and valuation (week 2)" and one paragraph (from section 1).
2. Where this fits: week 2 of 6; before it FM_intro; after it FM_yield_curve. Link to FM_intro's course map.
3. Before you start: FM_intro notebooks 6 to 9, the git material, and the team exercise with its two fpdf2 guides (linked).
4. Getting started in a Codespace (the devcontainer installs requirements; `pip install -r requirements.txt` if working elsewhere; choose the Python 3 kernel). No instruction to fork.
5. Contents with times (the six notebooks, 100, 100, 110, 90, 45, 80 minutes), then `task_sheet.ipynb`, the four modules, `data/`, `tools/`, `output/`.
6. Data: everything runs from the dated snapshot in `data/`; live downloads are optional (`LIVE = True`); no API key is needed this week; keys never go in notebooks (pointer to FM_intro notebook 9 section 4).
7. AI use in this week: the paragraph in 7.3, and a pointer to notebook 3 section 9.
8. Getting help (same list style as FM_intro, with: yfinance refused, set `LIVE = False`; `ImportError: openpyxl`, install requirements; both `fpdf` and `fpdf2` installed, `pip uninstall fpdf` then reinstall `fpdf2`).
9. Glossary additions (section 5). Licence.

### 7.2 `task_sheet.ipynb` (markdown only, kernel metadata set, no solution code)

Sections, in order:

1. **The task in one paragraph.** A team builds a program that produces an equity research report as
   a PDF for its allocated S&P/ASX 200 company. "In FM_intro you built a three-part report (title,
   commentary, chart). This assignment extends it to six parts and adds real data and a valuation."
   A two-column table lists what differs from the FM_intro exercise: notebook name
   (`analyst_report.ipynb` here, `EAR_generator.ipynb` there); inputs in `data/` (there `assets/`);
   generated files in `output/` in both.
2. **Learning goals** (four bullets: working with real price and statement data; a consistent
   valuation; file interchange; collaborating through git).
3. **Owner to confirm** box (section 7.5), placed before any detail so nobody mistakes a placeholder
   for a rule.
4. **What the report must contain** (D16), marked inside the existing criteria, not in addition to
   them: company, code, as-at date and price; a rating and the definition of the scale used; a
   12-month price target and the implied return; a thesis of two to four points; a key-data box with
   ratios, each labelled with currency and date; an extract of the team's Excel DCF with its main
   assumptions and a sensitivity table; a chart of the share price, the S&P/ASX 200 and the team's
   price-target history, labelled price return; a table obtained programmatically from a permitted
   source, with the source and date; key risks; data sources; the disclaimer footer on every page;
   the words "illustrative" beside the price-target history.
5. **The six features and their weights**, reproduced unchanged (see OTC), each followed by "how to
   read this criterion" notes that record the default decisions:
   - DCF: an internally consistent valuation with clearly stated assumptions (D13): a forecast of at
     least five years of free cash flow, a stated discount rate with its build-up, a terminal value
     with growth below the discount rate, a bridge to value per share. It is marked for how well it
     is brought into the report, not for the forecast.
   - Price targets: the team invents an illustrative history of at least four dated targets in a CSV
     (`date, target_price, rating`) and labels it illustrative in the report (D15). Example format:
     `data/kurrajong_price_targets.csv` in the course repository.
   - Web content: a table obtained programmatically from a permitted source (D9), with a saved copy
     in the repository so the report builds offline; no scraped images.
   - Ratios: computed by functions in a `.py` file the team wrote and imports.
6. **Workstreams** (not person-by-person, because team size is not this document's to set):
   A data and ratios; B valuation workbook and extract; C chart and price targets; D commentary and
   web table; E report assembly and repository lead. Each workstream owns its files and its branch.
7. **Repository layout** (a tree): `README.md`, `requirements.txt`, `.gitignore`, `AI_USE.md`,
   `analyst_report.ipynb` (a thin driver: imports, parameters, calls), one `.py` module per
   workstream, `data/` (commentary `.txt`, price-target `.csv`, DCF `.xlsx`, saved copies of
   downloaded data and of the web table), `output/` (ignored by git). Function names only, no bodies.
8. **How to work**: a new private repository (never public, never a fork of the course repository);
   one branch and one pull request per milestone, reviewed by a teammate, no direct commits to `main`
   after set-up; milestones in order: (1) repository, layout and a report skeleton that builds;
   (2) data and ratios; (3) valuation extract; (4) chart; (5) text, web table and final layout.
   Advice on notebooks and git: keep code in modules, clear outputs before committing, one owner for
   the driver notebook. Link to FM_intro's git cheat sheet.
9. **Definition of done** (checklist): on a fresh Codespace, `pip install -r requirements.txt` then
   Run All on `analyst_report.ipynb` builds the PDF in `output/` with no errors and with no network
   (from the saved copies); nothing in the code is typed that could be computed; every figure has a
   currency and an as-at date; trading and reporting currency have been checked and the README says
   what was found; the chart compares like with like; required content is all present; the disclaimer
   is on every page; `AI_USE.md` is complete; no key, password or generated PDF is committed; every
   member has merged pull requests.
10. **AI use and disclosure** (7.3).
11. **Disclaimer and publication rule** (7.4).
12. **Permitted sources** (default list, in OTC): Yahoo Finance through yfinance for prices and
    fundamentals, with saved copies kept private in the team repository; Wikipedia with an
    identifying user agent; the company's own results announcements and annual report for checking
    figures by hand. Anything else needs the tutor's agreement.
13. **Common problems** (currency mismatch; adjusted prices against targets; `openpyxl` cached
    values; both fpdf packages installed; Yahoo refusing requests near the deadline, hence saved
    copies).

No worked solution: the sheet contains no code beyond file and function names, and every example it
points to is the fictional company.

### 7.3 AI policy paragraph (README and task sheet; use the coordinator's standard wording if one is issued)

> **AI assistants.** From this week you may use AI assistants such as GitHub Copilot, ChatGPT or
> Claude. Two conditions apply. You must understand every line you submit and be able to explain it
> when asked. And you must disclose how you used AI: which tool, for what, and how you checked the
> result. For assessed work the disclosure goes in `AI_USE.md` in your repository, one entry per use
> that mattered. Never paste API keys, passwords or other people's personal information into an
> assistant. Notebook 3 shows how to specify a task for an assistant and check what comes back.

`AI_USE.md` format given in the task sheet: a table with columns Date, Who, Tool, Used for, How it
was checked.

### 7.4 Disclaimer (`report_tools.DISCLAIMER`; required footer in the task)

> Prepared by students for educational purposes as part of a university course. This document is not
> financial product advice and must not be relied on. The authors do not hold an Australian financial
> services licence. It does not take into account any person's objectives, financial situation or
> needs. Not for distribution or publication.

Plus a holdings statement in the body: "The authors do not hold securities in the company
discussed." (or a statement of what they hold). The task sheet repeats beside it: the repository
stays private and the report is not to be posted anywhere, before or after submission.

### 7.5 "Owner to confirm" box (verbatim content for the task sheet)

Nothing below has been changed from the 2025 task sheet. Items marked "contradiction" are flagged,
not resolved.

| Item | 2025 text, unchanged | Note |
|---|---|---|
| Due date | "Wednesday, 30th April at 4pm" (no year) | To be supplied through the LMS |
| Weights | PDF of the final report 20%; key ratios through an API, computed in functions imported from a `.py` file 20%; commentary from a `.txt` file 10%; extract from a DCF model built in Excel 10%; chart of price history, historical price targets from a CSV and the ASX 200 20%; a relevant image or table scraped from a website 10%; overall code quality 10% | Unchanged. The notes in section 5 of the sheet are default readings (D9, D13, D15, D16) that the owner can overturn |
| Team size | Not stated in the 2025 sheet | To be supplied |
| Marking descriptors | "Marks will be awarded based on the quality of implementation of each of these features" | No rubric exists; none has been invented |
| Individual marks | "modified based on the total quality of each team member's contribution as recorded by their commits to the forked repo" | Contradiction: the sheet also says to create a new private repository, and a fork of a public repository cannot be private. How marks are modified is not stated |
| Ticker allocation | "randomly assigned a ticker" from the ASX 200 | (a) BHP and CBA are used in the worked examples and should not be allocated. (b) A FCFF DCF does not suit banks, insurers and property trusts (D13): exclude them or tell those teams what to do |
| Submission | Zip of the folder including `.git` and generated output, uploaded by the leader; repository URL in the submission text; tutors invited as collaborators | Unchanged (D6). Three overlapping mechanisms. Generated PDFs are now in a git-ignored `output/`, so the PDF reaches the marker only through the zip |
| Submission link and tutor usernames | A Blackboard link and three usernames | Removed from the file; to be supplied through the LMS (D4) |
| Repository creation | "create a new private GitHub repo" | A template repository or GitHub Classroom would give teams the layout and `.gitignore` (D5) |
| Reuse of course code | Not addressed | The course repository now contains working ratio, DCF and PDF helper functions. Default written into the sheet: reuse is allowed if acknowledged in the team README, and the ratio criterion is assessed on functions the team wrote. Confirm, or require a minimum of new metrics |
| Must the program run offline | Not addressed | Default written into the sheet: it must build from saved copies with no network |
| Disclaimer wording | None in 2025 | Wording in 7.4 is the reviewers' reading of the general position, not legal advice; check with the university if certainty is wanted (D14) |
| AI wording | None in 2025 | Paragraph in 7.3 (C5) |
| Permitted sources | "scraped from a website" | Default list in section 12 of the sheet (D9) |

---

## 8. Build order and parallelism

**Stage 0 (one builder, first).**
1. Repo housekeeping: deletions and moves in 2.2 (coordinate the SPX file with the FM_options
   builder), `git mv` of the task sheet and licence, `requirements.txt`, `.gitignore`, devcontainer.
2. Copy the staged `tools/make_data.py` and `data/` in; write `data/README.md` and
   `data/kurrajong_commentary.txt` (3.7); repeat the workbook recalculation check.
3. Write the four modules exactly to section 3.
4. Write `tools/check_expected_values.py` asserting section 3.6 through the modules, and run it.
   If any number differs, stop and report rather than adjust a notebook.

**Stage 1 (parallel, after stage 0).** Notebooks 1, 2, 3, 4 and 5 are independent of each other:
each reads only `data/` and the modules, and writes only to `output/` under file names that start
with the notebook's own subject (no notebook reads another notebook's output). One builder each.
The task sheet and README can be written in parallel as well (sections 7.1 to 7.5).

**Stage 2.** Notebook 6 after the modules exist; it can run alongside stage 1, but its builder
should read notebook 5's finished text so the two do not explain `ReportPDF` twice.

**Stage 3 (one reviewer).** Fresh Codespace from the devcontainer, network off: run
`tools/check_expected_values.py`, then every notebook with
`jupyter nbconvert --to notebook --execute` under `python -W error::DeprecationWarning`; then once
more with network on and `LIVE = True` in a copy to see that the live cells work or fall back
cleanly. Check cross-references ("notebook 2 section 5") and that glossary terms are used as
defined. Search the working tree for `fpdf` in requirements, `input(`, `API_KEY`, `except Exception`
in notebooks, and single-quoted strings.

---

## 9. Open questions and risks

Facts used in teaching text and their status:

| Fact | Status |
|---|---|
| `yf.download` and `Ticker.history` default to `auto_adjust=True`, so the default `Close` is dividend-adjusted | Confirmed by running yfinance 1.9.0 on 23 December 2026 (default `Close` equalled `Adj Close`) |
| `^AXJO` is a price index | Consistent with the data (`Adj Close` equals `Close` throughout); to be confirmed against S&P Dow Jones Indices |
| Yahoo's `Close` is adjusted for splits but not dividends; it may also be adjusted for some capital events (BHP's 2016 values looked lower than the traded price) | To be confirmed against Yahoo's help pages; the notebook words this as a caution and uses CBA for the main example |
| BHP reports in USD; CSL and ResMed also | BHP confirmed from the snapshot; the other two were confirmed live by the content review, not rechecked here |
| Australian company tax rate 30% and the gross-up formula | To be confirmed against the ATO |
| Wikipedia refuses pandas' default user agent (HTTP 403) and accepts an identifying one | Confirmed by running on 23 December 2026; `robots.txt` allowed the page |
| Wikipedia text is licensed CC BY-SA | To be confirmed against Wikipedia's terms of use |
| `"ME"` and `"YE"` are the current resample aliases | Confirmed on pandas 3.1.2; the version that introduced them is to be confirmed before it is named |
| A workbook saved by openpyxl has no cached values for formulas | Confirmed by running |
| ASIC regulatory guides on research (RG 79, RG 264) and the Corporations Act position on advice and licensing | To be confirmed against asic.gov.au and legislation.gov.au; notebook 6 names no section or guide number unless confirmed |
| "One common approach" to a 12-month target (value grown at the cost of equity less dividends) | Presented as one approach, not as a convention |

Open questions, each with the default this blueprint assumes:

1. **Teaching tickers and the allocation.** BHP.AX and CBA.AX are S&P/ASX 200 members, so they are
   "non-assignable" only if the owner removes them from the allocation. Default: flagged in OTC.
   Alternative if the owner will not exclude them: no real ticker avoids the problem, because the
   currency lesson needs a real USD reporter.
2. **How much of the assessed task the teaching now gives away.** Notebook 6 builds a complete report
   for a fictional company from importable modules. That is what D11 and finding G1 ask for, and
   there is no solution for any real company, but the "create a PDF" and "ratio functions" criteria
   become partly reuse. Default: reuse allowed with acknowledgement (OTC). The owner may prefer to
   reweight or add descriptors; this blueprint does not.
3. **Committed Yahoo data.** The snapshot follows C8 and FM_intro's precedent, but the content review
   (G16) notes Yahoo's terms are for personal and educational use. Default: commit small files with
   source and date in `data/README.md`. Alternative: transcribe the handful of statement figures the
   notebooks use from the companies' annual reports and cite them.
4. **`sami/advanced_2026`.** Adds only `2026_advanced_task_sheet.ipynb`, a draft "Quantitative Trading
   Team" brief (two trading systems on a CSV of prices, five pull-request hurdles) with leftover
   assistant text, no data file and no marks. Left untouched (D3). Its topic belongs with FM_momentum
   if it is wanted; its one-pull-request-per-milestone idea is borrowed in the task sheet.
5. **Committed key (C11, D2).** Deleting the notebook removes the key from the working tree only.
   Revocation and any history rewrite are the owner's and key holder's actions.
6. **Links to FM_intro.** The fpdf2 guides are linked at `main` of `howesrichard/FM_intro`; the
   reviewed versions are on `content-review` until merged. A linked notebook cannot be run in this
   repo's Codespace; notebook 5's recap cell is the mitigation. If the owner prefers copies, that is
   option (b) of D1.
7. **Cross-repo actions this blueprint cannot take.** (a) FM_intro's `assets/commentary.txt` is the
   same text of unknown provenance (P14): replace it there too. (b) `stock_market.jpg` in FM_intro
   has no known source (D12). (c) FM_options must accept the SPX CSV and its data notes. (d) FM_intro
   does not teach `assert`, `raise`, `fig, ax` or `json.load`; this week teaches the first, second and
   fourth at first use and avoids the third. If FM_intro later adds them, shorten those cells.
8. **Fictional name and code.** "Kurrajong Logistics Limited" and "KJL" were chosen as fictional;
   `KJL.AX` returned no data from Yahoo on 23 December 2026. A builder should search the ASX company
   list and the ASIC register for a clash before publishing and rename if needed (one constant in
   `make_data.py`, then rebuild the fictional files).
9. **Snapshot ageing.** As-at dates are December 2026 (real data) and 30 June 2026 (fictional). Refresh
   yearly with `make_data.py` and then recompute section 3.6; the notebooks quote those numbers in
   prose.
10. **Numerical-solving thread (C15).** Week 2 has no use for `scipy.optimize` that does not pre-empt
    week 3's introduction of `brentq`. Default: a grid search for the implied growth rate with a
    forward pointer. If the coordinator wants SciPy in every week, the reverse-DCF cell is where it
    would go (answer 1.93%).
11. **The one class.** `ReportPDF` uses a class a week before classes are taught. fpdf2 offers no
    other way to get a footer on automatically broken pages. Default: teach it as a labelled recipe.
12. **Week load.** About nine hours plus an assessed team task is heavy for one week. If it must be
    cut, drop notebook 1 section 8's volatility chart, notebook 2 section 8, and notebook 4 section 5's
    formatting lines (about 30 minutes), not the DCF.
13. **Slides.** If the lecture is still presented live, no slide deck now exists (D11 default). The
    notebooks can be projected; a deck would be a separate job.
14. **Maintainer dependency.** `xlsxwriter` is needed only by `tools/make_data.py` (it can write a
    formula together with its cached value; openpyxl cannot). It is not in `requirements.txt`.
15. **Devcontainer image and requirements bounds** should be made identical across the six repos by
    the coordinator.
