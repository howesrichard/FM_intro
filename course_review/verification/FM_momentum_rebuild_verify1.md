# FM_momentum (week 4) rebuild: independent verification, round 1

Date: 23 December 2026. Verifier did not write any of the material. Nothing in `/home/user/FM_momentum` was edited.

## Verdict

The rebuild is in good shape. Install, tests and every notebook run from a fresh environment with the network blocked; every stored text output equals a fresh run; all 247 reference values I recomputed independently match; all 34 collapsed code solutions run and their prose matches their output; assessment terms are unchanged; no secret and no assessed solution is in the tree.

One Blocker under the brief's definition (a wrong statement in a solution, a one-word fix), eight Should fix, eighteen Minor.

## How it was checked (what was actually run)

- Copy: `/tmp/claude-0/s/423323922360/scratchpad/work/verify/FM_momentum_r1/` (working tree without `.git`, copied 21:16 UTC; the working tree's file times had not changed when I finished). Scratch work is in the sibling folder `FM_momentum_r1_aux/`.
- Fresh venv `FM_momentum_r1_aux/venv`: `python3 -m venv`, then `pip install -r requirements.txt jupyter nbconvert ipykernel pytest`. Exit 0. Python 3.13, numpy 2.5.5, pandas 3.1.2, scipy 1.18.1, matplotlib 3.11.2, yfinance 1.9.0, nbconvert 7.18.0, pytest 9.2.0.
- `python -m pytest`: 50 passed. Tests read in full.
- Run A (`execA/`): each of the seven notebooks, the lab and the assessment executed alone with the standard nbconvert command, no `--allow-errors`, with `HTTP_PROXY`/`HTTPS_PROXY`/`ALL_PROXY` set to `http://127.0.0.1:9` (I confirmed separately that yfinance returns nothing under that setting), `MATPLOTLIBRC` set to matplotlib's packaged file, `PYTHONWARNINGS=default`. All exit 0. No warning in any output.
- Run B (`execB/`): the same with the plain command and no environment changes (this machine's `/etc/matplotlib/matplotlibrc`). All exit 0. Sizes recorded below.
- Stored against fresh: cell-by-cell text diff of dumps of stored and fresh notebooks (images compared by size and pixel dimensions only).
- Solutions (`sol/`): every ```` ```python ```` block inside a `<details>` was inserted as a code cell after its exercise and the notebook executed top to bottom: 34 code solutions, 0 errors (notebook 3 exercise 1 is prose). The withheld lab solutions notebook was executed in a copy: exit 0, outputs equal to stored.
- Independent recomputation (`indep/recompute.py`, numpy and pandas only, no import of `backtest_tools`; breakout by an explicit state loop, regression by normal equations, windows by my own date arithmetic, break-even by bisection): 247 comparisons against `data/check_values.json`, 0 failures. Lab check values recomputed by my own loop and bisection.
- `tools/make_check_values.py` run on a copy: output identical to the committed JSON.
- Charts: all 28 stored images extracted; 23 viewed (all of notebooks 1 (6 of 7), 2 (3 of 5), 3, 4, 5 (4 of 5), 6, 7).
- Live paths, once each from a scratch script (not in a notebook): `bt.download_prices(["CBA.AX"], ...)` worked (21 rows, within 0.00005 of the snapshot) and raised `RuntimeError` for a bad ticker; the notebook 4 Wikipedia code worked with `"Ticker" in table.columns` (101 tickers; 14 in, 14 out against the committed list).
- Sources opened: FA magazine obituary (Driehaus), IG Prime article (fees), Wikipedia PDT Partners, the Yahoo copy of TheStreet's Nvidia split article (through search). All four support the sentences that cite them.
- `jupyter nbconvert 3_momentum_evidence.ipynb --to slides` on a copy: works (32 sections, 18 notes blocks).

## Problems

| ID | Severity | Where | Evidence | Suggested fix |
|---|---|---|---|---|
| V1 | Blocker (wrong statement; one word) | `3_momentum_evidence.ipynb` cell 57, exercise 4 solution | "five of the eight worst months are in the 1930s (1931, two in 1932, 1933, 1938 and 1939). The other two are January 2001 and April 2009". The list in brackets has six months and six plus two is eight; the solution's own output shows six (1932-08, 1932-07, 1939-09, 1938-06, 1931-06, 1933-04). | "six of the eight". |
| V2 | Should fix (coordinator decision) | Stored outputs of all notebooks | Two execution environments are mixed. Notebooks 1, 2, 4, 7 are stored at 100 dpi in DejaVu Sans (PNG about 890 by 390). Notebooks 3, 5, 6, the lab and the withheld solutions are stored at 200 dpi in Inter (PNG about 1,550 by 800). With the plain command on this machine: nb1 1,506,191 bytes, nb2 1,039,482, nb4 1,686,242 (all over the 1 MB limit of blueprint 4.0), nb7 935,449; nb5 as stored is 972,586 (97% of the limit). With matplotlib's packaged rc: 673,547 / 476,316 / 123,374 / 720,149 / 447,485 / 243,610 / 435,956, lab 82,451. | Re-execute every notebook, the lab and the withheld solutions with `MATPLOTLIBRC=<venv>/lib/python3.13/site-packages/matplotlib/mpl-data/matplotlibrc` (what a Codespace gives) and record that in the PR notes. |
| V3 | Should fix | `2_signal_backtest.ipynb` cell 58 (stored error output) | The stored traceback contains `File /home/user/FM_momentum/backtest_tools.py:372`. A fresh run always writes the local path of whoever ran it. Notebook 1 avoids this with `%xmode Minimal`; notebook 2 does not, so the two deliberate-error cells of the week behave differently. | Use the notebook 1 treatment in notebook 2 (or drop it in both and accept a path), so that the stored output is path-free and the two agree. |
| V4 | Should fix | `2_signal_backtest.ipynb` cell 0 ("Before you start") and cell 57 | "`raise` and `ValueError` (week 2 notebook 2 section 7)" and "week 2 notebook 2 section 7 introduced `raise`". In week 2 as built (`/home/user/FM_equity_research/2_statements_and_ratios.ipynb`) and in its blueprint, `raise` is in section 6; section 7 is `DateOffset`. The week 4 blueprint section 1 has the same slip. | "section 6" in both places (and in blueprint section 1). |
| V5 | Should fix | `CONTENT_REVIEW.md` "Rewrite status"; `work/build/FM_momentum/PR_NOTES.md` | The status section still says "The seven teaching notebooks ... are written in a later step" and "All other findings: Notebooks step". The notebooks now exist. PR_NOTES.md covers the foundation step only. | Extend the status table to every finding (the coverage table below can be used) and complete the PR notes. |
| V6 | Should fix | `7_alpha_beta_and_the_2009_crash.ipynb` cell 11 | "That is close to 1, as you might expect of the largest company in the index." A market fact with no source, and not true of the whole 2010 to 2025 sample (BHP was larger for long stretches). | Drop the clause, or say "one of the largest companies in the index". |
| V7 | Should fix | `5_repeated_windows.ipynb` cell 86, exercise 5 | "a momentum strategy rebalanced every month, the way the academic studies in notebook 3 build theirs". `CONTENT_REVIEW.md` marks "overlapping portfolios" in Jegadeesh and Titman as "Not confirmed online", and notebook 3 part 2 lists the paper's design as unconfirmed. | "the way the French library's factor is rebuilt every month" (that is confirmed by the file header), or remove the clause. |
| V8 | Should fix | README contents table; time lines in notebooks 3 and 7 | Prose word counts excluding solutions: nb1 5,815; nb2 5,638; nb3 5,981; nb4 5,520; nb5 5,262; nb6 5,478; nb7 7,625. Notebook 7 is given 65 core minutes for 7,600 words, 42 code cells and four core exercises; notebook 3 is given 45 minutes for about 6,000 words and five exercises. The others work out at about 70 to 80 words a minute; these two at 117 and 133. | Raise the two estimates (about 90 and 60 to 70 minutes) or mark more of notebook 7 optional (for example the QQEW check in section 5 and "Beta through time"). Owner decision on workload. |
| V9 | Should fix (flag required by the brief; by design) | `data/ndx_prices.csv` | 1,974,373 bytes, the only file over 1 MB. Blueprint 2.2 and default D16 keep it as plain CSV. | None unless the coordinator wants gzip; then `load_prices` and the tests change. |
| V10 | Minor | Notebooks 1 and 6 | `nbformat_minor` 4 with no cell ids; the other five, the lab and the assessment are 4.5 with ids. All validate. | Normalise to 4.5. |
| V11 | Minor | `backtest_tools.py`, notebook 1 | `bt.log_returns` is defined (blueprint 3.2: taught in notebook 1 sections 3 and 9) and is not mentioned or used in any notebook. | Add it to the "saved versions" table in notebook 1 section 9 with one assert. |
| V12 | Minor | `3_momentum_evidence.ipynb` cell 26 | "1927 to 1989, the period before the paper was published". The paper is dated 1993. | "the period up to 1989". |
| V13 | Minor | `5_repeated_windows.ipynb` cell 57 | "the other three samples met that peak later, on its way down". The October sample's nearest points are 31 October 2012 (+51.1%, before the peak of 4 March 2013) and 31 October 2013 (+6.8%). True of the April and July samples only. | "the other samples met it earlier or later, lower down". |
| V14 | Minor | `4_cross_sectional_momentum.ipynb` cell 3 | Constant `N_NAMES = 5`; blueprint 4.0 fixes `N_POSITIONS` and notebooks 5 and 6 use it. | Rename, or leave and note the departure. |
| V15 | Minor | Charts | Notebook 1 section 8 teaches replacing power-of-ten tick labels on a log axis; the log charts in notebook 3 (cell 18) and notebook 5 (cell 69, top panel) keep `10^0`, `10^1`. Price axis labels: "AUD" in notebook 1, "A$" in notebook 2, plain "Price" from `bt.plot_trades`. | Set ticks in the two charts; pick one currency label. |
| V16 | Minor | `tests/test_snapshot.py` | Not vacuous, but: `test_check_values_has_the_fixed_keys` checks top-level keys only; `expected["entries"] + expected["exits"] == expected["trades"]` compares the JSON with itself; the `survivorship`, `original_loop`, `crash_2009.table`, `non_overlapping` std and t, and most `regression` entries are not reproduced by any test. (I reproduced all of them independently.) | Optional: add assertions for those groups. |
| V17 | Minor (coordinator) | `REWRITE_BLUEPRINT.md` in the repository root | Not in the file plan of blueprint 2.1; 181 KB; contains nine absolute scratch paths (`/tmp/claude-0/...`) and build instructions; `CONTENT_REVIEW.md` points students to it. Identical to the scratch blueprint. The other four repositories carry the same file, so this is a course-wide choice. | Decide once for the course: keep out of the student branch, or strip the scratch paths. |
| V18 | Minor | `4_cross_sectional_momentum.ipynb` cell 36 | `assert formation_prices.index.max() <= dates["formation_end"]` is true by construction (the frame was sliced to that date two cells earlier), so it cannot fail. | Assert on the two rows actually used: `start_prices.name` and `end_prices.name`. |
| V19 | Minor | First uses without a line of explanation | `value_counts()` (nb2 cell 21), `Index.intersection` (nb5 cell 43; `difference` was explained in nb1), `rename(columns=...)` (nb6 cell 39). | One clause each. |
| V20 | Minor | Unsourced but accurate statements | nb1 cell 72 (ASX closes hours before the US opens on the same date); nb5 cell 61 ("the best known is called Newey-West and the `statsmodels` library provides it"); nb3 cell 4 gives the fee figures as from an article "published in 2025" where the article says the Broadridge figures are as of 2023. | Add "as of 2023" to the fee sentence; the other two can stand or lose the named method. |
| V21 | Minor | `1_time_series_pandas.ipynb` cell 68 | "This is the first time the course uses `axis=`": the reviewed FM_intro notebook 9 has one `axis=1`. | "the first time the course explains `axis=`". |
| V22 | Minor | Stored outputs | Several cells store one print loop as two or three separate stream outputs (nb5 cells 10, 60, 71; nb7 cell 34 in a fresh run). Chunking varies from run to run; content is identical. Notebook 1 has a heading "Live data (optional)" that is not in the README's list of optional parts. | Cosmetic. |
| V23 | Minor | Conventions | CAGR in notebook 6 uses 4,045 "returns" including the first-row 0.0 (16.05 years); notebook 4 exercise 5 drops the first row. Each is internally consistent and the effect is in the fourth decimal. | A clause in notebook 6 section 2. |
| V24 | Minor (builder-reported, accepted) | README | Lab row has no time in either column; "Before this / After this" is a two-item list. Both read well. | None. |
| V25 | Minor (owner item K) | `Assessment/assignment.ipynb` new AI cell | "Include your statement of AI use with your submission." is a new instruction to teams. It follows the blueprint and is listed in the Owner box (item K). No date, weight, team size or criterion changed. | Owner to confirm, as flagged. |
| V26 | Minor (not verified) | `tools/build_data.py` | Compiles and `--help` works; not run (network, rate limits). The edited second-pass path the builder reported remains unexecuted. Old notebooks were removed with `rm`, so Git will show three deletions and three additions unless the coordinator uses `git mv` semantics at commit. | Coordinator note. |
| V27 | Minor | `1_time_series_pandas.ipynb` cell 21 | The deliberate-error cell carries a second line `%xmode Minimal` and the next cell starts with `%xmode Context` (builder-reported departure from blueprint 4.0). It works and the prose explains it. See V3. | Keep, and apply the same in notebook 2. |

## Finding coverage (`CONTENT_REVIEW.md`)

R = resolved, P = partly, N = not resolved, NA = not applicable now (content removed), O = left for the owner.

| ID | Status | Evidence |
|---|---|---|
| E1 | R | Committed list and prices are the default; nb4 section 2 selects the table by `"Ticker" in table.columns` with a fallback (ran live from a script). |
| E2, E3 | R | Lab cell 31: one run cell on `EXTENSION`, correct keyword for each function, one set of names. |
| E4 | R | `data/amd_prices.csv` has `YYYY-MM-DD` dates; lab filter prints 505. |
| E5 | R | nb4 section 5: original legend shown as wrong on purpose, then short and long/short profit computed and charted; nb3 section 5 teaches shorting first. |
| E6 | R | nb4 section 6(a): survivorship named and measured (1.78 against 1.46 for QQEW; 28.6% against 18.6% a year in exercise 5). |
| E7 | R | nb5 section 5 "this design cannot say"; nb7 section 5 universe alpha t 3.36. |
| E8 | R | nb5 sections 2 to 4 (113 zeros, 364 and 111 truncated windows; `window_dates` refuses). |
| E9 | R | nb5 section 1 "What this is not"; chained windows are the rebalanced strategy. |
| E10 | R | nb5 sections 5 to 7. |
| E11 | R | nb4 section 6(b). |
| E12 | R | nb4 section 6(d), section 8; true 12-month formation window. |
| E13 | R | nb4 section 6(c), `bt.eligible_tickers`; nb5 exercise 1. |
| E14, E15 | R | Lab step 5 and step 0 text. |
| E16 | R | nb3 section 6 table; stochastic formulas only. |
| E17 | R | Image deleted; nb3 section 1 table with sources. |
| E18 | R | nb3 section 2 and the "where each idea appears" table. |
| E19 | R | nb3 section 4. |
| E20 | R | nb3 section 8, "often called", source opened by me. |
| E21 | R | nb3 section 1 definition and fee sentence (source opened by me). |
| E22 | P / O | Teaching side: nb2 section 4 and exercise 3. Brief unchanged; Owner box A. |
| E23, E24, E26 | O | Brief unchanged; Owner box B, C, D. |
| E25 | P / O | nb3 sections 2, 3, 6 say what the evidence covers; brief wording is Owner box F. |
| E27 | O | Key not in the tree (pattern search: no key-like string in any file); revocation is the owner's. |
| E28 | R | Fresh install from `requirements.txt` succeeded; no pip cells. |
| E29 | R | No `inplace=True` in any notebook or module. |
| E30 | NA | Both notebooks rewritten; dates printed from `window_dates`. |
| G1 | R | Notebooks 1 and 2. |
| G2 | R | nb1 sections 2, 7, 8; `nlargest` at first use in nb4; `.squeeze()` not used. |
| G3 | R | nb3 section 5; nb4 section 5. |
| G4 | R | nb3 section 7; nb7 section 8. |
| G5 | R | Notebook 6. |
| G6 | R | nb1 section 1; nb4 section 1 (NVDA 1.1493, split source cited and found). |
| G7 | O | Owner box E; nb2 exercise 5 gives class practice. |
| G8 | R | nb3 sections 2, 3, 6, 9. |
| G9 | R | nb3 section 7; nb7 sections 6 and 7; nb6 section 7. |
| G10 | R | Every notebook ran with the network blocked. |
| G11 | R | README, devcontainer, `pytest.ini`. |
| G12 | R | Lab steps 2 and 3, `check_baseline`; solutions withheld outside the repository and verified by me. |
| G13 | R | "What did we find?" in nb4 s8, nb5 s5 and s9, nb6 s6, nb7 s5 and s7. |
| G14, G15 | P / O | Taught in nb2 and nb6 (exercise 5); deliverables are Owner box G. |
| S1 | R | Numbered notebooks, README table, "Before you start" and "Next" in each (the chain 1 to 7, lab, assessment is intact). |
| S2 | R | Lab opening paragraph and discussion question 2; nb3 exercise 1. |
| S3 | R | nb3 order; industry context is one optional section. |
| S4 | R | nb4 section order. |
| S5 | R | `backtest_tools.py`; nb4 section 7 table. |
| S6 | O | Owner box H. |
| P1 | R | Objectives, time, recap, next in all seven; lab has objectives and time. |
| P2 | R | 3, 2, 2, 2, 2, 2, 2 predict prompts; five exercises each; all solutions executed by me. |
| P3 | R | nb4 section 2 prints shape and first columns per table. |
| P4 | R | Snake case throughout; one naming slip (V14). |
| P5, P6 | R | Lab rules; stubs raise `NotImplementedError`. |
| P7 | P / O | AI paragraph added word for word (README, lab, assessment: checked by string comparison); the rest is Owner box H. |
| P8 | R | No slogans, no firm table. |
| P9 | R | Charts viewed; labels, units and legends present; the one mislabelled chart is the labelled reproduction of the original. V15 is cosmetic. |
| P10 | R | ASX data in notebooks 1, 2, 6, 7 and offered in the lab. |
| P11 | R | nb5 section 1. |
| P12 | P / O | nb1 section 6 defines the EMA with `adjust=False`; brief wording is Owner box F. |
| X1, X2, X4, X5 | NA / R | Old notebooks gone; nb3 has slide metadata on every cell and no `<style>`. |
| X3 | R | Image deleted. |
| X6 | P | Outputs are from a fresh run and execution counts are sequential; open points V2 (size and two environments) and V3 (local path in an output). |
| X7 | R | Plain `python3` kernelspec on all nine notebooks; no local path in metadata. |
| X8, X9 | R | Lab redone; assessment typos fixed (diff against HEAD read line by line). |
| X10 | R | `.gitignore`, requirements, slide export command (ran). |
| X11 | P | `Lab/AMD.csv` replaced (derived file equals HEAD's file rounded to four decimals: checked); folder capitalisation kept on purpose. |
| X12 | R | No American spellings found outside two paper titles; no em dashes in new text (the brief's original headings keep theirs). |

## Blueprint file plan and API: built or built differently

- Every file in blueprint 2.1 exists; `Lab/AMD.csv`, both PNGs and the three old notebooks are deleted. Extra file: `REWRITE_BLUEPRINT.md` (V17). `output/build_report.json` exists in the working tree and is gitignored.
- All 30 public functions of section 3 exist with the stated signatures and are exercised by tests. `bt.log_returns` is not taught (V11). No type hints, double quotes, no classes.
- No `.py` existed at HEAD, so no importable name could break. The lab's five function names and signatures are unchanged from HEAD; the old-style calls (`trading_algorithm_1(amd_df_filtered)`, `return_on_investment(pl_1, results_1_filtered)`, `profit_taking_strategy(..., profit_take_percentage=0.20)`) run against the withheld implementations. Only `raw` and `cols` (old loader temporaries) are gone.
- `raises-exception` tags: exactly nb1 cell 21, nb2 cell 58, and lab cells 16, 26, 31, 34. No other error output anywhere.
- "Using AI well": one section, notebook 6 section 8, four bold labels in order, closing line word for word.
- Optional headings match blueprint section 1 and the README sentence.
- Departures seen: V3/V27 (`%xmode`), `pd.concat(..., sort=True)` in nb1, V14, README items in V24, deletion with `rm`, status documents written at stage 0 (V5). Appendix A's second chained window (+0.289, +0.149) is wrong; my own code gives +0.3488 and +0.1039, the module's values.

## Verified correct

- Data: shapes, dates, four decimals, LF endings, sorted unique indexes, missing counts (STW.AX 24 October 2025 only), no gap after a first price, 101 tickers equal to the stored output of HEAD's `single_window.ipynb` cell 10, AMD file equal to HEAD's `Lab/AMD.csv`, agreement with week 5's snapshot (12,655 values, largest difference 0.0001).
- Independently recomputed and equal to `check_values.json` and to the notebooks' outputs: CBA breakout (+119.2%, +543.4%, 193 trades, 97 and 96, 48.3%, +3,987.6% without the lag, +50.9% at lag 2, +80.7% at 10 bp, CAGR, volatility, Sharpe, drawdowns, break-even 40.59 bp, 689 and 547 condition days); all ASX regressions; the single window (names, formation returns, 2.762, 1.898, 1.778, 85-name universe, skip-month variant, NVDA weight 36.8%); survivorship CAGRs; 2,388 repeated windows and their statistics and autocorrelations; the four non-overlapping samples; the chained series (ten windows, 2,511 days, CAGR, Sharpe, drawdown, the four chains ending at 2.30, 0.53, 0.34, 1.00); all QQQ and QQEW regressions; factor means and t-statistics; worst months; 2008 to 2009 cumulative returns; 2009 betas (-1.08, 2.98, 0.69); rolling beta extremes; drawdown dates (-57.8% September 2009, -78.4% September 1939, 1932 peak regained December 1956); alpha by sub-period.
- Lab: 505 rows, 249 buys, 2,062,636.00, 1,520,474.00, 73.72%, 81.73%, 193.08% and 71.32%; worked example 10.62%.
- Prose against output: every figure I read in the seven notebooks and their solutions matches a printed value, except V1.
- Finance and statistics statements read and found sound, including: simple against log returns; the lag convention and its stated assumption; Sharpe times root-years equals the t-statistic at a zero rate; half-and-half has the same Sharpe ratio; the chord argument in nb6 exercise 3; raw-return intercept equals alpha plus (1 - beta) times the risk-free rate; squared-return share explains the breakout beta of 0.34.
- Assessment: diff against HEAD shows only the listed typos, `$n$` and `$t$`, the comment line, kernelspec, and three added markdown cells (Owner box, pointer, AI paragraph). No code, no outputs. No notebook, lab or withheld solution computes a rate-of-change signal, compares two moving averages or computes MACD; the three names appear only in notebook 3's classification table and in the brief.
- Cross-week pointers checked against the built weeks 2 and 3 and the reviewed week 1: all correct except V4.

## Not checked

- `tools/build_data.py` was not run. The fresh-download path, retries and Ken French download were not re-executed.
- The notebooks were not executed with `USE_LIVE_DATA = True`; the two live code paths were exercised once from a script.
- Python 3.14 (the Codespaces default noted in the review brief) was not tried; only 3.13.
- Five of the 28 charts were not opened (nb1 cell 79, nb2 cells 32 and 56, nb5 cell 38, the lab chart); their code and fresh rendering raised nothing.
- Wikipedia pages for AQR, SAC and Point72, and the Daniel and Moskowitz, Moskowitz, Ooi and Pedersen, Jegadeesh, Lehmann and Carhart abstracts were not re-opened; I relied on the sources table in `CONTENT_REVIEW.md` for those.
- The reference `original_loop` counts were reproduced by running the notebook's own function, not by a separate implementation.
- The devcontainer was not built.
