# FM_equity_research (week 2): independent verification of the rebuild, round 3

The verifier did not write any of the rebuilt files. Nothing in `/home/user/FM_equity_research` was
edited, committed or staged (`git status --short` showed the same nine modified files before and after).
Date of the run: 24 December 2026 (UTC).

- State checked: the working tree of `/home/user/FM_equity_research` on branch
  `claude/sharp-planck-t3qsvl`: commit `521d2e6` (the round 2 state) plus nine uncommitted files
  (`1_` to `6_*.ipynb`, `task_sheet.ipynb`, `README.md`, `tools/check_expected_values.py`). The four
  modules, `tests/`, `data/`, `requirements.txt` and the devcontainer are unchanged since round 2.
  The pre-rebuild state, used for the assessment comparison, is `ddf6ebb`.
- Copy checked: `/tmp/claude-0/s/423323922360/scratchpad/work/verify/FM_equity_research_r3/`
  (working tree without `.git`; the nine changed files were compared byte for byte with the
  repository again at the end of the run: identical).
- Own venv: `/tmp/claude-0/s/423323922360/scratchpad/work/verify/er_r3_venv` (`python3 -m venv`, then
  `pip install -r requirements.txt jupyter nbconvert ipykernel pytest`, nothing else; Python 3.13.18,
  pandas 3.1.2, numpy 2.5.5, matplotlib 3.11.2, yfinance 1.9.0, fpdf2 2.9.0, openpyxl 3.1.5,
  lxml 6.2.1, requests 2.34.2, scipy 1.18.1, pytest 9.2.0, nbconvert 7.18.0).
- Own scratch files: `/tmp/claude-0/s/423323922360/scratchpad/work/verify/er_r3_aux/` (`run.sh`,
  `runsol.sh`, `cmp.py`, `nbdiff.py`, `own_recompute.py`, `recompute_r2copy.py`, `exec/`, `solsrc/`,
  `solexec/`, `live/`, `txt/`, `img/`, `pdf/`).

## Verdict

No Blocker. The one Should-fix item of round 2 and twelve of its thirteen minor items are fixed or
correctly left alone. One of the fixes introduced a regression (S1 below): the rename of `prices` to
`kjl_prices` in notebook 6 missed the text of exercise 4, which still tells students to cut a variable
called `prices` that no longer exists in that notebook. That is the only Should-fix item. Eleven minor
points follow; five are new, the rest are carried over and need no action from a builder.

`safe to commit`: yes, with S1 as a one-word follow-up.

## 1. Round 2 items: are they really fixed?

Cell numbers are 0-based indexes into the notebook's cell list.

| Round 2 | Status now | Evidence |
|---|---|---|
| S1 README and script docstring name `REWRITE_BLUEPRINT.md` | **Fixed** | README row now lists `CONTENT_REVIEW.md` only. The script docstring says "the reference values agreed when the week was designed"; its four "Section 3.6 / 4.2 / 4.3" comments are reworded. `grep -r REWRITE_BLUEPRINT` over the tree: no hit. No `/tmp/claude` or `/home/user` path in any file. Every path the README names exists (the FM_intro ones are links; all eleven external links were HTTP 200 in round 2 and are unchanged) |
| M1 Owner box has no row for requirements the rewrite added | **Fixed**, one small omission (M5) | New row "Requirements added by the rewrite" lists the section 4 content (D16), the footer, holdings statement and do-not-publish rule (D14), "illustrative" (D15), permitted sources (D9) and the AI statement; the Weights row now says "The list in section 4 and the notes in section 5". Diff against `521d2e6` touches only those two rows. Weights, criteria wording, submission list unchanged against `ddf6ebb:2025_task_sheet.ipynb` (read side by side) |
| M2 leftovers of the unclosed `pd.ExcelFile` | **Fixed** | NB4 cell 5 keeps `sheet_names` inside the `with` block and cell 7 asserts on it; the recap bullet teaches the `with` form; the script uses `with`. `python -W error -m pytest`: 58 passed (round 2: 1 failed) |
| M3 template details differ | **Fixed** | Time is "**Time:** about N minutes." in all six; exercises are `### Exercise n` in all six; objectives are in the title cell in all six |
| M4 `prices` means three things | **Fixed in NB4 and NB6, with a regression** | `kjl_prices` in NB4 cells 87, 89, 118, 127, 129 and NB6 cells 13, 15, 17, 27, 34, 52, 60, 102, 114. Outputs unchanged. Missed: NB6 cell 112 (S1) |
| M5 `figsize` against "default figure size" | Not changed | Round 2 said "accept or align"; carried as M6 |
| M6 "printed over it" in the NB5 recap | **Fixed** | "or body text runs into the footer area" |
| M7 three conventions stated without a source | **Fixed** | NB3 cell 66 and NB6 cell 41 "this course publishes its target to the cent"; NB2 cell 57 "a company publishes a balance sheet only a few times a year (twice, for the two companies here)"; NB2 cell 70 "A common way to report such a ratio is n/m ... and it is the one this course uses" |
| M8 small things used unexplained | **Fixed**, one leftover (M1) | `tail(3)` explained (NB1 cell 10); `:+` explained (NB2 cell 34, NB3 cell 40; the code in NB2 cell 35 does use `:+.2%`); `np.abs` / `np.max` explained (NB4 cell 61); `os.path.join` replaced by plain paths (NB5 cell 74, NB6 cells 21, 24; `os` is still used in both, so no unused import); NB6 cell 34 uses `DateOffset(months=12)` with matching prose. Leftover: the exercise 4 solution still has `years=1` |
| M9 stream outputs split differently | None needed | NB2 cell 101 is now one stream. NB6 cell 56 is stored as two stream outputs where my fresh run gave one; the joined text is identical (M8) |
| M10 no status table in `CONTENT_REVIEW.md` | Not changed | Coordinator; carried as M7 |
| M11 blueprint line on `fetch_table`'s fallback text | Not a repository matter | The blueprint is not in the repository; for the coordinator if the blueprint is kept |
| M12 `nbformat_minor` 4 in NB1 and NB6 | Not changed | All seven validate; carried as M9 |
| M13 predict prompt answered in the next cell | **Fixed** | NB2 cell 47 no longer gives the direction; the "divide" sentence is in cell 49, after the code |

## 2. Problems found in this round

### Should fix

| ID | File and location | Evidence | Suggested fix |
|---|---|---|---|
| S1 | `6_building_the_report.ipynb` cell 112 (Exercise 4, statement) | "Inside the function, cut **every** dated series at the as-at date (`prices`, `index_level`, `targets`)". This round renamed the notebook's price Series to `kjl_prices` (cells 13 to 60, the "Your turn" introduction in cell 102 and the solution in cell 114 all say `kjl_prices`), and no variable called `prices` is defined anywhere in notebook 6. A student who follows the statement writes `prices.loc[:as_at]` and gets a `NameError`; the statement also contradicts the list of variables two cells above it. Regression of the fix to round 2 M4. The solution itself runs (executed: 2 pages, A$3.03, 32.5%, 5 targets) | Change `prices` to `kjl_prices` in cell 112 |

### Minor

| ID | File and location | Evidence | Suggested fix |
|---|---|---|---|
| M1 | NB6 cell 114 (Exercise 4 solution) | `prices_cut[prices_cut.index > as_at - pd.DateOffset(years=1)]`. Cell 34 was changed this round to `DateOffset(months=12)` so that it matches what NB2 section 7 taught; the solution was not. `years=` is used nowhere else in the week and is not explained. The result is the same | `pd.DateOffset(months=12)` |
| M2 | NB4 cell 4 | The sentence added this round ("The list is kept in a variable inside the block, so that it can still be used after the file is closed.") sits between "`pd.ExcelFile` opens the workbook..." and "It is used in a `with` block for the same reason as `open()`...". "It" now reads as the list or the variable; it means `pd.ExcelFile` | Move the new sentence to the end of the paragraph, or write "`pd.ExcelFile` is used in a `with` block..." |
| M3 | NB1 cell 1 (Before you start) | "This notebook builds on three parts of FM_intro (week 1)" is followed by four bullets (notebook 8 section 2; notebook 8 sections 4 and 5; notebook 9 section 5; notebook 6 section 11). Present since the round 1 state; not reported before | "four parts", or drop the count |
| M4 | NB2 cell 36 against NB1 cell 23 | NB1 was corrected in round 2 to "this snapshot has no index value for 22 December 2026, and the data does not say why". NB2 still says "Notebook 1 dropped the last row because the index had no value for it yet", which states the cause NB1 now declines to state. (In today's live download the index value for 22 and 23 December is still missing, so "yet" is not supported.) | "because the index had no value for it" |
| M5 | `task_sheet.ipynb` cell 8 against cell 2 | The checklist block "Required by this sheet" has five items. The fifth, "No key or password is committed, and the repository is private", has a first half that is in neither the 2025 sheet nor the new Owner-box row "Requirements added by the rewrite" (the private repository is the 2025 sheet's). The row is otherwise complete | Add "no key or password committed" to that row, or move that half of the item to the "Suggested" block |
| M6 | NB3 cell 59; NB6 cells 54, 58 and exercise 2 solution; `report_tools.save_price_chart` | `figsize=(8, 4.5)` and `(9, 4.5)` against blueprint 4.0 "charts at the default figure size". Carried from rounds 1 and 2; the charts read well | Accept |
| M7 | `CONTENT_REVIEW.md` | Byte-identical to `ddf6ebb`; the file plan says a status table is added at the top later | Coordinator |
| M8 | NB6 cell 56 (stored outputs) | Stored as two `stdout` stream outputs (the first ends without its newline), my fresh run produced one; joined text identical. An artefact of kernel flushing, not a mismatch. It renders the same in Jupyter | None needed |
| M9 | NB1, NB6 | `nbformat_minor` 4; the other five notebooks 5. All validate | None needed |
| M10 | NB2 cell 39 | "The convention is to write a multiple with an "x": 24.5x." A statement of convention with no source, of the kind round 2 M7 hedged in three other places. Harmless and widely true | Optional: "A multiple is usually written with an x" |
| M11 | NB2 cell 37 against NB1 | `prices` is the three-column `Close` table in NB1 and a two-column table in NB2 (the cell says so and explains why). The remainder of the old "three meanings" point | Optional: none |

## 3. What I ran, and what came out correct

1. **Install and tests.** Fresh venv from the copy's `requirements.txt` plus the four tools named in
   the task: exit 0. `python -m pytest`: 58 passed. `python -W error -m pytest`: 58 passed.
   `python tools/check_expected_values.py`: "All 338 checks passed." Tests read again: an AST pass
   over the 58 test functions found none without an `assert` or `pytest.raises`, and none asserting a
   constant. Four mutations of my own in a scratch copy, each caught: terminal value discounted one
   year too few (3 failed), `usd_to_aud` multiplying (2 failed), the dividend window as 360 days
   (2 failed), the window including its first day (2 failed). (A fifth mutation, of `rebase`, did not
   apply because my search text was wrong; it says nothing either way.)
2. **Execution.** Each of the seven notebooks alone, from a fresh kernel, `output/` deleted before
   each, the prescribed nbconvert command (written to another directory, without `--inplace` and
   without `--allow-errors`), with `HTTP_PROXY`, `HTTPS_PROXY`, `ALL_PROXY` and the lower-case forms
   set to `http://127.0.0.1:9`, `NO_PROXY` empty, `MATPLOTLIBRC` unset, `PYTHONWARNINGS=default`: all
   exit 0. Stored against fresh, cell by cell (stream text joined per stream, results, error name and
   value, PNG bytes by MD5): no difference in any cell; one cell differs only in how stdout is split
   (M8). No stderr output in any cell. Execution counts run 1..n with no unexecuted code cell.
   Exactly three cells carry `raises-exception` (NB1 cell 30 `AssertionError`, NB3 cell 39
   `ValueError`, NB5 cell 61 `FPDFUnicodeEncodingException`), each the intended error, and no other
   cell holds an error. `data/` is byte-identical after all runs (SHA-256 of all 18 files) and equal
   to the repository's; the 16 staged files equal the staged originals. Nothing was written outside
   `output/` except Python's `__pycache__`, which I removed. Every network call in a notebook sits
   under `if USE_LIVE_DATA:`, and every notebook sets it to `False`.
3. **Collapsed solutions.** All 30 solutions were put into their empty cells in a scratch copy and
   each notebook executed whole with the network blocked: all exit 0, no stderr, no untagged error.
   NB6 exercise 2 part B was also run the way its text instructs (part A and the part B cell placed
   above "Step 7"): the page-count assert passes, and I looked at the resulting page 2. Every figure
   quoted in a solution's prose matches its output (254 and 59.40; 2,344, 63.4% and 58.4%; 2018 and
   -6.9%; 77.8%; 22.0x and 21.2x, about A$6.73; A$14.13, 4.07x, 14.26; 5.17% and 2.57% with 1.9009,
   36.75, 4.75, 184.75; 298.8, 36.13, 8.3x; 1,128.69, A$4.14, 14.2%; A$3.33; 1,070.82, 45.16, 1.044;
   2.60 to 4.66 and 0.52; 1,183.82, 0.0005%, 95.4%; 0.106 and 18 entries; (121, 3) and (120, 3);
   21.8% and -3.1%; 894.6, 698.6, 260.3, 37.3%, about 12%; 1.5 and 6.5 points; 152.0, 52.0% and 63
   points; 54.9%; A$3.03, 32.5%, five targets).
4. **Independent recomputation.** `er_r3_aux/own_recompute.py`, written by me in plain Python
   (`csv`, `json`, `math`, no pandas, no repository module) from the definitions: the whole Kurrajong
   forecast, cost of equity 10.6%, WACC 9.0%, 256.2495, 1,183.8264, 769.4059, 1,025.6554, 3.6283,
   75.0%, +9.9%; all 25 sensitivity cells; corners 3.8060 and 3.4583; 2.9324 at a 10% WACC; the level
   perpetuity 379.08 + 620.92 = 1,000; implied growth 1.933% by bisection and 1.93% on the notebook's
   grid at 3.2985; 1,412.72, +19.3%, -15.4%, +18.2%; target 3.8529 and 3.85; 16.7%, 4.8%, 21.5%; 3.49
   and 10.6%; 14.6% and -2.2%; Kurrajong 660, 960, 0.273, 12.1x, 0.2999, 11.0x, 4.5%, 8.8%; 759
   prices, 1.792 to 3.300, +84.2%; index +21.2% and 2.171; 52-week range 2.559 to 3.413 over 254
   closes; the six target rows; real data 2,546 and 2,543 rows; price changes 153.2, 100.4, 61.4 and
   396.2, 204.8, 61.4; volatilities 27.2, 22.2, 14.7 (sample standard deviation, 2,542 returns);
   rebased 253.2, 200.4, 161.4; relative 124.2 and the 39.1-point difference; 0.6787 and 0.68824;
   29.79, 2.847, 20.22, 47%; 292.5, 6.23, 298.8, "about a third"; ROA 8.5% and 0.77% (ratio 11.0),
   ROE 19.9% and 13.8%; 6.4995 against 6.49, 24.5x, 23.6x; 5.05 and 2.4184, 3.18%, 4.20%, 1.70%;
   5.714%; 4.09%. In addition the round 2 verifier's pandas script (also independent of the
   repository's modules) was re-run against this copy's data as `recompute_r2copy.py`: every row of
   blueprint section 3.6, both tables, agrees, including the monthly, yearly, rolling, correlation,
   Yahoo-field and workbook rows (95 formula cells, none volatile, largest grid difference 1.3e-15).
5. **Prose against outputs.** I read all six notebooks and the task sheet in full, source and
   outputs. Every number in the cells changed this round matches its output, and I found no number
   in unchanged prose that disagrees with its output or with my recomputation. Finance and statistics
   statements read for accuracy: price against total return and the adjustment ratio (0.9834 = 1 -
   2.70 / 162.63), compounding, the square-root-of-time argument with its stated assumption, the
   AUDUSD direction, average against balance-date rates, trailing against forward, the franking
   gross-up formula (rate labelled illustrative, reader sent to the ATO), ROA on average assets, FCFF
   and the tax shield counted once in the WACC, Gordon growth and its two conditions, the bridge, the
   mid-year factor, the target formula (labelled "one common approach"), and the cached-value
   behaviour of `openpyxl` and pandas. None is wrong. Conventions without a source: only M10.
6. **Pedagogy.** Read in order as a student with only the reviewed FM_intro. All six notebooks have
   objectives, "Before you start" with section pointers, predict prompts (3, 2, 2, 1, 1, 2), five
   exercises with collapsed solutions, "Recap" and "Next". First uses this week owns are where the
   blueprint and A3 put them (`assert` NB1 section 3, `raise` NB2 section 6, `DateOffset` NB2 section
   7, the polite request NB4 section 7). I searched the reviewed FM_intro for the constructs the week
   uses: those absent from week 1 (`tail`, the `+` format flag, `np.max`, `tuple(...)`, `rstrip`,
   `pd.to_datetime`, `1e9`, `argmin`, nested loops, `class`) are each explained where they first
   appear, except `DateOffset(years=1)` (M1). "Using AI well" is `## 9. Using AI well` in NB3 with the
   four bold labels of CROSS_CHECK 3.2 in order, a weak and a specified prompt, five `assert` checks
   with the three known values 3.6283, 3.8060 and 3.4583 plus the level perpetuity, and the closing
   line word for word. The standard AI paragraph is word for word in the README and in task sheet
   section 10 (N = 3). The README contents table has the two time columns (480 and 525 minutes, sums
   checked) and NB5 is marked optional in its title, its first sentence, the README and NB4's "Next".
   Names, numbers and data agree between notebooks except S1, M1, M4 and M11.
7. **Charts and PDFs looked at.** The eight stored notebook charts; the solution charts of NB1
   exercise 3 and NB6 exercise 2; both pages of `KJL_report.pdf` (heading rows shaded, body rows
   white, disclaimer and "Page n of 2" on both pages, legend "Past price targets (illustrative)");
   page 2 of the part B variant; page 1 of exercise 4. `pdftotext` of `KJL_report.pdf` and
   `KJL_report_step_by_step.pdf` is identical. Titles, axis labels with units, legends, "price
   return" where it applies, "fictional" or "illustrative" on every Kurrajong chart; the one chart
   with mismatched scales is titled "What not to do". No defect seen.
8. **Module API and public names.** The 38 signatures in the tables of blueprint sections 3.1 to 3.4
   were compared by program with the modules: all equal (`calculate_payout_ratio` is deliberately
   not built: it is NB2 exercise 1, and a test pins its absence). `ReportPDF(FPDF)` with `header` and
   `footer` is present. No `.py` module existed at `ddf6ebb`; the lecture's four function names exist
   in `ratios.py` and old-style positional calls return 20.0, 10.0, 0.1 and 0.05. (The lecture's
   parameter names `earnings` and `total_assets` are now `eps` and `average_total_assets`, as the
   blueprint specifies; the lecture only ever called them positionally.)
9. **Live check** (network on, scratch copy with `USE_LIVE_DATA = True` in NB1, NB2 and NB4, 24
   December 2026): all three ran with no error. Default `yf.download` gave `Close` 52.2917 for CBA on
   2016-12-01, equal to `Adj Close` with `auto_adjust=False` (79.53 unadjusted); live statement (53,
   5) and `.info` (177 fields) worked; `pd.read_html(ASX200_URL)` printed "Refused: HTTP Error 403:
   Forbidden"; the identified request returned 200 with 282,647 characters; 200 constituent rows.
10. **Rules.** Secrets: every tracked file searched for long tokens, key assignments and common key
    prefixes, printing counts and file names only: the only hits are the twelve SHA-256 strings in
    `tests/test_data_files.py`. `example_files/` is gone and no tracked path matches `API_examples`
    or `spx_options`; the scratch copy of the option file has the SHA-256 of `ddf6ebb`'s. Assessed
    work: the task sheet has no code cell and no worked example for a real company. Assessment terms:
    section 1 above. No em or en dash in any source cell, module, test, markdown or data file (the
    one en dash is the printed output of the labelled curly-quote demonstration, NB5 cell 57). No US
    spelling in prose (hits were `color=` arguments, `scipy.optimize`, the file name `LICENSE` and
    the correct verb "licensed"). No single-quoted strings in code cells, `input(`, `fig, ax`,
    `lambda`, `zip`, `enumerate`, type hints, pip cells or YouTube links. Kernelspec `Python 3` /
    `python3` on all seven notebooks; metadata keys `kernelspec` and `language_info` only; cell
    metadata holds nothing but the three tags; all validate with nbformat. Largest file 398 KB (NB1);
    none over 1 MB; tree without `.git` and `output/` 2.0 MB. No `__pycache__`, `.pytest_cache` or
    checkpoint folder in the repository; `output/` is git-ignored. 46 tracked files.

## 4. Coverage of CONTENT_REVIEW.md

R = resolved, P = partly, N/A = not applicable now (content removed), O = left for the owner.

| ID | Status | Evidence |
|---|---|---|
| E1 | R in the tree / O | File deleted; no key-like string in any tracked file. Revocation and history are the owner's |
| E2 | R | `ratios.calculate_dividend_yield`; NB2 section 7; old positional call returns 0.05 |
| E3 | R | Fresh install from `requirements.txt` alone; `fpdf2`, `openpyxl`, `lxml` listed; no pip cell |
| E4 | R | `fetch_table`, NB4 section 7; 403 and 200 reproduced live today |
| E5 | R | No `input(` in any notebook |
| E6, E17 | N/A | NewsAPI and joke examples removed |
| E7 | R | Loaders, `.get()`, `summarise_company`; NB2 section 9 "The pattern to avoid" (shown as text) |
| E8 | R | README rewritten; every path it names exists (round 2's dead reference is gone) |
| E9 | R | NB2 section 7; 5.05, 3.18%, 1.70% recomputed |
| E10 | R | NB2 section 5; 29.79 against 20.2 recomputed |
| E11 | R | NB1 section 4; default-adjust behaviour reproduced live |
| E12, E13 | R | `kurrajong_dcf.xlsx`: 95 formulas, none volatile, dated units note on every sheet, "PV" labels, stated timing |
| E14 | R | NB4 section 4.6, including the circular check shown as such |
| E15, E16 | N/A | Guides deleted; week 1's guides are linked |
| E18 | R | `.gitignore`; every generated file goes to `output/` (checked after each run) |
| E19 | R here / O | README has no "fork"; "forked repo" is quoted and flagged in the Owner box |
| G1 | R | NB6 section 8 and `build_report`; PDF viewed |
| G2 | R | NB1 section 6, NB6 section 6, `save_price_chart` |
| G3 | R | NB3 section 10, NB4 section 6 |
| G4 | R | NB3 sections 2 to 8 |
| G5 | R | NB4 sections 2 to 5; tables in the PDF |
| G6 | R | NB4 section 7; task sheet section 12 |
| G7 | R | NB2 sections 1 and 2 |
| G8 | R | NB2 section 3 table; the caution on `dividendYield` in cell 88 |
| G9 | R | Each notebook ends in its module; `importlib.reload` in NB2 section 9 |
| G10 | R | No key needed; `.env` ignored; README pointer to FM_intro notebook 9 section 4 |
| G11 | R | `clean_text`; NB5 section 5; NB6 section 7 |
| G12 | R | NB5 (optional); NB6 section 8 recipe |
| G13 | R as advice | Task sheet sections 6 to 8, each "we suggest" |
| G14 | R | Option file moved out (checksum equal); the price-target CSV is the example |
| G15 | R | NB6 section 1; task sheet section 4, now listed in the Owner box |
| G16 | R / O | `DISCLAIMER`, NB6 section 2, task sheet section 11; wording for the owner |
| G17 | P | EV/EBITDA not taught (EV/EBIT is NB2 exercise 5); free float, gearing and half-year reporting are named at most |
| S1 | R | Old guides deleted; one new optional guide; FM_intro's linked |
| S2, S6, S7 | R | Six numbered self-study notebooks; README reading order and times |
| S3, S4 | R | Deleted; pointers to FM_intro notebook 9 |
| S5 | R | Task sheet section 1 table; notebook name kept as the 2025 requirement |
| P1 | R | Task sheet in 13 sections with learning goals, workstreams, layout, checklist |
| P2 | R / O | "internally consistent valuation"; ticker allocation in the Owner box |
| P3 | R | Four modules; suggested layout with example names only |
| P4 | R | Template complete and now uniform in all six |
| P5 | R | Timeout, status check, named exceptions, fallback; tested |
| P6 | R | BHP.AX, CBA.AX, `^AXJO`, a fictional AUD company |
| P7 | R | fpdf2 keyword style throughout; no deprecation warning in any run |
| P8, P9 | R | NB2 sections 4, 6 and 8 |
| P10 | R / O | Standard paragraph in README and task sheet; NB3 section 9; form of disclosure for the owner |
| P11 | O | Submission text unchanged; the three mechanisms flagged |
| P12 | R | NB6 section 1 and the finished report |
| P13 | R | NB6 section 1; no regulatory guide or section number cited |
| P14 | R here / O | New fictional commentary; FM_intro's copy is another repository's matter |
| P15 | N/A | Removed |
| P16 | R | NB4 section 7.8 |
| P17 | R | NB2 section 1 |
| X1, X2, X3 | R | Fresh runs in order; one H1 per notebook; no US spelling found |
| X4, X5, X6, X7 | N/A | Files deleted |
| X8 | R | Kernelspec on all seven; double quotes |
| X9 | R | `task_sheet.ipynb`; year-specific items removed to the LMS |
| X10 | R | Both large files gone; largest file 398 KB |
| X11 | R / O | README in plain prose; history untouched |
| D1, D3, D4, D8 to D11, D13 to D16 | R as decided | As the rows above |
| D2, D5, D6, D7, D12 | O | In the Owner to confirm box or the decisions register |

Blueprint file plan and module API: every path of section 2.1 exists and every path of section 2.2 is
gone. Built differently, all known and none new this round: `CONTENT_REVIEW.md` has no status table
yet (M7); chart sizes (M6); `fetch_table`'s fallback line reads "...; using the saved copy."; NB1
section 6 uses `np.allclose` where the blueprint wrote `.eq(100).all()`; NB2's second predict prompt
shows -20.0 first and then redefines the function to return `None`. `data/` holds 17 files where
blueprint 2.1 says 16, because `kurrajong_commentary.txt` is written from blueprint 3.7 and not
staged; `data/README.md` says seventeen and a test pins the exact list.

## 5. What I did not check

- The LibreOffice recalculation of the workbook (round 1's result; `data/` is byte-identical since).
- `tools/build_data.py` was not run (it needs `xlsxwriter` and, for the real files, the network).
- Git history was not searched for secrets (left to the owner by the decisions register).
- The eleven external links were not re-requested this round; none of them changed.
- Behaviour on Windows, on Python 3.14, and in a real Codespace built from the devcontainer.
- NB5 exercises 1 to 5 and NB6 exercises 1, 3 and 5 were executed (their asserts pass) and their PDFs
  rendered to PNG, but I opened only the files listed in section 3 item 7.
- The NB5 pointers into FM_intro's two fpdf guides ("quick guide, section 7") and the `strftime`
  pointer to FM_intro notebook 7 were taken from round 2's check, apart from confirming that
  `strftime` occurs in notebook 7 and in the quick guide.
- Redistribution terms of the Yahoo and Wikipedia data, the disclaimer wording and the AI paragraph:
  owner matters, flagged in the repository, not judged here.
