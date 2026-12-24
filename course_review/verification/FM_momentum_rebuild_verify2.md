# FM_momentum (week 4) rebuild: independent verification, round 2

Date: 24 December 2026 (UTC). The verifier wrote none of the material and edited nothing in `/home/user/FM_momentum`.

## Verdict

Every Blocker and Should-fix item of round 1 is fixed or was left with a stated reason that I checked. The fixes introduced no failure: install, tests and all nine notebooks run from a fresh environment with the network blocked, every stored text output equals a fresh run, and every stored image is byte-identical to a fresh render.

New in this round: one Blocker under the brief's definition (a wrong arithmetic clause in notebook 7, a one-clause fix), three Should fix, twelve Minor.

**State of the repository while I worked.** I copied the working tree at about 21:41 UTC on 23 December. While I was working the coordinator committed it as `dd43ada` ("Rebuild the week ... (checkpoint)"). Every file in that commit is byte-identical to my copy. One file in my copy is not in the commit: `REWRITE_BLUEPRINT.md` (see W2). "HEAD" in the brief's diff checks therefore means the pre-rebuild commit `599d099`.

## How it was checked (what was actually run)

- Copy: `/tmp/claude-0/s/423323922360/scratchpad/work/verify/FM_momentum_r2/`. Scratch: sibling folder `FM_momentum_r2_aux/`.
- Fresh venv `FM_momentum_r2_aux/venv` (`python3 -m venv`; `pip install -r requirements.txt jupyter nbconvert ipykernel pytest`, exit 0). Python 3.13.18, numpy 2.5.5, pandas 3.1.2, scipy 1.18.1, matplotlib 3.11.2, yfinance 1.9.0, nbconvert 7.18.0, pytest 9.2.0.
- `python -m pytest`: 54 passed (twice: once with the network blocked). The four new tests and the changed ones were read.
- Run A (`execA/`): seven notebooks, the lab and the assessment, each alone, standard nbconvert command, no `--allow-errors`, with all proxy variables set to `http://127.0.0.1:9`, `MATPLOTLIBRC` set to matplotlib's packaged file, `PYTHONWARNINGS=default`. All exit 0. No warning and no stderr in any output. No file written outside the notebooks themselves.
- Run B (`execB/`): the same with the plain command and this machine's own matplotlib settings. All exit 0.
- Stored against fresh (run A): cell-by-cell text diff of dumps; all 28 PNGs compared byte for byte.
- Round 1 against round 2: text diff of the dumps of every notebook, the README, `CONTENT_REVIEW.md`, tests and tools, to see exactly what the fixes changed.
- Solutions (`sol/`): every `python` block inside a `<details>` inserted as a code cell after its exercise and each notebook executed top to bottom: 34 code solutions (5, 5, 4, 5, 5, 5, 5), 0 errors, no stderr; notebook 3 exercise 1 is prose. The withheld lab solutions notebook executed in a copy: exit 0, outputs equal to stored.
- Independent recomputation, two scripts, neither imports `backtest_tools`:
  - my own (`indep/mine.py`): breakout by vectorised pandas, regressions by `numpy.linalg.lstsq` with standard errors from the residual variance, windows by my own date arithmetic, break-even by bisection: 194 comparisons with `data/check_values.json`. One real difference of convention (below), no error.
  - round 1's script, rerun unchanged on the round 2 data: 247 comparisons, 0 failures.
- `tools/make_check_values.py` run on a copy: output equals the committed JSON except the `built` date (W9).
- Charts: all 28 stored images and the 4 images produced by solutions were looked at.
- Sources opened: the IG Prime fee article and the French library's momentum factor page.
- Prose: notebooks 2 to 7 and the lab read in full with their outputs; notebook 1 read at heading level plus every line changed since round 1 and selected passages.

## Round 1 items: fixed or not

| R1 ID | Status | Evidence |
|---|---|---|
| V1 (Blocker) | Fixed | nb3 exercise 4 solution: "six of the eight worst months are in the 1930s"; the solution's output lists six. |
| V2 | Fixed | All nine notebooks are stored at 100 dpi in the packaged font; every stored PNG is byte-identical to my run A. Sizes: 676 / 475 / 123 / 721 / 450 / 246 / 436 KB, lab 82 KB. See W4 for the residual fragility. |
| V3, V27 | Fixed | nb2 cell 58 carries `%xmode Minimal`, the next code cell `%xmode Context`; the stored error is one line; no `/home/`, `/tmp/`, `/root/` or `/Users/` string in any notebook. |
| V4 | Fixed | "section 6" in nb2 cells 0 and 57; week 2 notebook 2 has `raise` in section 6 (checked in `/home/user/FM_equity_research`). |
| V5 | Fixed | `CONTENT_REVIEW.md` has a status row for every finding; `PR_NOTES.md` covers notebooks, stored outputs and round 1. But see W2. |
| V6 | Fixed | nb7 cell 11: the unsourced clause is gone. |
| V7 | Fixed | nb5 exercise 5 refers to the monthly rebuilding of the factor; the French library page says the portfolios are formed monthly (opened). |
| V8 | Fixed as an estimate | nb3 60/75 and nb7 90/100 in the notebooks, README and review; totals 525 and 610 add up. Workload itself: W3. |
| V9 | Unchanged by design | `data/ndx_prices.csv` 1,974,373 bytes (default D16). |
| V10, V11, V13, V14, V18, V19, V21 | Fixed | Seen in the diff and in fresh output. |
| V12 | Fixed, clumsily | See W5. |
| V15 | Mostly fixed | Log ticks set in nb3 and nb5; nb2 price axes say AUD. Remainder in W10. |
| V16 | Fixed | 54 tests; regression, survivorship, factor, crash and non-overlapping groups are reproduced. Remainder in W11. |
| V17 | Resolved by removal | The file is not in commit `dd43ada`. This created W2. |
| V20 | Left, with a reason that holds | The article says the fee "now stands at 1.35%" and "16.01%", and is dated 2025. |
| V22 | Partly | One stream per print loop in the stored files; a fresh run of nb5 still splits two of them (W8). |
| V23 | Addressed | A convention sentence was added to nb6; its wording is W6. |
| V24, V25, V26 | Owner or coordinator | No change needed. |

## Problems found in round 2

| ID | Severity | Where | Evidence | Suggested fix |
|---|---|---|---|---|
| W1 | Blocker (wrong arithmetic statement; one clause) | `7_alpha_beta_and_the_2009_crash.ipynb` cell 59, last bullet | "the momentum factor lost about 49%, and 34 percentage points of that came in April alone". April's return was -34.36% of the value at the start of April. Of the 49.4% lost from the end of February, March took 11.8 points, April 30.3 (0.882 x 0.3436) and May 7.3. Returns compound and do not add, which notebook 1 teaches. | "and April alone was a loss of 34%". |
| W2 | Should fix | `CONTENT_REVIEW.md` lines 404 and 408 | Both say the specification is "`REWRITE_BLUEPRINT.md` in the repository root" and cite its sections 6 and 12. The file is not in commit `dd43ada` and not in the working tree. | Remove the two references, or commit the file. |
| W3 | Should fix (owner and coordinator) | README contents table and "Where this fits" | The week is 525 minutes of core self-study (8.8 hours) plus a 1.5-hour lab, described as "Week 4 of 6". The request that started this run says the course is six consecutive eight-hour days with lectures and interactive work. As built, the core alone does not fit one such day. This is not a defect against the blueprint. | Decide what is delivered in the day and what is marked optional or pre-reading; notebook 7 sections 4(a) and "Beta through time", notebook 3 section 4 and notebook 5 section 8's four-chain comparison are the natural candidates. |
| W4 | Should fix (coordinator) | Stored outputs, all notebooks | Stored outputs are reproducible only with `MATPLOTLIBRC` pointing at the packaged file. With the plain command on this machine: nb1 1,508,717 bytes, nb2 1,038,755, nb4 1,686,609 (all over 1 MB), nb5 973,212, nb7 935,085. The rule is recorded in `PR_NOTES.md`, outside the repository. | Any later re-execution must use the same setting; consider a line in `tools/` or the README's maintainer notes. |
| W5 | Minor | `3_momentum_evidence.ipynb` cell 26 | "1927 to 1989, the period up to 1989" says the same thing twice (the V12 fix). | "1927 to 1989, the years the original studies could have used" or just "1927 to 1989". |
| W6 | Minor | `6_costs_and_performance.ipynb` cell 14 | "changes the answer only in the fourth decimal place". Computed: 0.050103 against 0.050116 for the rule and 0.122968 against 0.123000 for buy and hold, differences of 0.000013 and 0.000032. | "changes the answer by less than 0.01 percentage points". |
| W7 | Minor | `3_momentum_evidence.ipynb` cell 23 | "the average return of past winners over past losers was not luck". A t-statistic of 4.5 makes luck very unlikely; it does not exclude it, and the notebook's own next section qualifies the result. | "is very unlikely to be luck". |
| W8 | Minor | `5_repeated_windows.ipynb` cells 10 and one later print loop | Stored as one stream output; a fresh run splits them into several. Content identical. | Cosmetic; no action needed. |
| W9 | Minor | `tools/make_check_values.py` | Stamps today's date in `meta.built`, so regenerating on another day changes one line of `data/check_values.json` with no change of data. | Take the date from the data files, or leave and note it. |
| W10 | Minor | Chart labels | nb2 equity charts say "Value of $1 invested" for an AUD share where nb1 says "Value of 1 AUD invested"; `bt.plot_trades` and the lab chart say "Price" with no currency (round 1 records this as deliberate for `plot_trades`). | One wording for the growth-of-1 axis. |
| W11 | Minor | `tests/test_snapshot.py::test_original_loop_counts_are_consistent` | Two assertions compare the JSON with itself; the old loop is reproduced by the tool and by notebook 5, not by a test. Stated in the build record. | Optional. |
| W12 | Minor | README, lab, assessment AI cell | The heading "## Using AI assistants" is followed by the paragraph's own bold "**Using AI assistants.**". The paragraph is the fixed standard text, so this is a course-wide choice. | Drop the heading or accept. |
| W13 | Minor | `Assessment/assignment.ipynb` Owner box | Items run A to I, then K. J and L exist only in `CONTENT_REVIEW.md`. | Add "J, L: see CONTENT_REVIEW.md" or renumber. |
| W14 | Minor | `Lab/Simple_Strategy.ipynb` cell 34 | `buy_hold_profit = 100 * (...)` hard-codes 100 where the functions take `share_size`. | Use a named constant. |
| W15 | Minor (by design) | `data/ndx_prices.csv` | 1,974,373 bytes, the only file over 1 MB. | None unless gzip is wanted. |
| W16 | Minor (not verified) | `tools/build_data.py`, live paths, devcontainer, Python 3.14 | Compiles; not run. | Coordinator note. |

## Finding coverage (`CONTENT_REVIEW.md`)

R = resolved, P = partly, NA = content removed, O = left for the owner. Evidence is from my own reading and runs unless marked (r1), where I relied on round 1 because the file has not changed.

| ID | Status | Evidence |
|---|---|---|
| E1 | R | Committed list is the default; nb4 section 2 selects by `"Ticker" in table.columns` (live path not rerun; r1 ran it). |
| E2, E3, E4 | R | Lab cell 31 one run cell on `EXTENSION`; filter prints 505 rows. |
| E5 | R | nb4 section 5: legend reproduced as wrong on purpose, then short profit -898,383 and long/short 863,568. |
| E6 | R | nb4 section 6(a): 1.78 against 1.46; exercise 5: 28.6% against 18.6%. |
| E7 | R | nb5 section 5; nb7 section 5 (universe alpha t 3.36, 6.71 against QQEW). |
| E8 | R | nb5 sections 2 to 4: 113 zeros, 364 and 111 truncated; `window_dates` refuses. |
| E9, E10, E11, E12, E13 | R | nb5 sections 1 and 5 to 8; nb4 sections 6(b), 6(c), 6(d). |
| E14, E15 | R | Lab step 5 and step 0. |
| E16 | R | nb3 section 6: assessed rules named and classified only; no implementation anywhere (pattern search of all code cells, the module, tests and the withheld solutions). |
| E17, E18, E19, E20, E21 | R | nb3 sections 1, 2, 4, 8; fee sentence checked against the article. |
| E22 | P / O | nb2 section 4 states the convention; brief unchanged; Owner box A. |
| E23, E24, E26 | O | Owner box B, C, D. |
| E25 | P / O | nb3 sections 2, 3, 6; Owner box F. |
| E27 | O | No key-like string in the tree (three pattern searches, counts only); revocation is the owner's. |
| E28 | R | Fresh install exit 0; no pip cell. |
| E29 | R | No `inplace=True`. |
| E30 | NA | Notebooks rewritten. |
| G1 to G6, G8, G9 | R | Notebooks 1 to 7 as listed in the review's own status table; each pointer checked. |
| G7 | O | Owner box E. |
| G10 | R | All notebooks ran with the network blocked. |
| G11 | R | README, devcontainer, `pytest.ini`. |
| G12 | R | Lab worked example and `check_baseline`; solutions outside the repository, executed by me. |
| G13 | R | "What did we find?" sections present in nb4, nb5, nb6, nb7. |
| G14, G15 | P / O | Taught in nb2 and nb6; Owner box G. |
| S1 to S5 | R | Numbered notebooks; "Before you start" and "Next" chain intact. |
| S6 | O | Owner box H. |
| P1, P2 | R | Objectives, time, before-you-start, predict prompts (at least two per notebook), five exercises with collapsed solutions, recap, next: present in all seven. |
| P3, P4, P5, P6, P8, P10, P11 | R | As in round 1; unchanged text. |
| P7 | P / O | AI paragraph in README, lab, brief; "Using AI well" is nb6 section 8; Owner box H, K. |
| P9 | R | All charts viewed; W10 is cosmetic. |
| P12 | P / O | nb1 section 6; Owner box F. |
| X1, X2, X4, X5 | NA / R | Old notebooks gone. |
| X3 | R | Images deleted. |
| X6 | R | Stored equals fresh, text and images; execution counts sequential; no local path. |
| X7 | R | Plain `python3` kernelspec on all nine; nbformat 4.5 with unique ids; all validate. |
| X8, X9, X10 | R | Lab redone; brief typos fixed (diff below). |
| X11 | P | `Lab/AMD.csv` replaced; W15. |
| X12 | R | No em dash outside the brief's original headings; no American spelling outside code keywords and one paper title. |

## Blueprint file plan and API

- Every file of blueprint 2.1 is in commit `dd43ada`. The three old notebooks, `Lab/AMD.csv` and both PNGs are deleted. `REWRITE_BLUEPRINT.md` is not committed (W2). `output/build_report.json` is in the working tree and gitignored.
- `backtest_tools.py`: 30 public functions, the same 30 names as the blueprint's section 3 tables, signatures equal, every one with a docstring, no type hints, no `inplace`, no `np.random`. Unchanged since round 1.
- No `.py` existed before the rebuild, so no importable name can break. The lab's five function names and keyword arguments are unchanged; the withheld solutions call them in the old style and run.
- `raises-exception` tags: nb1 cell 21, nb2 cell 58, lab cells 16, 26, 31, 34. No other error output.
- Departures recorded by the builder and seen by me: `%xmode` in the two deliberate-error cells; times of nb3 and nb7 raised above the blueprint's.

## Verified correct

- **Numbers.** My 194 comparisons and round 1's 247 all agree with `check_values.json` and with the notebooks' outputs: the CBA breakout (+119.2%, +543.4%, 193 trades, 48.3%, +3,987.6% without the lag, +50.9% at lag 2, +80.7% at 10 basis points, break-even 40.59), all ten regressions, the single window, the 2,388 repeated windows and their statistics, the four non-overlapping samples, the ten chained windows and their measures, the factor means and t-statistics, the eight worst months, the 2008 to 2009 cumulative returns and the 2009 betas. The one convention difference: `survivorship.ew_universe_cagr` uses the number of returns (n - 1 rows), where a first-row-zero series gives 0.2856 against the recorded 0.2857; notebook 6 now says so.
- **Prose against output.** Every figure I read in notebooks 2 to 7, their 34 solutions and the lab matches a printed value, except W1 and W6.
- **Finance and statistics statements** read and found sound: the lag convention; t-statistic and standard error; Sharpe ratio times root-years equals the t-statistic at a zero rate (derived); half-and-half has the same Sharpe ratio; raw-return intercept equals alpha plus (1 - beta) times the risk-free rate; the chord argument in nb6 exercise 3; the standard error of a difference in nb7 exercise 5; beta as covariance over variance.
- **Citations.** The six papers' journal, volume and pages match what I know of them; the abstracts as paraphrased (Jegadeesh and Titman; Moskowitz, Ooi and Pedersen; Daniel and Moskowitz) are accurate. The French library page confirms the 30th and 70th NYSE percentiles, monthly formation, months -12 to -2, and NYSE, AMEX and NASDAQ. Nvidia's splits (4-for-1 in July 2021, 10-for-1 in June 2024) are correct.
- **Cross-week pointers.** `brentq` is in week 3 notebook 4 section 4; `raise` in week 2 notebook 2 section 6; `resample` and annualised volatility in week 2 notebook 1; week 5 uses a 2.0% risk-free rate. All as the notebooks say.
- **Assessment.** Diff against `599d099`: an Owner box, a reading pointer and the AI cell added; `$n$` and `$t$`; five typos; one comment line. No date, weight, team size or criterion changed; no code, no outputs. No teaching file, test, tool or withheld solution computes a rate of change signal, a moving-average comparison or MACD.
- **Rules.** No secret; NewsAPI appears only as a word in `CONTENT_REVIEW.md`. No stray `__pycache__`, `.pytest_cache` or `.ipynb_checkpoints` in the repository. Repository 6.2 MB without `.git`.

## Not checked

- Notebook 1's prose was not read in full this round (round 1 did; five lines changed since and I read those).
- `tools/build_data.py` was not run; no notebook was run with `USE_LIVE_DATA = True`; the devcontainer was not built; Python 3.14 was not tried.
- Wikipedia pages for AQR, PDT, SAC, Point72 and Driehaus, the TheStreet article and the Financial Advisor obituary were not reopened; the facts quoted from them agree with what I know.
- The old loop's counts (113, 364, 111) were not reproduced by separate code of mine; they come from the notebook's own loop, which ran.
- The lab's old-style calls were exercised only through the withheld solutions notebook.
