# Blueprint: FM_equity_research (week 2, "data and valuation")

Design document only. No repository was edited. Written 23 December 2026 against `main` at `e3b5438`
(the review commit `ddf6ebb` adds only `CONTENT_REVIEW.md`).

Binding inputs: `COURSE_DECISIONS.md` (C1 to C18, and D1 to D16 for this repo), this repo's
`CONTENT_REVIEW.md` (71 findings), `CROSS_COURSE_REVIEW.md`, the reviewed FM_intro.

**Amended on 23 December 2026 after the cross-check of the five blueprints**
(`blueprints/CROSS_CHECK.md`: amendments A1 to A41, the workload table, the standard texts and the
defaults). The amendments are worked into the sections they touch. Section 10 lists every amendment
and default, what was done about it, and the conflicts recorded. In this document "D1" to "D16" mean
this repository's decisions in `COURSE_DECISIONS.md`; the cross-check's defaults are always written
"cross-check default D..". Where this document and the coordinator's build rules (section 8.0)
disagree, the build rules win.

**Amended again on 23 December 2026 by the foundation build** (stage 0 of section 8). The modules,
data, tools, tests, README and task sheet now exist in the repository, and this document was changed
wherever the build showed that it could not be followed as written. Section 11 lists every such
change; notebook builders should read it first. The module files themselves (their docstrings) are
the final word on the API.

**Staged files.** To fix every shared number, the data files and their generator were built and
checked during design and are staged (outside every repository) at

`/tmp/claude-0/s/423323922360/scratchpad/blueprints/FM_equity_research_staged/`

- `tools/make_data.py`: the generator (maintainers only). It is staged under that name; in the
  repository it is called `tools/build_data.py` (A26, section 2.1).
- `data/`: all 16 data files listed in section 2.3, as produced by that script on 23 December 2026.

The first builder copies `data/` into the repo unchanged, byte for byte, and copies the script as
`tools/build_data.py`, changing only the file name written in its own docstring (line 3, the usage
line). The real-market files are **not** downloaded again: the week 4, 5 and 6 snapshots were checked
against these exact files (A8, A16). Every number in this blueprint was
computed from those files (pandas 3.1.2, numpy 2.5.5, yfinance 1.9.0, fpdf2 2.9.0, openpyxl 3.1.5,
Python 3.13). If the scratchpad has been cleared, stop and report to the coordinator before
rerunning the script, because all four equity snapshots of the course must then be rebuilt on one day
(A8); the fictional-company files are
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
and two-column layout, which is optional reading for the week and is meant to be read when a team
builds its report. The assessed team task is still the equity research report, rewritten as a
clear brief with nothing changed in dates, weights, team size or marking criteria.

**Student time:** about 8 hours of core self-study (five core notebooks: 100 + 100 + 110 + 90 + 80 =
480 minutes), or 8 hours 45 minutes (525 minutes) with the optional notebook 5 (45 minutes), plus 20
minutes to read the task sheet. The assessed task is extra. Notebook 5 is marked optional as the
cross-check's workload table proposes (Part 2): nothing is deleted, notebook 6 still calls
`build_report` for everyone, and the layout detail is there for the students who take the layout
workstream. Whether about 8 hours of core is accepted is an owner question (cross-check O11).

**At the end the student can:**
- select, align, resample and roll a date-indexed price table, and say which close to use for what;
- compute EPS, P/E (trailing and forward), trailing dividend yield, ROA, ROE, market capitalisation
  and enterprise value in one consistent currency, with every figure labelled and dated;
- build and sanity-check a five-year FCFF DCF with a terminal value, an enterprise-to-equity bridge,
  a per-share value, a sensitivity table and a 12-month price target;
- read labelled blocks from an Excel workbook, explain cached values, and write results to Excel;
- fetch one table from a permitted web source with an identifying user agent and a cached fallback;
- produce a two-page PDF report with header, disclaimer footer, tables and a chart from Python (by
  calling the course's `build_report`; laying one out from nothing is the optional notebook 5);
- check each of the above with `assert` against a known value, and specify and check a task given to
  an AI assistant.

---

## 2. File plan

### 2.1 After the rewrite

| Path | Status | What it is |
|---|---|---|
| `README.md` | rewritten | FM_intro pattern: section 7.1 gives the contents |
| `LICENSE` | renamed from `LICENSE.txt` (a plain rename in the working tree; the coordinator commits it) | unchanged MIT text; name matches the other repos |
| `requirements.txt` | rewritten | section 2.4 |
| `.gitignore` | rewritten | section 2.4 |
| `.devcontainer/devcontainer.json` | new | section 2.4 |
| `.github/CODEOWNERS` | kept | unchanged |
| `CONTENT_REVIEW.md` | kept | implementers add a status table at the top later |
| `1_prices_and_returns.ipynb` | new, core | date-indexed prices, adjusted closes, returns, rebasing against `^AXJO`, resampling, rolling window; introduces `assert` (the course's first use: weeks 3 to 6 point back here) |
| `2_statements_and_ratios.ipynb` | new, core | statement snapshots, `Ticker.info` fields, ratios with correct definitions and currency |
| `3_dcf_valuation.ipynb` | new, core | DCF in Python on the fictional company, sensitivity table, price target; holds the week's "Using AI well" section |
| `4_excel_csv_and_web_tables.ipynb` | new, core | `read_excel`, cached values, Python reproduces the workbook, writing Excel, dated CSV, polite web table |
| `5_fpdf2_layout_guide.ipynb` | new, **optional** | the one new fpdf2 guide (D1): header and footer, table from a DataFrame, two-column layout. Title and README mark it "(optional)": read it when your team builds the report |
| `6_building_the_report.ipynb` | new, core | what a research report contains; assembling the fictional company's report. Must be readable by a student who skipped notebook 5 |
| `task_sheet.ipynb` | rewritten and renamed from `2025_task_sheet.ipynb` (plain rename in the working tree) | the assessed brief (section 7) |
| `market_data.py` | new | loaders with snapshot default and optional live call; `rebase`; `fetch_table` |
| `ratios.py` | new | ratio functions (keeps the four lecture names) |
| `dcf.py` | new | DCF functions |
| `report_tools.py` | new | PDF and chart helpers, `DISCLAIMER` |
| `data/` | new | 16 data files plus `data/README.md` (section 2.3) |
| `tools/build_data.py` | new (the staged `make_data.py` under the course-wide name, A26) | builds `data/`; maintainers only, and the README says so; needs `xlsxwriter`, which is named in the script's docstring and is not in `requirements.txt` (cross-check default D10) |
| `tools/check_expected_values.py` | new | asserts every number in section 3.6 (and the exercise figures of sections 4.2 and 4.3) using the four modules; run by each builder before and after writing a notebook with `<venv>/bin/python tools/check_expected_values.py`. It is a plain script that prints `All 338 checks passed.` |
| `tests/`, `pytest.ini` | new (foundation build; the coordinator's rules ask for them, section 11) | `pytest` tests that pin the behaviour of the four modules, run the expected-values script, and hold checksums of the real-market data files. For maintainers: `pytest` is taught in week 3, so no notebook mentions them and the README gives no `pytest` command. Run with `<venv>/bin/python -m pytest` from the repo root. `tests/kurrajong_content.py` builds the full `content` dictionary for `build_report` and is a working reference for the notebook 6 builder |
| `output/` | not committed | every generated chart, PDF and workbook goes here |

### 2.2 Deleted or moved

| Path | Action | Reason |
|---|---|---|
| `lecture.ipynb` | deleted; replaced by notebooks 1 to 6 | D11, S2, S4, S6. Salvage: the buy-side and sell-side paragraphs (cells 1 to 3), corrected per P13, go to notebook 6 section 1. Nothing else is reused. |
| `example_files/API_examples.ipynb` | deleted | D10, S3, E1. It contains a committed API key. The file is deleted without being opened for copying. No builder may copy, quote or print any part of that key anywhere, including reports and commit messages. History keeps the file (C10); revocation is the key owner's action (C11). |
| `example_files/DCF_test.xlsx` | deleted; replaced by `data/kurrajong_dcf.xlsx` | D8, E12 to E14 |
| `example_files/commentary.txt` | deleted; replaced by `data/kurrajong_commentary.txt` | D12, P14 |
| `example_files/spx_options_combined.csv` | moved out of this repo. The foundation builder first copies it, unchanged, to `/tmp/claude-0/s/423323922360/scratchpad/work/spx_options_combined.csv`, checks that the copy has the same size and checksum, and only then deletes it here. The FM_options foundation takes its own copy and decides the file name there | D10, C16. This is the coordinator's repo-specific instruction and replaces the earlier wording "delete here in the same change that adds it there" (conflict 1 in section 10). The data notes in CONTENT_REVIEW G14 (quote date 29 January 2025, duplicate AM/PM series keys, zero-time rows, IV in decimals, use mid not last) go with it. |
| `fpdf_instructions/1_mechanics.ipynb`, `2_quick_guide.ipynb`, `stock_market.jpg` | deleted | D1, S1. README and notebook 5 link to FM_intro's `1_fpdf_quick_guide.ipynb` and `2_fpdf_mechanics.ipynb`. |
| `images/API Diagram.jpg`, `images/Requests.jpg` | deleted | S4, X4: the API introduction is FM_intro notebook 9; this week links to it |
| `example_files/`, `fpdf_instructions/`, `images/` | folders disappear | S7 |

Nothing in the current repo is a `.py` module, so no importable name exists that FM_labs could depend
on (C2). The four function names defined in lecture cells are kept anyway (section 3.2).

Branches: `2025` and `jason2026` are identical to `main`; `sami/advanced_2026` adds one file
(`2026_advanced_task_sheet.ipynb`, a draft trading-systems brief). None is touched, and
`sami/advanced_2026` is never checked out (C10, D3).

`LICENSE` at the root and `.github/CODEOWNERS` stay as planned; the other weeks place these files
slightly differently, which is harmless and is the owner's to align (A38).

### 2.3 Data files (`data/`)

All produced by `python3 tools/build_data.py` run from the repo root (maintainers need `xlsxwriter` in
addition to `requirements.txt`). `--fictional-only` rebuilds the Kurrajong files without touching the
network. Real-market files are a snapshot retrieved on 23 December 2026, the same retrieval date
that the week 4, 5 and 6 `data/README.md` files give (A8). The cross-check compared
`prices_adj_close.csv` with week 5's `asx_prices.csv` and week 6's `bhp_prices.csv`: BHP and CBA
agree on every overlapping date to a relative difference below 0.00001. A builder therefore never
reruns the network part of the script; a refresh is done for all snapshots of the course together,
once a year, and every number table is then recomputed (cross-check default D9).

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
| `README.md` | hand-written to the course template below (A16, A29) | one block per file, then the common closing paragraph. Notes that must appear in the "Caveats" lines: Yahoo data is unofficial; statements are in the reporting currency; the Wikipedia table is not an authoritative constituent list (its licence is named only if confirmed, section 9); every Kurrajong file is fictional; and, once at the top, "whether these files may be redistributed with the course is for the course owner to confirm" (cross-check O6) |

`data/README.md` template (cross-check Part 3.3), one block per file, in this order:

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

Price basis by file, in the template's fixed words: `prices_adj_close.csv` "adjusted close (dividends
and splits; not the price that traded on the day)"; `prices_close.csv`, `kurrajong_prices.csv` and
`audusd.csv` "unadjusted close" (for `prices_close.csv` the Caveats line adds: Yahoo's `Close` with
`auto_adjust=False`, which Yahoo adjusts for share splits; for `kurrajong_prices.csv`: simulated,
fictional; for `audusd.csv`: an exchange rate, US dollars per A$1); every other file "not a price
file". The three statement files of a company may share one block. Closing paragraph, common to all
weeks: the notebooks run from these files; live downloads are optional (`USE_LIVE_DATA = True`) and
give different numbers; rerunning the build script changes the numbers quoted in the notebooks.

Checked by the foundation build: every cached value in `kurrajong_dcf.xlsx` equals a LibreOffice
headless recalculation of the same formulas to 1e-11. A plain
`soffice --headless --convert-to xlsx` does **not** recalculate a workbook on load (a copy whose
cached values were all overwritten with 999 came back with 999), so the design-phase check as
described proved nothing. The foundation build forced recalculation with a throwaway LibreOffice
profile in which `/org.openoffice.Office.Calc/Formula/Load/OOXMLRecalcMode` is 0 ("always"): the
overwritten copy then came back with all 95 formula cells equal to the committed cached values
(largest difference 4.8e-12). The copies were written to the scratchpad, never into the repo.
`tools/check_expected_values.py` also compares the cached values with `dcf.py`.

Total size of `data/`: about 320 KB.

### 2.4 Environment files

`requirements.txt`:

```text
# FM_equity_research (week 2). Install with:  pip install -r requirements.txt
# Last tested: Python 3.13, pandas 3.1.2, numpy 2.5.5, matplotlib 3.11.2, yfinance 1.9.0,
# fpdf2 2.9.0, openpyxl 3.1.5, lxml 6.2.1, requests 2.34.2, scipy 1.18.1, pytest 9.2.0

# Core block, the same in every week of the course
ipykernel
numpy>=2.0
pandas>=2.2
matplotlib>=3.8
scipy>=1.11
pytest>=8
yfinance>=1.0

# Extras for this week
requests
lxml
fpdf2>=2.8
openpyxl>=3.1
```

This is the course-wide pattern (A10, cross-check default D4): the core block is identical in all
five later weeks, and the week's extras follow under their own comment line. `scipy` and `pytest`
are in the block only so that it is identical everywhere; week 2 imports neither (no SciPy this week,
cross-check default D6; `pytest` starts in week 3), and no notebook or module here may import them.
The foundation builder adds the installed `scipy` and `pytest` versions to the "Last tested" comment
from the build environment, because the design run did not have them. `fpdf2`, never `fpdf`. No
`ipywidgets` (D10), `textblob` or `matplotlib-inline`. `xlsxwriter` is a maintainer-only dependency
of `tools/build_data.py` and is deliberately not listed (cross-check default D10).

`.gitignore`: the course-wide core list (A27), with no week-specific additions:

```text
# Generated by the notebooks
output/
*.html
*.pdf

# Python and Jupyter housekeeping
__pycache__/
*.pyc
.ipynb_checkpoints/
.venv/
.env
.pytest_cache/
.DS_Store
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

This is the one devcontainer of the course (A9, cross-check default D3): the same file in all five
later weeks, with only `name` different. FM_intro has no devcontainer; adding this file there is an
owner action outside this repository (cross-check O16).

---

## 3. Shared module API

Conventions for all four modules: double quotes; `snake_case`; no type hints anywhere, in modules or
notebooks (none are taught in the course, A24); a module docstring that says which notebook teaches
it; every function has a docstring with units; no printing except the one-line fallback message in
the loaders; no `input()`; no network access unless `live=True`. The loaders' argument is called
`live`; the notebooks' switch is the variable `USE_LIVE_DATA` (A7), and a notebook passes one to the
other (`load_prices(live=USE_LIVE_DATA)`) only inside an optional cell. Modules find the data folder
with

```python
DATA_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "data")
```

(explained in one sentence in notebook 1: "this finds the folder the module file lives in, so the
loaders work whatever your working directory is").

Rates, yields, margins and returns are decimals everywhere (0.09, not 9). Money for the fictional
company is A$ million unless the name says per share.

**Names shared with other weeks (A7).** No function of this week is renamed. Three names also exist
elsewhere, and the first line of each docstring here says which version this is:

- `market_data.load_prices`: every week has its own loader with its own signature, under one
  contract that this one already meets: the result has a `DatetimeIndex` named `Date`, the data
  folder is found relative to the module file (`DATA_DIR`), and missing values are never filled.
  Docstring first line: "Week 2 loader: closing prices from the committed snapshot, missing values
  left as they are."
- `dcf.present_value(cash_flows, rate)`: annual compounding on a list of end-of-year amounts. Week 3
  discounts continuously and calls its notebook function `present_value_flat_rate`. Docstring first
  line: "Present value of end-of-year cash flows at one annual rate, compounded once a year."
- The data-folder pattern `DATA_DIR` is the course's (weeks 4, 5 and 6 use the same line).

### 3.1 `market_data.py` (taught in notebooks 1, 2 and 4)

Module constants: `SNAPSHOT_TICKERS = ["BHP.AX", "CBA.AX", "^AXJO"]`, `SNAPSHOT_RETRIEVED = "2026-12-23"`,
`ASX200_URL = "https://en.wikipedia.org/wiki/S%26P/ASX_200"`,
`USER_AGENT = "FM-equity-research-teaching/1.0 (university course notebook)"`.

| Function | Returns | Behaviour |
|---|---|---|
| `load_prices(tickers=None, start=None, end=None, adjusted=False, live=False)` | `pd.DataFrame`, `DatetimeIndex` named `Date`, one float column per ticker, in the order asked | `tickers` is a list of Yahoo tickers (default `SNAPSHOT_TICKERS`). `adjusted=False` gives Yahoo's `Close` (adjusted for splits, not dividends); `True` gives `Adj Close` (also adjusted for dividends). `start` and `end` are ISO date strings, both inclusive, default the whole snapshot. The index is a `DatetimeIndex` named `Date` in both branches (the live branch renames it if needed). `live=False` reads `prices_close.csv` or `prices_adj_close.csv`; a ticker that is not in the snapshot raises `KeyError("XYZ.AX is not in the snapshot; call load_prices(..., live=True)")`. `live=True` calls `yf.download(tickers, start=start, end=end plus one day, auto_adjust=False, progress=False)` and picks `Close` or `Adj Close`; if the call raises or returns no rows it prints `Live download failed (...); using the snapshot retrieved 2026-12-23.` and returns the snapshot rows, or raises `RuntimeError` if the snapshot cannot supply the tickers. Missing values are returned as they are (never filled). |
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

As built (section 11): `load_prices` also accepts one ticker as a plain string and raises
`ValueError` for an empty list; with `live=True` and no `start` it downloads from
`SNAPSHOT_START = "2016-12-01"`; `load_dividends`, `load_statement` and `load_company_info` raise the
same kind of `KeyError` as `load_prices` for a ticker that is not in the snapshot (the message names
the function called); `load_company_info(live=True)` treats a dictionary with neither `currency` nor
`longName` as a failed call, because yfinance returns a nearly empty dictionary instead of raising
when Yahoo answers HTTP 401; `rebase` also raises `ValueError` for empty input. `fetch_table` prints
the same fallback line as the loaders (`Live download failed (<reason>); using the snapshot retrieved
2026-12-23.`).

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
| `calculate_grossed_up_yield(dividend_yield, franking=1.0, company_tax_rate=0.30)` | float | `dividend_yield * (1 + franking * company_tax_rate / (1 - company_tax_rate))`. `ValueError` if `franking` is outside 0 to 1. The docstring calls the default rate "an illustrative company tax rate; use the rate that applies to the company" unless the builder confirms the rate and the gross-up formula against the ATO and cites the page (A35, section 9). |
| `calculate_roe(net_income, equity)` | float, or `None` if `equity <= 0` | |
| `calculate_market_cap(price, shares_outstanding)` | float, in the currency of `price` | |
| `calculate_enterprise_value(market_cap, net_debt)` | float | both in the same currency; `net_debt` may be negative (net cash) |
| `calculate_payout_ratio(dps, eps)` | float, or `None` if `eps <= 0` | not in the module as shipped: it is exercise 1 of notebook 2, and its solution is in the collapsed block only |

As built (section 11): `calculate_pe_ratio` also returns `None` when `price` is `None` or NaN;
`calculate_grossed_up_yield` also raises `ValueError` if `company_tax_rate` is below 0 or not below 1.

### 3.3 `dcf.py` (taught in notebook 3; reused in 4 and 6)

Cash flows are end-of-year amounts for years 1 to n after the valuation date.

| Function | Returns | Behaviour on bad input |
|---|---|---|
| `cost_of_equity(risk_free_rate, beta, equity_risk_premium)` | float | none |
| `wacc(cost_of_equity, pre_tax_cost_of_debt, tax_rate, weight_equity)` | float: `we * ke + (1 - we) * kd * (1 - tax)` | `ValueError` if `weight_equity` is outside 0 to 1 |
| `project_free_cash_flows(revenue, growth_rates, ebit_margin, tax_rate, da_pct, capex_pct, nwc_pct)` | `pd.DataFrame`, index `year` = 1..n, columns `revenue, ebit, tax, nopat, da, capex, change_in_nwc, fcff` | `revenue` is the last reported year's revenue; `growth_rates` a list of n decimals. `change_in_nwc = nwc_pct * (revenue_t - revenue_t-1)`; `fcff = nopat + da - capex - change_in_nwc`. `ValueError` if `growth_rates` is empty. |
| `present_value(cash_flows, rate)` | float: sum of `cf_t / (1 + rate) ** t`, t = 1..n | annual compounding (see "Names shared with other weeks" above); accepts a list, array or Series; `ValueError` if `rate <= -1` |
| `terminal_value(final_cash_flow, discount_rate, growth)` | float: `final_cash_flow * (1 + growth) / (discount_rate - growth)`, a value at the end of the final forecast year | `ValueError("terminal growth must be below the discount rate")` if `growth >= discount_rate` |
| `dcf_valuation(cash_flows, discount_rate, terminal_growth, net_debt, shares)` | `dict` with keys `pv_cash_flows`, `terminal_value`, `pv_terminal_value`, `enterprise_value`, `equity_value`, `value_per_share`, `terminal_share` (PV of terminal value / enterprise value) | propagates `terminal_value`'s error; `ValueError` if `shares <= 0`. With money in millions and shares in millions, `value_per_share` is in currency units. |
| `sensitivity_table(cash_flows, wacc_values, growth_values, net_debt, shares)` | `pd.DataFrame` of value per share: index = `wacc_values` (name `wacc`), columns = `growth_values` (name `terminal_growth`) | cells where growth >= WACC are NaN (no exception) |
| `target_price(value_per_share, cost_of_equity, expected_dps=0.0)` | float: `value_per_share * (1 + cost_of_equity) - expected_dps` | |
| `implied_total_return(target, price, expected_dps=0.0)` | float: `target / price - 1 + expected_dps / price` | `ValueError` if `price <= 0` |
| `rating_from_return(total_return, buy_above=0.15, sell_below=0.0)` | `"Buy"`, `"Hold"` or `"Sell"` | Buy if `total_return > buy_above`; Sell if `< sell_below`; otherwise Hold. The scale is illustrative and the docstring says every report must define its own. |

As built (section 11): `dcf_valuation` and `sensitivity_table` also raise `ValueError` for empty
`cash_flows`; `sensitivity_table` raises it for `shares <= 0`; `rating_from_return` raises it if
`sell_below > buy_above`; `present_value([], rate)` is 0.0. `target_price` does **not** round: the
notebooks round the target to the cent themselves (`round(dcf.target_price(...), 2)`, section 3.6).

### 3.4 `report_tools.py` (taught in notebooks 5 and 6)

| Name | Signature and return | Behaviour |
|---|---|---|
| `DISCLAIMER` | str constant | exact text in section 7.4 |
| `clean_text(text)` | str | replaces curly quotes, en and em dashes, ellipsis and non-breaking space with plain equivalents, then `encode("latin-1", "replace").decode("latin-1")` so nothing can raise in the built-in fonts |
| `format_numbers(df, decimals=1, percent=False)` | DataFrame of str, same shape | `f"{x:,.{decimals}f}"`, or `f"{x:.{decimals}%}"` when `percent=True`; missing values become `""`; non-numeric cells pass through `str()` |
| `class ReportPDF(FPDF)` | `ReportPDF(header_text, footer_text)` | `header()` prints `header_text` in 9-point bold with a rule under it; `footer()` prints `footer_text` in 7-point with `multi_cell` starting 18 mm from the bottom and `Page n of {nb}` right-aligned 8 mm from the bottom. The constructor calls `set_auto_page_break(auto=True, margin=22)`. This is the only class of the week. It is a labelled recipe (cross-check default D7): the optional notebook 5 explains it in full, the core notebook 6 section 8 shows the block and says in three sentences what it is, and both point to week 3. Week 3 notebook 3 opens by referring back to it ("In week 2 you copied one class as a recipe (`ReportPDF`)") and uses `ReportPDF(FPDF)` as an example of inheritance (A4), so the class name, its base class and its two method names must not change. |
| `add_dataframe_table(pdf, df, index_label="", width=None, col_widths=None, font_size=9)` | `None` | draws `df` with `pdf.table()`: first column is the index (left aligned), other columns right aligned, bold shaded heading row. Starts at the current x position, so it works inside a column. Cells are written with `str()`; format first with `format_numbers`. |
| `save_price_chart(stock, index, targets=None, path="output/price_chart.png", stock_label="Share price", index_label="S&P/ASX 200, rebased to the first share price", currency="A$", title="")` | the path (str) | `stock`, `index`: Series of closes (the argument names stay; the docstring and all prose say "share" and "share price", A41); they are inner-joined on date, and the index is rebased to the share's first close so the y-axis stays in dollars. `targets`: optional Series of target prices indexed by date, drawn as diamond markers with no line. Uses the `plt.` interface only (weeks 1 to 3 use only `plt.`; week 4 teaches `fig, ax`, A5). Y label `f"Price ({currency})"`; calls `savefig(path, dpi=150)` then `plt.close()`. `ValueError` if the two series share no dates. |
| `build_report(content, output_path)` | the path (str) | `content` is a dict with exactly the keys listed below; a missing key raises `ValueError` naming every missing key; a missing chart file raises `FileNotFoundError`. Writes a two-page A4 PDF (layout in notebook 6, section 8). |

`content` keys: `company_name`, `code`, `as_at` (str, for example `"30 June 2026"`), `rating`,
`rating_definition`, `share_price`, `target_price`, `implied_total_return` (floats), `thesis` (list of
str), `commentary` (str), `risks` (list of str), `key_data` (one-column DataFrame of str),
`forecast`, `valuation`, `sensitivity`, `sector_table` (DataFrames of str), `chart_path`, `sources`
(list of str), `holdings_statement` (str). The list is also the module constant
`report_tools.REPORT_KEYS`.

**As built (section 11): three optional keys.** The nineteen keys above could not produce the header
of section 4.6 row 8 ("..., fictional company. ..."), the source line under the sector table, or a
currency symbol, so `build_report` also reads three optional keys, each with a default:
`company_note` (str, default `""`; printed after the code in the header and the title line, for
example `"fictional company"`), `currency` (str, default `"A$"`; put before the share price and the
target in the strip) and `sector_table_source` (str, default `""`; printed in small italics under the
sector table). Any other extra key is ignored. Only a missing required key raises.

**As built: what `build_report` draws.** Header on every page:
`<company_name> (<code>)[, <company_note>]. As at <as_at>.`; footer: `DISCLAIMER` and `Page n of N`.
Page 1: title line (`<company_name> (<code>)[, <company_note>]`, 16-point bold) and the line "Equity
research report. Prices as at <as_at>."; a strip of four boxes (Rating, filled; Share price;
12-month price target; Implied total return, formatted `A$3.30`, `A$3.85`, `21.5%`); the rating
definition in small italics; two columns (left: heading "Investment view" then `commentary`, one
paragraph per line break, then heading "Thesis" and the `thesis` items as hyphen bullets; right:
heading "Key data" and the `key_data` table); the chart, fitted into the width and the height left
on the page. Page 2: "Forecast" table at full width; "Valuation" (left) and "Sensitivity: value per
share" (right) tables side by side; "Key risks" bullets; "Sector" table at half width with
`sector_table_source` under it; "Sources" bullets; the holdings statement. For every table the name
of the DataFrame's index (`df.index.name`), if set, becomes the heading of the first column. All text
passes through `clean_text`. With the Kurrajong content of `tests/kurrajong_content.py` the result is
exactly two pages (about 118 KB); much longer text or tables would run on to a third page.

**As built: smaller points.** `add_dataframe_table` passes every cell through `clean_text(str(...))`,
uses default relative column widths of 2 for the index column and 1 for each other column, sets the
font to Helvetica at `font_size` and leaves it set, leaves the cursor at the left margin below the
table, and raises `ValueError` if `col_widths` has the wrong length. `save_price_chart` creates the
folder of `path` if needed, drops dates on which either series is missing, draws with
`plt.figure(figsize=(9, 4.5))`, and labels the targets "Past price targets (illustrative)" in the
legend. `format_numbers` treats `bool` cells as non-numeric. `ReportPDF` does not clean its two
texts: pass them through `clean_text` first if they may hold curly quotes.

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
| Annualised volatility of daily simple returns of `Close` (unadjusted), aligned sample 2016-12-01 to 2026-12-21, sample standard deviation x sqrt(252): BHP, CBA, `^AXJO` | 27.2%, 22.2%, 14.7% |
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
| 12-month target: 3.6283 x 1.106 - 0.16 | 3.8529 before rounding; A$3.85 rounded to the cent |
| Implied price return; expected dividend yield; total, **computed from the rounded target 3.85** (`target = round(dcf.target_price(...), 2)`) | 16.7%; 4.8%; 21.5% (0.16 / 3.30 is 4.85%, which prints as 4.8% with `:.1%`). From the unrounded 3.8529 they would be 16.8% and 21.6%, so every notebook rounds the target first and says so: a target is published to the cent (section 11) |
| Rating on the illustrative scale (Buy above 15%, Sell below 0%) | Buy |
| `kurrajong_prices.csv`: first close (2023-07-03); last (2026-06-30); price change | 1.792; 3.300; +84.2% |
| `^AXJO` over the same dates; index rebased to the share's first close, last value | +21.2%; 2.171 |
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

### 4.0 Common rules for all six notebooks

Common to all six: title `# N. Title`; one motivating paragraph; "By the end of this notebook you
will be able to"; "Before you start" with pointers; one imports cell at the top that also runs
`os.makedirs("output", exist_ok=True)` and sets `USE_LIVE_DATA = False` (the same switch name as
weeks 4 to 6, A7); numbered sections in small steps with "What happened" notes; "Predict the output"
prompts as specified; "Your turn" with five exercises, each followed by an empty code cell and a
collapsed `<details><summary>Solution</summary>` block whose code has been executed by the builder;
"Recap" and "Next". Runs top to bottom from a fresh kernel with no network; outputs committed. Every
live call sits in a cell that begins `if USE_LIVE_DATA:`, is preceded by a sentence saying it is
optional and may be rate-limited, and is therefore not executed in the committed run. No `input()`,
no `try/except Exception` in notebook cells, no `lambda`, no type hints, no classes except the
`ReportPDF` recipe (notebook 5 in full, notebook 6 section 8 in brief). Worked examples use only
BHP.AX, CBA.AX, `^AXJO`, `AUDUSD=X` and the fictional company. Charts of the fictional company carry
"fictional company, illustrative data" in the title or a note. Prose says "share" and "share price",
never "stock" (A41); the one place the word survives is the argument name `stock` of
`save_price_chart`.

**Charts (A5).** Weeks 1 to 3 use the `plt.` interface only; week 4 teaches `fig, ax`; weeks 5 and 6
use `plt.` for one chart and `fig, ax` for panels. So no `fig, ax` and no `plt.subplots` in any
notebook or module of this week.

**Deliberate errors and deliberately wrong cells (A40).** Two fixed labels, the same in every week:

- A cell that raises: the markdown sentence "**The next cell raises an error on purpose.**"
  immediately before it, the comment `# Deliberate error: <what it shows>` as the cell's first line,
  and the cell tag `raises-exception` on that cell and on no other. There are exactly three such
  cells in the week: notebook 1 section 3, notebook 3 section 6 and notebook 5 section 5.
- A cell that runs but computes the wrong thing: the markdown sentence "This cell is wrong on
  purpose." before it and a comment on its first line saying what is wrong. There are three: the
  mixed-currency P/E (notebook 2 section 5), last payment over price (notebook 2 section 7) and the
  adjusted share price against the price index (notebook 1 section 6).

**Size (A39).** Every committed notebook is under 1 MB, and no cell prints more than 12 rows of a
table (use `head()`, `tail()` or a slice; charts at the default figure size, saved at `dpi=150` to
`output/` only).

**Optional material.** One whole notebook is optional this week: notebook 5, whose title is
"# 5. fpdf2 layout guide (optional)". Inside the core notebooks the only optional passage is the
openpyxl formatting cell in notebook 4 section 5, whose heading carries "(optional)". No exercise is
marked optional: the fifth exercise of each notebook stays "(Harder)". The README contents table
shows the times in two columns, "Core" and "With optional" (section 7.1).

Things week 1 does not teach and this week therefore teaches at first use: `assert` (notebook 1
section 3), `np.allclose` and `np.isclose` (notebook 1 section 5; week 1 shows `np.isclose` only
inside one exercise solution, A24), `raise` (notebook 2 section 6), `json.load` (notebook 2),
`pd.to_datetime` (notebook 2), `pd.DateOffset` (notebook 2 section 7), `resample` and `rolling`
(notebook 1), `.asof` (notebook 4 exercise hint), `io.StringIO` (notebook 4), marker-only plotting
(`linestyle=""`, notebook 4), a web request with an identifying `User-Agent` and choosing a
`read_html` table by its content (notebook 4 section 7).

**This week owns four first uses for the whole course (A3, cross-check default D5).** `assert`,
`raise`, `pd.DateOffset` and the polite web request are taught here from nothing, and later weeks
only remind and point back, by these exact references: "you first used `assert` in week 2 notebook
1" (week 3 then turns asserts into `pytest` tests); `raise` in week 2 notebook 2 section 6;
`DateOffset` in week 2 notebook 2 section 7; the `User-Agent` and select-by-content pattern in week 2
notebook 4 section 7. Week 6 also points to notebook 1 section 4 for what `Close` means and to
notebook 1 section 5 for annualising (A16, A36). Builders must therefore keep these section numbers,
teach each of the four completely enough to be pointed at, and not move them. The cross-check's
default list for week 2 is: `assert`, `raise`, `resample`, `rolling` (first look), adjusted prices.
Nothing here teaches `zip`, `enumerate`, classes (beyond the recipe), `shift`, `fig, ax`, `axis=`,
`brentq` or `pytest`: they belong to weeks 3 to 5. Notebook cells this week do not use them; module
code avoids them where a plain form exists (for example an inner join with `DataFrame.join` or
`dropna()` in place of `pd.concat(..., axis=1)`).

### 4.1 `1_prices_and_returns.ipynb` (100 minutes)

**Objectives.** Load and select from a date-indexed price table; explain `Close` and `Adj Close` and
what yfinance returns by default; compute returns and cumulative returns; align two series and
rebase them to 100 to chart a share price against the S&P/ASX 200; change frequency with `resample`; use a
rolling window; write a check with `assert`.

**Before you start.** FM_intro notebook 8 (DataFrames, `loc`, `pct_change`, rebasing, `savefig`),
notebook 9 section 5 (yfinance, two-level columns, the fallback pattern), notebook 6 section 11
(importing your own module).

| # | Section | Worked example |
|---|---|---|
| 1 | The data for this week | Why a snapshot (reproducible, runs offline, Yahoo rate limits). `prices = pd.read_csv("data/prices_close.csv", index_col="Date", parse_dates=True)`; shape (2546, 3); `head()`; the index is a `DatetimeIndex`. Name the three series; `^AXJO` is Yahoo's symbol for the S&P/ASX 200 and the caret marks an index. Whether it is a price index is stated only as an observation from this data ("it behaves as a price index here", shown in section 4) unless the builder confirms it against S&P Dow Jones Indices and cites the page (A35). Point to `data/README.md`. |
| 2 | Selecting by date | `prices.loc["2024"]`, `prices.loc["2026-06"]` (21 rows), `prices.loc["2026-06-01":"2026-06-30", "CBA.AX"]`, `prices.index[-1]`, `prices["CBA.AX"].idxmax()` (2025-06-25, 191.40). Recall that label slices include both ends. **Predict 1:** how many rows does `prices.loc["2020-03-23":"2020-03-27"]` return? (5: Monday to Friday, no holiday.) |
| 3 | Missing values and alignment; `assert` | `prices.isna().sum()` shows 3 for `^AXJO`; display the three rows; the last one is today's partly formed row. `aligned = prices.dropna()` (2,543 rows). Say why this notebook drops rather than fills (a comparison should use days on which both traded; FM_intro's `ffill` suits a single series). Teach `assert condition, "message"` in three short cells: a passing check (`assert aligned.isna().sum().sum() == 0`), `assert len(aligned) == 2543`, and one deliberate error labelled as section 4.0 fixes (`assert len(aligned) == 2546, "expected every row to survive"`, tagged `raises-exception`); read the `AssertionError` and its message together. State the rule for the course: every model gets at least one check against a value you already know. This is the first `assert` of the whole course and later weeks point here (A3), so the three cells and the rule stay in this section. |
| 4 | Two kinds of closing price | Load `prices_adj_close.csv` as `adjusted`. CBA on 2016-12-01: 79.53 against 52.2917; equal on the last day. Explain: `Adj Close` rescales past prices so that percentage changes include dividends; `Close` is adjusted for share splits only. Ten-year change: CBA +100.4% (close) and +204.8% (adjusted); BHP +153.2% and +396.2%; the index +61.4% both ways: in this data `^AXJO` has the same `Adj Close` as `Close` on every day (`assert` it), which is how a price index, one that leaves dividends out, behaves. Then "what yfinance returns by default": a markdown code block and an `if USE_LIVE_DATA:` cell showing that `yf.download("CBA.AX", ...)` with no other arguments returns a column called `Close` that holds the adjusted price (`auto_adjust=True`), and that `auto_adjust=False` returns both columns. Table "which series for which job": price chart with price targets, or comparison with a price index: `Close`, labelled "price return"; performance including dividends: `Adj Close`, labelled "total return", compared only with a total-return (accumulation) index. Caution box: data vendors also adjust `Close` for some capital events, so check anything that matters against the company's or the exchange's record. Finish with `from market_data import load_prices` (read the file first; one sentence on the `DATA_DIR` line) and `assert load_prices().equals(prices)`. Week 6 points to this section when it meets an adjusted series called `Close` (A16), so the sentence "with `auto_adjust=False`, `Close` is the unadjusted price and `Adj Close` the adjusted one" appears here in those words. |
| 5 | Returns | `returns = aligned.pct_change().dropna()`. Cumulative return two ways: `aligned.iloc[-1] / aligned.iloc[0] - 1` and `(1 + returns).prod() - 1`; `assert np.allclose(...)`, with `np.allclose` and `np.isclose` taught here at first use in three sentences and one cell: computers store decimals approximately, so `0.1 + 0.2 == 0.3` is `False`; `np.isclose(a, b)` asks whether two numbers agree to a small tolerance, and `np.allclose` asks it of every element at once; from here on every check of a computed number uses one of them (A24). **Predict 2:** `(1 + pd.Series([-0.5, 0.5])).prod() - 1` (-0.25, not 0: returns compound, they do not add). Annualised volatility: recall the one line from FM_intro notebook 8 (`returns.std() * np.sqrt(252)`, sample standard deviation, 252 trading days in a year by convention), then say why the square root in two sentences (A15): "If daily returns are uncorrelated with one another, the variance of a sum of them is the sum of their variances, so a year's variance is 252 times a day's. Volatility is the square root of variance, so the yearly figure is the daily figure times the square root of 252." Weeks 4 to 6 point back to these two sentences. Results 27.2%, 22.2%, 14.7%, printed with the sample named (daily simple returns of `Close`, 1 December 2016 to 21 December 2026), because later weeks get other figures for BHP from other samples (A16); correlations with the index 0.63 and 0.73. |
| 6 | Rebasing and relative performance | `rebased = aligned / aligned.iloc[0] * 100`; line chart of the three series titled "Price return, rebased to 100 on 1 December 2016", y label "Rebased price (1 Dec 2016 = 100)", saved to `output/relative_performance.png`. Last values 253.2, 200.4, 161.4. Relative performance as a ratio: `rebased["CBA.AX"] / rebased["^AXJO"] * 100`, with the sentence "relative return is the ratio minus one, not the difference between the two lines". Then the unfair version, in a cell labelled "This cell is wrong on purpose.": CBA `Adj Close` rebased ends at 304.8 against the price index at 161.4; say why this flatters every dividend payer. Then `from market_data import rebase` and `assert rebase(aligned).iloc[0].eq(100).all()`. |
| 7 | Changing frequency with `resample` | `monthly = aligned.resample("ME").last()` (121 rows; labels are calendar month ends even when the last trading day is earlier; `"ME"` and `"YE"` replace the older `"M"` and `"Y"`). `monthly_returns = monthly.pct_change().dropna()`; CBA's best and worst months. `aligned.resample("YE").last().pct_change()` as a table of calendar-year price returns in per cent. Check: `assert np.allclose((1 + monthly_returns).prod() - 1, monthly.iloc[-1] / monthly.iloc[0] - 1)`. |
| 8 | A first rolling window | `ma_200 = aligned["CBA.AX"].rolling(200).mean()`; the first 199 values are missing; first valid date 2017-09-19; chart of price and moving average; last value 166.01. Rolling 21-day volatility of CBA returns, annualised: peak 110% on 2020-04-06, last 26.4%. State that a rolling window at date t uses only rows up to t. One sentence: week 4 turns such windows into trading rules; here they only describe. **Predict 3:** the five values of `pd.Series([1, 2, 3, 4, 5]).rolling(3).mean()` (NaN, NaN, 2, 3, 4). |

**Your turn.**
1. BHP's close on the last trading day of FY2026 and the number of trading days in FY2026 (1 July 2025 to 30 June 2026). Tests date slicing.
2. BHP's five-year price return and total return to the last aligned date, and the difference between them. Tests `Close` against `Adj Close`.
3. Rebase CBA and `^AXJO` to 100 at the first trading day of FY2026, chart FY2026, label it as price return, save to `output/`. Tests alignment, rebasing, `savefig`.
4. Calendar-year returns of `^AXJO`; name the worst year (2018, -6.9%); assert that compounding the yearly returns reproduces the return from the end of 2016. Tests `resample` and `assert`.
5. (Harder) 50-day and 200-day moving averages of BHP; on what fraction of days where both exist was the 50-day above the 200-day? Tests `rolling`, boolean arithmetic, handling the missing start.

**Sanity checks (asserts).** No missing values after alignment; row count 2,543; loader equals the CSV; two cumulative-return methods agree; rebased first row is 100; compounded monthly returns equal the month-end price ratio.

**Threads.** Checking a model: `assert`, `np.isclose` and `np.allclose` are introduced here and used in every later notebook of this week and of the course. Numerical solving: none. AI: none (the week's section is in notebook 3).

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
| 1 | Where fundamentals come from | yfinance is an unofficial wrapper around Yahoo's website, not an API Yahoo supports; `.info` is the call most often refused; field meanings have changed between versions. So this notebook reads the snapshot retrieved on 23 December 2026 and shows each live call in an `if USE_LIVE_DATA:` cell. Rule: check any figure that matters against the company's own results announcement. |
| 2 | Reading an income statement | `income = pd.read_csv("data/BHP_AX_income.csv", index_col="item")`; shape (53, 5); rows are line items, columns are financial year ends, newest first; `income.columns = pd.to_datetime(income.columns)`; `list(income.index)[:15]`; `income.loc["Net Income"]`; `.iloc[0]` is FY2026: 9,833,000,000. Note the mostly empty oldest column. Then `load_statement("BHP.AX", "balance")` and `load_statement("CBA.AX", "income")`: a bank has no `Total Revenue` value, so never assume a row exists. Australian financial years mostly end on 30 June. |
| 3 | Company information is a dictionary | `json.load` in three lines, then `info = load_company_info("BHP.AX")`. A table of the fields kept, with meaning and trap: `currency` AUD (trading), `financialCurrency` USD (reporting); `dividendYield` 4.2 is a percentage number while `trailingAnnualDividendYield` 0.0299 is a fraction; `lastDividendValue` is one payment; `trailingEps` is in the trading currency, unlike the statements; `targetMeanPrice` is the analysts' consensus, not your target; `recommendationMean` runs from 1 (strong buy) to 5 (strong sell). |
| 4 | EPS and P/E for a company that reports in AUD | Write `calculate_eps` and `calculate_pe_ratio` with docstrings. CBA: 10.866bn / 1,671,830,607 = 6.4995, against the statement's `Diluted EPS` 6.49 (weighted average diluted shares; use the statement row when it exists). Price is the last close in notebook 1's table, 158.74 on 22 December 2026; P/E 24.5, labelled "P/E, last financial year, diluted EPS". Check: `assert abs(simple_eps / 6.49 - 1) < 0.01`. |
| 5 | Currency: the BHP trap | Naive P/E 57.55 / 1.932 = 29.79, in a cell labelled "This cell is wrong on purpose.": an AUD price over a USD EPS. **Predict 1:** AUDUSD is 0.68; is US$1.93 more or less than A$1.93? (More: about A$2.84.) `usd_to_aud`; which rate: income-statement items at the average rate over the financial year (0.6787 from `load_fx().loc["2025-07-01":"2026-06-30"].mean()`), balance-sheet items at the balance-date rate (0.68824). EPS A$2.847, P/E 20.2. Reconcile with an independent source: Yahoo's `trailingEps` 2.85 and `trailingPE` 20.28 (computed by Yahoo at 57.81). `assert 19 < pe < 22`; `assert np.isclose(usd_to_aud(0.68, 0.68), 1.0)`. Rule box: read `currency` and `financialCurrency` first; label every figure with its currency and date. Market capitalisation (price x shares, A$292.5bn) is in AUD while net debt (US$4.29bn) is not: convert before adding. Close with "BHP is not the only ASX company that reports in a currency other than the one its shares trade in: read `financialCurrency` for your own company." No other company is named unless the builder confirms its reporting currency from the company's latest annual report and cites it (A35: the review's "CSL and ResMed" was not rechecked). |
| 6 | Trailing and forward P/E; "not meaningful" | Trailing: price over the last twelve months' EPS (here the last financial year, stated as an approximation). Forward: price over forecast EPS (analysts' consensus `forwardEps`): BHP 16.1, CBA 23.6. Always say which. Introduce `raise ValueError(...)` (how a function refuses bad input) in two cells: a three-line function that raises, and a call that triggers it inside `try` / `except ValueError` so the notebook keeps running and the message is printed (week 1 taught `try` and `except`). It is then used in `calculate_dividend_yield`. This is the first `raise` of the course and week 3 points here (A3). A P/E on zero or negative earnings is not meaningful: `calculate_pe_ratio` returns `None`, `describe_pe` gives `"n/m"`, and `"n/a"` when an input is missing. **Predict 2:** what does `calculate_pe_ratio(40.0, -2.0)` return? (`None`, not -20.) |
| 7 | Dividend yield over twelve months | `dividends = load_dividends("CBA.AX")`; `tail(4)`. Wrong (cell labelled "This cell is wrong on purpose."): last payment over price, 2.70 / 158.74 = 1.70%. Right: `calculate_trailing_dividends(dividends, as_at)`, with `pd.DateOffset(months=12)` taught at first use in one short cell and two sentences (`as_at - pd.DateOffset(months=12)` is the same calendar day a year earlier, which subtracting 365 days does not give in a leap year; week 4 points back here, A3): 2.35 + 2.70 = 5.05, yield 3.18%. BHP: 2.4184, 4.20%. Note that the live `Ticker.dividends` index carries a time zone, which the loader removes. Franking in one paragraph and one function: a fully franked 4% yield grosses up to 5.71% at a company tax rate of 30%, where the 30% is called "an illustrative rate" in the text unless the builder confirms the rate and the formula against the ATO and cites the page (A35); Yahoo does not report franking, so it comes from the company's dividend announcement. |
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
| 6 | Terminal value | Gordon growth: 75.072 x 1.025 / (0.09 - 0.025) = 1,183.83 at the end of FY2031; PV 769.41; 75% of enterprise value. Growth must be below the discount rate and should not exceed long-run growth of the economy: a deliberate error cell, labelled and tagged as section 4.0 fixes, calls `terminal_value(75.07, 0.09, 0.10)`. Known value: `assert np.isclose(terminal_value(100, 0.10, 0.0), 1000)` (a level perpetuity). **Predict 1:** if terminal growth rises from 2.5% to 3.5%, does the terminal value rise by about 1%, about 5% or about 20%? (19%.) |
| 7 | From enterprise value to value per share | 1,025.66 less net debt 300 = 725.66, over 200 million shares = A$3.63; price A$3.30. `dcf_valuation` returns the dictionary. Known value for the whole function: a level 100 for ever at 10% is worth 1,000: `assert np.isclose(dcf_valuation([100] * 5, 0.10, 0.0, 0, 1)["enterprise_value"], 1000)`. |
| 8 | Sensitivity table | Two nested `for` loops fill a DataFrame (WACC down, growth across); display rounded to 2 dp; then `sensitivity_table`. Asserts: base-case cell equals `value_per_share`; value falls as WACC rises (`(table.diff().dropna() < 0).all().all()`). Reading: A$2.53 to A$5.69, so a valuation is a range. **Predict 2:** which moves value per share more, WACC up half a point or growth down half a point? (WACC: 3.26 against 3.34.) Reverse question: what growth does the A$3.30 price imply at 9% WACC? Between the 1.5% and 2.0% columns; a loop over `np.linspace(0.01, 0.03, 201)` finds 1.93%. One sentence: week 3 introduces `scipy.optimize.brentq`, which solves this kind of equation in one call. No SciPy is imported this week (cross-check default D6, A23). |
| 9 | Using AI well | The week's one section, heading exactly `## 9. Using AI well`, about 15 minutes, in the course's fixed four-part format (below). |
| 10 | From value today to a price target | A sell-side target is usually a price twelve months ahead. One common approach: value per share grown at the cost of equity less dividends expected over the year: 3.6283 x 1.106 - 0.16 = 3.8529, rounded to the cent as a published target is: A$3.85 (`target = round(dcf.target_price(...), 2)`). From the rounded target: implied price return 16.7%, plus expected dividend yield 4.8%, total 21.5% (unrounded, the figures would be 16.8% and 21.6%; section 3.6). Rating scales differ between firms and every report must define its own; this notebook uses Buy above 15%, Sell below 0%, Hold between. `target_price`, `implied_total_return`, `rating_from_return`. |
| 11 | The module | `import dcf` and reproduce sections 3 to 10 in about eight lines; `assert` the value per share to 1e-9. |

**"Using AI well" section (the only one this week; A11 and cross-check Part 3.2).** The same
template is used in every week: four parts with exactly these bold labels, in this order, then one
closing line. No AI tool is run in the notebook; the section is prose, two quoted prompts and the
check cells.

1. **The task.** One function from this week, named with its full signature:
   `sensitivity_table(cash_flows, wacc_values, growth_values, net_debt, shares)`.
2. **How to specify it.** What goes in, with types and units (cash flows as a list of A$ million at
   the end of years 1 to n; rates as decimals; shares in millions); what comes out (a DataFrame, WACC
   as index, growth as columns, value per share in A$); the method in one line (present value of the
   cash flows plus a Gordon terminal value on the last one, discounted n years, less net debt, over
   shares); the edge case (growth at or above WACC gives NaN, not an error); what not to do (no new
   libraries, no changes to existing code). Shown as one weak prompt ("write a DCF sensitivity table
   in Python") beside one specified prompt of about six lines, both as quoted blocks.
3. **A known value to check against.** Written as `assert` lines **before** the assistant is asked:
   the base-case cell (9.0%, 2.5%) must be 3.6283; the corners (8.0%, 1.5%) 3.8060 and (10.0%, 3.5%)
   3.4583; and a level 100 for ever at 10% with no debt and one share must be 1,000 (the level
   perpetuity). The notebook runs these asserts against `dcf.sensitivity_table`, so the cell executes
   and shows what a passing check looks like.
4. **When it fails.** Do not paste the error back and hope. Shrink to the smallest case that fails;
   compare intermediate numbers (terminal value 1,183.83, its PV 769.41) with this notebook; name
   this week's usual faults (discounting the terminal value one year too many or too few, treating
   rates as percentages, using mid-year timing unasked); give the assistant the failing check and its
   output; keep nothing you cannot explain line by line.

Closing line, word for word: "Say in your submission how you used the assistant: see the AI policy in
the README."

**Your turn.**
1. Rerun the valuation with an EBIT margin of 13%. Tests using the functions end to end.
2. Add a lease liability of A$60 million to the bridge; value per share becomes A$3.33. Tests the enterprise-to-equity bridge.
3. Mid-year convention: discount each cash flow at t - 0.5 and the terminal value at 4.5 years; enterprise value becomes 1,070.82, which is the base case times 1.09 ** 0.5. Assert that. Tests timing.
4. A one-way table of value per share for EBIT margins from 10% to 14% in steps of 1 point. Tests building a table alone.
5. (Harder) Show that the Gordon terminal value equals the present value at FY2031 of 200 further years of cash flows growing at 2.5%, to within 0.01%. Tests what the formula stands for.

**Sanity checks.** As listed in sections 4 to 8 and 11, plus `assert inputs["terminal_growth"] < wacc_value`.

**Threads.** Checking a model: known-value asserts at each step. Numerical solving: the reverse question, by grid, with the pointer to week 3 (no SciPy this week; the cross-check accepts this reading of C15 with no change to the register, A34). AI: section 9.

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
| 5 | Writing to Excel | `table.to_excel("output/kjl_sensitivity.xlsx", sheet_name="Sensitivity")`; several sheets with `with pd.ExcelWriter("output/kjl_valuation.xlsx") as writer:`; read back and `assert np.allclose`. Then one cell under the sub-heading "Formatting the workbook (optional)": six lines of openpyxl to set a column width and a number format. What you wrote holds values, not formulas. |
| 6 | A CSV with dates: price targets | `targets = pd.read_csv("data/kurrajong_price_targets.csv", parse_dates=["date"], index_col="date")`; `dtypes`. What a price-target history is and that this one is invented and labelled illustrative. Plot `load_fictional_prices()` with the targets as diamonds (`plt.plot(targets.index, targets["target_price"], linestyle="", marker="D")`), currency on the axis, "fictional company, illustrative data" in the title; save to `output/`. Targets and prices must be on the same basis: dollars, unadjusted close. |
| 7 | A table from the web, politely | Rules as a short list: use an API or a file download when one exists; read the site's terms and `robots.txt`; send a `User-Agent` that says who you are; ask once and keep a copy; cite the source and the date in your report; pick the table by its content, never by its position on the page. Show (in an `if USE_LIVE_DATA:` cell) that `pd.read_html(ASX200_URL)` is refused with HTTP 403 because pandas does not identify itself. Then the function, built in cells and afterwards imported as `market_data.fetch_table`: `requests.get(..., headers={"User-Agent": ...}, timeout=30)`, `raise_for_status()`, `pd.read_html(io.StringIO(response.text), match="Company")`, choose the table whose columns include `Code` and `Company`; `except requests.RequestException` falls back to the committed copy. Default path: `constituents = load_asx200_constituents()` (200 rows). Add `constituents["ticker"] = constituents["Code"] + ".AX"`; count companies by `Sector` with `groupby`. Caveats: Wikipedia is not the index provider and can be out of date; the market-capitalisation column is whatever the page showed on the retrieval date; the committed copy was retrieved on 23 December 2026 and a report that uses it names the source and the date (the licence, CC BY-SA, is named only if the builder confirms it against Wikipedia's terms of use, section 9). This section is the course's first polite web request: week 4 notebook 4 section 2 points here and uses the same header pattern and the same select-by-content rule (A3), so both are shown in full. |

**Your turn.**
1. Build a `{label: value}` dictionary from the `Inputs` sheet; recompute the cost of equity from its three inputs and assert it equals the sheet's 0.106. Tests reading by label.
2. From the `DCF` sheet compute EBIT / revenue for each forecast year and assert every value is 0.12. Tests row selection and alignment.
3. Write notebook 1's month-end prices and monthly returns to one workbook with two sheets in `output/`; read both back and assert the shapes. Tests `ExcelWriter`.
4. For each price target find Kurrajong's close on the target date (hint: `prices.asof(date)`), compute target / price - 1, and say which target implied the largest gain. Tests dated CSV against a price series.
5. (Harder) From the constituents table: total market capitalisation by sector, largest first, and BHP's share of the Materials total; add one sentence on why these figures are only indicative. Tests `groupby` on a web table and judgement about the source.

**Sanity checks.** Sheet names; WACC cell 0.09; Python against workbook (FCFF, value per share, sensitivity grid); Excel round trip; constituents table has 200 rows and the two required columns.

**Threads.** Checking a model: two independent implementations must agree, and what agreement does not show. Others: none.

### 4.5 `5_fpdf2_layout_guide.ipynb` (optional; 45 minutes)

**Optional notebook (cross-check Part 2).** Title: "# 5. fpdf2 layout guide (optional)". The first
paragraph after the title says: "This notebook is optional. Notebook 6 builds the report by calling
functions that are already written, so you can do the week without it. Read it when your team builds
its own report, or now if you will take the layout workstream." It keeps the full notebook template
(objectives, a predict prompt, five exercises with executed collapsed solutions, recap and next),
and nothing in it is cut. Its "Next" says notebook 6. No core notebook depends on having read it.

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
| 5 | Characters the built-in fonts cannot print | A deliberate error, labelled and tagged as section 4.0 fixes: a sentence with curly quotes and a long dash raises `FPDFUnicodeEncodingException`. Fix with `clean_text`. Mention `add_font` with a TrueType file as the alternative, without using it. |
| 6 | `report_tools.py` | The finished versions; import and rebuild the section 4 page in a few lines. |

**Your turn.** (1) Add the date, right aligned, to the header. (2) Draw the `Valuation` sheet as a two-column table with right-aligned values to 1 dp. (3) A three-column strip of key figures (price, target, rating). (4) Take the footer text from a variable and confirm it appears on every page of a three-page file by opening it. (5) (Harder) Shade the base-case cell of the sensitivity table (`row.cell(text, style=FontFace(fill_color=...))`).

**Sanity checks.** Each output file exists and is not empty (`os.path.getsize(path) > 0`); page counts as stated.

**Threads.** Checking: file and page-count asserts. Others: none.

### 4.6 `6_building_the_report.ipynb` (80 minutes)

**Objectives.** List what an equity research report contains; assemble inputs from files into
tables, a chart and text; build a two-page PDF with one function call; check a report before it
leaves your hands; say what the assessed task asks beyond this example.

**Before you start.** Notebooks 1 to 4; FM_intro's team exercise (`EAR_generator` and
`build_report(ticker, commentary_text, chart_path)`) and its two fpdf2 guides, which this notebook
extends. Notebook 5 is optional: this notebook uses the helpers it explains (`ReportPDF`,
`add_dataframe_table`, `format_numbers`, `clean_text`) and says what each does in a sentence where it
is first called, with "notebook 5 shows how it is built" as the pointer.

| # | Section | Content |
|---|---|---|
| 1 | What a research report contains | Two short paragraphs on buy-side and sell-side analysts (salvaged from the old lecture, with the sentence about investment banking replaced by: research is kept separate from a firm's corporate advisory work by information barriers and conflict rules). Then an annotated list, each item tagged with the notebook that produces it: company, code, date and price as at; rating and its definition; 12-month target and implied return; thesis in a few bullets; key-data box; forecast table; valuation method and assumptions with sensitivity; price chart against the index with past targets; key risks; sources; disclaimer and holdings statement. |
| 2 | The disclaimer | Why a student report carries one and is never published; the `DISCLAIMER` text; a sentence that this is general information from the course, not legal advice. |
| 3 | Gathering the pieces | `load_fictional_company()`, `load_fictional_prices()`, `load_prices(["^AXJO"])` cut to the same dates, `load_price_targets()`, the four workbook sheets, the commentary file, `load_asx200_constituents()`. |
| 4 | Key data and ratios | With `ratios.py`: price A$3.30 (30 June 2026), market capitalisation A$660m, enterprise value A$960m, trailing P/E 12.1x, forward P/E 11.0x, trailing dividend yield 4.5%, ROE 8.8%, 52-week closing range A$2.56 to A$3.41. One-column DataFrame of strings. Asserts tie each figure back to section 3.6. |
| 5 | Valuation block | Read `Valuation` and `Sensitivity` from the workbook; `target_price` rounded to the cent (A$3.85; `round(..., 2)`, section 3.6), `implied_total_return` from the rounded target (21.5%), `rating_from_return` (Buy). `assert np.isclose(valuation_sheet.loc["Value per share (A$)", "Value"], dcf_result["value_per_share"])`. |
| 6 | The chart | Build it in cells: inner-join the two series, rebase the index to the share's first close (it ends at 2.17 against the share price of 3.30), plot both in dollars, add past targets as diamonds, title "Kurrajong Logistics (fictional): share price, S&P/ASX 200 rebased, and past price targets. Price return." Then the same through `save_price_chart(...)` to `output/kjl_price_chart.png`. **Predict 1:** if the index were rebased to 100 instead, what would the chart look like? (The share price would be a flat line near the bottom; that is why the index is rebased to the share price.) |
| 7 | Text | Read `data/kurrajong_commentary.txt`, `clean_text`, split into thesis, valuation and risks paragraphs. |
| 8 | Assembling | Build the `content` dictionary (the nineteen required keys plus `company_note="fictional company"` and `sector_table_source`, section 3.4; `tests/kurrajong_content.py` is a working example), then the PDF step by step, then `build_report(content, "output/KJL_report.pdf")`. The step-by-step part starts by showing the `ReportPDF` block from `report_tools.py` as a recipe, in three sentences that a student who skipped notebook 5 can follow: fpdf2 calls functions named `header` and `footer` on every page; the block `class ReportPDF(FPDF):` is how you supply them, "an FPDF with two extra functions"; week 3 teaches classes properly and returns to this block, so for now copy it (cross-check default D7, A4). Layout: header "Kurrajong Logistics Limited (KJL), fictional company. As at 30 June 2026."; page 1: title line; a strip with rating, price, target and implied total return; two columns (left: investment view and thesis; right: key-data table); the chart at full width; page 2: forecast table; valuation table and sensitivity table side by side; key risks; sector table (number of S&P/ASX 200 companies by sector) with its source line; sources; holdings statement. Footer on both pages: `DISCLAIMER` and page numbers. `assert pdf.page_no() == 2`. No number is typed into the layout code: every figure comes from a variable. |
| 9 | Before a report leaves your hands | A checklist run as asserts or by eye: figures in the tables equal the workbook's; every money figure has a currency; the as-at date is printed; the chart says price return and the targets are labelled illustrative; sources are listed; the disclaimer is on every page; the notebook runs from a fresh kernel. |
| 10 | How this maps to the assessed task | A table: left, what this notebook did for a fictional company with supplied files; right, what the team must produce itself for its allocated company (real prices and statements with the currency checked, its own Excel DCF, its own illustrative target history, its own commentary, its own module, its own layout). No code. Link to `task_sheet.ipynb`. |

**Your turn.** (1) Change the rating scale to Buy above 20% and Sell below -5%, update the definition text, rebuild. (2) Add a second chart to page 2: the ratio of the share price to the index, rebased to 100. (3) Add trailing dividends per share and payout ratio to the key-data table. (4) Make the holdings statement and the as-at date arguments of your own wrapper function and rebuild as at 31 December 2025 with every series cut at that date. (5) (Harder) Add a column of forecast growth rates (per cent, 1 dp) to the forecast table and keep the page count at two.

**Sanity checks.** Chart file exists; report file exists, is larger than 20 KB and has two pages; key figures equal section 3.6.

**Threads.** Checking: section 9. Others: none (the AI section is not repeated).

**Recap and next.** "Next" names two things, in this order (A28): `task_sheet.ipynb`, the assessed
team task that this notebook prepares for; then week 3, FM_yield_curve, which treats discounting
properly and explains what the `class` block was.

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
| `USE_LIVE_DATA` | `False` by default; guards every network cell (`if USE_LIVE_DATA:`). The loaders' own argument is `live` |
| `path` | a file path string |

**Symbols** (markdown formulas): price `P`; return `r_t = P_t / P_(t-1) - 1`; free cash flow to the
firm `FCFF_t`; discount rate `WACC`; cost of equity `k_e`; pre-tax cost of debt `k_d`; tax rate
`tax_rate`, written out in full in every formula because `t` is the year index in
`cf_t / (1 + rate) ** t` (A18), so the WACC formula reads
`WACC = w_e * k_e + (1 - w_e) * k_d * (1 - tax_rate)`; terminal growth `g`; terminal value `TV_n = FCFF_n (1 + g) / (WACC - g)`; enterprise value `EV`.
Week 1 uses `r` for a rate and `sigma` for volatility; both keep those meanings. Discounting this
week is annual, `1 / (1 + rate) ** t`; week 3 moves to continuous zero rates and says so.

**Words.** "Share" and "share price", not "stock" (A41). "Rebased price", never "index", for a series
divided by its first value (A17: week 4 uses the same term and rebases to 1; week 1's axis label
"Index (first day = 100)" is an FM_intro matter for the owner, cross-check O16). "Maturity" is not
used this week.

**Glossary additions for the README** (week 1 terms are not repeated):

| Term | Meaning in this course |
|---|---|
| **close** and **adjusted close** | The closing price, adjusted for share splits only; and the same series rescaled so that percentage changes include dividends. yfinance returns the adjusted series under the name `Close` unless you pass `auto_adjust=False`. |
| **price return**, **total return** | Change in price alone; change in price plus dividends. Never compare one with the other. |
| **price index**, **accumulation index** | An index of prices only; an index that also counts dividends. In this week's data the S&P/ASX 200 series (`^AXJO` on Yahoo) behaves as a price index. (The builder may write "is a price index" only after confirming it against S&P Dow Jones Indices, A35.) |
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
| E3 | `requirements.txt` (2.4): the course's core block plus this week's extras (`requests`, `lxml`, `fpdf2`, `openpyxl`); no `ipywidgets`, `textblob`; lower bounds and tested versions; no `pip install` cells |
| E4 | `fetch_table` with user agent, selection by column names, committed fallback (N4 section 7); Nasdaq example gone |
| E5 | No `input()` anywhere; parameters set in cells |
| E6 | NewsAPI example deleted |
| E7 | Loaders separate fetching from calculating; live calls only under `USE_LIVE_DATA`; `.get()`; N2 section 9 names the pattern to avoid; as-at date stamped; last price from `dropna()`ed table |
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
| E18 | `.gitignore` (2.4, the course-wide list); everything generated goes to `output/` |
| E19 | README no longer says "fork"; TS says create a new private repository; the phrase "forked repo" in the individual-marks rule is flagged in OTC |
| G1 | N6 section 8, `build_report` |
| G2 | N1 section 6 (rebasing, alignment, ratio); N6 section 6 and `save_price_chart` (index rebased to the share's first close, targets in dollars) |
| G3 | N3 section 10 (target, horizon, implied return, rating scale); N4 section 6; `kurrajong_price_targets.csv`; TS defines the term (D15) |
| G4 | N3 whole notebook; workbook structure (3.5) |
| G5 | N4 sections 2 to 4 (core); DataFrame to PDF table: used in N6 section 8 through `add_dataframe_table` (core), built and explained in N5 section 3 (optional) |
| G6 | N4 section 7; TS permitted-sources rule (D9) |
| G7 | N2 sections 1 and 2; statement snapshots |
| G8 | N2 section 3 field table; `yfinance>=1.0` with tested version noted |
| G9 | Each of N1 to N3 (core) and N5 (optional) ends by moving its functions to a module; N2 section 9 |
| G10 | No key is needed this week (said in README); `.env` ignored; pointer to FM_intro notebook 9 section 4 |
| G11 | `clean_text`: used in N6 section 7 with one sentence on why (core); the failure and the fix are shown in N5 section 5 (optional) |
| G12 | N5 sections 2 and 4 (optional notebook); N6 section 8 uses the same header, footer and two-column layout for everyone and gives the `ReportPDF` recipe in brief |
| G13 | TS: workstreams, one module per workstream, thin driver notebook, pull requests, clear notebook outputs before committing, link to FM_intro's cheat sheet. All of it is written as suggestion ("we suggest"), not as a rule or a marking criterion (A33) |
| G14 | SPX file moved to FM_options with its data notes; the CSV example is now the price-target history |
| G15 | N6 section 1; TS required-content list (D16) |
| G16 | N6 section 2; `DISCLAIMER`; TS footer rule and do-not-publish rule (D14) |
| G17 | In this week: trailing and forward multiples, market capitalisation, EV, net debt, ROE, payout ratio (exercise), franking, price and total return, rebasing, currencies, June year ends, target horizon and implied return, rating definitions, WACC, terminal value, sensitivity, risks section, disclaimer, as-at dating, source checking. Named but not taught: sector-specific valuation methods (N3 section 1), free float, gearing, half-year reporting. Not addressed: EV/EBITDA as a taught ratio (EV/EBIT is an exercise) |
| S1 | Guides deleted, FM_intro linked, one new guide (D1), marked optional for workload (cross-check Part 2) |
| S2 | Six notebooks in the order of the work: data, ratios, valuation, files, layout (optional), report |
| S3 | `API_examples.ipynb` deleted |
| S4 | API introduction removed; README and N2 point to FM_intro notebook 9 |
| S5 | TS opens with the link to the FM_intro exercise and a table of what differs (names, folders, six parts instead of three) |
| S6 | D11: self-study notebooks to the FM_intro standard; no slide metadata |
| S7 | Layout in 2.1; README reading order |
| P1 | TS rewritten (7.2) |
| P2 | TS: "internally consistent valuation with clearly stated assumptions"; DCF minimum stated; allocation question in OTC (D13) |
| P3 | Four small modules model the structure; TS gives a target layout with function names only |
| P4 | Template applied to all six notebooks, including the optional one; deliberate-error labels, size limit and switch name follow the course-wide rules in section 4.0 |
| P5 | Loaders with fallback; `fetch_table` with timeout, status check and named exceptions |
| P6 | All real examples are ASX (`BHP.AX`, `CBA.AX`, `^AXJO`); the fictional company reports in AUD |
| P7 | No legacy fpdf calls; N5 uses fpdf2 style throughout |
| P8 | N2 sections 4 and 6; parameter renamed to `eps`; labels; `None`, "n/m", "n/a"; statement `Diluted EPS` row preferred |
| P9 | N2 section 8; `average_total_assets`; ROE; note on banks |
| P10 | The course's standard AI paragraph, word for word, in README and TS (7.3); "Using AI well" in N3 section 9 in the standard four-part format; where the disclosure goes is the owner's to set, with `AI_USE.md` suggested (C5, D7, A11, cross-check O9) |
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
| X8 | Double quotes; kernel metadata `python3` (display name "Python 3") on every notebook including the task sheet, with no local paths |
| X9 | `task_sheet.ipynb`; dates, link and tutor names left to the LMS (D4) |
| X10 | Both large files leave the repo |
| X11 | README rewritten in plain prose; history untouched (C10) |
| D1 | N5 (optional); links to FM_intro at `main` (cross-check default D11) |
| D2 | Open (C11) |
| D3 | TS is the equity research report; `sami/advanced_2026` untouched; its "one pull request per milestone" structure is borrowed in TS as a suggestion only (A33) |
| D4 | `task_sheet.ipynb`; LMS placeholders |
| D5 | README and TS do not say "fork"; template repository or Classroom is in OTC |
| D6 | Unchanged text in OTC; `output/` ignored |
| D7 | Section 7.3 (the standard paragraph of cross-check Part 3.1) |
| D8 | `kurrajong_dcf.xlsx` |
| D9 | N4 section 7; TS |
| D10 | Section 2.2 (the SPX file is first copied to the coordinator's scratchpad path, then deleted here); requirements |
| D11 | Six self-study notebooks |
| D12 | Commentary replaced. `stock_market.jpg` leaves this repo; its source remains unknown for FM_intro's copy (OTC and section 9) |
| D13 | TS wording; allocation rule unchanged and flagged |
| D14 | `DISCLAIMER`; wording flagged in OTC |
| D15 | N4 section 6; example file; TS requires the "illustrative" label |
| D16 | TS required-content list (the items D16 covers); weights unchanged; the rewrite's further suggestions are labelled as suggestions and listed in OTC (A33) |

---

## 7. README and assessment material

### 7.1 README contents (builder writes prose from this list)

The section order is the course's one README order (A28), the same in all five later weeks. There is
no "What changed" or "Notes for the course owner" section: that material belongs in the pull request
description.

1. **Title and paragraph.** "FM_equity_research: data and valuation (week 2)" and one paragraph (from
   section 1), saying who it is for.
2. **Where this fits.** Week 2 of 6. Before: FM_intro. After: FM_yield_curve. Link to FM_intro's
   course map.
3. **Before you start.** FM_intro notebooks 6 to 9, the git material, and the team exercise with its
   two fpdf2 guides (linked at `main` of `howesrichard/FM_intro`, cross-check default D11).
4. **Getting started in a Codespace.** The devcontainer installs requirements;
   `pip install -r requirements.txt` if working elsewhere; choose the Python 3 kernel. No instruction
   to fork.
5. **Contents with times.** One table with two time columns, "Core" and "With optional":

   | Notebook | What it covers | Core (min) | With optional (min) |
   |---|---|---|---|
   | `1_prices_and_returns.ipynb` | one line | 100 | 100 |
   | `2_statements_and_ratios.ipynb` | one line | 100 | 100 |
   | `3_dcf_valuation.ipynb` | one line | 110 | 110 |
   | `4_excel_csv_and_web_tables.ipynb` | one line | 90 | 90 |
   | `5_fpdf2_layout_guide.ipynb` (optional) | one line, and "read it when your team builds the report" | 0 | 45 |
   | `6_building_the_report.ipynb` | one line | 80 | 80 |
   | Total | | 480 (8 hours) | 525 (8 hours 45 minutes) |

   Then, outside the table: `task_sheet.ipynb` (about 20 minutes to read; the assessed task itself is
   extra), the four modules, `data/`, `output/`, and `tools/`, described as "for maintainers: the
   scripts that built `data/` and that check the numbers quoted in the notebooks; you do not need to
   run them".
6. **Data.** Everything runs from the dated snapshot in `data/` (retrieved 23 December 2026; see
   `data/README.md`); live downloads are optional (`USE_LIVE_DATA = True`) and give different numbers;
   no API key is needed this week; keys never go in notebooks (pointer to FM_intro notebook 9
   section 4).
7. **Using AI assistants.** The standard paragraph in 7.3, word for word, and nothing else.
8. **Getting help.** Same list style as FM_intro, with: yfinance refused, set `USE_LIVE_DATA = False`;
   `ImportError: openpyxl`, install requirements; both `fpdf` and `fpdf2` installed,
   `pip uninstall fpdf` then reinstall `fpdf2`.
9. **Glossary additions** (section 5).
10. **Licence.**

### 7.2 `task_sheet.ipynb` (markdown only, kernel metadata set, no solution code)

Sections, in order:

1. **The task in one paragraph.** A team builds a program that produces an equity research report as
   a PDF for its allocated S&P/ASX 200 company. "In FM_intro you built a three-part report (title,
   commentary, chart). This assignment extends it to six parts and adds real data and a valuation."
   A two-column table lists what differs from the FM_intro exercise: notebook name (we suggest
   `analyst_report.ipynb` here; `EAR_generator.ipynb` there); inputs in `data/` (there `assets/`);
   generated files in `output/` in both.

   **Rules and suggestions (A33).** The sheet keeps two kinds of statement visibly apart. What the
   2025 sheet and the decisions register require is written as a requirement: the six features and
   their weights, the required-content list (D16), the "internally consistent valuation" reading
   (D13), the illustrative price-target history (D15), the permitted-source reading (D9) and the
   disclaimer footer with the do-not-publish rule (D14). Everything else this rewrite adds is written
   as advice, each time with the words "we suggest", is listed once in the Owner to confirm box, and
   is not a marking criterion: four or more dated targets; five or more forecast years; one branch
   and one pull request per milestone with no direct commits to `main`; every member merging pull
   requests; a report that builds with no network; the `AI_USE.md` file and its columns; the driver
   notebook's name. Dates, weights, team size and marking criteria are not changed anywhere.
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
   - DCF: an internally consistent valuation with clearly stated assumptions (D13). We suggest a
     forecast of five or more years of free cash flow, a stated discount rate with its build-up, a
     terminal value with growth below the discount rate, and a bridge to value per share. The
     criterion's own words are "extract from a DCF model built in Excel"; the sheet does not add a
     statement of what it is marked for.
   - Price targets: the team invents an illustrative history of dated targets in a CSV and labels it
     illustrative in the report (D15). We suggest four or more targets and the columns
     `date, target_price, rating`. Example format: `data/kurrajong_price_targets.csv` in the course
     repository.
   - Web content: a table obtained programmatically from a permitted source (D9). We suggest keeping
     a saved copy in the repository so the report still builds when the site refuses a request.
   - Ratios: the criterion's own words are kept: "key ratios through an API, computed in functions
     imported from a `.py` file". Whether those functions may be, or build on, the course's
     published `ratios.py`, `dcf.py` and `report_tools.py` is not answered in the sheet: it is an
     owner question, shown in the OTC box only (A32, cross-check O2). The sheet states no default.
6. **Workstreams** (not person-by-person, because team size is not this document's to set):
   A data and ratios; B valuation workbook and extract; C chart and price targets; D commentary and
   web table; E report assembly and repository lead. Each workstream owns its files and its branch.
7. **Repository layout** (a tree, introduced with "we suggest this layout"): `README.md`,
   `requirements.txt`, `.gitignore`, `AI_USE.md`, `analyst_report.ipynb` (a thin driver: imports,
   parameters, calls), one `.py` module per workstream, `data/` (commentary `.txt`, price-target `.csv`, DCF `.xlsx`, saved copies of
   downloaded data and of the web table), `output/` (ignored by git). Function names only, no bodies.
8. **How to work**: a new private repository, as the 2025 sheet says ("create a new private GitHub
   repo"), never public (D14). The rest of this section is advice: we suggest one branch and one pull
   request per milestone, reviewed by a teammate, with no direct commits to `main` after set-up;
   suggested milestones in order: (1) repository, layout and a report skeleton that builds;
   (2) data and ratios; (3) valuation extract; (4) chart; (5) text, web table and final layout.
   Advice on notebooks and git: keep code in modules, clear outputs before committing, one owner for
   the driver notebook. Link to FM_intro's git cheat sheet.
9. **A checklist before you submit**, headed "A suggested checklist. It is not the marking scheme."
   In two parts. Required by this sheet: the required content (section 4 of the sheet) is all
   present; the disclaimer is on every page; the price-target history is labelled illustrative; how
   AI was used is stated; no key or password is committed and the repository is private. Suggested:
   on a fresh Codespace, `pip install -r requirements.txt` then Run All on the driver notebook builds
   the PDF in `output/` with no errors, and from saved copies with no network; nothing is typed that
   could be computed; every figure has a currency and an as-at date; trading and reporting currency
   have been checked and the README says what was found; the chart compares like with like; no
   generated PDF is committed; every member has merged pull requests.
10. **Using AI assistants** (7.3): the standard paragraph word for word, then the one sentence on
    where the statement goes.
11. **Disclaimer and publication rule** (7.4).
12. **Permitted sources** (D9; a default list, in OTC): Yahoo Finance through yfinance for prices and
    fundamentals, with saved copies kept private in the team repository; Wikipedia with an
    identifying user agent; the company's own results announcements and annual report for checking
    figures by hand. Anything else needs the tutor's agreement.
13. **Common problems** (currency mismatch; adjusted prices against targets; `openpyxl` cached
    values; both fpdf packages installed; Yahoo refusing requests near the deadline, hence saved
    copies).

No worked solution: the sheet contains no code beyond file and function names, and every example it
points to is the fictional company.

### 7.3 AI policy paragraph (README and task sheet)

The course's one standard paragraph (A11, cross-check Part 3.1), used word for word in the README and
in the task sheet, with the week's notebook number, 3, filled in. Builders do not reword it. It is
subject to the owner's approval (cross-check O9).

> **Using AI assistants.** In week 1 you were asked not to use AI coding assistants. From week 2
> onward you may use them, for example GitHub Copilot or a chat assistant, on two conditions. You must
> understand your code and be able to explain any line of it when asked. And anything you submit must
> say how you used AI: which tool, for what, and how you checked the result. Never paste API keys,
> passwords or other people's personal information into an assistant. Notebook 3 has a short section,
> "Using AI well", on how to specify a task, check the answer against a value you already know, and
> what to do when the answer is wrong.

The task sheet adds exactly one sentence after the paragraph, saying where the statement goes. That
sentence is the owner's to set; the form recommended for the whole course is a file in the team
repository, so the sheet says: "We suggest you keep this statement in a file called `AI_USE.md` in
your team repository, as a table with the columns Date, Who, Tool, Used for, How it was checked; your
tutor will confirm the form." The README does not have this sentence. The file and its columns are a
suggestion until the owner confirms them (A33; OTC box).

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
| Reuse of course code | Not addressed | The course repository now contains working ratio, DCF and PDF helper functions (`ratios.py`, `dcf.py`, `report_tools.py`), and 20% of the marks is for ratio functions imported from a `.py` file and 20% for the PDF. May teams import or adapt the course modules in assessed work, and if so how is that marked? The sheet states no rule and no default; this box is the only place the question appears. The same question arises in week 4 for `backtest_tools.backtest_signal` (cross-check O2). One possible answer, for the owner to accept or replace: reuse is allowed if acknowledged in the team README, and the ratio criterion is assessed on functions the team wrote |
| Must the program run offline | Not addressed | The sheet only suggests keeping saved copies so the report builds with no network. Make it a requirement, or leave it as advice |
| Suggestions added by the rewrite | Not in the 2025 sheet | Written in the sheet as advice ("we suggest"), not as rules and not as marking criteria: four or more dated price targets; a forecast of five or more years of free cash flow; one branch and one pull request per milestone with no direct commits to `main`; every member has merged pull requests; the report builds with no network; an `AI_USE.md` file with the columns Date, Who, Tool, Used for, How it was checked; the driver notebook name `analyst_report.ipynb`; the suggested repository layout and workstreams. Promote any of these to a requirement, or delete it |
| Disclaimer wording | None in 2025 | Wording in 7.4 is the reviewers' reading of the general position, not legal advice; check with the university if certainty is wanted (D14) |
| AI wording and disclosure form | None in 2025 | The course's standard paragraph (7.3; C5) needs approval, and the owner chooses where the statement goes. `AI_USE.md` in the team repository is the form recommended for the whole course (cross-check O9) |
| Permitted sources | "scraped from a website" | Default list in section 12 of the sheet (D9) |

---

## 8. Build order and parallelism

### 8.0 Build rules from the coordinator (these win over anything else in this document)

- No builder runs `git commit`, `git push`, `git tag`, `git stash`, `git reset` or a checkout of
  another branch. Files are edited, renamed and deleted in the working tree only (plain `mv` and
  `rm`, not `git mv`); the coordinator commits. Each builder touches only the files its step owns.
- One shared build environment:
  `/tmp/claude-0/s/423323922360/scratchpad/work/build/FM_equity_research/venv`, created by the
  foundation step with `python3 -m venv` and holding `requirements.txt` plus `jupyter`, `nbconvert`,
  `ipykernel` and `pytest`. Notebook builders use it and do not `pip install` into it; a missing
  package is reported. `xlsxwriter` is needed only to rerun the fictional part of
  `tools/build_data.py`, which no builder needs to do because the staged files are copied.
- Executing a notebook, from the repo root:
  `<venv>/bin/jupyter nbconvert --to notebook --execute --inplace --ExecutePreprocessor.record_timing=False --ExecutePreprocessor.timeout=900 <notebook>`,
  with no `--allow-errors`. The three deliberate-error cells (section 4.0) carry the cell tag
  `raises-exception`, and no other cell does. Stored outputs are the real outputs of a fresh
  top-to-bottom run with `USE_LIVE_DATA = False` and no network.
- Kernelspec on every notebook, including the task sheet: display name "Python 3", name `python3`,
  language `python`; no local paths anywhere in the metadata.
- Every collapsed solution is executed separately by its builder (for example in a scratch copy of
  the notebook in the scratchpad) and shown to work before it is pasted in.
- Every number in prose comes from code output in the same notebook or from a committed data file,
  and matches it. No market convention, statistic, historical figure or citation is stated as fact
  unless section 9 marks it confirmed with a source, or the builder confirms it against a source and
  cites it; otherwise it is left out or worded as section 9 gives.
- Afterwards remove `__pycache__`, `.pytest_cache`, `.ipynb_checkpoints` and anything written
  outside `data/` and the gitignored `output/`.
- No secret in any file; `example_files/API_examples.ipynb` is deleted unread. No worked solution of
  the assessed task. Dates, weights, team size and marking criteria are never changed.
- Each builder's report says exactly what was run and what was not.

**Stage 0 (one builder, first).**
1. Repo housekeeping: deletions in 2.2; the SPX file is copied to
   `/tmp/claude-0/s/423323922360/scratchpad/work/spx_options_combined.csv`, the copy is verified,
   and only then is it deleted here; plain renames of the task sheet and licence;
   `requirements.txt`, `.gitignore`, devcontainer.
2. Copy the staged `data/` in unchanged and the staged `tools/make_data.py` in as
   `tools/build_data.py`; write `data/README.md` to the template in 2.3 and
   `data/kurrajong_commentary.txt` (3.7); repeat the workbook recalculation check if LibreOffice is
   available.
3. Write the four modules exactly to section 3.
4. Write `tools/check_expected_values.py` asserting section 3.6 through the modules, and run it.
   If any number differs, stop and report rather than adjust a notebook.

**Stage 1 (parallel, after stage 0).** Notebooks 1, 2, 3, 4 and 5 are independent of each other:
each reads only `data/` and the modules, and writes only to `output/` under file names that start
with the notebook's own subject (no notebook reads another notebook's output). One builder each.
The task sheet and README can be written in parallel as well (sections 7.1 to 7.5).

**Stage 2.** Notebook 6 after the modules exist; it can run alongside stage 1. Because notebook 5 is
optional, notebook 6 does not rely on it: it gives the three-sentence `ReportPDF` recipe itself
(section 4.6, row 8) and one sentence for each other helper, and leaves the full explanations to
notebook 5. The two builders do not need each other's text.

**Stage 3 (one reviewer).** In the build environment, network off: run
`python3 tools/check_expected_values.py`, then every notebook with the command in 8.0; where
possible once more in a scratch copy with `PYTHONWARNINGS=error::DeprecationWarning`, and once with
network on and `USE_LIVE_DATA = True` in a scratch copy (never in the committed notebook) to see
that the live cells work or fall back cleanly. Report which of these were and were not done. Check
cross-references ("notebook 2 section 5"), above all the four sections later weeks point to (4.0),
and that glossary terms are used as defined. Search the working tree for `fpdf` in requirements,
`input(`, `API_KEY`, `except Exception` in notebooks, single-quoted strings, `fig, ax`, `subplots`,
`LIVE =` without the `USE_` prefix, `make_data`, type hints (`->`), the word "stock" in prose, em
dashes, and any notebook over 1 MB.

---

## 9. Open questions and risks

Facts used in teaching text and their status. The rule (cross-check default D26, A35): nothing
unconfirmed is printed as fact. For each "to be confirmed" row the builder either confirms it against
the named source and cites the page in the notebook, or uses the hedged wording given in the row.
None of the "to be confirmed" rows was confirmed while this blueprint was amended.

| Fact | Status |
|---|---|
| `yf.download` and `Ticker.history` default to `auto_adjust=True`, so the default `Close` is dividend-adjusted | Confirmed by running yfinance 1.9.0 on 23 December 2026 (default `Close` equalled `Adj Close`) |
| `^AXJO` is a price index | Consistent with the data (`Adj Close` equals `Close` throughout); to be confirmed against S&P Dow Jones Indices. Until confirmed, notebook 1 and the glossary say "behaves as a price index in this data" (A35) |
| Yahoo's `Close` is adjusted for splits but not dividends; it may also be adjusted for some capital events (BHP's 2016 values looked lower than the traded price) | To be confirmed against Yahoo's help pages; the notebook words this as a caution and uses CBA for the main example |
| BHP reports in USD; CSL and ResMed also | BHP confirmed from the snapshot (`financialCurrency`). The other two were not rechecked: the names are dropped from notebook 2 section 5 unless the builder confirms each from the company's latest annual report and cites it (A35) |
| Australian company tax rate 30% and the gross-up formula | To be confirmed against the ATO. Until confirmed, the notebook text and the `calculate_grossed_up_yield` docstring call 30% "an illustrative company tax rate" and the 5.71% an arithmetic example (A35) |
| Wikipedia refuses pandas' default user agent (HTTP 403) and accepts an identifying one | Confirmed by running on 23 December 2026; `robots.txt` allowed the page |
| Wikipedia text is licensed CC BY-SA | To be confirmed against Wikipedia's terms of use. Until confirmed, notebook 4 and `data/README.md` say only that the source and retrieval date must be named and that reuse terms are on Wikipedia's site |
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
   become partly reuse. After the cross-check (A32) no default is written into the task sheet: the
   question appears only in the OTC box, with "reuse allowed if acknowledged" offered there as one
   possible answer, and it is raised with week 4's equivalent as one owner question (cross-check
   O2). The owner must rule before release. The owner may also prefer to reweight or add
   descriptors; this blueprint does not.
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
6. **Links to FM_intro.** Settled by cross-check default D11: the fpdf2 guides are linked at `main`
   of `howesrichard/FM_intro`, and the owner merges `content-review` first; the reviewed versions are
   on `content-review` until merged. A linked notebook cannot be run in this
   repo's Codespace; notebook 5's recap cell is the mitigation. If the owner prefers copies, that is
   option (b) of D1.
7. **Cross-repo actions this blueprint cannot take.** (a) FM_intro's `assets/commentary.txt` is the
   same text of unknown provenance (P14): replace it there too. (b) `stock_market.jpg` in FM_intro
   has no known source (D12). (c) FM_options must accept the SPX CSV and its data notes. (d) FM_intro
   does not teach `assert`, `raise`, `fig, ax` or `json.load`; this week teaches the first, second and
   fourth at first use and avoids the third, which week 4 teaches (A5). After the cross-check, week
   2 is the course's owner of `assert`, `raise`, `DateOffset` and the polite web request (A3), so
   those cells are not shortened. (e) FM_intro's notebook 8 axis label "Index (first day = 100)"
   should read "Rebased price (first day = 100)" (A17), and FM_intro should get the standard
   devcontainer (A9); both are in cross-check O16.
8. **Fictional name and code.** "Kurrajong Logistics Limited" and "KJL" were chosen as fictional;
   `KJL.AX` returned no data from Yahoo on 23 December 2026. A builder should search the ASX company
   list and the ASIC register for a clash before publishing and rename if needed (cross-check default
   D8). Foundation build, 23 December 2026: the ASX's own list of listed companies
   (`https://www.asx.com.au/asx/research/ASXListedCompanies.csv`, dated 24 December 2026 AEDT) has
   no code KJL and no company name containing "Kurrajong", and a web search for "Kurrajong
   Logistics" found no company of that name. The ASIC register and ABN Lookup could not be searched
   from the build environment (HTTP 403), so that half of the check is still open for the owner.
   A rename is not a one-line change: the name and code are in `tools/build_data.py`, every
   Kurrajong data file and file name, section 3.7 and all six notebooks, so a builder who finds a
   clash reports it to the coordinator and does not rename alone. If no search can be made (no
   network), the builder says so in the report and the question stays open for the owner.
9. **Snapshot ageing.** As-at dates are December 2026 (real data) and 30 June 2026 (fictional).
   Settled by cross-check default D9: all snapshots of the course are refreshed together once a year
   (here with `tools/build_data.py`), and section 3.6 is then recomputed; the notebooks quote those
   numbers in prose. Week 2's files are never refreshed alone, because weeks 4, 5 and 6 were checked
   against them (A8).
10. **Numerical-solving thread (C15).** Settled by cross-check default D6 and A34: no SciPy in
    week 2. A grid search finds the implied growth rate (1.93%) with a forward pointer to week 3's
    `brentq`, and the register needs no change. `scipy` is in `requirements.txt` only because the
    core block is the same in every week (A10).
11. **The one class.** `ReportPDF` uses a class a week before classes are taught. fpdf2 offers no
    other way to get a footer on automatically broken pages. Settled by cross-check default D7: keep
    it as a labelled recipe; week 3 refers back to it (A4). Because notebook 5 is now optional, the
    recipe is also shown briefly in notebook 6 section 8, so that every student has met the block
    week 3 refers to.
12. **Week load.** Handled as the cross-check proposes (Part 2): notebook 5 is optional, which
    brings the core to 8 hours (480 minutes; 525 with it). Nothing is deleted. Whether 8 hours of
    core plus an assessed team task is acceptable is the owner's call (cross-check O11). If more must
    go, the next candidates to mark optional are notebook 1 section 8's volatility chart, notebook 2
    section 8, and notebook 4 section 5's formatting cell (about 30 minutes), not the DCF.
13. **Slides.** If the lecture is still presented live, no slide deck now exists (D11 default). The
    notebooks can be projected; a deck would be a separate job.
14. **Maintainer dependency.** `xlsxwriter` is needed only by `tools/build_data.py` (it can write a
    formula together with its cached value; openpyxl cannot). Settled by cross-check default D10: it
    is not in `requirements.txt` and is named in the script's docstring in `tools/`.
15. **Devcontainer image and requirements bounds.** Settled by A9 and A10 (cross-check defaults D3
    and D4): section 2.4 now holds the course-wide devcontainer and the common core block.
16. **Redistribution of the committed data** (Yahoo price and statement snapshots, the Wikipedia
    table) is for the owner to confirm (cross-check O6); `data/README.md` says so.
17. **Are the lectures still presented live** (item 13) is cross-check O15.

---

## 10. Cross-check amendments: what was done

Source: `blueprints/CROSS_CHECK.md`. "Applied" means the sections named were changed. "No change
needed" means the amendment names this week only to say it already complies. Amendments that concern
other weeks only (A1, A2, A6, A13, A14, A19, A21, A22) are not listed.

| # | Subject | Outcome for week 2 | Where |
|---|---|---|---|
| A3 | First teaching of `assert`, `raise`, `DateOffset`, the polite web request | Applied: week 2 owns all four; section numbers fixed as pointer targets; `raise` and `DateOffset` each get their own short cell | 4.0; 4.1 row 3; 4.2 rows 6 and 7; 4.4 row 7 |
| A4 | Week 3 refers back to `ReportPDF` | Applied: class and method names frozen; recipe also shown in the core notebook 6 | 3.4; 4.6 row 8 |
| A5 | `fig, ax` taught once, in week 4 | Applied as the course rule: `plt.` only this week | 4.0; 3.4 |
| A7 | Same names in different weeks | Applied: `LIVE` becomes `USE_LIVE_DATA` (loaders keep `live=`); `load_prices` contract stated; docstring first lines for `load_prices` and `present_value`. No function of this week is renamed | 3; 3.1; 3.3; 4.0; 5; 7.1 |
| A8 | One download for the equity snapshots | Applied on this side: staged files copied byte for byte, never re-downloaded; retrieval date 23 December 2026 in `data/README.md` | header; 2.3; 9 item 9 |
| A9 | One devcontainer | Applied (the file already matched; the note about choice removed) | 2.4 |
| A10 | One requirements pattern | Applied: common core block, including `scipy>=1.11` and `pytest>=8`, then the extras | 2.4 |
| A11 | One AI paragraph and one "Using AI well" format | Applied: standard paragraph word for word; four bold labels and the closing line | 4.3; 7.1 item 7; 7.2 item 10; 7.3 |
| A12 | Risk-free rates | No change needed: the DCF's 4% is labelled illustrative | 4.3 row 4 |
| A15 | Why the square root of 252 | Applied: two sentences in notebook 1 section 5 | 4.1 row 5 |
| A16 | Adjusted and unadjusted closes; naming the sample | Applied: price basis in the template's fixed words; volatility printed with its sample; the sentence week 6 points to | 2.3; 3.6; 4.1 rows 4 and 5 |
| A17 | Rebasing | No change needed here; FM_intro's axis label noted as a cross-repository action | 5; 9 item 7 |
| A18 | Tax rate symbol | Applied: `tax_rate`, not `t` | 5 |
| A20 | Seeds | No change needed: seed 2027 only in the maintainers' script, through `np.random.default_rng` | 2.3 |
| A23 | `brentq` chain | No change needed: grid search with the forward pointer | 4.3 row 8 |
| A24 | Small first-use gaps | Applied: `np.isclose` and `np.allclose` taught in notebook 1 section 5; "no type hints" rule added | 3; 4.0; 4.1 row 5 |
| A25 | Test configuration | Not applied: week 2 has no `tests/` folder and `pytest` is taught in week 3; the expected-values check stays a script and the README gives no `pytest` command | 2.1 |
| A26 | Data-building script | Applied: `tools/build_data.py`; README says `tools/` is for maintainers | 2.1; 2.3; 7.1 item 5 |
| A27 | `.gitignore` | Applied: course-wide core list | 2.4 |
| A28 | README order; "Next" of the last notebook | Applied | 7.1; 4.6 |
| A29 | Snapshot policy and `data/README.md` | Applied: template adopted; `USE_LIVE_DATA` | 2.3; 4.0 |
| A30 | Hidden solutions | No change needed | 4.0; 7.2 |
| A31 | Numbering, folders, modules | No change needed | 2.1 |
| A32 | Published code against assessed criteria | Applied: no reuse rule or default in the task sheet; the question is in the OTC box only | 7.2 item 5; 7.5; 9 item 2 |
| A33 | Task-sheet requirements beyond the register | Applied: the seven added items are worded "we suggest" and listed in the OTC box | 7.2 items 1, 5, 7, 8, 9; 7.3; 7.5 |
| A34 | Departures from the register | No change needed: no SciPy in week 2 is accepted with no register change | 4.3 |
| A35 | Statements to confirm or soften | Applied as softening: company tax rate "illustrative"; CSL and ResMed dropped; `^AXJO` "behaves as a price index in this data". Each may be stated as fact only by a builder who confirms and cites it | 3.2; 4.1 rows 1 and 4; 4.2 rows 5 and 7; 5; 9 |
| A36 | Week 6 pointers to week 2 | Applied on this side: notebook 1 sections 4 and 5 fixed as targets | 4.0 |
| A37 | Illustrative share prices in weeks 3 and 6 | No change here: this week supplies the two closes (57.55 and 158.74 on 22 December 2026) if those weeks adopt them | 3.6 |
| A38 | Licence and CODEOWNERS location | No change: `LICENSE` at the root, `.github/CODEOWNERS` kept; owner may align | 2.2 |
| A39 | Notebook size | Applied: under 1 MB, at most 12 table rows per cell | 4.0 |
| A40 | Deliberate-error labels | Applied: both fixed labels; the cells listed | 4.0 and the notebook rows |
| A41 | "Share", not "stock" | Applied in prose; `save_price_chart` keeps its argument names | 3.4; 4.0; 4.6; 5 |
| Part 2 | Workload and optional marking | Applied: notebook 5 optional; README table with "Core" and "With optional" columns; core 480 minutes | 1; 2.1; 4.0; 4.5; 7.1 item 5 |
| Part 3.3 | `data/README.md` template | Applied | 2.3 |

Cross-check defaults (section 4.2 of the cross-check) that touch this week: D3 devcontainer image
(applied, 2.4); D4 requirements (applied, 2.4); D5 what earlier weeks teach (applied, 4.0); D6 no
SciPy in week 2 (applied, 4.3 and 9 item 10); D7 `ReportPDF` kept as a labelled recipe (applied, 3.4,
4.5, 4.6); D8 fictional-name search (builder action, 9 item 8); D9 yearly joint refresh (applied, 2.3
and 9 item 9); D10 `xlsxwriter` outside `requirements.txt` (applied, 2.1 and 2.4); D11 links to
FM_intro `main` (applied, 7.1 item 3); D26 hedged wording for unconfirmed facts (applied, 9). D1 and
D2 concern weeks 3 and 6 only.

**Conflicts recorded** (order of authority: the coordinator's repo-specific notes, then
`COURSE_DECISIONS.md`, then the cross-check):

1. **The S&P 500 option file.** This blueprint said to delete it here "in the same change that adds
   it" to FM_options and proposed a file name there. The repo-specific note says to copy it first to
   the scratchpad path in 2.2 and then delete it here, with FM_options taking its own copy. The note
   wins; D10 of the register ("move the SPX options CSV to FM_options") is still met.
2. **Column name for the optional time.** The cross-check (Part 2) names the README's two time
   columns "Core" and "Optional"; the coordinator's rule names them "Core" and "With optional". The
   coordinator's rule wins (7.1 item 5).
3. **Renames.** Earlier text used `git mv`. The coordinator's rule is that builders change only the
   working tree and the coordinator commits, so renames are plain renames (2.1, 8.0).
4. **A26 against the staged file name.** The staged generator is `tools/make_data.py`; A26 names it
   `tools/build_data.py` in every week. The staged file is copied under the new name and only its
   usage line changes; its output is unchanged. No register decision is involved.
5. **A10 against this blueprint's earlier "no scipy".** The identical core block puts `scipy` and
   `pytest` in `requirements.txt` although week 2 imports neither. Cross-check default D4 asks for
   the common block, so it is adopted; D6 (no SciPy taught or used in week 2) still holds, and D10 of
   the register (drop `ipywidgets`) is unaffected.
6. **Notebook 5 optional against D1 and A4.** D1 of the register asks for "one new guide"; marking
   it optional keeps it, so there is no conflict with the register. It does mean a student may skip
   the notebook that A4 assumes ("in week 2 you copied one class as a recipe"), so the recipe is
   repeated briefly in the core notebook 6 (4.6 row 8).
7. **A33 against the earlier task-sheet design.** Items this blueprint had written as rules or as a
   "definition of done" are now suggestions. The register's own additions (D9, D13, D14, D15, D16)
   stay as requirements, because the register outranks the cross-check; A33 itself lists them as
   covered. The sentence "it is marked for how well it is brought into the report, not for the
   forecast" was removed from the sheet, because it reads as a marking criterion and none may be
   added.

No amendment required a change that the decisions register forbids.

---

## 11. Foundation build: what changed in this document

The foundation step (stage 0) built everything except the six teaching notebooks. Changes made to
this blueprint so that it matches the files, each for the reason given:

| # | Change | Why | Where |
|---|---|---|---|
| F1 | `tests/` and `pytest.ini` exist; A25 is now half applied (a test folder, but no `pytest` command in the student README) | The coordinator's foundation rules require `pytest` tests that pin the module behaviour and the reference values; this document had said week 2 has no `tests/` folder. The coordinator's rules win. `tools/check_expected_values.py` stays a plain script and is also run by one test | 2.1 |
| F2 | `build_report` reads three optional keys (`company_note`, `currency`, `sector_table_source`) and ignores unknown extra keys | The nineteen listed keys cannot produce the header "..., fictional company. ...", the sector table's source line, or a currency symbol, all of which section 4.6 row 8 asks for | 3.4; 4.6 row 8 |
| F3 | The exact layout that `build_report` draws is written down | Section 4.6 gave the order of blocks only; the notebook 6 builder needs the headings and the mapping of keys to blocks | 3.4 |
| F4 | The price target is rounded to the cent before the implied returns are computed | 3.6283 x 1.106 - 0.16 is 3.8529; the quoted 16.7% and 21.5% follow only from the rounded 3.85 (unrounded: 16.8% and 21.6%). `dcf.target_price` does not round; notebooks 3 and 6 use `round(..., 2)` | 3.3; 3.6; 4.3 row 10; 4.6 row 5 |
| F5 | Extra input checks and conveniences in the modules, listed under each API table | Sensible behaviour the tables did not specify (empty inputs, a ticker passed as a string, yfinance returning a nearly empty `info`); none changes a specified behaviour | 3.1; 3.2; 3.3; 3.4 |
| F6 | The workbook recalculation check is described as it has to be done | A plain LibreOffice conversion does not recalculate; the check was repeated with recalculation forced and passed | 2.3 |
| F7 | `requirements.txt` "Last tested" line names scipy 1.18.1 and pytest 9.2.0 | As section 2.4 asked | 2.4 |
| F8 | Result of the fictional-name search | Cross-check default D8 | 9 item 8 |

Facts for notebook builders that are not changes:

- `tools/check_expected_values.py` passes (338 checks) and also pins these figures from section 4:
  CBA's highest close (191.40 on 2025-06-25), 21 rows in June 2026, CBA `Adj Close` rebased 304.8,
  CBA payout ratio 77.8%, BHP EV / EBIT 8.3x, the A$3.33 lease exercise, the mid-year enterprise
  value 1,070.82, the sensitivity corners 3.8060 and 3.4583, and the level perpetuity 1,000.
- Statement row labels used for section 3.6: `Net Income`, `Diluted EPS`, `EBIT`, `Total Assets`,
  `Stockholders Equity`, `Net Debt`, `Ordinary Shares Number`. CBA's income statement has no
  `Total Revenue` or `EBIT` row at all (not a row of empty cells), so `income.loc["Total Revenue"]`
  raises `KeyError` for CBA; test with `"Total Revenue" in income.index`.
- `audusd.csv` has 2,616 rows (more than the 2,546 trading days, because currencies trade on ASX
  holidays).
- Live calls tried from the build environment on 23 December 2026: `load_prices`, `load_dividends`,
  `load_fx` and `load_statement` with `live=True` worked; `load_company_info(live=True)` was refused
  by Yahoo (HTTP 401) and fell back to the snapshot; `load_asx200_constituents(live=True)` was
  refused by Wikipedia with HTTP 429 from this address and fell back to the snapshot, so the claim
  in section 9 that an identifying user agent is accepted could not be re-confirmed here.
- The old `lecture.ipynb`, the two old fpdf guides, the old commentary, `DCF_test.xlsx`, the old
  README and the 2025 task sheet are kept outside the repository at
  `/tmp/claude-0/s/423323922360/scratchpad/work/build/FM_equity_research/old/` for the notebook 6
  builder's salvage (section 2.2). `API_examples.ipynb` was deleted without being copied.
- The workbook's `Inputs` sheet has the note "Australian company tax rate" beside the 30% tax rate
  (written by the staged generator, which is copied unchanged). Notebook text must still call the
  rate illustrative unless the builder confirms it (A35).
