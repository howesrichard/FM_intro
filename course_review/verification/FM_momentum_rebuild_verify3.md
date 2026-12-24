# FM_momentum (week 4) rebuild: independent verification, round 3

Date: 24 December 2026 (UTC). The verifier wrote none of the material and edited nothing in `/home/user/FM_momentum`.

## Verdict

No Blocker. Every Blocker and Should-fix item of round 2 is fixed or was left for the owner with a reason that holds. The fixes introduced no failure: a fresh install, the tests, all nine notebooks and all 34 collapsed solutions run with the network blocked; every stored output is reproduced, and `tools/run_notebooks.py` reproduces the eight executed notebooks byte for byte.

New in this round: three Should fix and ten Minor. Two of the Should-fix items come from the decisions register (`COURSE_DECISIONS.md`, C17, C19, C20, added 24 December 2026 after this week's blueprint was written), not from a builder's mistake. The third is a real ambiguity in the lab's extension rules that changes the answer on the default data.

State of the repository: HEAD is `dd43ada` (the checkpoint commit). The working tree has ten modified files and one untracked file (`tools/run_notebooks.py`), which are the round 2 fixes. "HEAD" below means `dd43ada`; the pre-rebuild commit is `599d099`.

## What was run

- Copy of the working tree without `.git`: `/tmp/claude-0/s/423323922360/scratchpad/work/verify/FM_momentum_r3/`. Scratch: sibling folder `FM_momentum_r3_aux/`.
- Fresh venv (`python3 -m venv`, then `pip install -r requirements.txt jupyter nbconvert ipykernel pytest`, exit 0). Python 3.13.18, numpy 2.5.5, pandas 3.1.2, scipy 1.18.1, matplotlib 3.11.2, yfinance 1.9.0, nbconvert 7.18.0, pytest 9.2.0, requests 2.34.2, lxml 6.2.1.
- `python -m pytest` with every proxy variable pointed at `127.0.0.1:9`: 55 passed. The changed and new tests were read; the list of assertions in `tests/test_backtest_tools.py` was read.
- Run A (`execA/`): the seven notebooks, the lab and the assessment, each alone, the standard nbconvert command, no `--allow-errors`, network blocked, `MATPLOTLIBRC` set to matplotlib's packaged file, `PYTHONWARNINGS=default`. All exit 0. No stderr output and no warning in any notebook.
- Run B (`execB/`): the same with the bare command and this machine's own matplotlib settings (`/etc/matplotlib/matplotlibrc`, `figure.dpi` 200). All exit 0.
- Run C (`execC/`): `python tools/run_notebooks.py` on a copy, network blocked. Exit 0. All eight notebooks it executes came out byte-identical to the stored files.
- Stored against fresh (run A): cell-by-cell comparison of the full output JSON, plus text dumps and an MD5 of every PNG. Differences: none, except that three print loops (one cell in notebook 1, two in notebook 5) arrive as several stream pieces with the same text; the tool joins them (M6).
- `nbformat.validate` on all nine notebooks: valid, nbformat 4.5, unique cell ids, `python3` kernelspec ("Python 3"), no local path in any file, execution counts sequential (the assessment is stored unexecuted).
- Solutions (`sol/`): every `python` block inside a `<details>` inserted after its exercise and each notebook executed top to bottom, network blocked: 34 code solutions (5, 5, 4, 5, 5, 5, 5), 0 errors, no stderr. Notebook 3 exercise 1 has a prose solution. The withheld lab solutions notebook (`scratchpad/withheld/FM_momentum/Lab/Simple_Strategy_solutions.ipynb`) executed on a copy: exit 0, outputs equal to stored.
- Independent recomputation: three scripts of my own (`indep/mine1.py`, `mine2.py`, `mine3.py`), none importing `backtest_tools`. Breakout by an explicit state loop; rolling quantities by explicit loops; regressions by `numpy.linalg.lstsq` with standard errors from the residual variance; windows by my own date arithmetic; the old loop rebuilt by array positions; break-even by bisection; the lab's baseline and both extensions by my own loops; money-weighted return by `brentq` on my own cash flows. Results under "Verified correct".
- `tools/make_check_values.py` run on a copy: `data/check_values.json` byte-identical (the recorded date is kept). After I altered one recorded value, a rerun restored the values and stamped today's date, as intended.
- `jupyter nbconvert 3_momentum_evidence.ipynb --to slides`: writes the deck (one nbconvert notice about missing alt text on a chart).
- Charts: all 28 stored images and the 4 images produced by solutions were looked at.
- Sources opened by me: the French library page for the ten prior-return portfolios; the *Financial Advisor* obituary of Richard Driehaus; the IG Prime fee article.
- Prose: all seven notebooks, the lab, the README, `data/README.md` and the changed parts of `CONTENT_REVIEW.md` were read in full with their outputs (notebook 1 included, which round 2 read only in part).

## Round 2 items: fixed or not

| R2 ID | Status | Evidence |
|---|---|---|
| W1 (Blocker) | Fixed | nb7 cell 59 now reads "the momentum factor lost about **49%**, and April alone was a loss of about 34%." April 2009 `mom` is -34.36% in the file; March to May compounds to -49.4% (my computation). |
| W2 | Fixed | No `REWRITE_BLUEPRINT` or `PR_NOTES` string anywhere in the tree. |
| W3 | Not changed, set out for the owner | `CONTENT_REVIEW.md` "For the owner, beyond the brief" lists candidates. Superseded since by decision C19: see X3. |
| W4 | Fixed by a tool | `tools/run_notebooks.py` reproduces the stored files byte for byte (run C). Residue in M6. |
| W5 | Fixed | nb3 cell 26: "1927 to 1989: 0.71% a month, t-statistic 4.15." |
| W6 | Fixed | nb6 cell 14: "by less than 0.01 percentage points". Computed differences 0.0013 and 0.0032 points. |
| W7 | Fixed | nb3 cell 23: "is very unlikely to be luck". |
| W8 | Fixed in the stored files | The tool joins the stream pieces; a bare nbconvert run still splits three of them (M6). |
| W9 | Fixed | `keep_built_date` in `tools/make_check_values.py`; tested both ways (see above). |
| W10 | Fixed, with one regression | nb2 cells 32 and 41 say "Value of 1 AUD invested (log scale)"; outputs are fresh. The lab's chart now says "Price (USD)" whatever share is chosen (M1). Remaining variety in M9. |
| W11 | Addressed | New `test_original_loop_is_reproduced`. Remarks in M8. |
| W12, W15 | Left by design | Unchanged. |
| W13 | Fixed | Owner box has a line for J and L. |
| W14 | Fixed | `SHARES_HELD = 100` in the lab cell 34 and in the withheld solutions. |
| W16 | Still not run | See "Not checked". |

## Problems found in round 3

| ID | Severity | Where | Evidence | Suggested fix |
|---|---|---|---|---|
| X1 | Should fix | `Lab/Simple_Strategy.ipynb`, step 6, rules 3 and 4; the withheld solutions' check values | Rule 3: "If it is met and you hold shares, sell `accumulated_shares // 2` shares ... and do nothing else that day." When one share is held, `1 // 2` is 0. The rules do not say whether that day counts as a sale of nothing (so no purchase), or as no sale (so the buy test applies). On the default data (AMD, 2020 to 2021, profit-taking at 20%) the holding does reach one share. My own loop gives, for the literal reading, 67 buys, 17 sales, profit 96,981.70; for the other reading, 232 buys, 43 sales, profit 435,577.19. The withheld solutions use the second reading (`elif sale_test and accumulated_shares // 2 > 0`) and print 435,577.19 as the value "a marker can compare a submission with". A student who follows rule 3 as written gets the other number. Stop-loss at 20% is unaffected (both readings: 249 buys, profit 1,520,474.00). | Add one sentence to rule 3, for example "If `accumulated_shares // 2` is 0 (you hold one share), there is no sale and rule 4 applies", and keep the solutions as they are; or choose the other reading and change the solutions. |
| X2 | Should fix (decision made after the build) | `7_alpha_beta_and_the_2009_crash.ipynb`, last cell ("Next") | "the risk module later in the course returns to it." `COURSE_DECISIONS.md` C17 now reads "Dropped: six days leave no room for a seventh module (24 December 2026)." The sentence points to something that will not exist. It followed the blueprint (section 4.7 and A34), which predates the decision. | Delete the clause: "Drawdown was measured in full this week (notebook 6)." |
| X3 | Should fix (coordinator; outside this week's blueprint) | `README.md` ("Week 4 of the Financial Modelling course", "Week 4 of 6", times as self-study minutes, 525 core plus a 1.5-hour lab); every notebook's "week N" pointers; nb6 section 8 ("the only one of its kind this week"); the AI paragraph; `CONTENT_REVIEW.md` ("This is a delivery decision for the owner and has not been made here") | The register now holds C19 (six consecutive eight-hour days, one repository a day, an in-class path that fits the day with the rest kept as "Going further", FM_intro as pre-work) and C20 (a substantial AI strand each day including agents, superseding the one short section a week). The rebuilt week is still a week of self-study with one short AI section. Nothing here is wrong against the blueprint it was built from. | A refit pass for all days: mark the in-class path and "Going further" in the README table and headings; reword "week" where the register says "day"; update the `CONTENT_REVIEW.md` note. |
| M1 | Minor (regression from the W10 fix) | `Lab/Simple_Strategy.ipynb` cell 7 | `ax.set_ylabel("Price (USD)")` is fixed text. Cell 4 invites `TICKER = "BHP.AX"` and four other ASX shares, priced in Australian dollars; the title uses `TICKER` but the axis would still say USD. The withheld solutions carry the same line. | `currency = "USD" if TICKER == "AMD" else "AUD"` and use it in the label. |
| M2 | Minor | nb3 cell 14 (column table), nb3 exercise 5 solution ("top and bottom **tenths** of shares"), nb7 cell 51 | `losers` and `winners` are described as "the tenth of US shares with the lowest (highest) prior return". The French library page says "The portfolios are constructed monthly using NYSE prior (2-12) return decile breakpoints" (opened 24 December 2026: `https://mba.tuck.dartmouth.edu/pages/faculty/ken.french/Data_Library/det_10_port_form_pr_12_2.html`). With NYSE breakpoints and value weights the portfolios are deciles by NYSE ranking, not a tenth of all US shares by count. | "the lowest (highest) of ten portfolios ranked on prior return (NYSE breakpoints)". |
| M3 | Minor | nb5 cell 73 (section 9) | "which fixes the mean only to within about 11 percentage points either way". 11 points is one standard error. Section 7 of the same notebook gives the two-standard-error range (-23% to +21%), and notebook 7 teaches "plus or minus two standard errors". | "with a standard error of about 11 percentage points". |
| M4 | Minor | nb4 cells 20 and 34 (`enumerate`), nb5 cell 10 (`enumerate`) and cell 54 (`zip`) | The blueprint (10.2, A24) and CROSS_CHECK say `zip` and `enumerate` are not used this week. They are used, with no pointer. Week 3 teaches both (notebook 2 section 1, notebook 3 section 9), so nothing is used before it is taught. | Add "(week 3)" at first use, or leave. |
| M5 | Minor | `README.md`, "Other files" row for `backtest_tools.py` | "Each function is first written step by step in a notebook." Not so for `trading_day_on_or_before`, `window_dates`, `repeated_windows`, `chained_windows`: the notebooks describe what they do and use them. | "Most functions are first written step by step in a notebook". |
| M6 | Minor (coordinator) | `tools/run_notebooks.py` (untracked), `data/README.md` line 242, `tools/build_data.py` docstring | (a) The tool is untracked and must be added to the commit. (b) Stored outputs come from the tool, not from the bare command: on this machine the bare command gives 200-dpi images (notebooks 1, 2 and 4 at 1.51, 1.04 and 1.69 MB) and splits three print loops. (c) `data/README.md` and `build_data.py` still say only "re-execute the notebooks". (d) The tool's docstring says "four notebooks went over 1 MB"; three do here. | Name the tool in `data/README.md`; correct the count or say "several". |
| M7 | Minor (coordinator) | `CONTENT_REVIEW.md`, "Lab solutions" | "The course owner holds it." The withheld notebook exists only in the session scratchpad, which can be cleared. | Hand the file over, or reword. |
| M8 | Minor | `tests/test_snapshot.py` | `test_original_loop_is_reproduced` compares the tool's `original_loop` with values the same function wrote, so it guards against drift of code or data and is not an independent check (my own reimplementation does agree: see below). It imports `tools/make_check_values.py`, which leaves `tools/__pycache__/` after every `pytest` run (gitignored) and accounts for most of the 18 seconds. `test_original_loop_counts_are_consistent` still has two assertions that compare the JSON with itself. | Optional. |
| M9 | Minor | Axis and print wording for growth of 1 | nb1 "Value of 1 AUD invested" under the title "Growth of one dollar"; nb2 the same axis with prints "$1 grew to $2.19"; nb3 "Value of 1 dollar (dollars, log scale)"; nb4 "Value of $1"; nb5 "Growth of $1"; nb6 "Growth of 1". All correct; five wordings. | One wording, if wanted. |
| M10 | Minor (carried, by design) | README, lab, assessment; `data/ndx_prices.csv` | The heading "Using AI assistants" is followed by the same words in bold (standard paragraph). `ndx_prices.csv` is 1,974,373 bytes, the only file over 1 MB (default D16). | None. |

## Finding coverage (`CONTENT_REVIEW.md`)

R = resolved, P = partly, NA = content removed, O = left for the owner. Evidence is from my own reading and runs.

| ID | Status | Evidence |
|---|---|---|
| E1 | R | `data/ndx_constituents.csv` is the default; nb4 section 2 is off by default and picks the table with `"Ticker" in table.columns`. The repository history supports the text (commit `5011068`, 19 March 2025, "Update Column name for Wikipedia table"). Live path not run. |
| E2, E3 | R | Lab cell 31: one run cell on `EXTENSION`, correct keyword for each function. |
| E4 | R | `data/amd_prices.csv` has plain dates; the filter prints 505 rows. |
| E5 | R | nb4 section 5: wrong legend labelled as wrong; short leg -898,383, long/short 863,568 (recomputed). |
| E6 | R | nb4 section 6(a): 1.78 against 1.46 for QQEW (recomputed 1.7782 and 1.4604); exercise 5: 28.6% against 18.6% a year (recomputed). |
| E7 | R | nb5 section 5 and section 9; nb7 section 5 (universe alpha t 3.36 against QQQ, 6.71 against QQEW; recomputed). |
| E8 | R | nb5 sections 2 to 4: 113 zeros, 364 and 111 truncated windows (rebuilt by my own code); `bt.window_dates` refuses 30 June 2020. |
| E9 | R | nb5 section 1 "What this is not"; section 8 builds the rebalanced chain. |
| E10 | R | nb5 sections 5 to 7: per cent, labelled, with autocorrelation and four non-overlapping samples. |
| E11 | R | nb4 section 6(b). |
| E12 | R | nb4 section 6(d) and section 8. |
| E13 | R | nb4 section 6(c): 85 eligible against 78 (recomputed, same seven names). |
| E14 | R | Lab step 5: peak capital, return on peak capital, money-weighted return, buy and hold (example 10.62% recomputed). |
| E15 | R | Lab step 0 text on what the close is. |
| E16 | R | nb3 section 6 defines the stochastic oscillator correctly; the three assessed indicators are named and classified only. No teaching file, test, tool or withheld solution implements a rate-of-change rule, a moving-average comparison or MACD (pattern search of all code and solution blocks: no hit). |
| E17 | R | `hedge_funds.png` deleted; nb3 section 1 table with sources. |
| E18, E19, E20, E21 | R | nb3 sections 2, 4, 8, 1. Driehaus facts checked against the obituary (founded 1982; the *Barron's* quotation; "Various authors disagree ..."). Fee figures checked against the IG article ("now stands at 1.35%", "16.01%"). |
| E22 | P / O | nb2 section 4 states the course convention; brief unchanged; Owner box A. |
| E23, E24, E26 | O | Owner box B, C, D. |
| E25 | P / O | nb3 sections 2, 3, 6 say what the evidence covers; Owner box F. |
| E27 | O | No key-like string in the working tree (pattern searches, counts only; nothing printed). "NewsAPI" appears only as a word in `CONTENT_REVIEW.md`, which carries no fragment of the key. Revocation is the owner's. |
| E28 | R | Fresh install exit 0; no `pip` cell; `textblob` gone; `ipykernel` present. |
| E29 | R | No `inplace=True` anywhere. |
| E30 | NA | Old notebooks deleted. |
| G1 | R | nb1 (returns, `rolling`, `ewm`, `shift`), nb2 (signal, position, equity curve, trades, markers) on a rule that is not assessed. |
| G2 | R | nb1 sections 2, 7; nb4 section 2. |
| G3 | R | nb3 section 5. |
| G4 | R | nb3 section 7 table and the notebook each row points to. |
| G5 | R | nb6. |
| G6 | R | nb1 section 1; nb4 section 1 (NVDA 1.1493 times 40). |
| G7 | O | Owner box E. |
| G8 | R | nb3 section 3: design, skip month, factor data, t-statistic; exact J and K values deliberately not quoted. |
| G9 | R | nb3 section 7; nb7 sections 6 and 7. |
| G10 | R | All notebooks ran with the network blocked. |
| G11 | R | README sections; `.devcontainer/devcontainer.json` as specified (not built by me). |
| G12 | P | Worked pattern, hand example and `check_baseline` are there. The extension rules still have the gap in X1. |
| G13 | R | "What did we find?" in nb4, nb5, nb6, nb7. |
| G14, G15 | P / O | Taught in nb2 exercise 2 and nb6 (table, exercise 5); Owner box G. |
| S1 to S5 | R | Numbered notebooks; each "Next" names the following file. |
| S6 | O | Owner box H. |
| P1, P2 | R | All seven: objectives, time, "Before you start", at least two "Predict the output" prompts, five exercises with collapsed solutions, recap, next. |
| P3, P4 | R | No table dump; snake-case names. |
| P5 | P | Baseline rules are exact. Extension rules: X1. |
| P6 | R | Stubs raise `NotImplementedError` with a message. |
| P7 | P / O | AI paragraph word for word as CROSS_CHECK 3.1 (checked by string comparison in the README, lab and brief); Owner box H, K. |
| P8 | R | No marketing lines; no table of market makers. |
| P9 | R | All charts viewed: titles, axis labels with units, legends. M1 and M9 are the remainder. |
| P10 | R | CBA and BHP carry notebooks 1, 2, 6, 7. |
| P11 | R | nb5 section 1. |
| P12 | P / O | nb1 section 6 defines the exponential average and `adjust=False`; Owner box F. |
| X1, X2, X4, X5 | NA | Old notebooks deleted. |
| X3 | R | Image deleted. |
| X6 | R | Stored equals fresh. |
| X7 | R | Kernelspec on all nine. |
| X8, X9, X10 | R | Lab rewritten; brief typos fixed (diff below); `.gitignore` and `requirements.txt` as specified. |
| X11 | P | `Lab/AMD.csv` replaced; `ndx_prices.csv` stays at 1.97 MB by default D16. |
| X12 | R | No em dash outside the brief's original text (4, all original); no American spelling outside code keywords, library names and one paper title. |

## Blueprint file plan, module API and cross-check items

- File plan (2.1): every listed file is present; the three old notebooks, `Lab/AMD.csv` and both PNGs are gone. One file beyond the plan: `tools/run_notebooks.py` (untracked). `output/build_report.json` is in the working tree and gitignored.
- Module (section 3): 30 public functions with the names and signatures of the blueprint tables, each with a docstring; two private helpers; no type hints, no `inplace`, no `np.random`. Not changed since the checkpoint commit.
- No `.py` file existed at `599d099`, so no importable name can break. The lab's five function names and signatures are the same as at `599d099` (`trading_algorithm_1`, `profit_and_loss`, `return_on_investment`, `profit_taking_strategy`, `stop_loss_threshold`); the withheld solutions call them with the old keywords and run.
- `raises-exception` tags: nb1 cell 21, nb2 cell 58, lab cells 16, 26, 31, 34. No other error output.
- Built differently from the blueprint, all recorded: times of nb3 (60 and 75) and nb7 (90 and 100) against 45/60 and 65/75; `%xmode` in the two deliberate-error cells; 55 tests against 50; `zip` and `enumerate` used (M4).
- Optional marking (CROSS_CHECK Part 2): nb3 sections 1 and 8, nb4 section 2, exercise 5 of nb1, nb2, nb5, nb7 carry "(optional)"; the README has Core and With optional columns (525 and 610 minutes; both sums check); the lab is counted as class time.
- "Using AI well" (CROSS_CHECK 3.2): nb6 section 8 has the heading, the four bold labels in order, a weak and a specified prompt, the two known values as `assert` lines, and the closing line word for word. Superseded in scope by C20 (X3).
- A39: every notebook under 1 MB (largest 720,516 bytes); no table longer than 10 rows. A40: labels as specified.

## Verified correct

- **Numbers.** Every figure printed by notebooks 1 to 7, their 34 solutions and the lab that I recomputed agrees with my own code. Notebook 1: 4,045 rows, 21 January rows, -38.2%, -38.9%, 5.4339, 2.1895, 3.7861, 56.91 and 55.03, 16.5% and 109.9% on 6 April 2020, 4,130 / 86 / 107 / 3,938, 25 highs, 6.43 and 3.14; the 50-day average does turn on 26 May 2020. Notebook 2: 689 and 547, 1,955 and 2,090, +119.2%, +543.4%, 48.3%, +3,987.6%, 97 and 96, +1.37% and -1.65%, 18.65, 193 trades, six buys and six sells in 2020 on the dates the text names, +50.9% at lag 2, BHP -6.5% with 197 trades, 55/20 and 100/50. Notebook 3: 327.03, 521.61, 0.85, -52.61%, the four period means and t-statistics, the eight worst months (six in the 1930s), -74.2% and -49.4% with the market figures, the `wml` comparison. Notebook 4: winners, losers, 2,761,951 and 1,898,383, 1.78 against 1.46, 85 eligible, VRTX for REGN, the weights, all five exercises. Notebook 5: the old loop (2,756, 113, 364, 111, -12,213.90, 329,842.39, medians 191,380 and 27,707), 2,388 windows and their table, autocorrelations, the four non-overlapping samples, the four chains (2.30, 0.53, 0.34, 1.00), the peak and trough of the chain, exercises 1 to 5 (114 months, -0.014%, 0.373%, 0.90). Notebook 6: 5.0% and 12.3%, 11.8% and 20.2%, 0.474 and 0.675, 0.58 at 2%, t 2.71, -19.2% and -39.0%, the half-and-half row, the five-row Nasdaq table, +80.7%, break-even 40.59 basis points, 521 days under water, the nine-pair grid. Notebook 7: all regressions (CBA 1.025, 0.0143, +5.56%, t 1.66, R-squared 0.559; reversed slope 0.545; winners 1.364, +20.1%, t 1.43; breakout 0.340; the chained fits; QQEW 0.986, +8.8%, t 6.71), the yearly counts for the levered fund, the 2008 and 2009 tables and cumulative returns, betas -0.30, -1.08, 2.98, 0.69, the rolling beta and its five lowest values, the drawdown figures, the sub-period alphas.
- **Lab.** Baseline on AMD 2020 to 2021: 249 buys, purchases 2,062,636.00, profit 1,520,474.00, ROI 73.72%, money-weighted 81.73%, buy and hold 193.08% and 71.32% a year, all from my own loop. Worked example 10.62%. Profit-taking: see X1.
- **Prose against output.** Every number I read in the prose matches a printed value in the same notebook. Statements read from charts hold (similar steepness of 2012 to 2015 and 2023 to 2025 on the log axis; the 2013 peak in the four samples; dips of the rolling beta in the early 1930s, mid 1970s and 2003 to 2004; the 1932 hole closing in December 1956; 93% of months from 1958 to 2008 within 20% of the peak).
- **Finance and statistics statements** found sound: the lag convention and why the unlagged gap equals entry-day growth over exit-day growth; simple returns compound and log returns add; the standard error and t-statistic; Sharpe ratio times root-years equals the t-statistic at a zero rate; half-and-half keeps the Sharpe ratio; the chord argument in nb6 exercise 3; raw intercept equals excess-return alpha plus (1 - beta) times the risk-free rate; the standard error of a difference; factor alpha above its mean because beta is negative; the share-of-squared-returns explanation of the 0.34 beta.
- **Citations.** The six papers' journal, volume and pages agree with what I know of them; the paraphrases of the three abstracts are accurate. French library page: NYSE decile breakpoints, monthly construction, months -12 to -2, January 1927 to October 2026. Obituary and fee article: as quoted.
- **Cross-week pointers** checked against the rebuilt week 1, 2 and 3 files: `bdate_range`, `ffill`, `sort_values`, `.corr()`, histograms and filtering by a condition in FM_intro notebook 8; sets in notebook 5; `try` in notebook 9; `assert` in week 2 notebook 1 section 3; annualising in week 2 notebook 1 section 5; `resample` and a first rolling window there; `DateOffset` in week 2 notebook 2 section 7; the polite request in week 2 notebook 4 section 7; `zip` and `enumerate` in week 3.
- **Assessment.** Diff against `599d099`: the Owner box, the "Before you start" pointer and the AI cell added; `$n$` and `$t$`; five typos; two stub comments; kernelspec. Diff against HEAD: one line in the Owner box. No date, weight, team size or criterion changed; no code, no outputs.
- **Rules.** No secret. No stray `__pycache__`, `.pytest_cache` or `.ipynb_checkpoints` in the repository. 6.0 MB without `.git`.

## Not checked

- `tools/build_data.py` was not run (it compiles and prints its help); no notebook was run with `USE_LIVE_DATA = True`; the devcontainer was not built; Python 3.14 was not tried.
- The TheStreet article cited for Nvidia's splits in nb4 was not opened (the two split dates and ratios agree with what I know). The five Wikipedia pages cited in nb3 section 1 were not opened.
- Blueprint sections 4.3 to 4.7 were not compared row by row with the notebooks this round (round 1 did); I compared the file plan, the module API, sections 4.0 to 4.2, section 11 and the cross-check items.
- The time estimates in the README are the builders' estimates; nothing measures them.
- Whether a copy of the dip-buying lab exists elsewhere: `fm_labs` (now in scope under C22) holds no momentum lab and no file that refers to these functions.
