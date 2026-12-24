# FM_options (week 6) rebuild: independent verification, round 2

Dates: 23 to 24 December 2026 (UTC). I wrote none of the rebuilt material and edited nothing in
`/home/user/FM_options`. All work was done on a copy of the working tree (without `.git`) at
`/tmp/claude-0/s/423323922360/scratchpad/work/verify/FM_options_r2/`, with my own scripts and
outputs in `/tmp/claude-0/s/423323922360/scratchpad/work/verify/opt_r2/`.

State of the repository while I worked: when I copied it, the rebuild was uncommitted. Part way
through, the coordinator committed it as `ac851bf` ("Rebuild the week ... (checkpoint)"). At the end
`diff -rq` shows my copy equal to the committed tree except for `REWRITE_BLUEPRINT.md`, which was in
the working tree when I copied it and is not in the commit. "Before the rebuild" below therefore
means commit `b1d160f`, not `HEAD`.

## Verdict

No Blocker found. Both Blockers of round 1 are fixed and verified against the data with my own
code. Every notebook installs, runs offline, reproduces its stored outputs (text and images) from a
fresh kernel, and every number I recomputed matches. Three items should be fixed, none of them a
defect that stops the week working: one over-general sentence and one unexplained outlier that
trace back to a single stale quote which the cleaning does not catch (new), and the week 3 tag,
which is the owner's action (carried over). Twelve minor items are listed.

## What was run

| # | What | Result |
|---|---|---|
| 1 | Fresh venv `work/verify/opt_r2_venv` (Python 3.13.18) from the copy's `requirements.txt` plus `jupyter nbconvert ipykernel pytest` | Installed cleanly. numpy 2.5.5, pandas 3.1.2, scipy 1.18.1, matplotlib 3.11.2, yfinance 1.9.0, pytest 9.2.0, nbconvert 7.18.0, ipykernel 7.4.0. No week 3 package. |
| 2 | `python -m pytest` in that venv | 156 passed, 27 skipped (the curve tests). Round 1 had 150 + 27: six new tests. |
| 3 | Second venv `opt_r2_venvb`: the same plus `pip install` of a scratch copy of `/home/user/FM_yield_curve` (nothing written into that repository) | fm-yield-curve 1.0.0. `pytest`: 183 passed, 0 skipped. |
| 4 | Run A: all eight notebooks, each alone, fresh kernel, in order, venv without the week 3 package, `MATPLOTLIBRC` unset, `HTTP(S)_PROXY` / `ALL_PROXY` pointed at a dead local port, `NO_PROXY` unset, no `--allow-errors` | All exit 0 (4 to 19 seconds each). No warning and no stderr output in any cell. Nothing written outside the notebooks. |
| 5 | Run B: the same with the week 3 package installed | All exit 0. |
| 6 | Cell-by-cell comparison of stored outputs with runs A and B (stdout, results, error name and message, image size and image bytes) | Run B: identical in all eight notebooks, images byte for byte. Run A: identical in notebooks 1 to 6 and 8; notebook 7 gives the documented flat-rate numbers (0.952181, 4.9000%, 10.368 against 10.3974, "skipped" cells), as its text says. |
| 7 | All 38 collapsed solutions (5 in each of notebooks 1 to 7, 3 in notebook 8) appended and executed with the week 3 package; notebook 7's five also on the fallback path | All run. Only errors: the intended `ValueError` of notebook 7 exercise 4, and on the fallback path the documented `ImportError` of exercise 3. Every number in the solution prose compared with the output: all match. |
| 8 | Core-only run: notebooks 1 to 7 with every optional code cell removed, plus the four core solutions of each | All run; only the three deliberate errors and the exercise 4 error of notebook 7. No core cell depends on an optional part, including the rewritten exercise 4 of notebook 6. |
| 9 | Independent recomputation, my own code from the formulas, no repository import (`opt_r2/indep.py`, `indep2.py`, `chk.py`) | Everything reproduced; list under "Verified as correct". Two things the notebooks do not say were found: S1 and S2. |
| 10 | All 33 stored charts and the 9 charts drawn by solutions rendered to contact sheets and viewed | Titles, axis labels with units, legends present. Two clipped axes (notebook 2 convergence, notebook 8 hedging histogram) are stated in the text. No misleading scale. |
| 11 | Rules: nbformat validation, metadata, tags, key-like strings, em and en dashes, spelling, quotes, type hints, stray files, sizes, public names, assessment files | See "Rules". |

## Round 1 items: are they fixed?

| Round 1 ID | Status now | Evidence |
|---|---|---|
| B1 (`N(-d1)` "not a probability of anything") | Fixed | Notebook 3 cell 28 now reads "not the risk-neutral probability of exercise (that is `N(-d2)`) and not a real-world probability. Read it through delta". Correct. No other sentence in the week says `N(d1)` or `N(-d1)` is no probability at all. |
| B2 (which five expiries disappear; exercise 4 count) | Fixed | Recomputed from the CSV: 56 expiries remain after filter (a); the five that vanish are 29, 30, 31 January and 3, 4 February 2025 (filter b); the five merged expiries hold 6,872 rows, of which 6,748 are duplicated, 124 survive filter (a) and 118 survive all three; 46 expiries are not merged; 42 of them have at least 20 strike pairs. Notebook 6 cells 33 and 43, the exercise 4 text, hint and solution (46 and 42), exercise 5(b), `clean_option_chain`'s docstring and a new test all say this. Notebooks 6 and 8 now agree. 14,900 rows unchanged. |
| S1 (charts made with the container's Matplotlib settings) | Fixed | Stored images of all eight notebooks are byte-identical to a fresh run with `MATPLOTLIBRC` unset. Notebooks total 3.23 MB; largest is notebook 4 at 903 KB. |
| S2 (`np.empty` unexplained) | Fixed | Explained at first use in notebook 4 section 3, again for the 2-D case in section 5 and in notebook 5 section 5; listed in notebook 4's "New Python". |
| S3 (no status table in `CONTENT_REVIEW.md`) | Fixed | Section "Status after the rewrite": 70 rows, 61 Done, 7 Removed, 2 Owner (counted by program; every finding ID has a row). I agree with the statuses except that G12 has three small leftovers (M3 below). |
| S4 (`REWRITE_BLUEPRINT.md` with scratch paths) | Resolved | Not in commit `ac851bf`; no committed file refers to it. |
| S5 (week 3 tag `v1.0.0` does not exist) | Still open, owner | `git tag` in `/home/user/FM_yield_curve` is empty. See S3 below. |
| S6 (quote time stated as fact) | Fixed | "taken to be" closing quotes in notebook 6 (table, "When it is from", cell 41), notebook 8, `load_option_chain`, `data/README.md`, README. One leftover of the same family: M8. |
| M1 (term structure sentence) | Fixed | Notebook 8 cell 35 now "about 0.125 for the 28 February and 31 March expiries and rises with expiry after that". |
| M2 (`n_paths = 1` advanced the generator) | Fixed | Both pricers raise `ValueError` for 1, 0 and 10.5 before drawing (tested by me and by a new test; generator state unchanged). `K` is still unchecked in the two pricers: M7. |
| M3 (unsourced generalisations) | Fixed in the two places named | Related sentences remain elsewhere: M5. |
| M4 (`nunique`, `np.all`, `enumerate(start=1)`, `reshape`) | Fixed | Each has a clause where it appears. |
| M5 (template consistency) | Fixed | "Predict the output" unnumbered everywhere; title and opening paragraph share cell 0; "Time:" is the last item of "Before you start" in all eight. |
| M6 (`np.abs` sentence misplaced) | Fixed | |
| M7 (gamma and theta "same region") | Fixed | |
| M8 (data file over 1 MB) | Unchanged, by design | 1,963,785 bytes; the only file over 1 MB. |
| M9 (stdout stored as several stream outputs) | Not fixed, harmless | Now notebook 3 cell 59; notebook 5 cells 19, 34, 37, 64; notebook 6 cells 36, 38. The joined text equals a fresh run. It depends on timing, so re-executing moves it around. |
| M10 (unused import in notebook 3) | Fixed | No import in any notebook is unused by both its code cells and its solutions (checked by program). |

Regressions from the fixes: none found. The six new tests pass and are not vacuous, except that
`test_pricers_work_with_two_paths` only asserts that the price and standard error are not negative.

## Problems

| ID | Severity | Where | Evidence | Suggested fix |
|---|---|---|---|---|
| S1 | Should fix (new; over-general statement about the data) | `6_implied_volatility.ipynb` Recap, fourth bullet: "On the S&P 500 chain the line fits to within half an index point." | True for the expiry the notebook fits (31 March 2025: 0.37) and for 28 February, 30 June, 30 September and 31 December (0.36, 0.40, 0.19, 0.44). Not true of the chain: with the notebook's own method, 7 of the 42 usable expiries have a largest residual above 0.5 (6 Feb 2025 0.82; 18 Jul 1.11; 15 Aug 1.25; 19 Sep 1.26; 18 Jun 2026 0.92; 18 Dec 2026 0.73; 20 Feb 2026 25.70), and the notebook's own exercise 5(b) prints 0.64. | "For the 31 March 2025 expiry the line fits to within half an index point." |
| S2 | Should fix (new; one stale quote passes the cleaning) | `6_implied_volatility.ipynb` exercise 4 solution ("Beyond three months they lie between 4.39% and 4.81%"; "This chart is the option market's own discount curve") and its chart | The 4.81% is the 20 February 2026 expiry (387 days). Its parity fit has a residual of 25.70 index points at strike 5450, where the call is quoted 897.5 bid, 977.5 ask (an 80-point spread, no volume, vendor IV 0). That one quote passes the three filters (bid at least 0.5, ask above bid) and drags the least-squares line: discount factor 0.95029 and rate 4.81% with it, 0.95314 and 4.53% without it (largest residual then 0.47). On the solution's chart it is the lone point at T = 1.06 well above its neighbours, and the text explains the scatter at the short end only. Effect elsewhere is negligible: in notebook 8's surface the 387-day row moves by at most 0.0004 in implied volatility (checked at five moneyness levels), and the call and put implied volatilities at the forward still agree. | Smallest fix: two sentences in the solution ("The point at 4.81% is the 20 February 2026 expiry. One deep in-the-money call there has a bid-ask spread of 80 points; its mid is not a price, and it drags the fitted line. Without it the rate is 4.53%."), and "between 4.39% and 4.57%, with one outlier". A sturdier fix is a fourth filter on the relative spread, but that changes 14,900 and every number downstream, so only if the coordinator wants it. |
| S3 | Should fix (owner action; carried over from round 1 S5) | `7_discounting_with_a_curve.ipynb`, README, `discounting.INSTALL_COMMAND` | Tag `v1.0.0` does not exist on FM_yield_curve, so the install command shown fails today and the devcontainer does not install the package. Every student gets the flat-rate path: section 4's comparison prints zero differences and a re-run replaces the stored curve outputs. The notebook says this and runs clean on both paths (run A and run B, and all five solutions on both). FM_yield_curve's working tree was still being edited while I checked (five notebooks modified); its `data/zero_curve_2026-12-16.csv` is byte-identical to the copy here now and must stay so. | Owner creates the tag after week 3 is merged; then decide whether `requirements.txt` gets the Git line. Say in the pull request that notebook 7 shows the flat path until then. |
| M1 | Minor | Stored outputs of `3_black_scholes.ipynb` cell 38 and `6_implied_volatility.ipynb` cell 23 (the two deliberate errors raised inside `black_scholes.py`) | The stored traceback contains the builder's checkout path, `/home/user/FM_options/black_scholes.py`. A run anywhere else stores a different path. Error name and message match a fresh run. Metadata is clean. | Accept, or re-execute in a neutral path. Not worth a round on its own. |
| M2 | Minor (round 1 M9) | Notebook 3 cell 59; notebook 5 cells 19, 34, 37, 64; notebook 6 cells 36, 38 | One cell's stdout stored as two or three stream outputs. | None needed. |
| M3 | Minor (leftover of G12) | `6_implied_volatility.ipynb` cells 27 and 30 (`.unique()`); `8_extensions_optional.ipynb` cells 26, 30 (`np.isnan`, `~np.isnan`), cell 51 (`histtype="step"`) | Used without a word of explanation and not found in the built notebooks of weeks 1 to 5 (searched by program). `.nunique()` is explained beside `.unique()`; the notebook 8 ones are in optional material. | One clause each. |
| M4 | Minor | `8_extensions_optional.ipynb` cell 74: "steps (ii) to (iv) of notebook 5, section 3" | Notebook 5 labels them "Step 1" to "Step 4". | "steps 2 to 4". |
| M5 | Minor (unsourced market-practice statements; same family as round 1 M3) | Notebook 6 section 8 ("It is used as a way of *quoting* prices") and Recap ("the formula survives as a way of quoting prices"); notebook 8 cell 39 ("survives as a way of quoting prices"); notebook 3 section 9 ("Nobody quotes it that way in conversation. A volatility point is 0.01 of `sigma`") | Stated as market practice with no source. I believe them to be true, but the rule asks for a source or a hedge. | A source, or "can be used as" and "A volatility point here means". |
| M6 | Minor | `6_implied_volatility.ipynb` "Your turn" opening sentence | Lists the variables the exercises use; the rewritten exercise 4 also uses `is_duplicated` (and exercise 5 uses `key`), which are not in the list. Both exist after a run from the top. | Add the two names. |
| M7 | Minor (rest of round 1 M2) | `monte_carlo.monte_carlo_european`, `monte_carlo_asian_call` | `K` is not checked: `K = -5` and `K = 0` return a price with no error, although the docstrings now say every check runs before drawing. `test_pricers_work_with_two_paths` asserts only `price >= 0 and standard_error >= 0`. | Check `K > 0` as `geometric_asian_call` does; compare the two-path result with a hand value. |
| M8 | Minor | `data/README.md`, option chain caveat (4): "Index Spot is the index close, which is not taken at the same moment as the option quotes" | Stated as fact. Elsewhere the quotes are "taken to be from the close" and notebook 6 says the two "need not have been recorded at the same moment". The first half is sourced (the AP close of 6,039.31); the second half is an inference from parity. | "which need not have been taken at the same moment as the option quotes". |
| M9 | Minor | `6_implied_volatility.ipynb` cell 78: "The lines cross over between roughly 0.92 and 1.00 of the forward" | Recomputed: the ordering of the four smiles changes between 0.925 and 1.005, and again near 1.055 and 1.08, where the 28 February line turns up and crosses the 31 March and 30 June lines (visible on the chart). | Add "and again on the far right, where the shortest expiry turns up". |
| M10 | Minor (cosmetic; also true of weeks 1 and 2) | Notebook files | Notebooks 1, 4, 5, 7 are nbformat 4.4 (no cell ids); 2, 3, 6, 8 are 4.5. All validate. Opening and saving a 4.4 file in a current Jupyter adds ids and makes a noisy diff. | Normalise to 4.5 if the coordinator normalises the other weeks. |
| M11 | Minor (size rule; round 1 M8) | `data/spx_option_chain_2025-01-29.csv` | 1,963,785 bytes. Planned by the blueprint. | None. |
| M12 | Minor | `6_implied_volatility.ipynb` cell 37 | "at the close there is nothing left to price" for the options that expire on the snapshot date assumes closing quotes, which the notebook elsewhere only "takes" them to be. | "if these are closing quotes there is nothing left to price". |

On severity: S1 is a wrong sentence about the data, the kind round 1 rated Blocker in B2. I rate it
Should fix because the number is right for the expiry the notebook works through, nothing computed
depends on it, and no exercise answer changes. If the coordinator applies the Blocker definition
strictly to any wrong statement, S1 is the one item that would qualify; it is a one-line change.

## Coverage of CONTENT_REVIEW.md (70 findings)

The round 1 table stands; only the rows below changed. R = resolved, N/A = content removed,
O = left for the owner.

| ID | Round 1 | Now | Evidence |
|---|---|---|---|
| E3 | Partly | R | Notebook 3 cell 28 corrected (B1). |
| G12 | Partly | R, with three small leftovers | `np.empty`, `np.all`, `nunique`, `enumerate(start=1)`, `reshape` explained; `.unique()`, `np.isnan`, `histtype` are not (M3). |
| X1 | Partly | R | All eight stored with Matplotlib defaults; outputs reproduce byte for byte; execution counts 1..n; plain `python3` kernelspec; no path in metadata (one path inside two stored tracebacks: M1). |
| X3 | Partly | R | `black_scholes_d1_d2` no longer imported in notebook 3. |

Totals now: 61 resolved (E1 to E14, E19, E20, G1 to G12, G14, G15, G17, S1 to S6, P1 to P11, X1 to
X13), 7 not applicable because the content was removed (E15, E16, E17, E18, G16, P12, P13), 2 left
for the owner (E21 spreadsheet, G13 lab or assessment). This is the same split as the status table
in `CONTENT_REVIEW.md`.

Blueprint file plan and module API: every file in the plan is in commit `ac851bf`, and nothing
extra. Signatures of all 24 public functions match section 3 of the blueprint
(`inspect.signature`). Built beyond the blueprint, all harmless: `_check_at_least_two_paths` in
`monte_carlo.py`, the extra docstring paragraph in `clean_option_chain`, six tests. CROSS_CHECK
items for this week: the AI paragraph is in the README word for word (compared by program, N = 2);
"Using AI well" is section 9 of notebook 2 with the four labels in order and the closing line; the
optional marking matches Part 2 (notebook 7 sections 5 and 6, notebook 4 section 6 and the
derivation box in section 4, notebook 5 section 9, notebook 6 section 7, exercise 5 of notebooks 1
to 7, all of notebook 8); the README table has the two time columns and its totals add up (480 and
705 minutes) and agree with the "Time:" line of each notebook.

## Verified as correct

Recomputed with my own code (Black-Scholes from `erfc`, bisection for implied volatility, a
list-based CRR tree, simulators that follow the stated draw order, a hand-coded least-squares
parity fit, log-linear interpolation of the curve) and compared with stored outputs and prose:

- **Black-Scholes and Greeks**: 10.450584 and 5.573526; d1 0.35, d2 0.15; N(d1) 0.636831, N(d2)
  0.559618; week 1 example 13.346465 and 0.727897; fund put 1.561803; r = 8% row; strikes 80 to
  120 for calls and puts; T = 1, 0.25, 0.01; sigma 0.1 to 0.4; deep in and out of the money; vega
  37.524035 and 9.77 at K = 150; reprice at 0.21 (+0.3757); gamma 0.018762; theta -6.414028 and
  -1.657880; rho 53.232482 and -41.890461; the identity theta + gamma term + r S delta = r price
  (0.5225 both sides); implied volatilities 0.241117, 0.133776, 0.272813; pricing errors -5.5735
  and 88.3382; exercise values 13.6018, -0.6074, 5.2395, 14.8807, 3.5408.
- **Trees**: p 0.504237; 9.5929; put 4.7158; analyst 15.2197; two-step 24.8771, 3.8372, 13.7417;
  deltas 0.7013, 1, 0.2963; two-step European put 4.2254, hold 8.9601, American 4.7158; CRR prices
  for 1, 2, 3, 4, 5, 10, 50, 100, 500, 1000 steps; 1,000-step puts 5.5715 and 6.0896; three-step
  6.1668 and 6.4996; r = 0 equality 7.9636; American call equals European; odd step counts above
  and even below Black-Scholes for every n from 1 to 200; 50-step range 24.31 to 411.33 and mean
  105.1271; exercises 2.9373, 0.4007, 10.7344 / 10.6885 / 10.6768, premiums 0 / 0.1766 / 0.5193 /
  1.0655.
- **Simulation and Monte Carlo, seed for seed**: 10.3452 (0.1477), then 10.7439, 10.6588; 44.43%
  zero payoffs; 42.83 and 230.52; the drift table; put 5.6122 (0.0275); notebook 4's 110.44,
  108.13, 0.0792, 45.03, 0.0709; the single path 91.07, 86.99, 108.48 (its high is on day 51, so
  "early in the year" is right); 20 paths 100.36 (3.65); 2,000 paths 108.30; Asian 6.1650 (0.0270),
  geometric 5.9478, closed forms 5.9402 and 5.5655, standard deviations 21.34 and 12.78, Asian put
  3.5483; barrier 0.1793, 4.2349, 6.2721, 10.5070; continuous up-and-out 3.3329 from Hull's
  up-and-in form, a different expression from the one in the notebook; antithetic 10.4673
  (0.0331), correlation -0.499; control variate beta 1.0317, 6.1571 (0.00075); delta hedging
  -0.054 / 1.932, -0.009 / 0.942, 0.003 / 0.436, -3.91 with 100% losing at 30%, +3.47 with 100%
  gaining at 10%.
- **BHP**: 1,264 prices, 1,263 returns, 25.54%, mean 10.7%, standard errors 11.4% and 0.5%, 14
  days beyond three standard deviations against 3.4, -7.3% and +5.9%, rolling 15.6% to 37.8%,
  2025 alone 23.6%.
- **Option chain**: 24,858 by 13; 12,429 calls and puts; strikes 200 to 12,000; 56 expiries; 6,748
  duplicated rows in the five named expiries; 18,110, 15,684, 14,900; 408 and 2,426; 784 and 319;
  94% and 73%; 51, 46 and 42 expiries; 118 leftovers. For 28 Feb, 31 Mar, 30 Jun, 30 Sep, 31 Dec
  2025: forward, discount factor, rate, DF x F, number of pairs, largest residual, number of
  smile points, implied volatility at six levels, the lowest value and its strike, the gap to the
  vendor column (0.0020 for March). The 6040 trap (0.1380 / 0.1257 and 0.1309 / 0.1310); median
  spread 0.90; flat-volatility put 2.05; the two 21 February fits (6074.05 / 0.99716 / 4.51% /
  0.21 and 6074.28 / 0.99740 / 4.14% / 0.64); exercise 4's ranges 3.52% to 5.58% and 4.39% to
  4.81%.
- **Curve**: discount factors 0.987801, 0.963287, 0.952141, 0.879906; 4.99% at nine months; node
  check 2.2e-08; the six-row price table with curve and flat rates; two-year put 7.0724 against
  6.6861; forward rates 4.9097, 5.3963, 4.6555%; Monte Carlo 10.3698 (0.0467); Asian 6.1676
  against 6.1394, difference 0.0282 (0.0001); averages 102.75 and 102.70.
- Notebook 8's surface table and its counts (42 expiries, 26 with 61 days or fewer, 486 of 546
  cells, 0.1011 and 0.4345) were not rebuilt cell for cell by me; round 1 did that, the outputs
  are unchanged since, and my own values at five expiries agree with the table to interpolation
  accuracy.

Other checks that passed:

- **Prose against outputs**: I read all eight notebooks in full, in order, with their stored
  outputs, and checked every number quoted in "What happened", "Does this make sense?" and
  solution text against the output above it. No mismatch. Derived figures checked by hand include
  "some fifty times smaller" (52.9), "about eight times the standard error" (7.8), "about eleven
  times the bid-ask spread" (10.96), "about 40%" (0.403), "about 7% above" (1.0705), "about 128
  million".
- **Finance and statistics statements**: N(d2) and N(d1) wording; replication and the risk-neutral
  probability; the no-arbitrage condition and its failure case; early exercise of calls without
  dividends and of puts at a zero rate; the half-variance correction and mean against median; the
  five GBM properties; standard error and its square-root rate; why the spread's standard error
  is small; parity with a forward and discount factor; feeding `S = DF * F`; the Black-Scholes
  partial differential equation identity; gamma and vega equal for calls and puts by parity; the
  theta and rho gaps; in-out parity; the antithetic factor `sqrt(1 + c)`; the control variate.
  All correct as written.
- **Tests**: read all five files (108 test functions). Each has asserts or `pytest.raises`
  against reference values or exact relations (checked by program and by reading), apart from
  the weak one in M7.
- **Rules**: no key-like string in any file (pattern search, matches not printed; the only hits
  for the words are "API keys" in the README's AI paragraph); no assessment or task sheet exists
  before or after the rebuild, so there are no terms to diff and every solution is to practice
  work; `black_scholes(S, K, T, r, sigma, option_type='call')` gives results identical to the
  `b1d160f` implementation on 486 parameter sets (maximum difference 0) and keyword calls work;
  unknown option types now raise, which is finding E8's intended change; all eight notebooks
  validate with nbformat, have kernelspec `Python 3` / `python3`, no extra metadata, and
  `raises-exception` on exactly notebook 1 cell 16, 3 cell 38, 6 cell 23; no em or en dash in any
  notebook, module, test, README or data README; no American spelling in prose (regex over
  markdown cells, code comments and the two READMEs); no single-quoted string in code; no type
  hint; no YouTube link, `%pip` or legacy random call; no `__pycache__`, `.pytest_cache`,
  `.ipynb_checkpoints` or `output/` in the repository; tree without `.git` is 5.1 MB.
- **No network by default**: the only network call in a notebook is `yf.download` inside
  `if USE_LIVE_DATA:` in notebook 4 (flag `False`); `tools/build_data.py --download` is the only
  other. Both runs had the proxy variables pointed at a dead port.
- **Data**: md5 of the three data files equals the blueprint's values; the option chain equals
  `work/spx_options_combined.csv`; the curve file equals week 3's current file; `data/README.md`
  records source (not recorded, for the owner to confirm, for the option chain), retrieval date,
  columns and the redistribution caveat for each file.

## Not checked

- Nothing was run on a GitHub Codespace or on a Python other than 3.13.18.
- `USE_LIVE_DATA = True` and `tools/build_data.py --download` were not run. I confirmed only that
  `yf.download` in yfinance 1.9.0 accepts the arguments used.
- The install command for the week 3 package from GitHub was not run (the tag does not exist).
- The network was blocked through proxy environment variables, not at socket level.
- The four web sources (ASX contract specifications, Cboe SPX page, the AP market report archive,
  Privault chapter 11) were not fetched again; round 1 fetched them and the citing text is
  unchanged.
- Cross-week pointers ("week 4, notebook 1, section 8" and the like) were not re-opened one by
  one; round 1 checked them, the wording is unchanged, and the earlier weeks are still being
  edited by other agents, so section numbers there could move after this check.
- Redistribution terms of the data files and the true source and quote time of the option chain
  cannot be checked from here.
- Reading times are estimates and were not measured.
