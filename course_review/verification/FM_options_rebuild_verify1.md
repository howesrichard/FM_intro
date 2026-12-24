# FM_options (week 6) rebuild: independent verification, round 1

Date: 23 December 2026. Verifier did not write any of the rebuilt material and edited nothing in
`/home/user/FM_options`. All work was done on a copy of the working tree (without `.git`) at
`/tmp/claude-0/s/423323922360/scratchpad/work/verify/FM_options_r1/`.

## Verdict

Not ready to commit as it stands. Everything runs, every number checked reproduces, and no secret,
assessed solution, changed assessment term or broken public name was found. Two short passages of
teaching text are wrong and are rated Blocker under the definition given for this step (a wrong
finance or maths statement); each is a one or two sentence fix. Six further items should be fixed
before the coordinator commits, the main one being that the stored charts of six notebooks were
produced with this container's Matplotlib settings and do not match a fresh run in a clean
environment.

## What was run

| # | What | Result |
|---|---|---|
| 1 | Fresh venv `work/verify/venv_r1` (Python 3.13.18) from the copy's `requirements.txt` plus `jupyter nbconvert ipykernel pytest` | Installed cleanly. numpy 2.5.5, pandas 3.1.2, scipy 1.18.1, matplotlib 3.11.2, yfinance 1.9.0, pytest 9.2.0, nbconvert 7.18.0. No week 3 package. |
| 2 | `python -m pytest` in `venv_r1` | 150 passed, 27 skipped (the curve tests), as the foundation record says. |
| 3 | Second venv `venv_r1b`: the same plus `pip install` of a scratch copy of `/home/user/FM_yield_curve` (so nothing was written into that repository) | fm-yield-curve **1.0.0** (the finished week 3 working tree, with `rate_tools` and `zero_curve_from_csv`). `pytest`: 177 passed, 0 skipped. |
| 4 | Run A: all eight notebooks, each alone, fresh kernel, in order, `venv_r1` (no week 3 package), `MATPLOTLIBRC` unset, `HTTP(S)_PROXY`/`ALL_PROXY` pointed at a dead local port and `NO_PROXY` unset | All exit 0, 4 to 20 seconds each, no `--allow-errors`. Only log line besides conversion messages is the IPKernelApp "running over TCP" notice. No stderr output in any cell. |
| 5 | Run B: the same with `venv_r1b` (week 3 package) and the container's `MATPLOTLIBRC` left set | All exit 0. |
| 6 | Cell-by-cell comparison of stored outputs with runs A and B (text, results, errors, image size and bytes) | Text and errors: identical to the stored outputs in every notebook (notebook 7 identical in run B, the with-package path; run A gives the documented flat-rate numbers). Images: see problem S1. |
| 7 | Every collapsed solution (38 blocks: 5 in each of notebooks 1 to 7, 3 in notebook 8) appended to its notebook and executed in `venv_r1b`; notebook 7's five also on the fallback path | All run. The only error is the intended `ValueError` of notebook 7 exercise 4 (and the documented `ImportError` of exercise 3 on the fallback path). Every number in the solution prose was compared with the output: all match. |
| 8 | Core-only run: notebooks 1 to 7 with every code cell under an "(optional)" heading or "Optional:" box removed, plus the four core solutions | All run. No core cell or core solution depends on an optional part. |
| 9 | Independent recomputation, own code from the formulas, no repo imports (`work/verify/tools/indep1.py`, `indep2.py`, `indep3.py`) | Every blueprint section 3.7 value and every key notebook result reproduced (list under "Verified as correct"). |
| 10 | All 33 stored charts and the 9 charts drawn by solutions rendered to PNG and viewed | Labels, titles, legends and units present on all. No misleading scale found (two deliberate clipped axes are stated in the text). |
| 11 | Rules: nbformat validation, metadata, tags, secrets scan, em dashes, spelling, quotes, stray files, sizes, public names, assessment diff | See "Rules" below. |
| 12 | Four cited web sources fetched (ASX contract specifications, Cboe SPX page, AP market report archive, Privault chapter 11 PDF) | All four say what the notebooks and `data/README.md` quote (through the summarising fetch tool for the three web pages; the PDF was text-extracted locally). |

## Problems

Severity: Blocker / Should fix / Minor, with Blocker as defined for this step.

| ID | Severity | Where | Evidence | Suggested fix |
|---|---|---|---|---|
| B1 | Blocker (wrong finance statement; one sentence) | `3_black_scholes.ipynb` cell 28, "`N(-d1)` in the second term is not a probability of anything" | False as written. `N(d1)` is the probability that the call is exercised under the measure that uses the share as numeraire, and `N(-d1)` the same for the put. The repository's own review says so (CONTENT_REVIEW E3: "the exercise probability under the share (stock-numeraire) measure"). The blueprint's fixed wording was only "Neither is a real-world probability". | Replace with: "`N(-d1)` is not the risk-neutral probability of exercise (that is `N(-d2)`) and not a real-world probability. Read it through delta: `N(d1) - 1 = -N(-d1)` is the put's delta (section 8)." |
| B2 | Blocker (wrong statement about the data, contradicted by the file and by notebook 8; two sentences and one solution) | `6_implied_volatility.ipynb` cell 33 "That costs us five expiries and leaves plenty"; cell 43 "The five expiries with merged series have gone, which leaves 51 of the 56"; exercise 4 solution "43 expiries qualify" | Recomputed from the CSV: filter (a) removes rows, not expiries (56 expiries remain after it). The five expiries that disappear are 29, 30, 31 January and 3, 4 February 2025, removed by the 7-day filter (b). All five merged-series expiries (21 Feb, 21 Mar, 17 Apr, 16 May, 20 Jun) are still in `clean`, with 118 rows that were listed once. Notebook 8 cell 23 says this correctly ("leaves 46 of the 51 cleaned expiries") and calls those leftovers untrustworthy, so the two notebooks contradict each other. Exercise 4's 43 expiries include one of the merged-series expiries (42 of the 46 others qualify, which is notebook 8's count). | Cell 33: "That removes most of the rows of five expiries". Cell 43: "The five expiries that have gone are the ones with fewer than 7 days to run; a few once-listed strikes of the five merged expiries remain (118 rows), and we do not use those expiries". Exercise 4: exclude the five merged expiries (as notebook 8 does) and restate the count (42), or say that one of the 43 is built from leftovers. Consider making `clean_option_chain` drop the whole expiry when any key is duplicated; that changes 14,900 to 14,782 everywhere, so only if the coordinator wants it. |
| S1 | Should fix | Stored chart outputs of notebooks 2, 3, 5, 6, 7, 8 | These six were executed with the container's `MATPLOTLIBRC` (figure dpi 200, Inter font): their stored PNGs are byte-identical to run B and twice the pixel size of a fresh run with Matplotlib defaults (for example notebook 3 cell 14: stored 1413 x 802, default 705 x 392). Notebooks 1 and 4 were executed with defaults (byte-identical to run A). So six notebooks' stored images are not what a fresh run in a clean environment or a Codespace produces, and the week has two looks. Sizes: stored total 5.24 MB; all eight with defaults about 3.2 to 3.4 MB (run A total 3.21 MB, in which notebook 7 was on the flat-rate path). With the container settings notebook 4 would be 2.11 MB, over the 1 MB rule, so defaults are the only setting that works for all eight. | Re-execute notebooks 2, 3, 5, 6, 7, 8 with `env -u MATPLOTLIBRC` (notebook 7 in the venv with the week 3 package). Text outputs do not change. |
| S2 | Should fix | `4_simulating_share_prices.ipynb` cells 12, 15, 17, 31; `5_monte_carlo_pricing.ipynb` cell 29 | `np.empty` is used in core teaching cells and is not explained here or used in any earlier week (searched the reviewed week 1 and the built notebooks of weeks 2 to 5: no hit). Notebook 4's own "New Python" list omits it. | One sentence at first use ("`np.empty(n)` makes an array of n slots to be filled in; its starting contents are meaningless"), or use `np.zeros`, which week 1 notebook 8 used. |
| S3 | Should fix (not built) | `CONTENT_REVIEW.md` | The blueprint's file plan and stage 3 require a status table appended to the review. The file is unchanged from `HEAD`. | Append the table (the coverage table below can be the starting point). |
| S4 | Should fix (coordinator decision) | `REWRITE_BLUEPRINT.md` (new, 176 KB, untracked) | Not in the blueprint's file plan. Byte copy of the scratch blueprint: 15 lines contain absolute scratchpad paths, and it describes build venvs and scratch folders that will not exist. | Do not commit it, or commit a version with the scratch paths and build record removed. |
| S5 | Should fix (owner action; known) | `7_discounting_with_a_curve.ipynb`, README, `discounting.INSTALL_COMMAND` | `git tag` in `/home/user/FM_yield_curve` is empty, so the install command shown fails today, and the devcontainer does not install the week 3 package. Every student therefore gets the flat-rate path: the section 4 comparison prints zero differences, the "Predict the output" has no visible answer, and re-running replaces the saved curve outputs with flat-rate ones. The notebook says all this honestly and runs clean on both paths (checked), so this is a delivery gap, not a defect. | Owner creates tag `v1.0.0` on FM_yield_curve after its merge (blueprint Q1), then decides whether to add the Git line to `requirements.txt`. Until then say in the pull request that notebook 7 shows the flat path for students. |
| S6 | Should fix | `6_implied_volatility.ipynb` cell 28 table ("`bid`, `ask` ... at the close"), cells 40 to 41 ("closing bid and ask", "The bid and the ask are both from the close"); `8_extensions_optional.ipynb` cell 21 ("at the close of 29 January 2025"); `option_chain.load_option_chain` docstring ("closing bid and ask") | The file's source and quote time are not recorded (`data/README.md` says so, and notebook 6 itself says "taken to be the close" and, in section 5, that the index level and the quotes "need not have been recorded at the same moment"). The timing of the quotes is then stated as fact in these places. | Use "taken to be closing quotes" consistently, and in notebook 8 "taken to be the close of 29 January 2025". |
| M1 | Minor | `8_extensions_optional.ipynb` cell 35 | "At the forward (the 1.00 column) implied volatility rises with expiry from 28 February onwards": the printed table has 0.1251 (28 Feb) then 0.1247 (31 Mar). | "from 31 March onwards", or "is about 0.125 for the two shortest of these and then rises". |
| M2 | Minor | Blueprint foundation note for `monte_carlo.py` (copied into `REWRITE_BLUEPRINT.md`) | "the checks run before any random number is drawn, so a call that raises does not advance `rng`" is not true for `n_paths = 1`: `monte_carlo_european(..., 1, rng)` and `monte_carlo_asian_call(..., 1, rng)` raise from `monte_carlo_estimate` after the draw (generator state changed; tested). Also `K` is unchecked in the two pricers (`K = -5` returns a price), as the note admits. | Check `n_paths >= 2` before simulating, or correct the note. |
| M3 | Minor (unsourced generalisations) | `1_payoffs_and_parity.ipynb` cell 24 "the most common mistake in a first look at options"; `6_implied_volatility.ipynb` cell 0 "it is how option traders quote prices to each other" | Market-practice and frequency claims with no source. | "a common mistake"; "option prices are often quoted as implied volatilities" or cut. |
| M4 | Minor | Notebooks 4 and 6 | Python used without a word of explanation and not found in earlier weeks: `.nunique()` (notebook 6 cell 27), `np.all` (in the module excerpt of notebook 3 cell 29), `enumerate(..., start=1)` and `.reshape` in the notebook 7 exercise 5 solution. | One clause each. |
| M5 | Minor (template consistency) | All notebooks | "Predict the output" prompts are numbered in notebooks 3, 6 and 8 and unnumbered in 1, 2, 4, 5, 7. Notebook 4 has its title alone in cell 0 and the opening paragraph in cell 1; the others have both in cell 0. The time estimate sits at the top of "Before you start" in notebooks 1, 2, 5 and at the bottom in 3, 4, 6, 7, 8. | Pick one form. |
| M6 | Minor | `1_payoffs_and_parity.ipynb` cell 73 | The "What happened" for the arbitrage table contains a parenthesis about `np.abs` "in the next cell", in the middle of the explanation of the table above. | Move the sentence to just before cell 74. |
| M7 | Minor | `8_extensions_optional.ipynb` cell 16 | "Theta has a dip in the same region" and "mirror-image shapes": gamma peaks near 90 (89.6 on a fine grid) and both thetas are lowest near 107. The qualitative link is right; "the same region" is loose. | "Theta is most negative a little above the strike, gamma largest a little below it". |
| M8 | Minor (size rule) | `data/spx_option_chain_2025-01-29.csv` | 1,963,785 bytes: the only file over 1 MB. Planned by the blueprint and needed by notebooks 6 to 8. | None; recorded because the rule asks for it. |
| M9 | Minor | Stored outputs of notebook 3 cell 59, notebook 4 cells 33 and 43, notebook 5 cells 19 and 64, notebook 6 cell 19 | The stdout of one cell is stored as two or three separate stream outputs (timing of the original run). Concatenated text equals a fresh run; nothing is wrong, the JSON is just fragmented. | Disappears on re-execution (S1). |
| M10 | Minor | `3_black_scholes.ipynb` cell 2 | `black_scholes_d1_d2` is imported and never called (the notebook computes d1 and d2 by hand; the name appears only in the quoted module source). Checked by program for all eight notebooks; this is the only import unused by both code cells and solutions. | Drop it from the import, or use it once in section 4 to confirm the hand values. |

Not a problem, recorded for the coordinator: the departures the builders reported (old notebooks
removed with `git rm`; notebook 1's standard example introduced in section 3; the extra week 1
check and the 1.5618 cell in notebook 1; the `moneyness` helper; the README's extra "What you
learn" column; `data/README.md`'s two changed lines; `crr_parameters_simple` as the name of the
in-notebook function) were all checked and none causes an error or an inconsistency. The week 3
package in the build venv was 0.1.0; I reproduced notebook 7's stored text outputs exactly with
1.0.0, so the stored outputs are right for the finished week 3 code as well.

## Coverage of CONTENT_REVIEW.md (70 findings)

R = resolved, P = partly, N/A = content removed, O = left for the owner. "nb" = new notebook.

| ID | Status | Evidence |
|---|---|---|
| E1 | R | `simulate_gbm_paths` puts `S0` in row 0 and cumulates `n_steps` draws; nb 4 cell 15 asserts loop path equals cumsum path; the bug survives only as optional exercise 5, whose solution I ran (variances 0.0809 / 0.0505 / 0.0401 against 0.04; fixed 0.0404). |
| E2 | R | `rng` required, no default (`TypeError` for an integer, tested); nb 5 section 4 prints 10.3452, 10.7439, 10.6588. |
| E3 | P | nb 3 cell 24 has the blueprint's exact wording; nb 5 section 2 checks N(d2) against 0.5575. But cell 28 then says N(-d1) "is not a probability of anything" (problem B1). |
| E4 | R | nb 3 cell 24: `S0 N(d1)` is a present value; no "probability of delivering stock". |
| E5 | R | Comment block gone; nb 3 cells 24 to 25 give and check the d2 and d1 sentences. |
| E6 | R | nb 4 section 8 property 3, exact wording. |
| E7 | R | nb 4 section 8 properties 1 and 2 and the "care with the wording" list. |
| E8 | R | `"Call"` gives 10.4506, `"c"` raises `ValueError` (tested; nb 3 cells 36 to 39). |
| E9 | R | NumPy functions, arrays accepted, `ValueError` for `T = 0`, `sigma = 0`, `S = -1` (tested). |
| E10 | R | README rewritten in the common order; AI paragraph word for word (checked by program). |
| E11 | R | `requirements.txt` is the blueprint's exact text and installs cleanly into an empty venv; tests and all notebooks run from it alone. |
| E12 | R | nb 4 cell 18 "exact step, not an approximation"; nb 5 section 9 optional Euler cell (numbers reproduced). |
| E13 | R | nb 1 section 2 defines European and American and says which the formula prices; nb 2 section 8 prices the American put. |
| E14 | R | nb 4 section 4 wording and simulation (110.44 / 108.13 / 0.0792 reproduced). |
| E15 | N/A | Archive deleted; nb 8 section 4 draws whole paths and says why there is no payoff diagram. |
| E16 | N/A | Archive deleted; one barrier type, described once. |
| E17 | N/A | Lookbacks not restored. |
| E18 | N/A | Archive deleted; paths start at `S0`. |
| E19 | R | nb 8 cell 59 "estimated price" and "risk-neutral probability". |
| E20 | R | Picture redrawn from node probabilities (nb 2 cell 67); `dt` named correctly; `round` not `int` (cells 38 to 39). |
| E21 | O | Spreadsheet deleted from the working tree; whether it is used in a lecture is for the owner (blueprint section 7). |
| G1 | R | nb 2. All tree values recomputed independently. |
| G2 | R | nb 2 section 2, nb 5 section 2 (drift experiment 7.56 / 10.42 / 13.91 / 18.03 reproduced). |
| G3 | R | nb 1 section 2 table. |
| G4 | R | nb 1 sections 4 and 6, exercises 1, 3, 4. |
| G5 | R | nb 1 section 7; put formula nb 3 section 4; parity asserted in nb 1, 2, 3, 5, 7. |
| G6 | R | nb 5 sections 5 and 6. |
| G7 | R | nb 5 section 8 (6.1650, 5.9478 against 5.9402 reproduced). |
| G8 | R | Delta and vega nb 3; implied volatility nb 6; other Greeks and hedging nb 8. |
| G9 | R | nb 4 sections 2 to 4; SDE shown once with a plain reading. |
| G10 | R | nb 4 section 9 on `data/bhp_prices.csv` (25.5%, 14 days against 3.4 reproduced). |
| G11 | R | nb 3 section 2; limits in nb 4 section 9 and nb 6 section 8. |
| G12 | P | Almost every new function is introduced at first use or carries a pointer, and the pointers I checked against the built earlier weeks are right. `np.empty` is not (S2); three smaller ones in M4. |
| G13 | O | Exercises restored in every notebook. No lab or assessment on `main`; that is the owner's question. |
| G14 | R | nb 5 "Why one step was enough" (10.4205 / 10.5070 / 10.4846). |
| G15 | R | Monitoring stated for the Asian option and shown for the barrier (4.235 / 3.819 / 3.568; continuous 3.3329). |
| G16 | N/A | Spread option not restored. |
| G17 | R | By nb 2 and nb 5 section 8. |
| S1 | R | Seven core notebooks and one optional. |
| S2 | R | nb 3 section 1. |
| S3 | R | One `black_scholes.py`; in-notebook versions are stepping stones that are then checked against the module. |
| S4 | R | nb 4 sections 3 and 5. |
| S5 | R | Pricing is its own notebook. |
| S6 | R | `archive/` and `.vscode/` removed (staged deletions). Working tree without `.git` is 7.4 MB. |
| P1 | R | Five exercises with collapsed solutions in nb 1 to 7, three in nb 8; all 38 executed. Predict prompts: 3, 3, 2, 2, 3, 2, 1, 5. |
| P2 | R | Objectives, Before you start, Recap, Next present in all eight (checked by program). |
| P3 | R | nb 1 section 1. |
| P4 | R | nb 3 section 4. |
| P5 | R | nb 3 sections 6 and 7. |
| P6 | R | Plot code in cells; only `plot_binomial_tree` is a function. |
| P7 | R | nb 4 section 5 (100.36 against 108.33; 108.30 with 2,000 paths). |
| P8 | R | nb 4 section 6 (optional), same draws explained. |
| P9 | R | nb 4 section 7, shared x axis, mean and median marked. |
| P10 | R | `S0 = 100`, seeded, no fixed limits. |
| P11 | R | Docstrings only. |
| P12 | N/A | Archive deleted; nb 8 states the barrier must be on the far side. |
| P13 | N/A | Replaced by nb 8 section 4. |
| X1 | P | All eight executed in order from a fresh kernel, execution counts 1..n, plain `python3` kernelspec, no paths in metadata, outputs reproduce. The chart outputs were made under two different Matplotlib settings (S1). |
| X2 | R | `$...$` only. |
| X3 | P | Old unused imports gone; the `yfinance` import sits inside the guarded live cell on purpose. One new unused import: `black_scholes_d1_d2` in nb 3's first cell is never called in a code cell or a solution (M10). nb 7 imports `monte_carlo_asian_call` and `flat_zero_curve` for its exercise solutions only. |
| X4 | R | No mutable default argument in any module. |
| X5 | R | Text rewritten. |
| X6 | R | No single-quoted string in any module or notebook code cell (regex search). |
| X7 | R | No "stock", "expiration" in any notebook; "maturity" only for bills and the curve. |
| X8 | R | Text rewritten. |
| X9 | R | nb 1 cell 21 reminder and pointer; week 4 notebook 1 section 8 does teach `fig, ax` (checked). |
| X10 | R | No Unicode subscripts or superscripts in source (regex search). |
| X11 | R | `.gitignore` equals the blueprint text. |
| X12 | R | `.vscode/` gone, devcontainer equals the blueprint text. Not run on a Codespace. |
| X13 | R | `n_steps`, `n_paths` throughout; one docstring style. |

Blueprint file plan and module API: every file in the plan exists except the status table in
`CONTENT_REVIEW.md` (S3). `REWRITE_BLUEPRINT.md` is extra (S4). Every public function has the
blueprint's signature (compared with `inspect.signature`); `black_scholes`, `tools/build_data.py`,
`requirements.txt`, the devcontainer, `.gitignore`, `pytest.ini` and `data/README.md` are
identical to the blueprint text; the three data files have the blueprint's md5 values, and the
curve file is byte-identical to `/home/user/FM_yield_curve/data/zero_curve_2026-12-16.csv`.
Built differently, beyond what builders reported: notebook 8's sections are numbered 1 to 5 where
the blueprint has A to E, and the continuous barrier value is now sourced (Privault, formula
(11.5), which the blueprint asked to be confirmed before printing).

## Verified as correct

Recomputed with my own code (scalar and array Black-Scholes from `erf`, my own bisection for
implied volatility, my own tree, my own simulators using the specified draw order, my own
least-squares parity fit, my own log-linear curve), then compared with the stored outputs and the
prose:

- **Black-Scholes**: every row of blueprint 3.7 "Black-Scholes" (d1, d2, prices, deltas, vega
  37.524035, gamma, theta, rho, the week 1 example 13.346465 / 0.727897, extremes, the two other
  parameter sets, the three array rows, implied volatilities 0.241117 / 0.133776 / 0.272813, the
  BHP rows including 1.561803). The PDE identity of notebook 8 (0.5225 both sides). Exercise
  numbers of notebook 3 (13.60 / -0.61 / 5.24; below intrinsic up to 89; 35.18 against 35.12;
  hedge losses 0.01, 1.01, 0.84). Vega peaks at 97.05, "a little below the strike", as the text says.
- **Trees**: one-step (6.6667; 9.5929, p 0.504237, put 4.7158), two-step (13.7417; deltas 0.7013,
  1, 0.2963; puts 4.2254 and 4.7158), CRR parameters, the three three-step trees node by node, all
  14 rows of the convergence table for European call, European put and American put, the other
  American puts, the BHP tree values, the 50-step distribution (24.31 to 411.33, 105.1271,
  10.4107), the odd-above and even-below claim for every n from 1 to 200, tree deltas 0.6141 /
  0.6362 / 0.6368, and the exercise boundary of notebook 2 exercise 5.
- **Simulation and Monte Carlo** (seed for seed): terminal-price statistics, the single path
  (91.07, 86.99, 108.48) and the second path 114.04, 20 and 2,000 path averages, the convergence
  table, three runs on one generator, the 200-run study (mean 10.4475, sd 0.1538, 188 of 200), the
  put 5.6122 (0.0275), the drift table, 1 / 12 / 252 steps, parity 4.8083 (0.0641), the Asian
  call for 4, 12, 52, 252 dates with geometric values and closed forms 5.9402 and 5.5655, the
  Asian parity 2.616665, the Euler table, the strike table and spread of the exercises, 2,000,000
  paths (10.4556, 0.0104).
- **BHP**: 1,264 prices, 1,263 returns, 25.54%, mean 10.7%, standard errors 11.4% and 0.5%, 14
  days beyond three standard deviations against 3.4, largest fall -7.3% on 2021-08-18, rolling
  range 15.6% to 37.8%, 2025 alone 23.6% from 253 returns.
- **Option chain**: 24,858 rows, 13 columns, no empty cell, 56 expiries, 6,748 duplicated rows in
  the five named expiries, row counts 18,110 / 15,684 / 14,900, 408 and 2,426, 784 and 319, 94%
  and 73%; for 28 Feb, 31 Mar, 30 Jun, 30 Sep, 31 Dec 2025 the forward, discount factor, implied
  rate, DF x F, largest residual, number of smile points, the implied volatilities at six levels,
  the lowest value and its strike, the largest gap to the vendor column; the 6040 trap (0.1380 /
  0.1257 and 0.1309 / 0.1310); vega 9.86 and spread 0.90; exercise 5 (2.05, 20.10, 91%; 6074.05 /
  0.99716 / 4.51% and 6074.28 / 0.99740 / 4.14%).
- **Curve**: all 11 rows of the discounting table, the node check 2.2e-08, the six-row price table
  with curve and flat rates, monthly forwards 4.9097 / 5.3963 / 4.6555%, Monte Carlo 10.3698
  (0.0467) and flat 10.3676, the Asian pair 6.1676 and 6.1394 with path-wise difference 0.0282
  (0.0001), averages 102.75 and 102.70, the 90-day interpolation 0.98912 / 4.44%.
- **Notebook 8**: digital 0.5303 (0.0015) against 0.5323; barrier table for 12 / 52 / 252 dates
  with knock-in values; the continuous up-and-out value 3.3329 from a different published form of
  the formula (Hull's up-and-in expression) than the one in the notebook; hedging table (-0.054 /
  1.932, -0.009 / 0.942, 0.003 / 0.436, unhedged -3.560 / 17.838), the three growth rates, 30%
  realised (-3.91, 100%), 10% realised (3.47); antithetic 10.4673 (0.0331), correlation -0.499;
  control variate beta 1.0317, 6.1571 (0.00075); down-and-out put 2.17 / 1.90 / 1.73.

Other checks that passed:

- **Tests**: read all five files (104 test functions before parametrisation). None is vacuous:
  every function has asserts or `pytest.raises` blocks against reference values or exact
  relations; the curve tests are skipped, not failed, without the package.
- **Cross-week pointers**, checked against the reviewed week 1 and the built notebooks of weeks 2
  to 5: week 1 notebook 6 sections 7, 10, 11 and exercise 5, notebook 8 sections 3 and 4,
  notebook 9 sections 3 and 5.4, notebook 5 list comprehensions, notebook 3 section 4; week 2
  notebook 1 sections 3, 4, 5 (which does give the "variance adds" reason) and 8, `raise` in
  notebook 2; week 3 notebooks 1, 2 (log-linear interpolation, constant forward rate), 4 section
  4 (`brentq`), 5, 6 (the two-borrowers remark), `rate_tools.discount_factor`,
  `zero_curve_from_csv`, `pyproject.toml`, the two edge rules of `ZeroCurve`; week 4 notebook 1
  sections 3 and 8, `brentq` for a break-even cost in notebook 6, a regression line in notebook 7;
  week 5 notebook 1 sections 5 and 6. The three week 5 numbers quoted in notebook 4 (20.92%,
  17.01%, 27.9%) are printed in the built week 5 notebook 1.
- **Rules**: no key-like string in the tree (only the words "API keys" in the README's AI
  paragraph, and md5 hashes); no assessment or task sheet exists at `HEAD` or in the working tree,
  so nothing to diff, and every solution is to practice work; `black_scholes(S, K, T, r, sigma,
  option_type='call')` gives results identical to the `HEAD` implementation on 216 parameter sets
  (maximum difference 0.0) and week 1's keyword call works; all eight notebooks validate with
  nbformat, have the plain `python3` kernelspec, no extra metadata, and `raises-exception` on
  exactly the three cells the blueprint names (notebook 1 cell 16, 3 cell 38, 6 cell 23); no em
  or en dash, no YouTube link, no `%pip`, no legacy random call, no type hint; no `__pycache__`,
  `.pytest_cache`, `.ipynb_checkpoints` or `output/` in the repository; "Using AI well" appears
  once (notebook 2 section 9) with the four labels and the closing line exactly; optional labels
  and the two README time columns agree with the notebooks (480 and 705 minutes).
- **Sources**: ASX page ("Usually 100 shares per contract"; "American ... or European"; index
  options "European", "cash settled"); Cboe page ("Options can only be exercised at expiration";
  "Positions settle directly to cash"); AP report ("The S&P 500 fell 28.39 points, or 0.5%, to
  6,039.31."); Privault chapter 11: Proposition 11.2, formula (11.5), "This version: May 2, 2026".

## Not checked

- Nothing was run on a GitHub Codespace or on Python 3.14.
- `USE_LIVE_DATA = True` in notebook 4 and `tools/build_data.py --download` were not run (network
  path; read only).
- The install command for the week 3 package from GitHub was not run (the tag does not exist).
- The network was blocked through proxy environment variables only, not at socket level; no
  notebook cell on the default path makes a network call (read and searched).
- The three web pages were read through a summarising fetch tool, not as raw pages.
- CROSS_CHECK amendments A1 to A41 were not walked one by one; the ones that fix file contents,
  names, labels and standard texts for this week were checked through the items above.
- Redistribution terms of the three data files, and the true source and quote time of the option
  chain, cannot be checked from here.
- Reading times in the README are estimates and were not measured.
