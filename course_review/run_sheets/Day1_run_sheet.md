# Day 1 (FM_intro): run sheet and notebook outlines

Prepared 24 December 2026, in the session that rebuilt FM_intro as a taught day. The owner agreed
the run sheet before any file was changed. It replaces `DELIVERY_PLAN.md` section C for Day 1.
Where the two differ, this file wins. One change was made during the build and is marked below.

Abbreviations: O opening and wrap-up; L lecture or demonstration; W walk-through; H hands-on;
LAB lab; TEAM the team exercise; B buffer ("time in hand" in anything a participant reads).

## 1. What the day assumes

The pre-work app is finished and the completion code sent: the Python language (variables, types,
conditions, loops, strings, collections, functions), the terminal, and Git's commands against a
pretend GitHub. Day 1 does not teach any of it again. It checks it for 15 minutes at 09:20.

No AI assistant is used on Day 1. The opening says so, notebook 1 says so in its first cell, and
the README has the policy paragraph with Day 1 wording.

## 2. Run sheet

| Time | Min | Type | Content | Where |
|---|---|---|---|---|
| 09:00 | 20 | O | Welcome, the six days, completion codes, start the Codespace, no AI today and what changes on Day 2 | README |
| 09:20 | 15 | H | Pre-work check: five problems at the level of the app's module challenges | NB1 s1 |
| 09:35 | 15 | W | Cells and the kernel, three ways to run Python, reading a traceback | NB1 s2 to s4 |
| 09:50 | 5 | H | A kernel puzzle; a script and the prompt in the terminal | NB1 ex 1, 2 |
| 09:55 | 13 | W | Scope, docstrings, `help()`, the bond check (926.40) | NB2 s1, s2 |
| 10:08 | 9 | W | Black-Scholes read through: 13.35 and 0.728, the assumptions, the extremes | NB2 s3 |
| 10:17 | 8 | W | A module: `finance_tools.py`, importing it, loaded once per kernel | NB2 s4 |
| 10:25 | 5 | B | | |
| 10:30 | 15 | | Break | |
| 10:45 | 15 | H | Write a module of your own, import it, edit it, `importlib.reload` | NB2 ex 1, 2 |
| 11:00 | 14 | W | Working directory, relative paths, `output/`, `with open`, modes, `strftime` | NB3 s1 to s3 |
| 11:14 | 4 | H | A trade log that grows | NB3 ex 1 |
| 11:18 | 25 | W | pandas 1: DataFrame from a dictionary, `read_csv` (with `index_col`, `parse_dates`), `loc` and `iloc`, new columns, filters, `sort_values` | NB4 s1 to s4 |
| 11:43 | 12 | H | The portfolio table | NB4 ex 1, 2 |
| 11:55 | 15 | W | pandas 2: adding rows and `concat`, missing data, `pct_change`, `mean`, `std`, `groupby` | NB4 s5, s6 |
| 12:10 | 10 | W | NumPy: arrays against lists, the `std` trap, log returns, `np.dot`, `default_rng` | NB4 s7 |
| 12:20 | 10 | B | | |
| 12:30 | 60 | | Lunch | |
| 13:30 | 15 | W | Matplotlib: line chart, rebasing to 100, histogram, `savefig`; the worked example with `sqrt(252)`, `corr`, `axhline`, `to_csv` | NB4 s8, s9 |
| 13:45 | 30 | LAB | Day 1 Lab 1, in pairs | private labs repository |
| 14:15 | 10 | W | A request, status codes, JSON | NB5 s1, s2 |
| 14:25 | 12 | W | `try` and `except`, `raise_for_status`, query parameters | NB5 s3 |
| 14:37 | 5 | H | A conversion that cannot crash | NB5 ex 1 |
| 14:42 | 3 | L | Keys and `.env` | NB5 s4 |
| 14:45 | 10 | W | yfinance, `.AX`, the two-level columns, the fall-back to a saved file | NB5 s5 |
| 14:55 | 5 | B | | |
| 15:00 | 15 | | Break | |
| 15:15 | 10 | L | A pull request on real GitHub, end to end | instructor's own repository |
| 15:25 | 70 | TEAM | Equity research report in threes: set up 12, parallel work 30, review and merge 12, assemble 16 | task sheet |
| 16:35 | 10 | B | | |
| 16:45 | 15 | O | Recap, exit ticket, Day 2 and the AI strand | |

Totals (390 minutes): O 35, L 13, W 156, H 56, LAB 30, TEAM 70, B 30.

Longest stretch without a hands-on step: 30 minutes (09:55 to 10:25), with two predictions in it.

**Changed during the build.** Query parameters moved from the end of NB5 section 2 to the end of
section 3 (now 3.5), and the weather request is inside a `try`. The request to Open-Meteo timed out
in one of the test runs, and before the change that stopped the notebook at a point where `try`
had not been taught. The 22 minutes for sections 1 to 3 are unchanged; the split is 10 and 12
where the agreed sheet said 12 and 10.

## 3. Cut order if the day runs late

1. NB5 section 4 (keys and `.env`) becomes reading.
2. NB5 section 3.5 (query parameters) becomes reading.
3. NB3 exercise 1 is done after class.
4. The lab drops to 25 minutes.
5. NB4 section 7: stop after "Statistics, and a note on standard deviation" and read the finance
   examples after class. This costs the in-class log return, `np.dot` and `default_rng`, which
   Days 4 and 5 attribute to Day 1, so it is the last resort.

The team exercise never goes below 60 minutes, and the pull request demonstration is not cut.

## 4. Pace check

Estimated with the Day 2 run sheet's formula (0.8 minute a code cell, plus 0.5 for a cell of 20
lines or more, plus 0.5 for a deliberate error, plus 1.5 for each prediction, plus 1 minute per
350 words), from the notebooks as built:

| Block | Allowed | Estimate |
|---|---|---|
| NB1 s2 to s4 | 15 | 13.7 |
| NB2 s1, s2 | 13 | 6.3 |
| NB2 s3 | 9 | 5.2 |
| NB2 s4 | 8 | 4.9 |
| NB3 s1 to s3 | 14 | 13.9 |
| NB4 s1 to s4 | 25 | 21.3 |
| NB4 s5, s6 | 15 | 9.2 |
| NB4 s7 | 10 | 10.0 |
| NB4 s8, s9 | 15 | 10.7 |
| NB5 s1, s2 | 10 | 8.8 |
| NB5 s3 | 12 | 7.6 |
| NB5 s4 | 3 | 2.2 |
| NB5 s5 | 10 | 7.2 |

The estimate leaves out the minute or so it takes to open each notebook and run its first cell.
The tight blocks are NB3 and NB4 section 7. The loose ones are in notebook 2, where the allowance
includes questions on the Black-Scholes function.

## 5. File map (old to new)

| Old | New |
|---|---|
| `0_Prereading_2025.ipynb` | `reference/0_why_these_tools.ipynb` (why these tools, resources); setup to the README; the kernel section to NB1 s2; the AI policy to the README and NB1 |
| `1_what_is_python.ipynb` to `5_working_with_lists_tuples_dicts_sets.ipynb` | `reference/`, same names, not taught |
| `6_working_with_functions.ipynb` | `2_functions_and_modules.ipynb` |
| `7_file_handling.ipynb` | `3_files.ipynb` |
| `8_using_libraries.ipynb` | `4_pandas_numpy_matplotlib.ipynb` |
| `9_api_brief.ipynb` | `5_apis.ipynb` |
| (new) | `1_notebooks_and_prework_check.ipynb` |

The README's "Renamed in the six-day refit" table has the section-by-section map.

## 6. What is new, and what was only moved

Moved cells are unchanged apart from cross-references (old notebook numbers, "section N") and the
edits listed here.

- **NB1** is new: the five pre-work problems with their solutions, the three-cell kernel
  demonstration, exercises 1 and 2, the recap. Its sections 2 to 4 reuse the text of old notebook 0
  section 3 and old notebook 1 sections 2 and 5.
- **NB2**: the sentence on the two assumptions left unstated (geometric Brownian motion,
  frictionless trading); a three-line cell that prints the bond at 5%, 6% and 0% so that 926.40 is
  in Part A; the two module exercises, which reuse the functions of old exercises 1 and 2; the
  recap.
- **NB3**: one cell on `strftime` in Part A, because the only use of it was in the report that
  moved to Part B, and later days attribute it to Day 1.
- **NB4**: `read_csv` with `index_col` and `parse_dates` on `bhp_prices.csv`, and a chart of it,
  because later days attribute both arguments to Day 1 and old notebook 8 never used them; one
  cell with `corr()`, which was only in an exercise; a sentence on why the square root appears in
  `sqrt(252)`; the axis label "Rebased price (first day = 100)" in place of "Index (first day =
  100)" (cross-check A17).
- **NB5**: the query-parameters cell rewritten inside a `try`, as above.
- **Team exercise**: the task sheet rewritten for 70 minutes with one ticker as the target; the
  starter's `build_report(ticker, commentary_text, chart_path)` now works as supplied, and the
  layout work is an after-class list; `curl` lines replace copying files by hand.

## 7. What later days rely on, and where it now is

| Relied on (FINAL_course_verify.md section 4.3) | Where |
|---|---|
| `black_scholes_call(S, K, T, r, sigma)` returns `(price, delta)`; 13.35 and 0.728; four assumptions | `finance_tools.py` unchanged; NB2 s3 |
| `bond_valuation(50, 0.06, 10, 1000)` is 926.40, coupon in dollars | `finance_tools.py` unchanged; NB2 s2; NB1 problem 4 |
| Scope, docstrings, `help()`, own module, `importlib.reload` | NB2 s1, s2, s4 |
| `with open`, paths, output folder, `strftime` | NB3 s1 to s3 |
| `read_csv` with `index_col` and `parse_dates`, `head`, `loc`/`iloc`, filters, `isna().sum()`, `ffill`, `pct_change`, `mean`, `std`, `corr`, `groupby`, `sort_values`, `to_csv`, `concat`, a DataFrame from a dictionary | NB4 s1 to s6 and s9 |
| NumPy arrays and slices, `np.linspace`, `np.dot`, `default_rng(seed)`, `np.log`; log returns | NB4 s7 |
| `plt.plot`, `axhline`, `hist`, labels, `savefig`, rebasing to 100; `sqrt(252)` | NB4 s8, s9 |
| `requests.get`, `response.json()`, query parameters, `raise_for_status`, `try`/`except` with a named error, keys in `.env`, yfinance, `.AX`, the fall-back | NB5 s1 to s5 |
| The last line of a traceback | NB1 s4 |
| Pull requests and the team exercise; `build_report(ticker, commentary_text, chart_path)`; the two fpdf2 guides in the team exercise folder | `git_via_terminal/`, paths unchanged |
| From the app: `.get(key, 0)` | added to the app's module 5 (it was taught only with `in` before) |
| The put from parity, returning the price only | NB2 exercise 5, now after class |

Two things for the owner to know:

- Day 2 notebook 6 says "your team wrote a function `build_report(...)`". The leader now receives
  it written and reads, tests and connects it. The signature is the same.
- The put (NB2 exercise 5) is an after-class exercise, so on Day 6 not everyone will have done it.
  It was an optional "harder" exercise before as well.
